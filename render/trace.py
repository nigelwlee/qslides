#!/usr/bin/env python3
"""Build traces: turn a deck build's agent log into a step-by-step trace you can scan, then drill into.

  python3 render/trace.py [log.jsonl] [-o out_dir] [--deck deck.md] [--frames]
  python3 render/trace.py index <dir> [<dir> ...] [-o out_dir] [--meta extra.json]

Input: a Claude Code stream-json log (`claude -p --output-format stream-json --verbose > log.jsonl`) or a Claude Code
session transcript (~/.claude/projects/<project>/<session>.jsonl). With no path, the newest transcript for the current
directory is used.

Output (in out_dir, default ./trace/): trace.json (machine) and trace.html (timeline, decisions, flags, spec frames).
- Steps: one per tool call, with time, duration, stage, input and result, ok / error / denied.
- Stages: read pack, read recipe, read source, write spec, render, lint, story check, number trace, bash, other.
- Decisions: recipes read vs the recipe used, the pattern, each gate's result across rounds, the last check's state.
- Spec versions: every deck.md version rebuilt from Write/Edit calls; --frames renders each one to a thumbnail.
- Flags: permission denied, tool errors, finished with open lint or story rows, recipe never read (a recipe file or
  `vault.py show`), recipe previews never opened (no slide preview, which shows each recipe slide beside its
  recipe, opened after the last check_slides run), recipe read but unused, more than 4 render rounds, a word-budget warning left standing, [DATA NEEDED] in the final spec.

`index` scans directories for log.jsonl files, writes one trace per run beside its log, and an index.html table
(cost, time, turns, recipe, pattern, final gate state, flags), sortable, filterable by flag, linking to each trace.
Traces contain slide content: keep them out of git (traces/ and trace/ are ignored).
"""
import html
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE_COLOURS = {"read pack": "#6b7280", "read recipe": "#7c3aed", "read source": "#0891b2", "write spec": "#2563eb",
                 "render": "#059669", "lint": "#d97706", "story check": "#db2777", "number trace": "#9333ea",
                 "bash": "#475569", "note": "#94a3b8", "other": "#64748b"}
PACK_HINTS = ("QUARTERMASTER.md", "AGENTS.md", "CONTEXT.md", "stages/", "_shared/", "skills/", "agents/", "gallery/", "format-examples.md", "canvas.py",
              "vault/INDEX.md", "render/README.md", "docs/")


def ts(s):
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()
    except Exception:
        return None


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(text_of(c.get("text", c.get("content", ""))) if isinstance(c, dict) else str(c) for c in content)
    return str(content or "")


def classify(tool, inp):
    """Stage for one tool call, from its name and input."""
    s = json.dumps(inp) if not isinstance(inp, str) else inp
    path = str(inp.get("file_path", "")) if isinstance(inp, dict) else ""
    cmd = str(inp.get("command", "")) if isinstance(inp, dict) else ""
    if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        return "write spec" if path.endswith(".md") and "deck" in Path(path).name else "other"
    if "lint_slides.py" in cmd or "check_slides.py" in cmd:
        return "lint"
    if "check_story.py" in cmd:
        return "story check"
    if "trace_numbers.py" in cmd:
        return "number trace"
    if "render_deck.py" in cmd:
        return "render"
    if "vault/recipes" in s or "vault.py show" in s:
        return "read recipe"
    if tool in ("Read", "Grep", "Glob") or re.match(r"\s*(cat|head|sed -n|ls|grep)\b", cmd):
        if any(h in s for h in PACK_HINTS):
            return "read pack"
        if "input.md" in s or "page.png" in s or "source" in s.lower() or path.endswith((".png", ".pdf", ".txt")):
            return "read source"
        return "read pack" if tool in ("Grep", "Glob") else "read source"
    if tool == "Bash":
        return "bash"
    return "other"


def summarise(tool, inp):
    if not isinstance(inp, dict):
        return str(inp)[:160]
    if tool == "Bash":
        return re.sub(r"\s+", " ", inp.get("command", ""))[:160]
    if tool in ("Read", "Write", "Edit", "MultiEdit"):
        p = inp.get("file_path", "")
        return f"{tool} {p}" + (f" ({len(inp.get('content', ''))} chars)" if tool == "Write" else "")
    return json.dumps(inp)[:160]


def lint_fix_rows(out):
    return sum(1 for ln in out.splitlines() if "| fix |" in ln and not ln.lstrip().startswith("| id"))


def story_rows(out):
    return [ln for ln in out.splitlines() if re.match(r"\|\s*[\w-]+\s*\|\s*story\s*\|", ln.strip())]


def runs_of(steps, tool):
    """Steps whose command or input mentions a gate tool (one Bash call often renders, lints and checks at once)."""
    return [s for s in steps if tool in json.dumps(s["input"])]


def parse(path):
    """Read a stream-json log or transcript into {meta, steps, specs}."""
    calls, steps, notes, specs = {}, [], [], []
    meta = {"source": str(path), "cost": None, "turns": None, "secs": None, "model": None, "session": None}
    t0 = None
    spec_text = {}  # path -> current text, rebuilt from Write/Edit
    for ln in open(path, encoding="utf-8", errors="ignore"):
        try:
            e = json.loads(ln)
        except Exception:
            continue
        et, t = e.get("type"), ts(e.get("timestamp", "") or "")
        if t and t0 is None:
            t0 = t
        if et == "system" and e.get("subtype") == "init":
            meta["model"] = e.get("model"); meta["session"] = e.get("session_id")
        if et == "system" and e.get("subtype") == "permission_denied":
            c = calls.get(e.get("tool_use_id"))
            if c:
                c["denied"] = (e.get("message") or e.get("decision_reason") or "denied")[:200]
        if et == "result":
            meta.update(cost=e.get("total_cost_usd"), turns=e.get("num_turns"),
                        secs=round((e.get("duration_ms") or 0) / 1000) or None)
        msg = e.get("message") if isinstance(e.get("message"), dict) else None
        if not msg or not isinstance(msg.get("content"), list):
            continue
        for b in msg["content"]:
            bt = b.get("type")
            if et == "assistant" and bt == "tool_use":
                inp = b.get("input") or {}
                st = {"id": b.get("id"), "t": t, "tool": b.get("name"), "stage": classify(b.get("name"), inp),
                      "summary": summarise(b.get("name"), inp), "input": inp, "result": "", "ok": True,
                      "denied": None, "dur": None}
                calls[st["id"]] = st; steps.append(st)
                p = str(inp.get("file_path", ""))
                if st["stage"] == "write spec":
                    cur = spec_text.get(p, "")
                    if b.get("name") == "Write":
                        cur = inp.get("content", "")
                    elif b.get("name") == "Edit":
                        old, new = inp.get("old_string", ""), inp.get("new_string", "")
                        cur = cur.replace(old, new) if inp.get("replace_all") else cur.replace(old, new, 1)
                    elif b.get("name") == "MultiEdit":
                        for ed in inp.get("edits", []):
                            cur = cur.replace(ed.get("old_string", ""), ed.get("new_string", ""), 1)
                    spec_text[p] = cur
                    specs.append({"step": len(steps) - 1, "path": p, "text": cur, "t": t})
                elif b.get("name") == "Bash" and re.search(r"deck\.md", inp.get("command", "")) and \
                        re.search(r"(>|sed -i|tee |\.py\b(?!.*render_deck|.*lint|.*check|.*trace))", inp.get("command", "")):
                    st["spec_outside"] = True
            elif et == "assistant" and bt in ("text", "thinking"):
                txt = (b.get("text") or b.get("thinking") or "").strip()
                if txt:
                    notes.append({"t": t, "kind": bt, "text": txt, "after": len(steps) - 1})
            elif et == "user" and bt == "tool_result":
                c = calls.get(b.get("tool_use_id"))
                if c:
                    c["result"] = text_of(b.get("content"))
                    c["ok"] = not b.get("is_error")
                    if c["t"] and t:
                        c["dur"] = round(t - c["t"], 1)
    for s in steps:
        s["at"] = round(s["t"] - t0, 1) if (s["t"] and t0) else None
    for n in notes:
        n["at"] = round(n["t"] - t0, 1) if (n["t"] and t0) else None
    if meta["secs"] is None and steps and t0 and steps[-1]["t"]:
        meta["secs"] = round(steps[-1]["t"] - t0)
    return {"meta": meta, "steps": steps, "notes": notes, "specs": specs}


def spec_fields(text):
    f = {}
    for key in ("recipe", "pattern", "title"):
        m = re.findall(rf"^{key}:\s*(.+)$", text or "", re.M)
        f[key] = [x.strip() for x in m]
    return f


def analyse(tr, final_spec=None):
    """Decisions and flags from the parsed steps."""
    steps = tr["steps"]
    final = final_spec if final_spec is not None else (tr["specs"][-1]["text"] if tr["specs"] else "")
    fields = spec_fields(final)
    rtext = [json.dumps(s["input"]) for s in steps if s["stage"] == "read recipe"]
    ids = {q.stem for q in (Path(__file__).resolve().parent.parent / "vault" / "recipes").glob("*.md")}
    # any known recipe file named in a recipe read counts ('cd vault/recipes; cat a.md b.md' as well as full paths)
    read_recipes = sorted({m for t in rtext for m in re.findall(r"([\w-]+)\.md", t) if m in ids}
                          | {m for t in rtext for m in re.findall(r"vault\.py show ([\w-]+)", t)})
    seen_png = sorted({m for t in rtext for m in re.findall(r"([\w-]+)\.png", t) if m in ids})
    used = [re.split(r"[\s(]", r)[0] for r in fields["recipe"]]
    lint_runs = [lint_fix_rows(s["result"]) for s in runs_of(steps, "lint_slides.py") + runs_of(steps, "check_slides.py")]
    story_runs = [len(story_rows(s["result"])) for s in runs_of(steps, "check_story.py") + runs_of(steps, "check_slides.py")]
    renders = len(runs_of(steps, "render_deck.py") + runs_of(steps, "check_slides.py"))
    word_warn = [i for i, s in enumerate(steps) if re.search(r"over the \d+-word", s["result"])]
    last_render = max([i for i, s in enumerate(steps) if "render_deck.py" in json.dumps(s["input"])], default=-1)
    flags = []
    den = [s for s in steps if s["denied"]]
    if den:
        flags.append(("permission denied", f"{len(den)} call(s) blocked, e.g. {den[0]['summary'][:70]}"))
    errs = [s for s in steps if not s["ok"] and not s["denied"] and not re.search(r"CHECK \w+:|TO FIX:", s["result"])]
    if errs:
        flags.append(("tool error", f"{len(errs)} failed call(s), e.g. {errs[0]['summary'][:70]}"))
    if lint_runs and lint_runs[-1] > 0:
        flags.append(("open lint rows", f"last lint run still had {lint_runs[-1]} fix row(s)"))
    if not lint_runs and renders:
        flags.append(("no lint", "rendered but never ran lint_slides.py"))
    if story_runs and story_runs[-1] > 0:
        flags.append(("open story rows", f"last check_story run still had {story_runs[-1]} row(s)"))
    if not read_recipes:
        flags.append(("recipe never read", "no vault/recipes/ file was opened"))
    named = [u for u in used if u and u != "none"]
    # check_slides shows each recipe slide beside its recipe picture; a build that never opens a preview after its
    # last check never compared its slides with the recipes it named
    last_check = max([i for i, s in enumerate(steps) if "check_slides.py" in json.dumps(s["input"])], default=-1)
    looked = any(re.search(r"slide-[\w]+\.png", json.dumps(s["input"])) for s in steps[last_check + 1:]
                 if s["tool"] == "Read") if last_check >= 0 else False
    if named and last_check >= 0 and not looked and not seen_png:
        flags.append(("recipe previews never opened", f"named {', '.join(named[:3])}; opened no slide preview after the "
                      "last check_slides run, so never compared the slides with their recipes"))
    unused = [r for r in read_recipes if r not in used]
    closest = [m for r in fields["recipe"] for m in re.findall(r"closest\s+([\w-]+)", r)]
    if read_recipes and not any(u in read_recipes for u in used + closest):
        flags.append(("recipe read but unused", f"read {', '.join(read_recipes[:3])}; spec says {fields['recipe'][:1] or ['(none)']}"))
    if read_recipes and any(c in read_recipes for c in closest) and not any(u in read_recipes for u in used):
        flags.append(("recipe rejected", f"read {', '.join(read_recipes[:3])}, then wrote {fields['recipe'][0][:80]}"))
    if renders > 4:
        flags.append(("many render rounds", f"{renders} renders"))
    if word_warn and word_warn[-1] >= last_render:
        flags.append(("word budget", "the last render still warned over the word budget"))
    if "[DATA NEEDED" in final:
        flags.append(("data needed", "[DATA NEEDED] left in the final spec"))
    if any(s.get("spec_outside") for s in steps):
        flags.append(("spec edited outside Write/Edit", "some spec versions can't be rebuilt from the log"))
    stage_counts = {}
    for s in steps:
        stage_counts[s["stage"]] = stage_counts.get(s["stage"], 0) + 1
    return {"recipe": fields["recipe"], "pattern": fields["pattern"], "title": fields["title"][:1],
            "recipes_read": read_recipes, "recipe_images_seen": seen_png, "recipes_read_unused": unused, "lint_runs": lint_runs,
            "story_runs": story_runs, "renders": renders, "stage_counts": stage_counts, "flags": flags,
            "final_spec": final}


def render_frames(tr, out):
    """Render each spec version to a PNG thumbnail (needs headless Chrome via render_deck.py)."""
    frames = []
    seen = set()
    for i, sp in enumerate(tr["specs"]):
        if not sp["text"].strip() or sp["text"] in seen:
            continue
        seen.add(sp["text"])
        d = out / "frames" / f"v{i:02d}"; d.mkdir(parents=True, exist_ok=True)
        (d / "deck.md").write_text(sp["text"], encoding="utf-8")
        subprocess.run([sys.executable, str(HERE / "render_deck.py"), str(d / "deck.md"), str(d)],
                       capture_output=True, stdin=subprocess.DEVNULL, timeout=300)
        png = sorted(d.glob("slide-*.png"))
        if png:
            frames.append({"version": i, "step": sp["step"], "png": str(png[0].relative_to(out))})
    return frames


E = html.escape


def page(tr, an, frames, title):
    m = tr["meta"]
    rows = []
    events = [("step", s["at"] or 0, i, s) for i, s in enumerate(tr["steps"])] + \
             [("note", n["at"] or 0, n["after"] + 0.5, n) for n in tr["notes"]]
    for kind, _, _, x in sorted(events, key=lambda e: e[2]):
        if kind == "note":
            label = "thinking" if x["kind"] == "thinking" else "says"
            rows.append(f'<tr class="note"><td>{E(str(x["at"] or ""))}</td><td></td><td><span class="chip" style="background:{STAGE_COLOURS["note"]}">{label}</span></td>'
                        f'<td colspan="2"><details><summary>{E(x["text"][:140])}</summary><pre>{E(x["text"][:6000])}</pre></details></td></tr>')
            continue
        s = x
        state = "denied" if s["denied"] else ("ok" if s["ok"] else "error")
        extra = ""
        if s["stage"] == "lint":
            extra = f' · {lint_fix_rows(s["result"])} fix rows'
        if s["stage"] == "story check":
            extra = f' · {len(story_rows(s["result"]))} rows'
        res = (f"DENIED: {s['denied']}\n\n" if s["denied"] else "") + s["result"]
        rows.append(f'<tr class="{state}" data-stage="{E(s["stage"])}"><td>{E(str(s["at"] if s["at"] is not None else ""))}</td>'
                    f'<td>{E(str(s["dur"] if s["dur"] is not None else ""))}</td>'
                    f'<td><span class="chip" style="background:{STAGE_COLOURS.get(s["stage"], "#64748b")}">{E(s["stage"])}</span></td>'
                    f'<td class="st">{state}{E(extra)}</td>'
                    f'<td><details><summary>{E(s["summary"])}</summary><div class="io"><b>Input</b><pre>{E(json.dumps(s["input"], indent=1)[:8000])}</pre>'
                    f'<b>Result</b><pre>{E(res[:8000])}</pre></div></details></td></tr>')
    flags = "".join(f"<li><b>{E(k)}</b>: {E(v)}</li>" for k, v in an["flags"]) or "<li>none</li>"
    fr = "".join(f'<figure><img src="{E(f["png"])}" alt="spec version {f["version"]}"><figcaption>v{f["version"]} · after step {f["step"] + 1}</figcaption></figure>' for f in frames)
    stage_list = "".join(f'<button data-f="{E(k)}"><span class="chip" style="background:{STAGE_COLOURS.get(k, "#64748b")}">{E(k)}</span> {v}</button>' for k, v in sorted(an["stage_counts"].items()))
    def fmt(v, suf=""):
        return "–" if v is None else f"{v}{suf}"
    return f"""<!doctype html><meta charset="utf-8"><title>{E(title)}</title>
<style>body{{font:14px/1.45 system-ui,sans-serif;margin:0;color:#111;background:#fff}}.w{{max-width:1240px;margin:0 auto;padding:20px max(4vw,16px)}}
h1{{font-size:26px;margin:0 0 4px}}.sub{{color:#555;margin:0 0 14px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin-bottom:16px}}
.card{{border:1px solid #e5e7eb;border-radius:8px;padding:12px}}.card h2{{font-size:14px;margin:0 0 6px}}.card ul{{margin:0;padding-left:18px}}
.chip{{display:inline-block;color:#fff;border-radius:10px;padding:1px 8px;font-size:12px;white-space:nowrap}}
table{{border-collapse:collapse;width:100%}}td{{border-top:1px solid #eee;padding:5px 6px;vertical-align:top}}td:first-child,td:nth-child(2){{color:#666;white-space:nowrap;font-variant-numeric:tabular-nums}}
tr.error .st,tr.denied .st{{color:#b91c1c;font-weight:600}}tr.note td{{color:#555}}pre{{white-space:pre-wrap;word-break:break-word;background:#f8fafc;padding:8px;border-radius:6px;max-height:420px;overflow:auto;font-size:12px}}
summary{{cursor:pointer}}.frames{{display:flex;gap:10px;overflow-x:auto;padding-bottom:6px}}figure{{margin:0;flex:0 0 300px}}figure img{{width:300px;border:1px solid #ddd}}figcaption{{font-size:12px;color:#666}}
.filters button{{border:1px solid #ddd;background:#fff;border-radius:14px;padding:3px 8px;margin:0 6px 6px 0;cursor:pointer}}.filters button.on{{outline:2px solid #111}}.tw{{overflow-x:auto}}
.flags li b{{color:#b91c1c}}</style>
<div class="w"><h1>{E(title)}</h1><p class="sub">{E(m.get("source", ""))}</p>
<div class="grid"><div class="card"><h2>Run</h2>cost ${fmt(m.get("cost"))} · {fmt(m.get("secs"), " s")} · {fmt(m.get("turns"))} turns · {len(tr["steps"])} tool calls<br>model {E(str(m.get("model") or "–"))}</div>
<div class="card"><h2>Decisions</h2>title: {E((an["title"] or ["–"])[0])}<br>recipe: {E("; ".join(an["recipe"]) or "–")}<br>pattern: {E("; ".join(an["pattern"]) or "–")}<br>recipes read: {E(", ".join(an["recipes_read"]) or "none")}<br>
lint fix rows per run: {E(" → ".join(map(str, an["lint_runs"])) or "not run")}<br>story rows per run: {E(" → ".join(map(str, an["story_runs"])) or "not run")}<br>renders: {an["renders"]}</div>
<div class="card flags"><h2>Flags</h2><ul>{flags}</ul></div></div>
{f'<h2>Spec versions</h2><div class="frames">{fr}</div>' if fr else ''}
<h2>Timeline</h2><div class="filters">{stage_list}<button data-f="">all</button></div>
<div class="tw"><table><tbody id="tl">{"".join(rows)}</tbody></table></div>
<details><summary>Final spec</summary><pre>{E(an["final_spec"][:20000])}</pre></details></div>
<script>document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{{const f=b.dataset.f;document.querySelectorAll('.filters button').forEach(x=>x.classList.toggle('on',x===b&&f!==''));
document.querySelectorAll('#tl tr').forEach(r=>{{r.hidden=!!f&&r.dataset.stage!==f;}});}});</script>"""


def write_trace(log, out, deck=None, frames=False, title=None):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    tr = parse(log)
    final = Path(deck).read_text(encoding="utf-8") if deck and Path(deck).exists() else None
    an = analyse(tr, final)
    if final and not tr["specs"]:
        tr["specs"].append({"step": len(tr["steps"]) - 1, "path": "deck.md", "text": final, "t": None})
    fr = render_frames(tr, out) if frames else []
    data = {"meta": tr["meta"], "analysis": {k: v for k, v in an.items() if k != "final_spec"},
            "steps": [{k: (v if k not in ("result",) else v[:2000]) for k, v in s.items() if k != "t"} for s in tr["steps"]],
            "frames": fr}
    (out / "trace.json").write_text(json.dumps(data, indent=1, default=str), encoding="utf-8")
    (out / "trace.html").write_text(page(tr, an, fr, title or f"Build trace: {Path(log).parent.name}"), encoding="utf-8")
    return data


def latest_transcript(cwd=None):
    slug = re.sub(r"[^A-Za-z0-9]", "-", str(Path(cwd or os.getcwd()).resolve()))
    d = Path.home() / ".claude" / "projects" / slug
    files = sorted(d.glob("*.jsonl"), key=lambda p: p.stat().st_mtime) if d.exists() else []
    return files[-1] if files else None


def index(dirs, out, meta=None, frames=False):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    extra = json.loads(Path(meta).read_text()) if meta else {}
    rows, all_flags = [], set()
    logs = sorted({p for d in dirs for p in Path(d).rglob("log.jsonl")})
    for lg in logs:
        run = lg.parent.name
        deck = next((p for p in (lg.parent / "deck.md",) if p.exists()), None)
        tdir = out / run
        data = write_trace(lg, tdir, deck, frames, title=f"Build trace: {run}")
        an, m = data["analysis"], data["meta"]
        thumb = lg.parent / "slide.png"
        if thumb.exists():
            (tdir / "slide.png").write_bytes(thumb.read_bytes())
        fl = [k for k, _ in an["flags"]]; all_flags |= set(fl)
        rows.append({"run": run, "cost": m.get("cost"), "secs": m.get("secs"), "turns": m.get("turns"),
                     "recipe": "; ".join(an["recipe"]), "pattern": "; ".join(an["pattern"]),
                     "lint": an["lint_runs"][-1] if an["lint_runs"] else None,
                     "story": an["story_runs"][-1] if an["story_runs"] else None, "flags": fl,
                     "thumb": f"{run}/slide.png" if thumb.exists() else "", **extra.get(run, {})})
    (out / "index.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    cols = ["run", "cost", "secs", "turns", "recipe", "pattern", "lint", "story"] + sorted({k for r in rows for k in extra.get(r["run"], {})})
    head = "".join(f'<th data-k="{E(c)}">{E(c)}</th>' for c in ["slide"] + cols + ["flags"])
    body = []
    for r in rows:
        cells = "".join(f"<td>{E(str(r.get(c, '') if r.get(c) is not None else '–'))}</td>" for c in cols[1:])
        img = f'<img src="{E(r["thumb"])}" alt="">' if r["thumb"] else ""
        body.append(f'<tr data-flags="{E("|".join(r["flags"]))}"><td>{img}</td><td><a href="{E(r["run"])}/trace.html">{E(r["run"])}</a></td>{cells}'
                    f'<td>{E(", ".join(r["flags"]) or "–")}</td></tr>')
    counts = {f: sum(f in r["flags"] for r in rows) for f in all_flags}
    chips = "".join(f'<button data-f="{E(f)}">{E(f)} · {n}</button>' for f, n in sorted(counts.items(), key=lambda x: -x[1]))
    (out / "index.html").write_text(f"""<!doctype html><meta charset="utf-8"><title>Build traces</title>
<style>body{{font:14px/1.45 system-ui,sans-serif;margin:0;color:#111;background:#fff}}.w{{max-width:1240px;margin:0 auto;padding:20px max(4vw,16px)}}h1{{font-size:28px;margin:0 0 4px}}
.tw{{overflow-x:auto}}table{{border-collapse:collapse;width:100%}}th{{text-align:left;cursor:pointer;border-bottom:2px solid #111;padding:6px;white-space:nowrap}}td{{border-top:1px solid #eee;padding:5px 6px;vertical-align:top}}
td img{{width:160px;border:1px solid #ddd}}.filters button{{border:1px solid #ddd;background:#fff;border-radius:14px;padding:3px 9px;margin:0 6px 6px 0;cursor:pointer}}.filters button.on{{outline:2px solid #111}}</style>
<div class="w"><h1>Build traces</h1><p>{len(rows)} runs. Click a run for its step-by-step trace; filter by flag; click a column to sort.</p>
<div class="filters">{chips}<button data-f="">all</button></div><div class="tw"><table><thead><tr>{head}</tr></thead><tbody id="b">{"".join(body)}</tbody></table></div></div>
<script>document.querySelectorAll('.filters button').forEach(b=>b.onclick=()=>{{const f=b.dataset.f;document.querySelectorAll('.filters button').forEach(x=>x.classList.toggle('on',x===b&&f!==''));
document.querySelectorAll('#b tr').forEach(r=>{{r.hidden=!!f&&!r.dataset.flags.split('|').includes(f);}});}});
document.querySelectorAll('th').forEach((th,i)=>th.onclick=()=>{{const tb=document.getElementById('b');const rs=[...tb.rows];const d=th.dataset.d=th.dataset.d==='1'?'-1':'1';
rs.sort((a,b)=>{{const x=a.cells[i].textContent,y=b.cells[i].textContent;const nx=parseFloat(x),ny=parseFloat(y);return (isNaN(nx)||isNaN(ny)?x.localeCompare(y):nx-ny)*d;}});rs.forEach(r=>tb.appendChild(r));}});</script>""", encoding="utf-8")
    return rows


def main(argv):
    args = argv[1:]
    def opt(name, default=None):
        if name in args:
            i = args.index(name); v = args[i + 1]; del args[i:i + 2]; return v
        return default
    out = opt("-o"); deck = opt("--deck"); meta = opt("--meta")
    frames = "--frames" in args
    args = [a for a in args if a != "--frames"]
    if args and args[0] == "index":
        rows = index(args[1:] or ["."], out or "traces", meta, frames)
        print(f"{len(rows)} runs -> {Path(out or 'traces') / 'index.html'}")
        return 0
    log = Path(args[0]) if args else latest_transcript()
    if not log or not Path(log).exists():
        print("no log given and no transcript found for this directory", file=sys.stderr)
        return 2
    data = write_trace(log, out or "trace", deck, frames)
    print(f"{len(data['steps'])} steps; flags: {', '.join(k for k, _ in data['analysis']['flags']) or 'none'} -> {Path(out or 'trace') / 'trace.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

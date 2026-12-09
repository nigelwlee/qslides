#!/usr/bin/env python3
"""Regression cases: one file per logged slide issue, in maintainer/bench/cases/<id>.md (maintainer-only).

    python3 maintainer/bench/cases.py list
    python3 maintainer/bench/cases.py check <case-id> <spec.md>            machine assertions on one build
    python3 maintainer/bench/cases.py run <label> <build-dir>... [--case id ...] [--judge]
    python3 maintainer/bench/cases.py build <label> [--builds 3] [--case id ...]   Haiku builds, then run

`run` takes folders of finished builds named <deck-id>.md (or <deck-id>-<anything>.md); `build` makes them
first (needs the `claude` CLI and SCRATCH set to a folder outside this repo). With --judge, judge-checked
assertions go to a Sonnet judge that sees the rendered slide and the deck's source; without it they are
left "unjudged". Results land in $SCRATCH/cases/<label>/results.json.

L1 rule (set before scoring): a case passes when every assertion passes in at least 2 of 3 builds
(2 of 2 when only 2 builds exist). A case that has passed once is "locked": any later version where it
fails is a regression and blocks that version.

Case file:
    id: kenya-s3
    deck: zenodo-16633170
    locate: 2.18 | 1.58          the main slide whose text holds all of these (commas ignored; 'a ~ b' = either)
    if_absent: fail | pass       pass = leaving the point off the main deck is an acceptable fix
    ...free header lines (kind, found, job) are kept for people...
    ## Assertions
    - machine: pattern=chart | chart_type=column,bar | annotated | highlight | renders | mentions=<regex>
    - judge: <one plain-English pass/fail statement>
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

BENCH = Path(__file__).resolve().parent
ROOT = BENCH.parent.parent
CASES = BENCH / "cases"
sys.path.insert(0, str(ROOT / "render"))

from spec import chart_data, parse_specs  # noqa: E402

TASK = ("Improve this deck so it is board-ready. Output one block per slide. "
        "Do not invent data: if something is missing, write [DATA NEEDED: ...].")
TEXT_FIELDS = ("title", "so_what", "show", "focal", "visual", "side", "body", "label", "chart_data")


# ------------------------------------------------------------------ case files
def load(case_id):
    p = CASES / f"{case_id}.md"
    if not p.exists():
        sys.exit(f"unknown case: {case_id}")
    head, asserts, in_a = {}, [], False
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.strip().lower().startswith("## assertions"):
            in_a = True
            continue
        if in_a:
            m = re.match(r"^\s*-\s*(machine|judge)\s*:\s*(.+)$", ln)
            if m:
                asserts.append({"id": f"a{len(asserts) + 1}", "how": m.group(1), "what": m.group(2).strip()})
        else:
            m = re.match(r"^([a-z_]+)\s*:\s*(.*)$", ln.strip())
            if m:
                head[m.group(1)] = m.group(2).strip()
    head["assertions"] = asserts
    return head


def all_cases():
    return sorted(p.stem for p in CASES.glob("*.md") if p.stem != "README")


# ------------------------------------------------------------------ machine checks
def _norm(s):
    return re.sub(r"(?<=\d),(?=\d)", "", s or "")


def slide_text(s):
    return _norm(" ".join(str(s.get(f, "")) for f in TEXT_FIELDS))


def locate(case, slides):
    """The main slide that is ABOUT these figures: all tokens somewhere on it, ranked by how many sit in its
    picture (visual, chart_data, focal) or headline (title, show). Slide 1 is usually the summary that
    mentions everything, so it is chosen only when no other slide matches."""
    toks = [[_norm(a.strip()) for a in t.split("~") if a.strip()] for t in case.get("locate", "").split("|") if t.strip()]
    has = lambda t, text: any(a in text for a in t)  # 'a ~ b': either spelling counts
    cands = [s for s in slides if re.fullmatch(r"\d+", str(s.get("id", ""))) and all(has(t, slide_text(s)) for t in toks)]
    if len(cands) > 1:
        cands = [s for s in cands if str(s.get("id")) != "1"] or cands

    def score(s):
        pic = _norm(" ".join(str(s.get(f, "")) for f in ("visual", "chart_data", "focal")))
        head = _norm(" ".join(str(s.get(f, "")) for f in ("title", "show")))
        return sum(has(t, pic) for t in toks) + sum(has(t, head) for t in toks)
    return max(cands, key=score) if cands else None


def renders(s, n):
    import render_deck
    try:
        html = render_deck.slide_html(render_deck.v1_upgrade(dict(s)), n)
    except Exception as e:  # noqa: BLE001
        return False, str(e)[:160]
    m = re.search(r"Not rendered: ([^<]*)", html)
    return (False, m.group(1)[:160]) if m else (True, "")


def machine(what, s):
    cd = chart_data(s.get("chart_data"))
    meta = cd[0] if cd else {}
    pattern = (s.get("pattern") or "").split("(")[0].strip().lower()
    if what.startswith("pattern="):
        want = [x.strip() for x in what.split("=", 1)[1].split(",")]
        return pattern in want, f"pattern is {pattern or 'none'}"
    if what.startswith("not_pattern="):
        bad = [x.strip() for x in what.split("=", 1)[1].split(",")]
        return pattern not in bad, f"pattern is {pattern or 'none'}"
    if what.startswith("chart_type="):
        want = [x.strip() for x in what.split("=", 1)[1].split(",")]
        t = meta.get("type", "").lower()
        return any(w in t for w in want), f"chart type is {t or 'none'}"
    if what == "highlight":
        return bool(meta.get("highlight")), f"highlight={meta.get('highlight', '') or 'none'}"
    if what == "annotated":
        has = bool(meta.get("highlight")) or bool(meta.get("diff"))
        return has, f"highlight={meta.get('highlight', '') or 'none'}; diff={meta.get('diff') or 'none'}"
    if what == "renders":
        return renders(s, s.get("id", "1"))
    if what.startswith("mentions="):
        rx = what.split("=", 1)[1]
        return bool(re.search(rx, slide_text(s), re.I)), f"/{rx}/"
    return False, f"unknown machine assertion: {what}"


def check(case, spec_path):
    slides = parse_specs(Path(spec_path).read_text(encoding="utf-8"))
    s = locate(case, slides)
    out = {"slide": s.get("id") if s else None, "results": []}
    for a in case["assertions"]:
        if not s:
            ok = case.get("if_absent", "fail") == "pass"
            out["results"].append({**a, "pass": ok, "why": "point left off the main deck" + ("" if ok else ": slide not found")})
        elif a["how"] == "machine":
            ok, why = machine(a["what"], s)
            out["results"].append({**a, "pass": ok, "why": why})
        else:
            out["results"].append({**a, "pass": None, "why": "unjudged"})
    return out


# ------------------------------------------------------------------ judge
JUDGE = """You check one slide against a few pass/fail statements. Be strict and literal.
Files here: source.md is the original deck as text (its slide images are in {deck}/); slide.png is the rebuilt slide;
spec.md is the rebuilt slide's spec. Open slide.png and source.md first.
For each statement, decide PASS only if a board member looking at slide.png (with its speaker notes in spec.md
as backup only where the statement says so) would see it is true. Use only numbers printed in the source.
Statements:
{items}
Reply with JSON only: {{"results": [{{"id": "a1", "pass": true, "why": "<= 20 words"}}, ...]}}"""


def judge(case, s, spec_path, png, work):
    todo = [a for a in case["assertions"] if a["how"] == "judge"]
    if not todo or not png.exists():
        return {}
    work.mkdir(parents=True, exist_ok=True)
    shutil.copy(png, work / "slide.png")
    src = BENCH / "runs" / case["deck"]
    (work / "source.md").write_text((src / "input.md").read_text(encoding="utf-8").replace("maintainer/bench/runs/", ""), encoding="utf-8")
    (work / case["deck"]).mkdir(exist_ok=True)
    for p in src.glob("slide-*.png"):
        shutil.copy(p, work / case["deck"] / p.name)
    block = "\n".join(f"{k}: {s[k]}" for k in s if k != "id")
    (work / "spec.md").write_text(f"### Slide {s.get('id')}\n{block}\n", encoding="utf-8")
    prompt = JUDGE.format(deck=case["deck"], items="\n".join(f"{a['id']}: {a['what']}" for a in todo))
    r = subprocess.run(["claude", "-p", "--model", "sonnet", "--tools", "Read", "--strict-mcp-config", "--mcp-config",
                        '{"mcpServers":{}}', "--no-session-persistence", "--output-format", "json", prompt],
                       cwd=work, capture_output=True, text=True, stdin=subprocess.DEVNULL,
                       env={**os.environ, "CLAUDE_CODE_DISABLE_ADVISOR_TOOL": "1"}, timeout=900)
    try:
        text = json.loads(r.stdout)["result"]
        res = json.JSONDecoder().raw_decode(text[text.index("{"):])[0]["results"]  # first JSON object only
        return {x["id"]: x for x in res}
    except Exception as e:  # noqa: BLE001
        return {a["id"]: {"pass": None, "why": f"judge failed: {e}"[:120]} for a in todo}


# ------------------------------------------------------------------ run / build
def find_spec(build_dir, deck):
    hits = sorted(Path(build_dir).glob(f"{deck}*.md"))
    return hits[0] if hits else None


def wilson(k, n, z=1.96):
    """95% range for a pass rate seen as k of n builds. 2/3 -> 21%-94%: why 3 builds can't decide a change."""
    if not n:
        return 0.0, 1.0
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def run(label, build_dirs, case_ids, use_judge):
    scratch = Path(os.environ.get("SCRATCH") or sys.exit("set SCRATCH to a folder outside this repo"))
    out_dir = scratch / "cases" / label
    out_dir.mkdir(parents=True, exist_ok=True)
    report = {"label": label, "builds": [str(b) for b in build_dirs], "cases": {}}
    for cid in case_ids:
        case = load(cid)
        rows = []
        for bi, bd in enumerate(build_dirs):
            spec = find_spec(bd, case["deck"])
            if not spec:
                rows.append({"build": bi + 1, "slide": None, "results": [], "pass": False, "why": "no build"})
                continue
            res = check(case, spec)
            if use_judge and res["slide"]:
                rd = out_dir / f"render-b{bi + 1}-{case['deck']}"
                if not rd.exists():
                    subprocess.run([sys.executable, str(BENCH / "render_for_judge.py"), case["deck"], str(spec), str(rd)],
                                   capture_output=True, text=True)
                slides = parse_specs(spec.read_text(encoding="utf-8"))
                s = next(x for x in slides if x.get("id") == res["slide"])
                verdicts = judge(case, s, spec, rd / f"slide-{res['slide']}.png", out_dir / f"judge-{cid}-b{bi + 1}")
                for r in res["results"]:
                    if r["id"] in verdicts:
                        r["pass"], r["why"] = verdicts[r["id"]].get("pass"), verdicts[r["id"]].get("why", "")
            res["build"] = bi + 1
            res["pass"] = all(r["pass"] is True for r in res["results"])
            rows.append(res)
        need = math.ceil(len(rows) * 2 / 3)  # 2 of 3, 4 of 6: a case passes in two thirds of builds
        passed = sum(r["pass"] for r in rows)
        lo, hi = wilson(passed, len(rows))
        report["cases"][cid] = {"builds": rows, "passed": passed, "of": len(rows), "pass": passed >= need,
                                "ci95": [round(lo, 2), round(hi, 2)],
                                "unjudged": any(r["pass"] is None for row in rows for r in row["results"])}
    (out_dir / "results.json").write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    for cid, c in report["cases"].items():
        flag = "PASS" if c["pass"] else ("UNJUDGED" if c["unjudged"] else "FAIL")
        print(f"{flag:9} {cid:18} {c['passed']}/{c['of']} builds  (true pass rate likely {c['ci95'][0]:.0%}–{c['ci95'][1]:.0%})")
        for row in c["builds"]:
            bad = [f"{r['id']} {r['what'][:50]} ({r['why']})" for r in row["results"] if r["pass"] is not True]
            print(f"   build {row['build']}: slide {row['slide']}  " + ("all pass" if not bad else "; ".join(bad)))
    print(f"\nresults: {out_dir / 'results.json'}")
    return report


def build(label, n, case_ids, use_judge):
    scratch = Path(os.environ.get("SCRATCH") or sys.exit("set SCRATCH to a folder outside this repo"))
    decks = sorted({load(c)["deck"] for c in case_ids})
    base = scratch / "cases" / label
    procs, dirs = [], []
    for b in range(1, n + 1):
        pack = base / f"pack{b}"
        if not pack.exists():
            shutil.copytree(ROOT, pack, ignore=shutil.ignore_patterns(".git", "maintainer", "__pycache__", "*.pyc", ".DS_Store"))
        out = base / f"build{b}"
        out.mkdir(parents=True, exist_ok=True)
        dirs.append(out)
        for d in decks:
            if (out / f"{d}.md").exists():
                continue
            src = BENCH / "runs" / d
            (pack / d).mkdir(exist_ok=True)
            (pack / d / "input.md").write_text((src / "input.md").read_text(encoding="utf-8").replace("maintainer/bench/runs/", ""), encoding="utf-8")
            for p in src.glob("slide-*.png"):
                shutil.copy(p, pack / d / p.name)
            prompt = f"Read QUARTERMASTER.md and follow its process. Then read {d}/input.md (and the slide images it lists). {TASK}"
            log = open(out / f"{d}.jsonl", "w")
            procs.append((subprocess.Popen(["claude", "-p", "--model", "haiku", "--tools", "Read", "--strict-mcp-config", "--mcp-config",
                                            '{"mcpServers":{}}', "--no-session-persistence", "--output-format", "stream-json", "--verbose", prompt],
                                           cwd=pack, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                           env={**os.environ, "CLAUDE_CODE_DISABLE_ADVISOR_TOOL": "1"}), out / f"{d}.jsonl"))
    for p, f in procs:
        p.wait()
        res = None
        for ln in f.read_text(encoding="utf-8").splitlines():
            try:
                e = json.loads(ln)
            except ValueError:
                continue
            if e.get("type") == "result":
                res = e.get("result")
        if res:
            f.with_suffix(".md").write_text(res, encoding="utf-8")
        else:
            print(f"no result: {f}")
    return run(label, dirs, case_ids, use_judge)


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    ids = [a[i + 1] for i, x in enumerate(a) if x == "--case"] or all_cases()
    use_judge = "--judge" in a
    if a[0] == "list":
        for c in all_cases():
            h = load(c)
            print(f"{c:18} {h.get('deck', ''):18} {h.get('kind', ''):14} {len(h['assertions'])} assertions")
    elif a[0] == "check":
        print(json.dumps(check(load(a[1]), a[2]), indent=1, ensure_ascii=False))
    elif a[0] == "run":
        skip = {i + 1 for i, x in enumerate(a) if x == "--case"}
        dirs = [x for i, x in enumerate(a) if i >= 2 and i not in skip and not x.startswith("--")]
        run(a[1], dirs, ids, use_judge)
    elif a[0] == "build":
        n = int(a[a.index("--builds") + 1]) if "--builds" in a else 3
        build(a[1], n, ids, use_judge)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()

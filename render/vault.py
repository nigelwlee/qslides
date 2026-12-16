"""Slide vault: find the recipe for a slide's job, and keep vault/INDEX.md in step with the recipes.

usage:
  python3 render/vault.py index                 rewrite vault/INDEX.md (and the layout menu in QUARTERMASTER.md, if it has one)
  python3 render/vault.py show <id> [<id> ...]  recipes' anatomy, rules and spec to copy; with 2+ ids, one side-by-side
                                                picture of them to choose from
  python3 render/vault.py suggest "<text>"      recipes for a relationship or a `show` line, best first
  python3 render/vault.py suggest deck.md       one line per slide: the recipe its relationship points to
  python3 render/vault.py gaps deck.md ...      tally 'recipe: none (closest X): why' lines: the next recipes to build
  python3 render/vault.py keep <image> <id>     keep a slide the owner likes: copy it to vault/originals/ (git-ignored)
                                                with a tag file to fill in (job, use when, signal words, anatomy, scores)
  python3 render/vault.py originals             list kept slides: tags, and the recipe each became (or its gap)

Builders that can only read files use vault/INDEX.md; this script writes it, so the two never drift.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RECIPES = HERE.parent / "vault" / "recipes"
INDEX = HERE.parent / "vault" / "INDEX.md"
ORIGINALS = HERE.parent / "vault" / "originals"  # private: git-ignored, never committed (source slides and their wording)
TAGS = ["job", "use_when", "signal_words", "anatomy", "devices", "scores", "triage", "recipe", "gap", "source", "added"]

# vault job (screen tag) -> the pack's relationship names (QUARTERMASTER.md step 2 table)
JOB_TO_REL = {
    "ranking": "ranking", "composition": "parts", "drivers-of-change": "parts", "composition-shift": "change",
    "before-after": "change", "trend-over-time": "over time", "forecast-with-history": "over time",
    "trend-vs-benchmark": "gap to target", "gap-to-target": "gap to target", "single-number": "one number",
    "options-compared": "choices", "process-steps": "sequence", "timeline": "sequence",
    "claim-with-reasons": "structure", "table-detail": "exact values", "correlation": "position",
    "roadmap": "sequence", "evidence-quote": "evidence", "linked-points": "structure", "recommendation": "structure",
    "decision": "choices", "framework": "structure", "tracker": "sequence",
}
MENU_START, MENU_END = "<!-- layout-menu:start -->", "<!-- layout-menu:end -->"
RELS = ["one number", "change", "gap to target", "ranking", "over time", "parts", "sequence", "structure",
        "choices", "position", "evidence", "exact values"]
REL_WORDS = {  # words in a relationship or show line -> relationship
    "ranking": ["rank", "largest", "biggest", "leads", "top", "behind", "ahead of"],
    "parts": ["parts", "share of", "split", "mix", "composition", "drivers", "breakdown", "segment"],
    "change": ["before", "after", "shift", "change between", "from", "then vs now", "moved"],
    "over time": ["over time", "trend", "growth", "forecast", "cagr", "by 20", "since"],
    "gap to target": ["target", "goal", "benchmark", "gap"],
}


def load():
    out = []
    for p in sorted(RECIPES.glob("*.md")):
        t = p.read_text(encoding="utf-8")
        g = lambda rx: (re.search(rx, t, re.S) or [None, ""])[1].strip()
        job = g(r"\*\*Job:\*\*\s*`([^`]+)`")
        rules = [r.strip("- ").strip() for r in g(r"## Rules\n(.*?)\n## ").splitlines() if r.strip().startswith("-")]
        spec = g(r"```\n(### Slide.*?)```")
        sg = lambda rx: (re.search(rx, spec, re.M) or [None, ""])[1].strip()
        out.append({"id": p.stem, "job": job, "rel": JOB_TO_REL.get(job, job), "title": g(r"^# (.+?)\n"),
                    "pattern": sg(r"^pattern:\s*(\S+)"), "ctype": sg(r"^chart_data:\s*type=([\w-]+)"),
                    "use": re.sub(r"^\*\*Use when\*\*\s*", "", g(r"(\*\*Use when\*\*.*?)\n")),
                    "signals": [s.strip(" .") for s in g(r"\*\*Signal words:\*\*(.*?)\n").split(",") if s.strip()],
                    "rules": rules, "path": f"vault/recipes/{p.name}",
                    "liked": "owner-liked" in g(r"\*\*Provenance:\*\*(.*?)$")})
    return out


CANON = [("one number", "one number"), ("change", "change"), ("then vs now", "change"), ("gap", "gap to target"),
         ("rank", "ranking"), ("over time", "over time"), ("trend", "over time"), ("change over time", "over time"),
         ("parts", "parts"), ("drivers", "parts"), ("sequence", "sequence"), ("structure", "structure"),
         ("reasons", "structure"), ("choices", "choices"), ("position", "position"), ("evidence", "evidence"),
         ("exact values", "exact values"), ("decision", "choices")]


def canon(relationship):
    """The pack's relationship name for a spec's `relationship:` field ('Choices against criteria' -> choices)."""
    low = relationship.lower().strip()
    best = [(len(k), v) for k, v in CANON if low.startswith(k)]
    return max(best)[1] if best else None


def rel_of(text):
    low = text.lower()
    c = canon(text)
    if c:
        return c
    hits = {rel: sum(w in low for w in ws) for rel, ws in REL_WORDS.items()}
    exact = [r for r in REL_WORDS if low.strip().startswith(r)]
    return exact[0] if exact else max(hits, key=hits.get) if max(hits.values()) else None


def suggest(text, recipes=None):
    """Recipes for a relationship or show line, best first (relationship match, then signal words)."""
    recipes = recipes if recipes is not None else load()
    low, rel = text.lower(), rel_of(text)
    scored = [((r["rel"] == rel) * 10 + sum(s.lower() in low for s in r["signals"]), r) for r in recipes]
    keep = 10 if canon(text) else 2  # a named relationship must match; free text needs the relationship or 2 signal words
    return [r for s, r in sorted(scored, key=lambda x: -x[0]) if s >= keep]


def show(p):
    """What a builder needs from one recipe, in one read: anatomy, rules, the spec to copy, and the picture to look at
    (why-it-works prose and provenance are left out)."""
    t = p.read_text(encoding="utf-8")
    sec = lambda name: (re.search(rf"## {name}\n(.*?)(?=\n## |\Z)", t, re.S) or [None, ""])[1].strip()
    liked = " ★ owner-liked" if "owner-liked" in t else ""
    return (f"# {p.stem}{liked}\n\nANATOMY\n{sec('Anatomy')}\n\nRULES\n{sec('Rules')}\n\nSPEC (copy, then replace every "
            f"FORMAT EXAMPLE value)\n{(re.search(r'```\n(### Slide.*?)```', t, re.S) or [None, ''])[1].strip()}\n\n"
            f"PICTURE: vault/recipes/{p.stem}.png (check_slides shows it beside your slide)")


def contact_sheet(ids):
    """One image of several recipes' pictures, labelled, for choosing between them in one look (PIL, else Chrome)."""
    import tempfile
    out = Path(tempfile.gettempdir()) / f"recipes-{'-'.join(i[:12] for i in ids[:4])}.png"
    pngs = [RECIPES / f"{i}.png" for i in ids[:4]]
    try:
        from PIL import Image, ImageDraw, ImageFont
        try:
            f = ImageFont.load_default(size=16)
        except (TypeError, OSError):
            f = None
        w, h = 640, 360
        im = Image.new("RGB", (w * 2, (h + 26) * ((len(pngs) + 1) // 2)), "white")
        d = ImageDraw.Draw(im)
        for k, (i, p) in enumerate(zip(ids, pngs)):
            x, y = (k % 2) * w, (k // 2) * (h + 26)
            im.paste(Image.open(p).convert("RGB").resize((w - 8, h - 4)), (x + 4, y + 26))
            d.text((x + 6, y + 4), i, fill=(40, 40, 40), font=f)
        im.save(out)
        return out
    except ImportError:
        pass
    try:
        sys.path.insert(0, str(HERE))
        import slidekit
        cells = "".join(f"<div style='width:640px'>{i}<br><img src='{p.resolve().as_uri()}' style='width:632px'></div>"
                        for i, p in zip(ids, pngs))
        slidekit.screenshot(f"<body style='margin:0;display:flex;flex-wrap:wrap;font:14px Arial'>{cells}</body>", str(out),
                            width=1280, height=386 * ((len(pngs) + 1) // 2), scale=1)
        return out
    except Exception:
        return None


def shape(r):
    return f"`{r['pattern']}`" + (f" `type={r['ctype']}`" if r["ctype"] else "")


REL_ROW = {  # relationship -> (what the old pattern table called it, its default pattern, what to avoid)
    "one number": ("One number that matters", "`big-number` (number + grey comparison)", "A chart of 2 points"),
    "change": ("Change between two points", "`before-after`", "Two bullets"),
    "gap to target": ("Gap to a target", "`chart` bar + `line=Target:x`, or `progress`", "Variance in words"),
    "ranking": ("Ranking", "`chart` bar, sorted", "Pie, unsorted bars"),
    "over time": ("Change over time", "`chart` column (≤8 periods) or line", "Dual axes, 3D"),
    "parts": ("Parts / drivers of a total", "`chart` waterfall, or `mekko` for two dimensions", "Pie with >3 slices"),
    "sequence": ("Sequence or method", "`flow` (3–6 chevrons), `timeline`, or `chart` gantt", "Numbered bullets"),
    "structure": ("Reasons, actions or linked points under one claim", "`pillars`, or `panels` (one mini-visual each)", "A bullet list; one big number that drops the other points"),
    "choices": ("Choices against criteria; the ask", "`options` (Harvey balls 0–4 from stated scores) or `matrix`; `text-rows` for the ask", "Prose pros and cons"),
    "position": ("Two measures at once", "`chart` scatter", "Two separate rankings"),
    "evidence": ("A finding in the source's words", "`evidence` (quote, key phrase marked)", "Paraphrase in quotes"),
    "exact values": ("Exact values must stay", "`table` (one row highlighted), appendix by default", "10-column dumps"),
}


def menu(rs=None):
    """The layout table for QUARTERMASTER.md step 2: the pattern table, with each relationship's recipes added."""
    rs = rs if rs is not None else load()
    rows = [MENU_START, "| Relationship | Pattern | Recipes, ★ owner-liked first (*use when*: `vault/INDEX.md`) | Avoid |",
            "|---|---|---|---|"]
    for rel in RELS:
        name, pat, avoid = REL_ROW[rel]
        # ids only: the full 'use when' text lives in vault/INDEX.md, read once per build instead of carried by
        # every builder in the core card (it was ~3k tokens re-read on every turn)
        # owner-liked (★) first: they are studied from slides the owner picked; our own patterns are the fallback
        mine = sorted((r for r in rs if r["rel"] == rel), key=lambda r: not r["liked"])
        recs = ", ".join(f"`{r['id']}`{' ★' if r['liked'] else ''}" for r in mine) or "none yet"
        rows.append(f"| {name} | {pat} | {recs} | {avoid} |")
    rows.append("| A dense framework or scorecard (many boxes or rows) | appendix by default; in the main deck only when "
                "the framework itself is the message | none | A crowded main slide |")
    return "\n".join(rows + [MENU_END])


def write_menu(path):
    """Replace the generated menu between its markers in `path` (no-op if the markers are absent)."""
    path = Path(path)
    t = path.read_text(encoding="utf-8")
    if MENU_START not in t:
        return False
    a, b = t.index(MENU_START), t.index(MENU_END) + len(MENU_END)
    path.write_text(t[:a] + menu() + t[b:], encoding="utf-8")
    return True


def gaps(paths):
    """Tally 'recipe: none (closest X): why' lines across decks: the layouts builders wanted and did not find."""
    out = {}
    for p in paths:
        for m in re.finditer(r"^recipe:\s*none\s*(?:\(closest\s*([\w-]+)\))?\s*:?\s*(.*)$",
                             Path(p).read_text(encoding="utf-8"), re.M | re.I):
            out.setdefault(m.group(1) or "-", []).append(m.group(2).strip())
    return out


def write_index():
    rs = load()
    rels = RELS
    lines = ["# Vault index: recipes by relationship", "",
             "Generated by `python3 render/vault.py index` from `vault/recipes/`. Do not edit by hand.", "",
             "**Recipe first.** For every slide: name its relationship, find it below, and take the recipe whose *use "
             "when* matches the slide's `show`: copy its spec shape, follow its rules, fill every slot from the source "
             "and write `recipe: <id>`. A recipe is a look, not a content contract: change its item count, columns or "
             "labels and write `recipe: <id> (adapted): <what changed>`. Write `recipe: none (closest <id>): <why>` "
             "only when no recipe's visual device suits the relationship. A recipe never overrides the storyline's "
             "title, so-what or show; its placeholder values are never data (a slot the source cannot fill is "
             "[DATA NEEDED: ...]).", "",
             "| Relationship | Recipe | Use when | Shape | Key rules |", "|---|---|---|---|---|"]
    for rel in rels:
        for r in [r for r in rs if r["rel"] == rel]:
            lines.append(f"| {rel} | [`{r['id']}`]({r['path'].removeprefix('vault/')}){' ★' if r['liked'] else ''} | {r['use']} | {shape(r)} | "
                         f"{' · '.join(r['rules'][:2])} |")
    if any(r["liked"] for r in rs):
        lines += ["", "★ studied from a slide the owner picked (the original stays private; spec, values and drawing are ours)."]
    missing = [r for r in rels if r not in {x["rel"] for x in rs}]
    if missing:
        lines += ["", "No recipe yet for: " + ", ".join(missing) + ". Build from the closest recipe as inspiration."]
    lines.append("")
    INDEX.write_text("\n".join(lines), encoding="utf-8")
    return INDEX


def keep(image, rid):
    """Copy a liked slide into the private originals folder, with a tag file to fill in."""
    import json, shutil, datetime
    src = Path(image)
    if not src.is_file():
        raise SystemExit(f"no such file: {image}")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", rid):
        raise SystemExit("id: lower-case words joined by '-', e.g. liked-waterfall-margin-bridge")
    ORIGINALS.mkdir(parents=True, exist_ok=True)
    dst = ORIGINALS / f"{rid}{src.suffix.lower()}"
    if dst.exists():
        raise SystemExit(f"{dst.name} is already kept")
    shutil.copy2(src, dst)
    tag = ORIGINALS / f"{rid}.json"
    if not tag.exists():
        tag.write_text(json.dumps({k: "" for k in TAGS} | {"image": dst.name, "added": str(datetime.date.today())},
                                  indent=2) + "\n", encoding="utf-8")
    return dst, tag


def originals():
    import json
    have = {r["id"] for r in load()}
    out = []
    for t in sorted(ORIGINALS.glob("*.json")):
        d = json.loads(t.read_text(encoding="utf-8"))
        rec = d.get("recipe") or ""
        out.append((t.stem, d.get("job", ""), rec if rec in have else ("(" + rec + " missing)" if rec else "-"),
                    d.get("triage", ""), d.get("gap", "")))
    return out


# Reference-bank targets per screen job (maintainer/vault/screen-prompt.md), ~500 in all. Set by hand from what
# builders asked for across 221 past decks (structure, exact values, one number, over time, gap, parts, ranking lead),
# tilted towards charted jobs, since a text slide needs a reference less than a chart does.
# The bank's slide families: target kept slides and the screen jobs each covers (500 in all). The hunt fills the
# emptiest families first and caps any one family per round, so the bank is not all charts.
FAMILIES = {
    "Trend and time series": (70, ["trend-over-time", "trend-vs-benchmark", "forecast-with-history"]),
    "Ranking and comparison": (70, ["ranking", "options-compared", "gap-to-target"]),
    "Parts and bridges": (70, ["composition", "composition-shift", "drivers-of-change", "before-after"]),
    "One number / headline": (35, ["single-number", "scenario-outcome"]),
    "Process and flow": (45, ["process-steps"]),
    "Timeline and roadmap": (40, ["timeline", "roadmap"]),
    "Tracker and status": (40, ["tracker"]),
    "Framework and structure": (45, ["framework", "claim-with-reasons", "linked-points", "recommendation"]),
    "Table and scorecard": (30, ["table-detail", "decision"]),
    "Risks and scenarios": (25, ["risks-upside-downside"]),
    "Other diagrams": (30, ["correlation", "evidence-quote", "other"]),
}
TARGETS = {f: n for f, (n, _) in FAMILIES.items()}
JOB_FAMILY = {j: f for f, (_, js) in FAMILIES.items() for j in js}


def family(job):
    """The family a screen job belongs to (an unknown job counts as 'Other diagrams')."""
    return JOB_FAMILY.get((job or "other").strip(), "Other diagrams")


def coverage():
    """Kept originals per family against TARGETS, emptiest first; plus device counts. -> (rows, devices, kept, target)"""
    import json
    import collections
    have, dev = collections.Counter(), collections.Counter()
    for t in ORIGINALS.glob("*.json"):
        d = json.loads(t.read_text(encoding="utf-8"))
        have[family(d.get("job", ""))] += 1
        devs = d.get("devices", "")
        for x in (devs if isinstance(devs, list) else re.split(r"[,;]", devs)):
            if x.strip():
                dev[x.strip().lower()] += 1
    rows = sorted(((j, have[j], n) for j, n in TARGETS.items()), key=lambda r: (r[1] / r[2], -r[2]))
    return rows, dev, sum(have.values()), sum(TARGETS.values())


def write_coverage():
    rows, dev, kept, target = coverage()
    out = [f"# Reference bank coverage\n\nGenerated by `python3 render/vault.py coverage`. {kept} of ~{target} kept "
           f"({kept / target:.0%}). Originals are private; this file holds counts only. The slide hunt aims at the "
           "emptiest families first.\n", "| Family | Kept | Target | Filled |", "|---|---|---|---|"]
    out += [f"| {j} | {h} | {n} | {'█' * round(10 * min(h, n) / n)}{'░' * (10 - round(10 * min(h, n) / n))} |" for j, h, n in rows]
    if dev:
        out += ["", "**Devices seen in kept slides:** " + ", ".join(f"{k} ({v})" for k, v in dev.most_common(25))]
    p = HERE.parent / "vault" / "COVERAGE.md"
    p.write_text("\n".join(out) + "\n", encoding="utf-8")
    return p


def main(argv):
    if len(argv) >= 2 and argv[1] == "coverage":
        print("wrote", write_coverage())
        return 0
    if len(argv) >= 2 and argv[1] == "index":
        print("wrote", write_index())
        qm = HERE.parent / "stages" / "04_build" / "CONTEXT.md"
        if write_menu(qm):
            print("wrote layout menu in", qm)
            import subprocess
            subprocess.run([sys.executable, str(HERE / "build_card.py")], check=False)
        return 0
    if len(argv) >= 3 and argv[1] == "show":
        ids = argv[2:]
        bad = [i for i in ids if not (RECIPES / f"{i}.md").exists()]
        if bad:
            print(f"no recipe '{bad[0]}': ids are in vault/INDEX.md")
            return 1
        for i in ids:
            print(show(RECIPES / f"{i}.md"), end="\n\n")
        if len(ids) > 1:
            sheet = contact_sheet(ids)
            print(f"SIDE BY SIDE: {sheet} (open it once to choose)" if sheet else "")
        return 0
    if len(argv) >= 4 and argv[1] == "keep":
        dst, tag = keep(argv[2], argv[3])
        print("kept", dst, "\ntags:", tag)
        return 0
    if len(argv) >= 2 and argv[1] == "originals":
        rows = originals()
        for rid, job, rec, tri, gap in rows:
            print(f"{rid:40} {job:20} recipe: {rec:36} {tri}{' | gap: ' + gap if gap else ''}")
        print(f"{len(rows)} kept")
        return 0
    if len(argv) >= 3 and argv[1] == "gaps":
        for k, whys in sorted(gaps(argv[2:]).items(), key=lambda x: -len(x[1])):
            print(f"{len(whys):>3}  closest {k}: " + " | ".join(w for w in whys[:3] if w))
        return 0
    if len(argv) >= 3 and argv[1] == "suggest":
        arg = argv[2]
        if arg.endswith(".md") and Path(arg).exists():
            sys.path.insert(0, str(HERE))
            from spec import parse_specs
            rs = load()
            for s in parse_specs(Path(arg).read_text(encoding="utf-8")):
                hit = suggest(f"{s.get('relationship', '')} {s.get('show', '')}", rs)
                print(f"{s['id']:>3} | {s.get('relationship', '')[:28]:28} | "
                      f"{hit[0]['id'] if hit else '-'} | named: {s.get('recipe', '-') or '-'}")
            return 0
        for r in suggest(arg)[:3]:
            print(f"{r['id']}  ({r['rel']})  {r['use']}\n  rules: {' · '.join(r['rules'])}\n  spec: {r['path']}")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))

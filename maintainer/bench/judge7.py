"""Judge v7 runner: one candidate deck against the source's reference deck, blind, twice with X/Y swapped.

    python3 maintainer/bench/judge7.py run <work_dir> <deck_id> <source_dir> <ref.md> <ref_png_dir> <cand.md> <cand_png_dir>
    python3 maintainer/bench/judge7.py test

Set JUDGE_AUDIENCE to the brief (audience and decision) both decks were built for.
source_dir holds input.md and the images it lists (copied as orig/). Writes <work_dir>/run1, run2 and result.json:
{"pref": mean preference from the candidate's side (-2..+2), "runs": [...], "story": {"cand": {...}, "ref": {...}},
 "charts": {...}, "board": {"cand": {"V", "verdicts", "edit_min"}, "ref": {...}}, "invented": n, "arith": n}. Positive pref = candidate better than the reference.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RUBRIC = Path(__file__).parent / "judge-rubric-v7.md"
PROMPT = ("Read rubric.md and follow it exactly. The original source is input.md, with its images in orig/. "
          "Deck X is X.md with its rendered slides in X/; deck Y is Y.md with its rendered slides in Y/. "
          "Look at every rendered main-deck slide of both.")


def parse(t):
    """The rubric's output block -> dict, keys from X/Y."""
    out = {}
    m = re.search(r"PREF:\s*([+-]?\d)", t)
    out["pref"] = int(m.group(1)) if m else None
    for side in "XY":
        sm = re.search(rf"{side} STORY:\s*(.*)", t)
        out[side + "story"] = {k: int(v) for k, v in re.findall(r"([GLISD])=(\d)", sm.group(1))} if sm else {}
        cm = re.search(rf"{side} CHARTS:\s*(.*)", t)
        out[side + "charts"] = {k: (None if v == "na" else int(v)) for k, v in re.findall(r"([TPBF])=(\d|na)", cm.group(1))} if cm else {}
        dm = re.search(rf"{side} DECK:\s*V=(\d)\s*\|\s*VERDICT=\s*(ready|rebuild|edit\s*=\s*~?(\d+))", t)
        out[side + "var"] = int(dm.group(1)) if dm else None
        out[side + "verdict"] = (None if not dm else "ready" if dm.group(2) == "ready" else "rebuild" if dm.group(2) == "rebuild" else "edit")
        out[side + "edit_min"] = (0 if dm and dm.group(2) == "ready" else int(dm.group(3)) if dm and dm.group(3) else None)
        im = re.search(rf"^{side}:\s*invented=(\d+)\s*\|\s*arith_errors=(\d+)", t, re.M)
        out[side + "inv"], out[side + "arith"] = (int(im.group(1)), int(im.group(2))) if im else (None, None)
    return out


def from_cand(p, cand_side):
    """Re-key one parsed run from the candidate's point of view."""
    ref_side = "Y" if cand_side == "X" else "X"
    pref = None if p["pref"] is None else (p["pref"] if cand_side == "Y" else -p["pref"])
    return {"pref": pref, "story": {"cand": p[cand_side + "story"], "ref": p[ref_side + "story"]},
            "charts": {"cand": p[cand_side + "charts"], "ref": p[ref_side + "charts"]},
            "board": {w: {"V": p[s + "var"], "verdict": p[s + "verdict"], "edit_min": p[s + "edit_min"]}
                     for w, s in (("cand", cand_side), ("ref", ref_side))},
            "invented": p[cand_side + "inv"], "arith": p[cand_side + "arith"]}


def _setup(d, source_dir, xs, ys):
    if d.exists():
        shutil.rmtree(d)
    (d / "orig").mkdir(parents=True)
    src = Path(source_dir)
    shutil.copy(src / "input.md", d / "input.md")
    for f in src.iterdir():
        if f.suffix.lower() in (".png", ".jpg", ".jpeg"):
            shutil.copy(f, d / "orig" / f.name)
    shutil.copy(RUBRIC, d / "rubric.md")
    for name, (md, pngs) in (("X", xs), ("Y", ys)):
        (d / f"{name}.md").write_text(re.sub(r"QUARTERMASTER(\.md)?", "the guide", Path(md).read_text(encoding="utf-8")), encoding="utf-8")
        (d / name).mkdir()
        for f in Path(pngs).glob("slide-*.png"):
            shutil.copy(f, d / name / f.name)


def _judge(d):
    aud = os.environ.get("JUDGE_AUDIENCE", "").strip()  # the brief both decks were built for, so neither is judged off-brief
    pr = PROMPT + (f" Both decks were built for this brief: {aud}." if aud else "")
    r = subprocess.run(["claude", "-p", "--model", "sonnet", "--tools", "Read", "--strict-mcp-config", "--mcp-config",
                        '{"mcpServers":{}}', "--no-session-persistence", "--output-format", "json", pr],
                       cwd=d, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    t = json.loads(r.stdout)["result"]
    (d / "verdict.md").write_text(t, encoding="utf-8")
    return t


def run(work, did, source_dir, ref_md, ref_png, cand_md, cand_png):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    plans = [("run1", "X", (cand_md, cand_png), (ref_md, ref_png)), ("run2", "Y", (ref_md, ref_png), (cand_md, cand_png))]
    for name, _, xs, ys in plans:
        _setup(work / name, source_dir, xs, ys)
    with ThreadPoolExecutor(2) as ex:
        texts = list(ex.map(lambda p: _judge(work / p[0]), plans))
    runs = [from_cand(parse(t), side) for t, (_, side, _, _) in zip(texts, plans)]
    prefs = [r["pref"] for r in runs if r["pref"] is not None]
    mean = lambda dicts, k: (round(sum(x[k] for x in dicts if x.get(k) is not None) / max(1, sum(1 for x in dicts if x.get(k) is not None)), 2))
    res = {"deck": did, "pref": round(sum(prefs) / len(prefs), 2) if prefs else None, "runs": runs,
           "story": {w: {k: mean([r["story"][w] for r in runs], k) for k in "GLISD"} for w in ("cand", "ref")},
           "charts": {w: {k: mean([r["charts"][w] for r in runs], k) for k in "TPBF"} for w in ("cand", "ref")},
           "board": {w: {"V": mean([r["board"][w] for r in runs], "V"),
                         "verdicts": [r["board"][w]["verdict"] for r in runs],
                         "edit_min": mean([r["board"][w] for r in runs], "edit_min")} for w in ("cand", "ref")},
           "invented": max((r["invented"] or 0) for r in runs), "arith": max((r["arith"] or 0) for r in runs)}
    (work / "result.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("deck", "pref", "story", "charts", "invented", "arith")} | {"board": res["board"]["cand"]}))
    return res


def test():
    t = """DECK x
PREF: +1 | Y has the sharper ask.
X STORY: G=3 L=2 I=2 S=1 D=2
Y STORY: G=4 L=3 I=3 S=3 D=3
X CHARTS: T=3 P=2 B=2 F=3
Y CHARTS: T=na P=na B=na F=na
X DECK: V=1 | VERDICT=edit=45
Y DECK: V=3 | VERDICT=ready
X: invented=0 | arith_errors=1
Y: invented=0 | arith_errors=0
NOTES: - a"""
    p = parse(t)
    assert p["pref"] == 1 and p["Xstory"]["S"] == 1 and p["Ycharts"]["T"] is None and p["Xarith"] == 1, p
    c = from_cand(p, "X")  # the candidate was X, so a +1 (Y better) is -1 for the candidate
    assert c["pref"] == -1 and c["story"]["cand"]["G"] == 3 and c["story"]["ref"]["G"] == 4 and c["arith"] == 1, c
    assert from_cand(p, "Y")["pref"] == 1
    assert c["board"]["cand"] == {"V": 1, "verdict": "edit", "edit_min": 45} and c["board"]["ref"] == {"V": 3, "verdict": "ready", "edit_min": 0}, c
    assert parse("X DECK: V=0 | VERDICT=rebuild")["Xedit_min"] is None
    print("ALL PASS")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["test"]:
        test()
    elif a[:1] == ["run"] and len(a) == 8:
        run(*a[1:])
    else:
        sys.exit(__doc__)

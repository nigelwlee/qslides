"""Regression matrix: every version's saved builds, re-scored today with the same renderer and judge.

Why: case scores taken on the day each version was built mix two changes, the pack text and that day's renderer.
Re-scoring all versions together leaves only the pack text, so a drop between versions is a real drop.

    SCRATCH=<folder outside this repo> python3 maintainer/bench/regress.py run <manifest.json> [--judge]
    python3 maintainer/bench/regress.py test

manifest.json: {"label": "...", "versions": [["v9", ["<build dir>", ...]], ["v10", [...]], ...], "kept": ["v9"]}
Versions are listed oldest first. "kept" names the versions that shipped; each version is compared with the
newest kept version before it.

Rule (set before scoring; see cases/README.md):
- REGRESSION: a locked case fails its pass mark (two thirds of builds), or any case's pass rate falls below the
  baseline's and the two 95% ranges don't overlap.
- WITHIN NOISE: the rate falls but the ranges overlap. Shown, never counted as a regression.
- IMPROVED: the rate rises and the ranges don't overlap.
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import cases  # noqa: E402

LOCKED = ("gao-s3", "bioplastic-s3")


def compare(base, new, locked):
    """base, new: {passed, of, ci95, pass} for one case. Returns 'regressed' | 'noise-down' | 'same' | 'noise-up' | 'improved'."""
    if locked and not new["pass"]:
        return "regressed"
    pb, pn = base["passed"] / base["of"], new["passed"] / new["of"]
    apart = new["ci95"][1] < base["ci95"][0] or new["ci95"][0] > base["ci95"][1]
    if pn < pb:
        return "regressed" if apart else "noise-down"
    if pn > pb:
        return "improved" if apart else "noise-up"
    return "same"


def cell(passed, of):
    lo, hi = cases.wilson(passed, of)
    import math
    return {"passed": passed, "of": of, "ci95": [round(lo, 2), round(hi, 2)], "pass": passed >= math.ceil(of * 2 / 3)}


def matrix(results, order, kept):
    """results: {version: {case: cell}}. Adds each version's status vs the newest kept version before it."""
    out = {"versions": order, "cases": sorted({c for v in results.values() for c in v}, key=lambda c: (c not in LOCKED, c)),
           "cells": results, "verdict": {}, "regressions": []}
    for i, v in enumerate(order):
        base = next((b for b in reversed(order[:i]) if b in kept), None)
        out["verdict"][v] = {"vs": base, "pooled": [sum(c["passed"] for c in results[v].values()), sum(c["of"] for c in results[v].values())],
                             "cases": {}}
        if not base:
            continue
        for cid, c in results[v].items():
            if cid in results[base]:
                st = compare(results[base][cid], c, cid in LOCKED)
                out["verdict"][v]["cases"][cid] = st
                if st == "regressed":
                    out["regressions"].append({"version": v, "case": cid, "vs": base,
                                               "from": f"{results[base][cid]['passed']}/{results[base][cid]['of']}",
                                               "to": f"{c['passed']}/{c['of']}"})
    return out


def run(manifest, use_judge):
    m = json.loads(Path(manifest).read_text(encoding="utf-8"))
    results, order = {}, []
    for v, dirs in m["versions"]:
        rep = cases.run(f"{m['label']}-{v}", [Path(d) for d in dirs], cases.all_cases(), use_judge)
        results[v] = {cid: {k: c[k] for k in ("passed", "of", "ci95", "pass")} for cid, c in rep["cases"].items()}
        order.append(v)
    out = matrix(results, order, set(m.get("kept", [order[0]])))
    dest = Path(os.environ["SCRATCH"]) / "cases" / f"{m['label']}-regress.json"
    dest.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("\n" + " " * 16 + "".join(f"{v:>9}" for v in order))
    for cid in out["cases"]:
        print(f"{cid:16}" + "".join(f"{results[v][cid]['passed']}/{results[v][cid]['of']:<4}".rjust(9) for v in order))
    print(f"{'pooled':16}" + "".join(f"{out['verdict'][v]['pooled'][0]}/{out['verdict'][v]['pooled'][1]}".rjust(9) for v in order))
    print("regressions:", out["regressions"] or "none")
    print(f"matrix: {dest}")


def test():
    a = {"gao-s3": cell(6, 6), "kenya-s3": cell(4, 6), "solar-s2": cell(1, 6)}
    b = {"gao-s3": cell(1, 6), "kenya-s3": cell(3, 6), "solar-s2": cell(6, 6)}
    m = matrix({"v1": a, "v2": b}, ["v1", "v2"], {"v1"})
    st = m["verdict"]["v2"]["cases"]
    assert st["gao-s3"] == "regressed", st          # 6/6 -> 1/6 on a locked case
    assert st["kenya-s3"] == "noise-down", st       # 4/6 -> 3/6: inside the noise
    assert st["solar-s2"] == "improved", st         # 1/6 -> 6/6: ranges apart
    assert [r["case"] for r in m["regressions"]] == ["gao-s3"]
    # unlocked real drop counts; a drop against a non-kept version is not compared
    m2 = matrix({"v1": {"x": cell(6, 6)}, "v2": {"x": cell(0, 6)}, "v3": {"x": cell(0, 6)}}, ["v1", "v2", "v3"], {"v1"})
    assert m2["verdict"]["v2"]["cases"]["x"] == "regressed" and m2["verdict"]["v3"]["vs"] == "v1"
    print("ALL PASS")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["test"]:
        test()
    elif a[:1] == ["run"] and len(a) > 1:
        run(a[1], "--judge" in a)
    else:
        sys.exit(__doc__)

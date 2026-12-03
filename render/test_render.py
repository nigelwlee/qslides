#!/usr/bin/env python3
"""Renderer self-test: python3 render/test_render.py (Vega-Lite chart types need headless Chrome)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from patterns import PATTERNS, chart  # noqa: E402
from render_deck import content  # noqa: E402
from spec import SpecError, parse_specs  # noqa: E402

fails = 0


def ok(cond, msg):
    global fails
    print(("PASS " if cond else "FAIL ") + msg)
    fails += not cond


# 1. Every spec in the format examples and the visuals gallery renders.
specs = parse_specs((HERE / "format-examples.md").read_text(encoding="utf-8"))
for p in sorted((ROOT / "gallery" / "visuals").glob("[0-9]*.md")):
    after = p.read_text(encoding="utf-8").split("## After", 1)[1]
    specs += [dict(s, id=p.stem) for s in parse_specs(after.split("```")[1])]
seen = set()
for s in specs:
    try:
        content(s)
        ok(True, f"renders: {s['id']} ({s.get('pattern')})")
        seen.add(s.get("pattern"))
    except SpecError as e:
        ok(False, f"renders: {s['id']}: {e}")
ok(seen >= set(PATTERNS), f"every pattern has an example (missing: {sorted(set(PATTERNS) - seen) or 'none'})")

# 2. Honesty guard: annotations that don't match the data are refused, not drawn.
bad = {
    "diff": "type=column; diff=A>B:+50%; A=10; B=12",               # really +20%
    "cagr": "type=column; cagr=2020>2022:+30%; 2020=100; 2022=121",  # really +10%
    "total": "type=waterfall; start=Start:50; Step=+10; end=End; total=+15",
    "mekko": "type=mekko; x=P1:10; S1=60; S2=30",                    # sums to 90%
}
bad.update({
    "stacked diff": "type=stacked; x=2023,2025; Retail=8,8; Online=2,5; diff=2023>2025:+50%",  # really +30%
    "pie shares": "type=pie; unit=%; A=50; B=30",                                                 # sums to 80
    "gantt order": "type=gantt; Build=2026-08>2026-03",                                            # ends before it starts
    "stacked count": "type=stacked; x=Q1,Q2; A=1,2,3",                                             # 3 values, 2 labels
})
for name, cd in bad.items():
    try:
        chart({"chart_data": cd})
        ok(False, f"refuses wrong {name}")
    except SpecError:
        ok(True, f"refuses wrong {name}")

# 3. The vega: escape hatch accepts only inline values.
try:
    chart({"vega": '{"mark": "bar", "data": {"url": "https://example.com/d.csv"}}'})
    ok(False, "refuses vega with external data")
except SpecError:
    ok(True, "refuses vega with external data")

print("\nALL PASS" if not fails else f"\n{fails} FAILED")
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""Tests for trace_numbers.py: python3 render/test_trace.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from trace_numbers import check  # noqa: E402

SOURCE = """Postings: 157 in 2024, 218 in 2023. Previous analysis: 94 in 2022, 73 in 2021.
34% of postings included contract information. Share of reconciliation time: 58.2%.
Rail planned: 159.7 km and 143 km. Open: 15.7 km and 5.8 km. Revenue 6,700,000."""

CASES = []


def case(name, deck, rules):
    CASES.append((name, deck, rules))


case('traced figure', '### Slide 1\ntitle: Postings were 157 in 2024', [])
case('rounded figure', '### Slide 1\ntitle: 58% of reconciliation time', [])
case('unit word', '### Slide 1\ntitle: Revenue of $6.7M', [])
case('derived share', '### Slide 1\ntitle: 73 is 46.5% of 157', [])
case('growth %', '### Slide 1\ntitle: Postings up 115% (157 vs 73)', [])
case('year range is not a sum', '### Slide 1\nlabel: 2021–22 = 73 postings', [])
case('years and small counts skipped', '### Slide 1\ntitle: 3 analyses since 2021', [])
case('untraced figure', '### Slide 1\ntitle: Postings rose 41% to 412', ['T1 untraced', 'T1 untraced'])
case('correct shown sum', '### Slide 2\nannotation: 15.7 + 5.8 = 21.5 km open', [])  # the working is shown, so 21.5 counts as traced
case('wrong shown sum', '### Slide 2\nannotation: 159.7 + 143 = 312.7 km planned', ['T1 untraced', 'T2 arithmetic'])
case('shown share chain', '### Slide 2\nannotation: 15.7 + 5.8 = 21.5; 159.7 + 143 = 302.7; 21.5 ÷ 302.7 = 7% open', [])
case('heading with a name', '### Slide 3: Volume\ntitle: Postings rose 41% to 412', ['T1 untraced', 'T1 untraced'])
case('appendix heading', '### Appendix A1\ntitle: 412 postings', ['T1 untraced'])
case('wrong shown share', '### Slide 2\nannotation: 15.7 ÷ 159.7 = 12% open', ['T2 arithmetic'])

fails = 0
for name, deck, want in CASES:
    got = sorted(r['rule'] for r in check(SOURCE, deck))
    ok = got == sorted(want)
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}" + ('' if ok else f": got {got}, want {sorted(want)}"))
# 'tn' is trillion: 'US$106tn' on a slide traces to 'US$106 trillion' in the source
_tn = check("Sales reach US$106 trillion by 2033.", "### Slide 1\nside: US$106tn market by 2033")
print(('PASS' if not _tn else 'FAIL') + " tn means trillion" + ('' if not _tn else f": got {_tn}"))
fails += bool(_tn)
# T3: one figure, one value across the deck (from the numbers: fields)
_n = lambda sid, v: f"### Slide {sid}\nnumbers:      {v} | postings | job postings | 2024\n"
for name, deck, want in [
        ('same figure, same value', _n(1, 157) + _n(2, 157), []),
        ('same figure, two values', _n(1, 157) + _n(2, 218), ['T3 inconsistent']),
        ('fields in the other order', "### Slide 1\nnumbers: 157 | postings | job postings | 2024\n### Slide 2\nnumbers: 218 | job postings | postings | 2024\n", ['T3 inconsistent']),
        ('different periods', _n(1, 157) + "### Slide 2\nnumbers: 218 | postings | job postings | 2023\n", []),
        ('two values on one slide by design', "### Slide 1\nnumbers: 157 | postings | job postings; 218 | postings | job postings\n" + _n(2, 218), []),
        ('working is not a figure', _n(1, 157) + "### Slide 2\nnumbers: 157 + 218 | postings | job postings | 2024\n", [])]:
    got = sorted(r['rule'] for r in check(SOURCE, deck) if r['rule'].startswith('T3'))
    ok = got == want
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} T3 {name}" + ('' if ok else f": got {got}, want {want}"))
print('\nALL PASS' if not fails else f'\n{fails} FAILED')
sys.exit(1 if fails else 0)

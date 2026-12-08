id: solar-s2
deck: zenodo-815889
locate: 2040 | 5400 ~ 5.4 Mt ~ 4500 ~ 4.5–5.4
if_absent: fail
kind: renderer
found: v9 build 2, slide 2 (bench judge, 2026-12-08)
job: Show Europe's cumulative PV waste rising from 2030 to 2040 under both failure scenarios.
problem: The spec was right, but the renderer read '840,5400' as one number (8,405,400) and drew bars that contradict the title. Fixed in render/spec.py (num refuses it) and patterns.py (grouped columns).
## Assertions
- machine: pattern=chart
- machine: highlight
- machine: renders
- judge: Every value on the chart is a figure printed in the source (190, 840, 4,500, 5,400 kt). No summed or invented values appear.

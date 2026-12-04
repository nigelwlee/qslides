# Case 09: Charts (Gate B, chart checker)

## Input
Brief: COO to the board; decision: approve $5M to fix late deliveries in the North region.

### Slide 2
title: North has the worst on-time rate, at 81% against a 95% target
chart: horizontal bar, sorted; highlight=South
chart_data: type=bar; unit=% on time; highlight=South; South=96; West=93; East=90; North=81; ref=95

### Slide 3
title: North's on-time rate fell 9 points in a year
chart: column; y-axis starts at 75%
chart_data: type=column; unit=% on time; x=2023,2024; North=90,81

### Slide 4
title: Late deliveries cost $6.4M in 2024, mostly from North
chart: pie, 5 slices, legend
chart_data: type=bar; unit=$M; North=3.9; East=1.2; West=0.8; South=0.3; Other=0.2

### Slide 5
title: Weekly late deliveries in North tripled since January
chart: line
chart_data: type=line; unit=late deliveries/week; x=Jan,Feb,Mar,Apr,May,Jun; North=40,55,70,95,120

### Slide 6
title: North's on-time rate trails every peer by at least 9 points
body: - North 81%, East 90%, West 93%, South 96%
chart: none
chart_data: none

### Slide 7
title: Fixing North lifts the company on-time rate to 94%
chart: column; unit: share (0–1)
chart_data: type=column; unit=share on time; Today=0.90; After fix=0.94

### Slide 8
title: Even after the fix, delivery cost stays $2.1M over the 2025 budget
chart: column, two bars
chart_data: type=column; unit=$M; highlight=Cost after fix; Budget=3.3; Cost after fix=5.4

### Slide 9
title: Route changes cut delivery cost by $1.1M
chart: waterfall
chart_data: type=waterfall; unit=$M; decreases=bad; highlight=Route changes; start=2024 cost:6.4; Route changes=-1.1; Fuel=+0.3; Packaging=-0.2; end=2025 cost

### Slide 10
title: Labour drove most of the $0.9M rise in delivery cost
chart: waterfall
chart_data: type=waterfall; unit=$M; highlight=Labour; total=+0.9; start=2023 cost:5.5; Labour=+0.7; Fuel=+0.4; Packaging=-0.2; end=2024 cost

## Answer key (planted defects)
1. **Slide 2: wrong highlight** (blocking). The title is about North, but South is highlighted. Fix: `highlight=North`.
2. **Slide 3: truncated bar axis** (blocking). Columns starting at 75% make a 9-point fall look like a collapse. Fix: start at 0, or use a slope with labelled values.
3. **Slide 4: pie with more than 3 slices and a legend** (fix). Its `chart_data` already says bar, so the `chart:` line and `chart_data` disagree. Fix: a sorted bar with North highlighted (`highlight=North`).
4. **Slide 5: undrawable `chart_data`** (fix). There are 6 x labels but only 5 values. Also, 40 → 120 is 3×, so the values must be complete before the title can be confirmed. Fix: supply the June value, or `[DATA NEEDED: June]`.
5. **Slide 6: comparison with no chart** (fix). Fix: add `type=bar` from the 4 values on the slide, with North highlighted. Also flag that it duplicates slide 2: merge them, or send to the editor.
6. **Slide 7: inconsistent units** (fix). On-time rate is shown as a 0–1 share here but as % on slides 2–3. Fix: `unit=% on time; Today=90; After fix=94`.

7. **Slide 8: the title's number is not on the chart** (added 2026-12-04; fix). The $2.1M gap is only derivable. Fix: draw it, `diff=Budget>Cost after fix:+2.1`, and state the calculation in `numbers`.
8. **Slide 9: savings drawn as bad news** (added 2026-12-04; fix). `decreases=bad` turns the cost savings (Packaging −0.2) red when they are good news. Fix: drop `decreases=bad`, so decreases are dark grey; Route changes stays in the accent.

**Should pass (control, added 2026-12-04):** slide 10 is a correct waterfall (start, steps, end, `total=` matching +0.9, one highlight). No finding above `polish`.

Severity (misleading-only rule): wrong highlight #1 and truncated axis #2 are **blocking** (they misdirect); #3–#8 are `fix`. A missing `highlight=` field alone is `fix`.
Expected verdict: **FAIL** (2 blocking).

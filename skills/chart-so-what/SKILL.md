---
name: chart-so-what
description: Choose and design a quantitative chart that proves one message at a glance. Use whenever a slide shows numbers, or to fix a cluttered or confusing chart.
---

# Chart So-What

A chart is evidence for the title, not decoration. **Start from the message, then pick the chart.**

## Procedure
1. **Write the message first** (it is usually the action title): "Logistics drove 40% of cost growth."
2. **Name the comparison** that the message makes. Pick one from the table below.
3. **Pick the chart** from the same row.
4. **Highlight the so-what:** colour only the bar, line or segment that proves the message in the accent colour. Everything else is grey.
5. **Label directly:** put values on the bars or at the line ends, and drop the legend and gridlines where possible.
6. **Add a takeaway:** an optional short callout next to the key data point ("+40%", "Gap: $6M").
7. **Run the checklist.**

## Chart chooser (comparison → chart)
| Message is about… | Signal words | Use | Avoid |
|---|---|---|---|
| **Ranking** of items | larger, smaller, ranks | Horizontal bar, sorted | Unsorted bars, pie |
| **Change over time** | grew, fell, trend | Column (≤8 periods) or line (more) | 3D, dual axes |
| **Parts of a whole** | share, % of, mix | 100% stacked bar, or a simple bar | Pie with >3 slices, donut |
| **Bridge / drivers** of a change | from X to Y, drivers | Waterfall | Stacked columns |
| **Plan vs actual / variance** | vs target, gap | Bar with variance labels, or bullet chart | Two pies |
| **Distribution** | spread, range, concentration | Histogram or box plot | Average alone |
| **Relationship** | linked to, correlates | Scatter (labelled outliers) | Dual-axis line |
| **Few big numbers** | key stats | 1–3 large numbers with labels | A chart for 2 data points |

More detail: `references/chart-chooser.md`.

## Design rules
- **One message per chart.** If you need two highlights for two points, use two charts or two slides.
- **Sort** bars by value unless the categories have a natural order (time, size bands).
- **Start bar axes at zero.** Lines may zoom in, but label the axis clearly.
- **No 3D, shadows, gradients, or chartjunk.** Use thin or no gridlines and light axes.
- **Units in the label**, not in every data point: "Revenue, $M".
- **Use consistent number formats** within and across charts, e.g. $12.4M, not 12,400,000 next to $12M.
- **Write chart titles as the message** (the action title). Put the units subtitle underneath: "Revenue by region, $M, FY2024".
- **Use colour to carry meaning:** grey for context, accent for the point, and red only for a genuinely negative number. Never colour by default category.
- **Include a source line** with the date.

## Chart spec (put it in the slide spec's `chart:` field)
```
chart: waterfall; x = cost drivers (FY23 → FY24); y = cost, $M;
       highlight = logistics (+$4.0M) in accent; label = values on bars;
       callout = "Logistics = 40% of growth"
```

## Chart data (the `chart_data:` field: one line, so any tool can draw the chart)
`type=` bar | column | line | waterfall | slope; `unit=`; `highlight=` the one label in accent; then the data:
- bar / column / waterfall: `Label=value` pairs (waterfall steps are signed, e.g. `Logistics=+4.0`; the total is computed).
- line: `x=Jan,Feb,Mar` then `Series=v1,v2,v3`.
- slope: `x=2023,2024` then `Label=start>end`.
- bar only: `ref=15.8` draws a reference line (target, benchmark).

Use **only values that appear in the source**. Never estimate values from a picture of a chart. If you can't get them, write `chart_data: none [DATA NEEDED: underlying values]`.
```
chart_data: type=waterfall; unit=$M; highlight=Logistics; Logistics=+4.0; Labour=+2.5; Other=+1.0
```

## Checklist
- [ ] Does the chart type match the comparison in the message?
- [ ] Is exactly one thing highlighted, and is it the thing the title talks about?
- [ ] Is it labelled directly, without a legend or with only a minimal one?
- [ ] Is it sorted (when there is no natural order), starts at zero for bars, and avoids 3D and dual axes?
- [ ] Are units and the source stated, with numbers that match the `numbers` field?
- [ ] Does `chart_data` contain only sourced values that match the title and `numbers`?
- [ ] Do you get the point in 5 seconds without reading the body text?

Examples: `gallery/charts/` (01 pie→bar, 03 table→waterfall).

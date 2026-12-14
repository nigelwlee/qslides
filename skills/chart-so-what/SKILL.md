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
6. **Put the takeaway on the chart:** a difference arrow, CAGR, target line or net change (annotations below), next to the data it describes.
7. **Run the checklist.**

## Chart chooser (relationship → chart; same names as `slide-visuals`)
| Relationship | Signal words | Use | Avoid |
|---|---|---|---|
| **Ranking** | larger, leads, ranks | Horizontal bar, sorted | Unsorted bars, pie |
| **Change over time** | grew, fell, peak | Column (≤8 periods) or line | 3D, dual axes |
| **Parts of a whole** | share, mix | Sorted bar or 100% stacked; two dimensions → Mekko | Pie >3 slices, donut |
| **Drivers of a change** | from X to Y | Waterfall with start and end bars | Stacked columns |
| **Gap to target** (deviation) | vs target, gap | Bars + target line, or variance bars | Two pies |
| **Distribution** | spread, range | Histogram, box plot, dot or range plot | Average alone |
| **Correlation** | linked to | Scatter (bubble for a third measure), outliers labelled | Dual-axis line |
| **Flow** | moves from, reallocates | Waterfall or Sankey (appendix) | Arrows in prose |
| **One number** | key stat | `big-number` pattern, not a chart | A chart of 2 points |
| **Schedule** | phases, from–to | Gantt (`type=gantt`) | A table of dates |
| **Two categories at once** | hot spots | Heatmap | A wall of numbers |

Every form above is a `chart_data` type (see `QUARTERMASTER.md`). For a form no type covers, write a `vega:` block: a Vega-Lite spec with its values inline. The renderer refuses external data, so the number checker can still see every value.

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

## Drawing it well (per chart type: `references/chart-craft.md`)
- **Echo the title:** the item the title names is the one in the accent.
- **Grey first**, then add back one accent hue (a second emphasis is a lighter shade, never a new hue). When a vault slide codes its series by colour, keep that coding in shades of the accent (`palette=ramp`), with a legend if the series can't be labelled directly.
- **Compact numbers** (12.8k, $20M); one short note on any turn or outlier; **no rotated text** (use horizontal bars).
- **Mark forecasts** (`forecast=`); a **KPI** never stands alone (target or prior + gap); waterfall subtotals: `Label=sub`; `decreases=bad` turns falls red.

## Chart spec (put it in the slide spec's `chart:` field)
```
chart: waterfall; x = cost drivers (FY23 → FY24); y = cost, $M;
       highlight = logistics (+$4.0M) in accent; label = values on bars;
       callout = "Logistics = 40% of growth"
```

## Chart data (the `chart_data:` field: one line, so any tool can draw the chart)
`type=` bar | column | line | waterfall | slope | mekko; `unit=`; `highlight=` the one label in accent; then the data:
- bar / column / waterfall: `Label=value` pairs. Waterfall: `start=Label:value`, signed steps (`Logistics=+4.0`), optional subtotals (`Gross margin=sub`), `end=Label`.
- line: `x=Jan,Feb,Mar` then `Series=v1,v2,v3`. slope: `x=2023,2024` then `Label=start>end`.
- mekko: `x=Col A:width,Col B:width` then `Segment=%A,%B` (each column sums to 100).
- **Annotations** (the so-what on the chart): `line=Target:15.8` · `diff=A>B:+38%` (or an absolute difference) · `cagr=2018>2024:+12%` · `total=-20` (waterfall net change) · `forecast=2025,2026` (hollow bars). Each is derived: write the calculation in `numbers`. A renderer recomputes them and refuses a mismatch.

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
- [ ] Is the title's key item the highlighted one, in one accent hue, with no rotated text and the forecast marked?

Examples: `gallery/charts/` (01 pie→bar, 03 table→waterfall).

# Grouped bars against a benchmark line, with a crossover callout

**Job:** `options-compared` · **Recipe id:** `grouped-bars-benchmark-line-callout`

**Use when** several options in two or three families are compared on one cost or value measure against a benchmark option, and one driver (load, usage, scale) decides when a new option crosses the benchmark.
**Signal words:** per unit, cost per, compared with, in range of, challenge, break-even, with more, scenarios.

## Anatomy
1. Action title stating when the new option crosses the benchmark
2. Context tag at top left (the example or market)
3. Family headers in the accent colour over rules with dot ends, each spanning its bars
4. Chart header: measure and unit
5. Columns with direct values; one column has a lighter stacked segment showing a range (peak or worst case), labelled inside
6. Thin benchmark line across every column at the benchmark option's value
7. Callout text at top right with a dashed leader down to the column that crosses the line
8. Category labels under ticked baseline, then a driver row (the reason the new option's bars differ), with a connector line where one value spans several columns

## Why it works
- The benchmark line turns every column into an above/below reading without a second chart
- Family headers group options without a legend
- The driver row explains the scenario bars, so the callout's claim is visible in the data

## Rules
- 6-10 columns in 2-3 families; one benchmark line only
- Family colours: benchmark family in the accent, others in greys; the range segment lighter than its bar
- Callout under 15 words, with one leader to one column
- To change a value: h = value x 4, y = 78.8 - h; value label y = bar y - 6.6; the benchmark line sits at 78.8 - benchmark x 4

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The new model undercuts the baseline cost from two loads per trip
relationship: choices
recipe:   grouped-bars-benchmark-line-callout
pattern:  canvas
focal:    New model, load 2
title-weight: light
scale:    0.9
visual:
  - box: x=0.4 y=0 w=13 h=6.2 fill=grey stroke=none
  - text: x=0.4 y=0 w=13 h=6.2 role=small color=ink align=center plain | Example market
  - text: x=0.4 y=9.4 w=32.4 h=7.8 role=head color=accent align=center plain | Current options
  - line: x1=0.4 y1=17.7 x2=32.8 y2=17.7 color=muted width=1
  - dots: points=0.4,17.7 32.8,17.7 color=muted r=3
  - text: x=32.6 y=9.4 w=12.5 h=7.8 role=head color=muted align=center plain | Partner
  - line: x1=34.2 y1=17.7 x2=43.5 y2=17.7 color=muted width=1
  - dots: points=34.2,17.7 43.5,17.7 color=muted r=3
  - text: x=44.2 y=9.4 w=54.8 h=7.8 role=head color=muted align=center plain | New model
  - line: x1=44.2 y1=17.7 x2=99 y2=17.7 color=muted width=1
  - dots: points=44.2,17.7 99,17.7 color=muted r=3
  - text: x=0 y=19.5 w=33 h=6.9 role=body color=muted align=left plain | Total cost per unit delivered, ${sup:1}
  - box: x=2.4 y=54.8 w=6.9 h=24 fill=accent stroke=none
  - text: x=0.9 y=48.2 w=9.9 h=6.3 role=body color=ink align=center plain | 6
  - box: x=13.4 y=42.8 w=6.9 h=36 fill=accent stroke=none
  - text: x=11.9 y=36.2 w=9.9 h=6.3 role=body color=ink align=center plain | 9
  - box: x=24.4 y=50.8 w=6.9 h=28 fill=accent stroke=none
  - text: x=22.9 y=44.2 w=9.9 h=6.3 role=body color=ink align=center plain | 7
  - box: x=35.3 y=34.8 w=6.9 h=44 fill=grey stroke=none
  - box: x=35.3 y=26.8 w=6.9 h=8 fill=grey opacity=0.5 stroke=none
  - line: x1=35.3 y1=34.8 x2=42.2 y2=34.8 color=paper width=1
  - text: x=33.4 y=19.6 w=10.7 h=6.3 role=small color=ink align=center plain | Peak pricing
  - text: x=33.8 y=28.2 w=9.9 h=6.3 role=body color=ink align=center plain | 11
  - box: x=46.4 y=38.8 w=6.9 h=40 fill=muted stroke=none
  - text: x=44.9 y=32.2 w=9.9 h=6.3 role=body color=ink align=center plain | 10
  - box: x=57.4 y=30.8 w=6.9 h=48 fill=muted stroke=none
  - text: x=55.9 y=24.2 w=9.9 h=6.3 role=body color=ink align=center plain | 12
  - box: x=68.4 y=56.8 w=6.9 h=22.0 fill=muted stroke=none | focal
  - text: x=66.9 y=50.2 w=9.9 h=6.3 role=body color=ink align=center plain | 5.5
  - box: x=79.4 y=60.8 w=6.9 h=18.0 fill=muted stroke=none
  - text: x=77.9 y=54.2 w=9.9 h=6.3 role=body color=ink align=center plain | 4.5
  - box: x=90.4 y=62.8 w=6.9 h=16 fill=muted stroke=none
  - text: x=88.9 y=56.2 w=9.9 h=6.3 role=body color=ink align=center plain | 4
  - line: x1=0.4 y1=54.8 x2=99 y2=54.8 color=grey width=1
  - line: x1=0.4 y1=78.8 x2=99 y2=78.8 color=grey width=1
  - line: x1=0.4 y1=78.8 x2=0.4 y2=80.2 color=grey width=1
  - line: x1=11.7 y1=78.8 x2=11.7 y2=80.2 color=grey width=1
  - line: x1=22.7 y1=78.8 x2=22.7 y2=80.2 color=grey width=1
  - line: x1=33.8 y1=78.8 x2=33.8 y2=80.2 color=grey width=1
  - line: x1=44.8 y1=78.8 x2=44.8 y2=80.2 color=grey width=1
  - line: x1=55.9 y1=78.8 x2=55.9 y2=80.2 color=grey width=1
  - line: x1=66.9 y1=78.8 x2=66.9 y2=80.2 color=grey width=1
  - line: x1=78 y1=78.8 x2=78 y2=80.2 color=grey width=1
  - line: x1=89 y1=78.8 x2=89 y2=80.2 color=grey width=1
  - line: x1=99 y1=78.8 x2=99 y2=80.2 color=grey width=1
  - text: x=0.2 y=80.7 w=11.3 h=12 role=body color=ink align=center plain | Baseline
  - text: x=11.2 y=80.7 w=11.3 h=12 role=body color=ink align=center plain | Own fleet
  - text: x=22.2 y=80.7 w=11.3 h=12 role=body color=ink align=center plain | Contractor
  - text: x=33.1 y=80.7 w=11.3 h=12 role=body color=ink align=center plain | Partner
  - text: x=44.2 y=80.7 w=11.3 h=12 role=body color=ink align=center plain | New model
  - text: x=0 y=92.2 w=11 h=7.4 role=small color=ink align=center plain | Load
  - text: x=13.4 y=92.2 w=6.9 h=7.4 role=body color=ink align=center plain | 2.0
  - line: x1=26 y1=94.5 x2=32.3 y2=94.5 color=muted width=1
  - text: x=33 y=92.2 w=6 h=7.4 role=body color=ink align=center plain | 1.0
  - line: x1=39.7 y1=94.5 x2=46 y2=94.5 color=muted width=1
  - dots: points=26,94.5 46,94.5 color=muted r=3
  - text: x=56.4 y=92.2 w=8.9 h=7.4 role=body color=ink align=center plain | 1
  - text: x=67.4 y=92.2 w=8.9 h=7.4 role=body color=ink align=center plain | 2
  - text: x=78.4 y=92.2 w=8.9 h=7.4 role=body color=ink align=center plain | 3
  - text: x=89.4 y=92.2 w=8.9 h=7.4 role=body color=ink align=center plain | 4
  - text: x=70 y=21.5 w=28 h=20 role=body color=ink align=left plain | Above one load per trip, the new model undercuts the baseline
  - line: x1=71.9 y1=44 x2=71.9 y2=49.5 color=muted dash width=1
source:   placeholder
footnote: 1. Placeholder assumption behind the cost per unit
```

![redraw](grouped-bars-benchmark-line-callout.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-options-compared-r4-04`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

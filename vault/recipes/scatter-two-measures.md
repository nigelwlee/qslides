# Scatter: where two measures disagree

**Job:** `correlation` · **Recipe id:** `scatter-two-measures`

**Use when** the point is how items sit on two measures at once, or which item breaks the pattern.
**Signal words:** versus, relative to, premium, outlier, both, correlation.

## Anatomy
1. Action title naming the outlier or pattern
2. Chart header: the two measures and units
3. Points labelled directly; the title's item in the accent

## Why it works
- Position on two scales shows the trade-off at once

## Rules
- Both values for every point must be printed
- Up to about 12 labelled points

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Item G sells 3.2% of units but takes 5.4% of value
relationship: position
recipe:   scatter-two-measures
pattern:  chart
focal:    Item G
visual:
  - label: Share of units vs share of value, %, 2025
chart_data: type=scatter; axes=Share of units (%),Share of value (%); highlight=Item G; Item A=16.1,13.3; Item B=11.2,9.9; Item C=7.7,9.0; Item D=8.2,7.0; Item E=6.4,5.7; Item G=3.2,5.4
source:   placeholder
```

![redraw](scatter-two-measures.png)

**Provenance:** our own gallery example `gallery/visuals/13-scatter`; spec, values and drawing are ours.

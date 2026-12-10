# Annotated columns: one difference on the chart

**Job:** `trend-over-time` · **Recipe id:** `annotated-columns-difference`

**Use when** a few periods or items (8 or fewer) are compared and one difference between two of them is the point.
**Signal words:** peak, low, above, below, compared with, gap between.

## Anatomy
1. Action title naming the difference
2. Chart header: metric, period, unit
3. Columns in order, values on top
4. One accent column and a difference bracket (diff=) between the two named columns

## Why it works
- The bracket does the subtraction on the chart

## Rules
- 8 columns or fewer; more periods need the trend-line recipe
- The diff= value must match the two columns; the renderer drops it otherwise

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: July was the peak at 3.90, 12% above April's low
relationship: over time
recipe:   annotated-columns-difference
pattern:  chart
focal:    Jul
visual:
  - label: Value per month, € bn, 2025
chart_data: type=column; highlight=Jul; diff=Apr>Jul:+12%; Jan=3.70; Feb=3.48; Mar=3.80; Apr=3.48; May=3.76; Jun=3.80; Jul=3.90; Aug=3.84; Sep=3.83
numbers:  +12% = 3.90 ÷ 3.48 − 1 (derived)
source:   placeholder
```

![redraw](annotated-columns-difference.png)

**Provenance:** our own gallery example `gallery/visuals/12-columns-annotated`; spec, values and drawing are ours.

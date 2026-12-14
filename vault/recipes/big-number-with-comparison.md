# Big number with a comparison

**Job:** `single-number` · **Recipe id:** `big-number-with-comparison`

**Use when** the message is one figure, and a chart would show only two points.
**Signal words:** out of, of the, one in, alone, only.

## Anatomy
1. Action title stating the figure and what it means
2. The figure, large, with a one-line caption
3. One grey comparison (standard, prior period or benchmark)
4. Optional one-line note on how the figure was worked out

## Why it works
- One number read in a second beats a two-bar chart
- The grey comparison gives the number its scale without competing

## Rules
- One figure only; a second figure goes in the grey comparison, a third means a chart
- Write the figure as the source prints it ('22 of 54'); a derived % goes in the note with its sum

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: 41% of cases took over 30 months, twice the 15-month standard
relationship: one number
recipe:   big-number-with-comparison
pattern:  big-number
focal:    41%
visual:
  - number: 41% | of cases (22 of 54) took more than 30 months
  - compare: 15 months | the standard for every case
  - compare: 33 months | the slowest group's average
  - line: 41% = 22 ÷ 54
source:   placeholder
```

![redraw](big-number-with-comparison.png)

**Provenance:** our own gallery example `gallery/visuals/01-big-number`; spec, values and drawing are ours.

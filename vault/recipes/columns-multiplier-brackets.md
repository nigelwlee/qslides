# Columns with multiplier brackets

**Job:** `before-after` · **Recipe id:** `columns-multiplier-brackets`

**Use when** the message is how many times larger one item is than a baseline ("2x the average", "~12x since 2000").
**Signal words:** times, x, multiple, fold, double, triple, versus the average.

## Anatomy
1. Action title stating the multiple
2. Chart header: metric on one line, units and period on the next
3. Three to five columns, the baseline first, values on top, no axis or gridlines
4. The subject in the accent colour; the baseline and peers grey
5. One bracket per comparison from the baseline to the bar, labelled with the multiple in an oval

## Why it works
- The bracket says "how many times" before the reader compares heights
- The baseline sits first, so every bracket reads left to right from the same start

## Rules
- `diff=Baseline>Item:2.0x` draws the bracket; the renderer checks the multiple against the values (a label that doesn't compute is dropped)
- `~12x` states an approximate multiple and is checked to the nearest whole number
- Two or three brackets at most; more stack too high over the bars

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Channel C returns 2.0x the average, well ahead of every other channel
relationship: change
recipe:   columns-multiplier-brackets
pattern:  chart
focal:    Channel C
visual:
  - label: Return per $1 spent | indexed to the average (1.0x), 2025
chart_data: type=column; unit=x; highlight=Channel C; Average=1.0; Channel B=1.4; Channel C=2.0; diff=Average>Channel B:1.4x; diff=Average>Channel C:2.0x
source:   placeholder
```

![redraw](columns-multiplier-brackets.png)

**Provenance:** layout studied from owner-kept hunt slides (private vault `hunt-before-after-r5-03`, `hunt-composition-shift-r6-08`). Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

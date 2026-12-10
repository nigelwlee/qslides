# Build-up to a new total

**Job:** `composition` · **Recipe id:** `build-up-to-total`

**Use when** a total grows from today's level, and the message is how much of the new total is new.
**Signal words:** rises to, of which new, build-up, current vs future spend.

## Anatomy
1. Action title with the new total and the new part
2. Chart header: measure and units
3. Two stacked columns, today and future, segments labelled directly
4. New part in the focal colour; totals above the columns

## Why it works
- The eye compares the two heights, then finds the new block
- Direct segment labels remove the legend

## Rules
- Segments add up to the printed totals
- Up to five segments; group the rest

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Annual spend would rise to $9.2T, with $3.5T of it new
relationship: parts
recipe:   build-up-to-total
pattern:  chart
visual:
  - label: Average annual spend on physical assets, 2021-2050 | $ trillion
chart_data: type=stacked; highlight=New spending; x=Current,Transition; Existing high-emission=2.7,2.7; Existing low-emission=2.0,2.0; Reallocated=0,1.0; New spending=0,3.5
source:   placeholder
```

![redraw](build-up-to-total.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-build-up-to-total`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

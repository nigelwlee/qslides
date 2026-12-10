# Bars against a target line

**Job:** `gap-to-target` · **Recipe id:** `bars-vs-target-line`

**Use when** items are compared with a standard, target or benchmark, and the gap is the message.
**Signal words:** target, standard, benchmark, goal, above, below, short of, twice.

## Anatomy
1. Action title naming the item and its gap to the target
2. Chart header: metric, period, unit
3. Horizontal bars sorted, the title's item in the accent
4. A dashed, labelled target line
5. Up to 3 short side points, one per bar, with the multiple or gap

## Why it works
- The distance to the line is the message, so nobody does the subtraction
- Side points carry the caveat each bar needs

## Rules
- The target value must be printed in the source; never estimate it
- Up to about 8 bars; the side points name the gap as a multiple or difference worked out in numbers

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Item A and Item B took twice the 16-month standard
relationship: gap to target
recipe:   bars-vs-target-line
pattern:  chart
focal:    Item A
visual:
  - label: Average months to complete, 2025
chart_data: type=bar; highlight=Item A; line=Standard:16; Item A=33; Item B=31; Item C=17
side:
  - point: Item A 33 months | 2.1× the standard | focal
  - point: Item B 31 months | 1.9× the standard
  - point: Item C 17 months | near the standard
source:   placeholder
```

![redraw](bars-vs-target-line.png)

**Provenance:** our own gallery example `gallery/visuals/02-bars-vs-target`; spec, values and drawing are ours.

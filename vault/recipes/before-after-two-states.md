# Before → after: two states and the change

**Job:** `before-after` · **Recipe id:** `before-after-two-states`

**Use when** the message is a change between two points in time or two states, for one measure.
**Signal words:** rose, fell, from, to, up, down, change, grew.

## Anatomy
1. Action title stating the change
2. Before: label, value, one line
3. After: label, value, one line (in the accent)
4. The change, worked out

## Why it works
- Two values side by side with the change stated beat a two-bar chart

## Rules
- One measure only; a mix change needs the before-after-stacked recipe
- The change is derived: show its sum in numbers

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Average value per unit rose 4.8% in nine months
relationship: change
recipe:   before-after-two-states
pattern:  before-after
focal:    After value
visual:
  - before: January 2025 | €26,400 | per unit
  - after: September 2025 | €27,670 | per unit
  - change: +4.8%
numbers:  +4.8% = 27,670 ÷ 26,400 − 1 (derived)
source:   placeholder
```

![redraw](before-after-two-states.png)

**Provenance:** our own gallery example `gallery/visuals/11-before-after`; spec, values and drawing are ours.

# Paired bars per item: before vs after, elbow arrow and % change, impact beside

**Job:** `before-after` · **Recipe id:** `paired-bars-change-impact`

**Use when** the same measure is compared before and after a change for 3–6 items (steps, cohorts, activity groups), and the change differs by item.
**Signal words:** before vs after, pre vs post, with vs without, cut from … to, per step, rose most in.

## Anatomy
1. Action title naming the item that moved most and the size of the move
2. Chart header: measure, the two states, unit
3. One row per item: a label box, the before bar (grey) over the after bar (colour), both with values
4. An elbow arrow from before to after and the % change in a pill; the focal item's pill filled, the others soft
5. Side panel: up to 3 headline impacts the change delivered, one number each

## Why it works
- Before and after share a baseline per row, so the eye compares length, then reads the pill
- The pill computes the change (it is checked against the bars), so the title's claim is shown, not asserted

## Rules
- 3 rows, one measure and one unit for all rows (with `palette=ramp` a 4th row gets a mid shade that fails white-text contrast); more items belong in a table
- Give values as `Row=before>after`; let the chart compute each change (`chip.<Row>=` only to print the source's own figure; it is checked)
- `palette=ramp` with `pills=soft` and `highlight=` the row the title names; order rows so the focal row is first
- Side points are separate results from the source, not restated changes from the bars; drop `side:` if there are none

## Spec (placeholder values, not data)
```
### Slide 1
tracker:  Section name
title:    FORMAT EXAMPLE: The new way of working cuts time per step, most of all in step one
relationship: change
recipe:   paired-bars-change-impact
pattern:  chart
focal:    Step one
visual:
  - label: Average time per process step, current vs new way | days
chart_data: type=paired; palette=ramp; unit= days; highlight=Step one; pills=soft; x=Current way,New way; Step one=5>1.5; Step two=4>2; Step three=3>2
side:
  - point: 20% | more output per person
  - point: 25% | less overtime
numbers:  Step one −70% = 1.5 ÷ 5 − 1 (computed by the chart)
source:   placeholder
```

![redraw](paired-bars-change-impact.png)

**Provenance:** owner-kept vault slides hunt-before-after-r16-14, hunt-before-after-r16-29, hunt-before-after-r11-11, hunt-before-after-r12-07; layout studied from them, spec and values are ours (placeholders).

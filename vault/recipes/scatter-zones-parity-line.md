# Scatter with tinted zones and a parity line

**Job:** `correlation` · **Recipe id:** `scatter-zones-parity-line`

**Use when** items are placed on two measures of the same thing (before vs after, past vs planned, stated vs actual), and the point is which side of "equal" they sit and which zone (up on both, down on both, mixed) they fall in.
**Signal words:** expect to, more than before, both, plans vs actual, above the line, accelerate, slow down.

## Anatomy
1. Action title naming the leaders and where most items sit relative to the line
2. Four tinted zones split at zero on each axis: soft = up on both, red-tint = down on both, light = mixed
3. A thin diagonal from the origin: equal change on both measures
4. Points labelled directly; the title's items in the accent
5. Axis titles at the side and bottom, with "Decrease / Increase" at the ends in place of ticks
6. A note line saying what the diagonal and the shading mean

## Why it works
- Zones answer "up or down" at a glance; the diagonal answers "faster or slower than before"
- End words instead of ticks suit survey balances, where the direction matters more than the exact value

## Rules
- Canvas: plot `p` sets the data ranges; every zone, the diagonal and every dot use `in=p`, so swapping data means editing `points=` only
- Set `xrange`/`yrange` to cover the data with zero inside both; the zone polygons use the same lo,0,hi corners, so change them with the ranges
- Up to 8 labelled points (the word budget); one `dots:` line per point; add a point by copying a line, remove one by deleting it. Use `at=left` for points near the right edge
- Keep the zone label (`Above the line: ...`) in an empty corner above the diagonal; move it if a point lands there
- Every point's position is two numbers from the source; list them in `numbers:` (or an appendix table) even when the slide shows no values
- Use scatter-two-measures instead when the values themselves must be printed or there is no natural "equal" line

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Item A and Item B lead, and most items sit above the line: plans beat past spending
relationship: position
recipe:   scatter-zones-parity-line
pattern:  canvas
focal:    Item A and Item B, top right
visual:
  - plot: id=p x=20 y=0 w=80 h=80 xrange=-10,40 yrange=-10,40 noaxis
  - polygon: in=p points=-10,0 0,0 0,40 -10,40 fill=light
  - polygon: in=p points=0,0 40,0 40,40 0,40 fill=soft
  - polygon: in=p points=-10,-10 0,-10 0,0 -10,0 fill=red-tint
  - polygon: in=p points=0,-10 40,-10 40,0 0,0 fill=light
  - line: in=p x1=0 y1=0 x2=40 y2=40 color=muted width=1
  - text: x=38 y=3 w=24 h=12 role=small color=ink pad=0 | Above the line: plans beat past
  - dots: in=p points=33,36 color=accent r=6 at=left focal | Item A
  - dots: in=p points=38,31 color=accent r=6 at=left focal | Item B
  - dots: in=p points=22,32 color=ink r=5 at=right | Item C
  - dots: in=p points=4,22 color=ink r=5 at=right | Item D
  - dots: in=p points=14,24 color=ink r=5 at=right | Item E
  - dots: in=p points=8,15 color=ink r=5 at=right | Item F
  - dots: in=p points=-5,8 color=ink r=5 at=right | Item G
  - dots: in=p points=-4,-7 color=ink r=5 at=right | Item H
  - text: x=0 y=0 w=18 h=7 role=small align=right pad=0 | Increase
  - text: x=0 y=28 w=18 h=22 role=body align=right pad=0 | Planned spending, next 6 months
  - text: x=0 y=73 w=18 h=7 role=small align=right pad=0 | Decrease
  - text: x=20 y=83 w=14 h=7 role=small pad=0 | Decrease
  - text: x=32 y=83 w=54 h=7 role=body align=center pad=0 | Spending, last 6 months vs before
  - text: x=86 y=83 w=14 h=7 role=small align=right pad=0 | Increase
numbers:  placeholder | net % of buyers | each item's two balances (x: last 6 months, y: next 6 months)
footnote: Diagonal = equal past and planned change; shading: up on both, down on both, mixed
source:   placeholder
```

![redraw](scatter-zones-parity-line.png)

**Provenance:** owner-kept vault slide hunt-correlation-r17-08; layout studied from it, spec and values are ours (placeholders).

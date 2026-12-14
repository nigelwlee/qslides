# Sized circles in a group-by-measure grid

**Job:** `ranking` · **Recipe id:** `sized-circles-group-grid`

**Use when** four to six groups (countries, segments, business units) are compared on one headline measure, with a short qualitative row and a smaller second measure under it, and the message is which group stands out.
**Signal words:** particularly high in, stands out, pressure, intensity, by region, by segment, compared with the overall.

## Anatomy
1. Action title naming the standout group and its margin
2. Column headers: one per group, with the total or average as the last column
3. Row 1: circles sized to the headline measure, value printed inside; the standout circle in the accent, the rest in tint
4. Row 2: a short qualitative line per group (direction of change, status)
5. Row 3: small equal circles carrying a second measure
6. Row labels at left, thin rules between the bands, a light band behind the focal column

## Why it works
- Circle size shows who stands out before any number is read; the printed value keeps it exact
- Groups across and measures down read like a table, so each group's story is one column
- The total or average column at the right gives every circle a benchmark

## Rules
- 4-6 group columns including the total; more than 6 needs a heatmap table (`heatmap-table-takeaways`)
- Circle width proportional to the value in row 1: w = 16 × value / largest value (16 is the column width, so the largest fills its column); keep values printed inside, and say how size is scaled in the footnote
- Only the focal group's circle in the accent; the others tint; the second-measure circles all grey and the same size
- Row 2 text in 2-3 words per cell ("Up <10pp"); longer text belongs in a table
- To add or remove a group column: columns are 16 wide starting at x=16 (centres 24, 40, 56, 72, 88); for 4 columns use w=20 starting at x=16 (centres 26, 46, 66, 86) but keep the largest circle at w=16 (a wider circle is too tall for the row); move the focal band's x to the focal column

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Pressure is highest in Group B, at twice the level of Groups A and D
relationship: ranking
recipe:   sized-circles-group-grid
pattern:  canvas
scale:    dense
focal:    Group B
visual:
  - box: x=32 y=0 w=16 h=99 fill=light stroke=none
  - text: x=16 y=0 w=16 h=10 role=small bold align=center valign=bottom plain | Group A
  - text: x=32 y=0 w=16 h=10 role=small bold align=center valign=bottom plain | Group B
  - text: x=48 y=0 w=16 h=10 role=small bold align=center valign=bottom plain | Group C
  - text: x=64 y=0 w=16 h=10 role=small bold align=center valign=bottom plain | Group D
  - text: x=80 y=0 w=16 h=10 role=small bold align=center valign=bottom plain | All groups
  - line: x1=0 y1=12 x2=100 y2=12 color=grey width=1
  - text: x=0 y=30 w=14 h=16 role=small bold valign=middle plain | Measure 1
  - circle: cx=24 cy=38 w=8 fill=tint role=body bold | 15pp
  - circle: cx=40 cy=38 w=16 fill=accent role=body bold | 30pp | focal
  - circle: cx=56 cy=38 w=13 fill=tint role=body bold | 25pp
  - circle: cx=72 cy=38 w=8 fill=tint role=body bold | 15pp
  - circle: cx=88 cy=38 w=11 fill=tint role=body bold | 20pp
  - text: x=0 y=62 w=14 h=14 role=small bold valign=middle plain | Change vs. Year 1
  - text: x=16 y=62 w=16 h=14 role=small align=center valign=middle plain | Up <10pp
  - text: x=32 y=62 w=16 h=14 role=small align=center valign=middle plain | Up >10pp
  - text: x=48 y=62 w=16 h=14 role=small align=center valign=middle plain | Up <10pp
  - text: x=64 y=62 w=16 h=14 role=small align=center valign=middle plain | Down <10pp
  - text: x=80 y=62 w=16 h=14 role=small align=center valign=middle plain | Up <10pp
  - line: x1=0 y1=79 x2=100 y2=79 color=grey width=1
  - text: x=0 y=82 w=14 h=14 role=small bold valign=middle plain | Measure 2
  - circle: cx=24 cy=90 w=5 fill=grey role=small bold | 6pp
  - circle: cx=40 cy=90 w=5 fill=grey role=small bold | 8pp
  - circle: cx=56 cy=90 w=5 fill=grey role=small bold | 7pp
  - circle: cx=72 cy=90 w=5 fill=grey role=small bold | 6pp
  - circle: cx=88 cy=90 w=5 fill=grey role=small bold | 7pp
footnote: Note: pp = percentage points. Circle width is proportional to the value in each row.
source:   placeholder
```

![redraw](sized-circles-group-grid.png)

**Provenance:** owner-kept vault slide hunt-ranking-r12-11; layout studied from it, spec and values are ours (placeholders).

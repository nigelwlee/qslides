# Paired bars with a quartile range and sample-size chips

**Job:** `options-compared` · **Recipe id:** `paired-bars-quartile-range-chips`

**Use when** groups are compared on a median that moved between two periods, and the spread inside each group matters as much as the median (the best of a weak group beats the average of a strong one).
**Signal words:** median, quartile, top performers, spread, peers, cohort, by size, outperform.

## Anatomy
1. Action title with the median story and the spread story, subtitle with period and basis
2. Legend row at top right: two period swatches, a filled dot (bottom quartile) and an outlined dot (top quartile)
3. Chart header: measure and unit
4. Left-hand row labels naming the quartile positions (bottom quartile, median, top quartile) instead of an axis
5. Per group: two bars (earlier period dark, later period light) with values on top, and a dotted range line through the later bar from the bottom-quartile dot to the top-quartile dot, each dot labelled
6. Group labels under a baseline
7. Chip row: oval chips with the number in each group, with a row label at left

## Why it works
- Bars carry the median change; the dotted range shows that groups overlap, which a median alone hides
- Dark and light greys for the bars let the dots carry the only strong marks
- The chips show the sample behind each group, so a small group is read with care

## Rules
- 3-5 groups; one of them may be the total
- Both bars and the dots use one scale (grid units per unit of value); print only the values, no axis
- Dot labels sit to the right of the dot, never on a bar label
- Chip numbers across the groups add up to the total's chip
- To change a value: h = value x 1.05, y = 78.7 - h; bar value label y = bar y - 5.2; dot y = 78.7 - value x 1.05

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Small units run at the lowest cost, yet cost spreads overlap across sizes
label:    Year 1-2, reported basis
relationship: choices
recipe:   paired-bars-quartile-range-chips
pattern:  canvas
scale:    dense
title-size: small
title-style: rule
visual:
  - box: x=50 y=0.6 w=1.1 h=2.4 fill=ink
  - text: x=51.7 y=0 w=5 role=small plain | Year 1
  - box: x=57.5 y=0.6 w=1.1 h=2.4 fill=grey
  - text: x=59.2 y=0 w=5 role=small plain | Year 2
  - circle: cx=66 cy=1.8 w=1.3 fill=accent
  - text: x=67 y=0 w=16 role=small plain | Year 2 bottom quartile
  - circle: cx=84 cy=1.8 w=1.3 fill=paper stroke=accent
  - text: x=85 y=0 w=15 role=small plain | Year 2 top quartile
  - text: x=9.7 y=5.4 w=70 role=body bold plain | Cost ratio by unit size (cost as % of revenue), %
  - text: x=0 y=14.2 w=8 role=body bold plain | Bottom quartile
  - text: x=0 y=29 w=8 role=body bold plain | Median
  - text: x=0 y=44 w=8 role=body bold plain | Top quartile
  - line: x1=9.8 y1=78.7 x2=94.4 y2=78.7 color=ink width=1
  - box: x=11.8 y=34.6 w=8.7 h=44.1 fill=ink
  - text: x=11.8 y=29.4 w=8.7 role=small plain align=center | 42
  - box: x=20.7 y=36.7 w=8.7 h=42.0 fill=grey
  - text: x=20.7 y=31.5 w=8.7 role=small plain align=center | 40
  - line: x1=22.3 y1=17.8 x2=22.3 y2=47.2 color=ink dot width=1
  - box: x=32.9 y=40.9 w=8.7 h=37.8 fill=ink
  - text: x=32.9 y=35.7 w=8.7 role=small plain align=center | 36
  - box: x=41.8 y=43.0 w=8.7 h=35.7 fill=grey
  - text: x=41.8 y=37.8 w=8.7 role=small plain align=center | 34
  - line: x1=43.3 y1=32.5 x2=43.3 y2=50.4 color=ink dot width=1
  - box: x=54.0 y=28.3 w=8.7 h=50.4 fill=ink
  - text: x=54.0 y=23.1 w=8.7 role=small plain align=center | 48
  - box: x=62.8 y=31.5 w=8.7 h=47.2 fill=grey
  - text: x=62.8 y=26.3 w=8.7 role=small plain align=center | 45
  - line: x1=64.2 y1=15.7 x2=64.2 y2=43.0 color=ink dot width=1
  - box: x=75.1 y=21.0 w=8.7 h=57.8 fill=ink
  - text: x=75.1 y=15.8 w=8.7 role=small plain align=center | 55
  - box: x=83.9 y=24.1 w=8.7 h=54.6 fill=grey
  - text: x=83.9 y=18.9 w=8.7 role=small plain align=center | 52
  - line: x1=85.3 y1=13.6 x2=85.3 y2=46.1 color=ink dot width=1
  - dots: points=22.3,17.8 43.3,32.5 64.2,15.7 85.3,13.6 color=accent r=6 at=right | 58 | 44 | 60 | 62
  - circle: cx=22.3 cy=47.2 w=1.3 fill=paper stroke=accent
  - text: x=23.1 y=44.6 w=5 role=small plain | 30
  - circle: cx=43.3 cy=50.4 w=1.3 fill=paper stroke=accent
  - text: x=44.1 y=47.8 w=5 role=small plain | 27
  - circle: cx=64.2 cy=43.0 w=1.3 fill=paper stroke=accent
  - text: x=65.0 y=40.4 w=5 role=small plain | 34
  - circle: cx=85.3 cy=46.1 w=1.3 fill=paper stroke=accent
  - text: x=86.1 y=43.5 w=5 role=small plain | 31
  - text: x=15.6 y=80.6 w=10 role=small bold plain align=center | Total
  - text: x=36.8 y=80.6 w=10 role=small bold plain align=center | Small units
  - text: x=56.3 y=80.6 w=13 role=small bold plain align=center | Mid-size units
  - text: x=78.8 y=80.6 w=10 role=small bold plain align=center | Large units
  - text: x=0 y=89.8 w=15 role=small bold plain | Year 2, number of units per group
  - ellipse: cx=20.6 cy=94.6 w=4.8 h=8 stroke=ink fill=none role=small bold align=center | 150
  - ellipse: cx=41.8 cy=94.6 w=4.8 h=8 stroke=ink fill=none role=small bold align=center | 50
  - ellipse: cx=62.8 cy=94.6 w=4.8 h=8 stroke=ink fill=none role=small bold align=center | 55
  - ellipse: cx=83.8 cy=94.6 w=4.8 h=8 stroke=ink fill=none role=small bold align=center | 45
source:   placeholder
footnote: 1. Placeholder note on which units the analysis leaves out
```

![redraw](paired-bars-quartile-range-chips.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-options-compared-r12-30`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

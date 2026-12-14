# Design choices menu

**Job:** `framework` · **Recipe id:** `design-choices-menu`

**Use when** a strategy or operating model comes down to a few design dimensions, each with a short menu of mutually exclusive options to pick from.
**Signal words:** design choices, decisions to make, options for each, operating model, archetypes, from ... to ..., degree of.

## Anatomy
1. Action title naming how many choices there are (and the one that matters most, if the source says)
2. One row per choice, separated by full-width ink rules
3. Bold choice name at left
4. Options as rounded light pills across the row, ordered along a spectrum (e.g. least to most integrated)
5. Optional: one pill per row in soft fill and focal for the recommended or current option

## Why it works
- Rules and equal pills read as a menu: the board sees every option at once and how far apart they are
- Ordering options along one spectrum per row turns a list into a set of sliders

## Rules
- 3-6 choices, 2-4 options per choice; option text 1-5 words
- Order every row's options the same way (low to high, light to heavy) and say so in the title or a footnote if not obvious
- Mark at most one option per row focal, and only when the source makes a recommendation or shows the current state
- To add or remove a row: rows are 20 units tall for 5 rows (25 for 4, about 16 for 6); move the rules to y=0, 1×h, 2×h..., and each row's label to y=row top+3 and pills to y=row top+4 with h=row height−8
- To change the options in a row: pills sit between x=22 and x=100 with a 1-unit gap; 3 options use x=22/48/74 w=25 (last w=26), 4 use x=22/42/62/82 w=19 (last w=18), 2 use x=22/61 w=38 (last w=39)
- Optional icon per choice: put `icon: x=0 y=<row top+4> w=6 circle | name` and move the label to x=8 w=13

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Entering the new market comes down to five design choices, each with a short menu of options
relationship: structure
recipe:   design-choices-menu
pattern:  canvas
scale:    dense
focal:    Option B in choice one
visual:
  - line: x1=0 y1=0 x2=100 y2=0 color=ink width=1
  - line: x1=0 y1=20 x2=100 y2=20 color=ink width=1
  - line: x1=0 y1=40 x2=100 y2=40 color=ink width=1
  - line: x1=0 y1=60 x2=100 y2=60 color=ink width=1
  - line: x1=0 y1=80 x2=100 y2=80 color=ink width=1
  - line: x1=0 y1=100 x2=100 y2=100 color=ink width=1
  - text: x=0 y=3 w=20 h=14 role=body valign=middle | **Choice one**
  - box: x=22 y=4 w=25 h=12 fill=light round align=center valign=middle role=body plain | Option A
  - box: x=48 y=4 w=25 h=12 fill=soft round align=center valign=middle role=body plain | Option B | focal
  - box: x=74 y=4 w=26 h=12 fill=light round align=center valign=middle role=body plain | Option C
  - text: x=0 y=23 w=20 h=14 role=body valign=middle | **Choice two**
  - box: x=22 y=24 w=25 h=12 fill=light round align=center valign=middle role=body plain | Option A
  - box: x=48 y=24 w=25 h=12 fill=light round align=center valign=middle role=body plain | Option B
  - box: x=74 y=24 w=26 h=12 fill=light round align=center valign=middle role=body plain | Option C
  - text: x=0 y=43 w=20 h=14 role=body valign=middle | **Choice three**
  - box: x=22 y=44 w=25 h=12 fill=light round align=center valign=middle role=body plain | Option A
  - box: x=48 y=44 w=25 h=12 fill=light round align=center valign=middle role=body plain | Option B
  - box: x=74 y=44 w=26 h=12 fill=light round align=center valign=middle role=body plain | Option C
  - text: x=0 y=63 w=20 h=14 role=body valign=middle | **Choice four**
  - box: x=22 y=64 w=25 h=12 fill=light round align=center valign=middle role=body plain | Option A
  - box: x=48 y=64 w=25 h=12 fill=light round align=center valign=middle role=body plain | Option B
  - box: x=74 y=64 w=26 h=12 fill=light round align=center valign=middle role=body plain | Option C
  - text: x=0 y=83 w=20 h=14 role=body valign=middle | **Choice five**
  - box: x=22 y=84 w=19 h=12 fill=light round align=center valign=middle role=body plain | Option A
  - box: x=42 y=84 w=19 h=12 fill=light round align=center valign=middle role=body plain | Option B
  - box: x=62 y=84 w=19 h=12 fill=light round align=center valign=middle role=body plain | Option C
  - box: x=82 y=84 w=18 h=12 fill=light round align=center valign=middle role=body plain | Option D
source:   placeholder
```

![redraw](design-choices-menu.png)

**Provenance:** owner-kept vault slide hunt-framework-r18-20; layout studied from it, spec and values are ours (placeholders).

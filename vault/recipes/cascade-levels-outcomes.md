# Cascade: levels stacked down, outcome at each level

**Job:** `process-steps` · **Recipe id:** `cascade-levels-outcomes`

**Use when** the source says a change pays off in stages down a hierarchy (person, team, company; pilot, unit, group) and each level unlocks a bigger outcome, the last one with a number.
**Signal words:** at individual level, at team level, at company level, cascade, scale up, only when, fully realised, unlock, rewiring.

## Anatomy
1. Action title naming the level where the full payoff arrives
2. Left: 2–4 down-pointing level chevrons stacked top to bottom, the focal level in the accent, the others in neutral fills
3. Middle: 2–3 short bullets beside each level (what it gains)
4. Right: a tinted panel with one bold outcome per level, joined by a down arrow with chevron nodes at each divider
5. The last level's outcome carries 1–2 big numbers, each over a rule with its measure under it

## Why it works
- The arrow and stacked chevrons show the order; the panel shows what each level adds, read across one row
- Only the last row carries numbers, so the eye lands on the payoff the title names

## Rules
- 2–4 levels; one becomes a big-number slide, five crowds the bullets
- Bullets of 1–5 words, at most 3 per level; outcomes of 2–6 words
- Numbers only from the source; with none, drop the two number texts and their rules and let the last outcome stand alone
- To add or remove a level: the rows are 30 units tall (y=0, 30, 60…); with 4 levels use 24 (y=0, 24, 48, 72), move each polygon's points, its label, bullets, outcome text, the divider line and its circle + chevron node to the new row edges; keep x unchanged (levels x=0–14, bullets x=17–48, divider x=50, panel x=50–100)
- Keep the focal level in the accent and the others in muted/ink; never colour every level

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Gains reach the whole company only once the third level changes
relationship: sequence
recipe:   cascade-levels-outcomes
pattern:  canvas
scale:    dense
focal:    Level three
visual:
  - box: x=50 y=0 w=50 h=100 fill=soft stroke=none bleed=right,bottom
  - polygon: points=0,0 14,0 14,26 7,32 0,26 fill=muted stroke=none
  - polygon: points=0,30 7,36 14,30 14,58 7,64 0,58 fill=ink stroke=none
  - polygon: points=0,62 7,68 14,62 14,94 0,94 fill=accent stroke=none
  - text: x=0 y=8 w=14 h=14 size=15 bold align=center valign=middle color=on-accent plain | Level one
  - text: x=0 y=40 w=14 h=14 size=15 bold align=center valign=middle color=on-accent plain | Level two
  - text: x=0 y=72 w=14 h=14 size=15 bold align=center valign=middle color=on-accent plain | Level three
  - text: x=17 y=4 w=31 h=22 size=15 pad=0 plain bullet=accent | • Gain A | • Gain B
  - text: x=17 y=34 w=31 h=22 size=15 pad=0 plain bullet=accent | • Gain C | • Gain D
  - text: x=17 y=66 w=31 h=26 size=15 pad=0 plain bullet=accent | • Gain E | • Gain F
  - line: x1=17 y1=30 x2=100 y2=30 color=grey width=1
  - line: x1=17 y1=60 x2=100 y2=60 color=grey width=1
  - line: x1=50 y1=0 x2=50 y2=62 color=accent width=2
  - arrow: x1=50 y1=62 x2=50 y2=96 color=accent width=2
  - circle: cx=50 cy=30 w=3.6 fill=accent
  - circle: cx=50 cy=60 w=3.6 fill=accent
  - chevron: x=49.2 y=29 w=1.6 h=2 dir=down color=paper
  - chevron: x=49.2 y=59 w=1.6 h=2 dir=down color=paper
  - text: x=53 y=8 w=45 h=14 size=17 bold align=center valign=middle color=accent pad=0 plain | Local gains
  - text: x=53 y=38 w=45 h=14 size=17 bold align=center valign=middle color=accent pad=0 plain | Impact widens
  - text: x=53 y=64 w=45 h=10 size=17 bold align=center valign=middle color=accent pad=0 plain | Full impact
  - text: x=56 y=74 w=18 h=10 size=26 bold align=center color=ink pad=0 plain | 10–20%
  - text: x=79 y=74 w=18 h=10 size=26 bold align=center color=ink pad=0 plain | Up to 20%
  - line: x1=56 y1=85 x2=74 y2=85 color=ink width=4
  - line: x1=79 y1=85 x2=97 y2=85 color=ink width=4
  - text: x=56 y=87 w=18 h=8 size=14 align=center color=ink pad=0 plain | Measure A
  - text: x=79 y=87 w=18 h=8 size=14 align=center color=ink pad=0 plain | Measure B
source:   placeholder
```

![redraw](cascade-levels-outcomes.png)

**Provenance:** owner-kept vault slide hunt-process-steps-r15-21; layout studied from it, spec and values are ours (placeholders).

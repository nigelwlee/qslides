# Level chevrons with a verdict panel and a finish flag

**Job:** `process-steps` · **Recipe id:** `level-chevrons-verdict-panel`

**Use when** a change pays off step by step as it widens (one unit, a group, the whole business) and only the last level brings the full result, which the source puts a number on.
**Signal words:** scale up, only when, level by level, roll out wider, full payoff, unlock, once the whole, step change.

## Anatomy
1. Action title naming the level where the full payoff arrives
2. Left: a stack of down-pointing chevrons, one per level, each with an icon slot and its name; shades step from pale to the accent, so the last level stands out
3. Middle: 2–3 short bullets per level with accent markers (what that level gains), rows split by thin rules
4. A vertical accent divider with a down-chevron node at each row edge, ending in an arrow and a circled finish flag
5. Right: a tinted panel bled to the edge, one bold verdict per level, centred in its row
6. Payoff row: two big numbers, each over a thick rule with its measure under it

## Why it works
- The chevron stack and the noded divider both carry the order, so the eye runs down to the flag without reading a word
- Left is evidence, right is the verdict: each row reads across as "what it gains → what it means"
- Only the last row carries numbers, so the payoff lands where the title says it does

## Rules
- 3 levels (2 or 4 at most); rows split evenly, the focal level last and in the accent
- Bullets 2–3 words, at most 3 per level (the 100-word budget); verdicts 2–5 words
- Numbers only from the source; with none, drop the two big numbers and their rules and let the last verdict stand alone
- Keep the divider at x=50 and the panel x=50–100; move nodes to the row edges if rows change height
- Icons are slots: name each for what the level is, never a logo

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The new method pays off in full only once the whole business adopts it
title-style: band+rule
relationship: sequence
recipe:   level-chevrons-verdict-panel
pattern:  canvas
scale:    dense
focal:    Level three
visual:
  - box: x=50 y=0 w=50 h=100 fill=soft stroke=none bleed=right,bottom
  - polygon: points=0,2.7 13,2.7 13,29.5 6.5,38.5 0,29.5 fill=grey
  - polygon: points=0,31.5 6.5,40.5 13,31.5 13,58.1 6.5,67 0,58.1 fill=muted
  - polygon: points=0,60.1 6.5,69 13,60.1 13,93.3 0,93.3 fill=accent
  - icon: cx=6.5 cy=11 w=4.5 | icon
  - icon: cx=6.5 cy=46 w=4.5 | icon
  - icon: cx=6.5 cy=75 w=4.5 | icon
  - text: x=0 y=17 w=13 h=10 size=15 bold align=center color=ink plain | Level one
  - text: x=0 y=52 w=13 h=10 size=15 bold align=center color=on-accent plain | Level two
  - text: x=0 y=81 w=13 h=10 size=15 bold align=center color=on-accent plain | Level three
  - text: x=16 y=4 w=32 h=25 size=15 pad=0 plain bullet=accent | • Fewer manual steps | • Shorter waits | • Prompt replies
  - text: x=16 y=33 w=32 h=25 size=15 pad=0 plain bullet=accent | • Bigger remit | • Simpler planning | • Smoother hand-offs
  - text: x=16 y=63 w=32 h=30 size=15 pad=0 plain bullet=accent | • Smooth flow | • Lower unit cost | • Sooner launches
  - line: x1=16 y1=30.2 x2=100 y2=30.2 color=grey width=1
  - line: x1=16 y1=58.2 x2=100 y2=58.2 color=grey width=1
  - line: x1=50 y1=0 x2=50 y2=62 color=accent width=2
  - arrow: x1=50 y1=62 x2=50 y2=90 color=accent width=2
  - circle: cx=50 cy=30.2 w=3.6 fill=accent
  - circle: cx=50 cy=58.2 w=3.6 fill=accent
  - chevron: x=49.2 y=29.2 w=1.6 h=2 dir=down color=paper
  - chevron: x=49.2 y=57.2 w=1.6 h=2 dir=down color=paper
  - circle: cx=50 cy=94 w=5 fill=paper stroke=accent
  - icon: cx=50 cy=94 w=3 | flag
  - text: x=53 y=10 w=45 h=10 size=17 bold align=center valign=middle color=accent pad=0 plain | Gains stay local
  - text: x=53 y=37 w=45 h=14 size=17 bold align=center valign=middle color=accent pad=0 plain | Effects spread
  - text: x=53 y=60 w=45 h=12 size=17 bold align=center valign=middle color=accent pad=0 plain | Full payoff once | roles change
  - text: x=56 y=73 w=18 h=9.5 size=26 bold align=center color=ink pad=0 plain | 20–30%
  - text: x=79 y=73 w=18 h=9.5 size=26 bold align=center color=ink pad=0 plain | 35–45%
  - line: x1=56 y1=82.5 x2=74 y2=82.5 color=ink width=4
  - line: x1=79 y1=82.5 x2=97 y2=82.5 color=ink width=4
  - text: x=56 y=85 w=18 h=9 size=15 align=center color=ink pad=0 plain | Cycle time
  - text: x=79 y=85 w=18 h=9 size=15 align=center color=ink pad=0 plain | Unit cost
source:   placeholder
```

![redraw](level-chevrons-verdict-panel.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-process-steps-r15-21`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

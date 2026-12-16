# Rising ribbon across stage columns

**Job:** `timeline` · **Recipe id:** `rising-ribbon-stage-columns`

**Use when** an industry, market or organisation has moved through 3–5 eras and the point is where it stands now and that each stage builds on the last.
**Signal words:** evolution, stages, eras, journey, maturity, now entering, next stage, from ... to.

## Anatomy
1. Action title naming the stage we are in now and what that means
2. A thick accent ribbon that rises left to right in steps, one gentle wave per stage, ending in an arrowhead
3. Stage header above each step (period over stage name), staggered upward to ride the ribbon
4. Bullets under each stage, with one bold keyword per bullet and dash sub-points for drivers
5. Dotted vertical dividers between stages, running from the ribbon to the foot

## Why it works
- The rising ribbon says "progress" before any word is read, and the arrowhead says the story continues
- Staggered headers tie each era to its step, so no axis or dates line is needed
- Dotted dividers separate stages lightly, keeping the ribbon the only strong shape

## Rules
- 3–5 stages; more belongs in `timeline-milestones`
- Periods only as the source gives them; never invent dates
- 2–3 bullets per stage, one bold keyword each; sub-points start with a dash
- Keep the ribbon the only accent shape; the last (current) stage may carry the focal colour in its header
- To change the stage count, keep the ribbon points, move the dividers to equal column widths and re-stagger the headers by about 8 points per stage

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The sector has entered its fourth stage, where innovation now sets the pace
relationship: sequence
recipe:   rising-ribbon-stage-columns
pattern:  canvas
scale:    dense
title-weight: light
visual:
  - line: x1=26.9 y1=53.7 x2=26.9 y2=97 color=ink dot width=1.5
  - line: x1=52.5 y1=43.5 x2=52.5 y2=97 color=ink dot width=1.5
  - line: x1=78.6 y1=33.4 x2=78.6 y2=97 color=ink dot width=1.5
  - curve: points=0.8,58.0 2.8,55.7 5.6,52.5 8.7,49.6 12.1,47.6 15.7,46.1 19,45.3 21.9,45.7 24.4,46.9 27,47.0 29.6,45.1 32.2,41.9 34.9,39.5 38,37.9 41.3,36.7 44.4,36.0 47.1,36.7 49.5,37.7 52.4,37.6 56.1,35.3 60.2,31.9 64.3,29.2 68.4,28.5 72.5,28.3 76.2,27.4 79.1,25.4 81.6,22.7 84.1,20.3 87,18.7 90,17.6 94.5,16.9 smooth color=accent width=11
  - arrow: x1=94 y1=16.9 x2=100 y2=16.9 color=accent width=11 head=26
  - text: x=0.8 y=35 w=26 h=5.5 size=15 bold plain | Stage 1 (Period 1)
  - text: x=0.8 y=40.5 w=26 h=5.5 size=15 bold plain | Stage name
  - text: x=27.5 y=25 w=25 h=5.5 size=15 bold plain | Stage 2 (Period 2)
  - text: x=27.5 y=30.5 w=25 h=5.5 size=15 bold plain | Stage name
  - text: x=53.1 y=14.5 w=25 h=5.5 size=15 bold plain | Stage 3 (Period 3)
  - text: x=53.1 y=20 w=25 h=5.5 size=15 bold plain | Stage name
  - text: x=79 y=2.5 w=21 h=5.5 size=15 bold color=accent plain | Stage 4 (Period 4)
  - text: x=79 y=8 w=21 h=5.5 size=15 bold color=accent plain | Stage name
  - text: x=0.8 y=62.7 w=25 h=8 size=15 valign=top plain | • **Driver** of this stage
  - text: x=3 y=71.2 w=23 h=8 size=15 valign=top plain | – Supporting detail
  - text: x=27.5 y=53.3 w=24 h=8 size=15 valign=top plain | • **Growth** driven by
  - text: x=29.7 y=61.8 w=22.5 h=8 size=15 valign=top plain | – Cause one
  - text: x=29.7 y=70.3 w=22.5 h=8 size=15 valign=top plain | – Cause two
  - text: x=53.1 y=44.4 w=25 h=8 size=15 valign=top plain | • **Expansion** driven by
  - text: x=55.3 y=52.9 w=22.8 h=8 size=15 valign=top plain | – Cause one
  - text: x=55.3 y=61.4 w=22.8 h=8 size=15 valign=top plain | – Cause two
  - text: x=79.3 y=33.6 w=20.7 h=8 size=15 valign=top plain | • New **focus area**
  - text: x=79.3 y=42.1 w=20.7 h=8 size=15 valign=top plain | • Change **under way**
source:   placeholder
```

![redraw](rising-ribbon-stage-columns.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-timeline-r11-16`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

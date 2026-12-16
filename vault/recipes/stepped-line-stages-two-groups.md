# Stepped line rising through stages, split into two groups

**Job:** `process-steps` · **Recipe id:** `stepped-line-stages-two-groups`

**Use when** 3–5 ordered stages each go further than the last, and the stages fall into two groups the board should tell apart (catching up vs leading).
**Signal words:** stages, maturity, levels, step up, from ... to ..., two groups, where most sit, the hard jump.

## Anatomy
1. Action title naming where most sit and what the next step takes
2. A thin stepped line rising left to right, one tread per stage, running off the right edge
3. A dot at the start of each tread, darkening (grey to accent) as the stages rise
4. Under each dot: the stage name in the dot's colour, then one short line on what the stage does
5. A dashed vertical divider between the two groups, from under the line to the foot of the slide
6. Two group headers at the foot (soft strip each), a bold name and a one-line definition

## Why it works
- Height and dot shade both say "further along", so the order reads without numbers
- The divider turns four stages into two groups the board can remember, and puts the hard jump where it sits

## Rules
- 3–5 stages; one line of 4–6 words under each stage name keeps the slide inside the 100-word budget
- The divider sits where the source puts the group break, never between every stage
- Stage names take the dot colour; the focal stage (the one the title names) is marked `focal`
- Add or remove a stage: treads are 25 units wide for 4 stages (use 20 for 5, 33 for 3), each tread rises 11 units; move each dot to 2.5 units right of its riser and its text box to 1 unit right of the riser, 6 units under the tread

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Most units sit at stage two; stage three needs a different model
relationship: sequence
recipe:   stepped-line-stages-two-groups
pattern:  canvas
scale:    dense
focal:    Stage 3, the first step past the divider
visual:
  - line: x1=1.5 y1=40 x2=25 y2=40 color=grey width=4
  - line: x1=25 y1=40 x2=25 y2=29 color=grey width=4
  - line: x1=25 y1=29 x2=50 y2=29 color=grey width=4
  - line: x1=50 y1=29 x2=50 y2=18 color=grey width=4
  - line: x1=50 y1=18 x2=75 y2=18 color=grey width=4
  - line: x1=75 y1=18 x2=75 y2=7 color=grey width=4
  - line: x1=75 y1=7 x2=100 y2=7 color=grey width=4
  - dots: points=2,40 color=grey r=14
  - dots: points=27.5,29 color=muted r=14
  - dots: points=52.5,18 color=accent r=14
  - dots: points=77.5,7 color=ink r=14
  - text: x=0 y=46 w=23 h=24 pad=0 size=20 | {muted:Stage 1} | One short line on this stage
  - text: x=26 y=35 w=22 h=30 pad=0 size=20 | {muted:Stage 2} | What changes at this stage
  - text: x=51 y=24 w=22 h=30 pad=0 size=20 focal | {accent:Stage 3} | Where the hard jump happens
  - text: x=76 y=13 w=23 h=30 pad=0 size=20 | {accent:Stage 4} | What the top stage adds
  - line: x1=50 y1=35 x2=50 y2=100 color=grey dash width=1.5
  - box: x=0 y=78 w=48 h=22 fill=soft stroke=none pad=8 size=18 align=left valign=middle | Group A name | What stages 1–2 share
  - box: x=52 y=78 w=48 h=22 fill=soft stroke=none pad=8 size=18 align=left valign=middle | {accent:Group B name} | What stages 3–4 share
source:   placeholder
```

![redraw](stepped-line-stages-two-groups.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-process-steps-r13-13`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

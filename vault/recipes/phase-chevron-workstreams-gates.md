# Phase header and chevrons over workstream rows, with gate triangles

**Job:** `roadmap` · **Recipe id:** `phase-chevron-workstreams-gates`

**Use when** a programme runs in phases, the first phase is broken into steps that end in decision gates, and several workstreams move in parallel through every phase.
**Signal words:** phase 1, start with, roadmap, workstreams, gate, go/no-go, pilot then scale, in parallel, sequence the programme.

## Anatomy
1. Action title naming what the programme should start with
2. Header row: the active phase as a wide filled band spanning its steps, later phases as grey chevrons
3. Step heads under the active phase, in bold accent
4. Workstream rows, each with a bold label and an icon slot at the left, split by thin rules; one short action per cell
5. Vertical accent dividers at each step and phase boundary
6. Gate triangles at the foot of the dividers that close a step, each with an italic caption under it

## Why it works
- Colour alone tells the reader which phase is now and which come later
- Rows by columns turn the roadmap into a grid of short actions, read across one workstream or down one step
- The gate triangles mark where the programme decides to go on, so the timing reads without dates

## Rules
- 2–4 phases, 2–4 steps in the active phase, 2–4 workstreams
- Cells 1–3 words, starting with a verb; captions 1–3 words in italic
- Gates only at boundaries the source names; drop the triangles if it names none
- Only the active phase in the accent; later phases grey
- To add a workstream: give rows equal height between y=22 and y=76 and move the rules, labels, icons and cells with them

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Open one trial store and prove footfall before committing to more
title-style: band+rule
relationship: sequence
recipe:   phase-chevron-workstreams-gates
pattern:  canvas
scale:    dense
focal:    Phase 1
visual:
  - box: x=11.7 y=0 w=51.1 h=13.5 fill=accent stroke=none
  - text: x=12.9 y=0 w=48 h=13.5 size=17 bold color=on-accent valign=middle pad=0 | Phase 1: | Trial
  - polygon: points=62.8,0 80.1,0 81.5,6.75 80.1,13.5 62.8,13.5 64.2,6.75 fill=grey
  - text: x=64.3 y=0 w=16 h=13.5 size=17 bold color=ink valign=middle pad=0 | Phase 2: | Grow
  - polygon: points=81.3,0 98.6,0 100,6.75 98.6,13.5 81.3,13.5 82.7,6.75 fill=grey
  - text: x=82.7 y=0 w=15.8 h=13.5 size=17 bold color=ink valign=middle pad=0 | Phase 3: | Spread
  - line: x1=29.0 y1=13.5 x2=29.0 y2=88 color=accent width=1.5
  - line: x1=45.9 y1=13.5 x2=45.9 y2=88 color=accent width=1.5
  - line: x1=62.7 y1=13.5 x2=62.7 y2=88 color=accent width=1.5
  - line: x1=81.3 y1=13.5 x2=81.3 y2=84 color=grey width=1.5
  - line: x1=12.9 y1=44 x2=98.4 y2=44 color=grey width=1
  - line: x1=12.9 y1=66 x2=98.4 y2=66 color=grey width=1
  - text: x=12.9 y=15.5 w=15 h=6 size=17 bold color=accent plain pad=0 | Survey
  - text: x=29.8 y=15.5 w=15 h=6 size=17 bold color=accent plain pad=0 | Trial
  - text: x=46.8 y=15.5 w=15 h=6 size=17 bold color=accent plain pad=0 | Commit
  - text: x=0 y=24 w=12 h=6 size=17 bold color=accent plain pad=0 | Site
  - icon: x=0.8 y=31 w=4.4 | pin
  - text: x=0 y=46 w=12 h=6 size=17 bold color=accent plain pad=0 | Stock
  - icon: x=0.8 y=53 w=4.4 | box
  - text: x=0 y=68 w=12 h=6 size=17 bold color=accent plain pad=0 | Staff
  - icon: x=0.8 y=75 w=4.4 | team
  - text: x=12.9 y=24 w=15.6 h=14 size=17 color=muted plain pad=0 | Shortlist sites
  - text: x=29.8 y=24 w=15.6 h=14 size=17 color=muted plain pad=0 | Count footfall
  - text: x=46.8 y=24 w=15.6 h=14 size=17 color=muted plain pad=0 | Sign lease
  - text: x=63.7 y=24 w=17.3 h=14 size=17 color=muted plain pad=0 | Fit-out
  - text: x=82.1 y=24 w=16.4 h=14 size=17 color=muted plain pad=0 | Replicate
  - text: x=12.9 y=46 w=15.6 h=14 size=17 color=muted plain pad=0 | List ranges
  - text: x=29.8 y=46 w=15.6 h=14 size=17 color=muted plain pad=0 | Trial suppliers
  - text: x=46.8 y=46 w=15.6 h=14 size=17 color=muted plain pad=0 | Fix orders
  - text: x=63.7 y=46 w=17.3 h=14 size=17 color=muted plain pad=0 | Fill shelves
  - text: x=82.1 y=46 w=16.4 h=14 size=17 color=muted plain pad=0 | Add lines
  - text: x=12.9 y=68 w=15.6 h=14 size=17 color=muted plain pad=0 | Draft rotas
  - text: x=29.8 y=68 w=15.6 h=14 size=17 color=muted plain pad=0 | Hire leads
  - text: x=46.8 y=68 w=15.6 h=14 size=17 color=muted plain pad=0 | Train crew
  - text: x=63.7 y=68 w=17.3 h=14 size=17 color=muted plain pad=0 | Hire floor
  - text: x=82.1 y=68 w=16.4 h=14 size=17 color=muted plain pad=0 | Promote
  - polygon: points=27.7,88 30.3,88 29.0,83.6 fill=accent
  - polygon: points=44.6,88 47.2,88 45.9,83.6 fill=accent
  - polygon: points=61.4,88 64.0,88 62.7,83.6 fill=accent
  - text: x=23 y=89 w=12 h=7 size=16 align=center color=muted plain pad=0 | {italic:Shortlisted}
  - text: x=39.9 y=89 w=12 h=7 size=16 align=center color=muted plain pad=0 | {italic:Trialled}
  - text: x=56.7 y=89 w=12 h=7 size=16 align=center color=muted plain pad=0 | {italic:Signed}
source:   placeholder
```

![redraw](phase-chevron-workstreams-gates.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-roadmap-r15-09`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

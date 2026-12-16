# Two-lane swimlane with picture cards under phase arrows

**Job:** `process-steps` · **Recipe id:** `swimlane-phases-image-cards`

**Use when** a redesigned process splits work between a tool and a team (or a centre and the field), the point is who does each step and where work passes between them, and the steps are concrete enough to picture.
**Signal words:** redesigned process, hand-off, who does what, the team now, automated steps, end to end, reviews and approves, next step.

## Anatomy
1. Action title stating what the new split of work achieves
2. Phase headers across the top, each with a long arrow under it spanning its steps; the last phase marked "(next step)" in italic
3. Two lanes, each with a filled lane block at the left (icon slot + lane name), split by a dotted rule
4. One card per step: a picture slot over a short step name; lane 1 cards in a soft fill, lane 2 in white with a grey edge, the not-yet-live steps with a dashed accent edge
5. Down arrows where a lane-1 step hands to lane 2; elbow connectors from a lane-2 card back up to the next lane-1 step
6. Two takeaways under thin rules at the foot, each split at a phase boundary, key figure in the accent

## Why it works
- Across reads the order, down reads the hand-off: one picture says what happens and who does it
- Picture cards make each step concrete without adding words
- The dashed cards and italic header separate what runs today from what comes next, without a second colour

## Rules
- 2 lanes, 4–6 step columns, 2–3 phases; lane 2 may skip a column (no card, no arrow)
- Step names 2–3 words; picture slots are filled in a later visuals step, never with logos
- Down arrows only where work really passes; elbows only where lane 2 hands back
- Takeaways are text over a thin rule, never a tinted box; figures from the source only
- To add a column: shrink the card width so 6 cards plus gaps span x=12.7–100 and move arrows, elbows and phase arrows with them

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The system now handles most order steps, freeing staff for customers
title-style: band+rule
relationship: sequence
recipe:   swimlane-phases-image-cards
pattern:  canvas
scale:    dense
focal:    Sets stock levels
visual:
  - text: x=0 y=3 w=12 h=7 size=17 bold plain pad=0 | Steps
  - text: x=12.7 y=3 w=28 h=7 size=17 bold plain pad=0 color=accent | Order
  - text: x=42.6 y=3 w=28 h=7 size=17 bold plain pad=0 color=accent | Ship
  - text: x=72.2 y=3 w=28 h=7 size=17 bold plain pad=0 color=accent | Plan ahead {italic:(next step)}
  - arrow: x1=12.7 y1=10.8 x2=41.2 y2=10.8 color=accent width=2
  - arrow: x1=42.6 y1=10.8 x2=70.7 y2=10.8 color=accent width=2
  - arrow: x1=72.2 y1=10.8 x2=99.9 y2=10.8 color=accent width=2
  - box: x=0 y=14.5 w=10.5 h=31.5 fill=accent stroke=none size=15 bold align=left valign=bottom color=on-accent | System
  - box: x=0 y=53.1 w=10.5 h=31.5 fill=muted stroke=none size=15 bold align=left valign=bottom color=on-accent | Staff
  - icon: x=3.2 y=19 w=4 | screen
  - icon: x=3.2 y=57.6 w=4 | people
  - line: x1=0 y1=49.8 x2=100 y2=49.8 color=grey dot width=1
  - box: x=12.7 y=14.5 w=12.55 h=31.5 fill=soft stroke=none round
  - image: x=13.7 y=16.1 w=10.55 h=16 plain
  - text: x=13.2 y=33.5 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Takes order
  - box: x=27.8 y=14.5 w=12.55 h=31.5 fill=soft stroke=none round
  - image: x=28.8 y=16.1 w=10.55 h=16 plain
  - text: x=28.3 y=33.5 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Checks stock
  - box: x=42.6 y=14.5 w=12.55 h=31.5 fill=soft stroke=none round
  - image: x=43.6 y=16.1 w=10.55 h=16 plain
  - text: x=43.1 y=33.5 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Books courier
  - box: x=57.6 y=14.5 w=12.55 h=31.5 fill=soft stroke=none round
  - image: x=58.6 y=16.1 w=10.55 h=16 plain
  - text: x=58.1 y=33.5 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Sends invoice
  - box: x=72.2 y=14.5 w=12.55 h=31.5 fill=soft stroke=accent dash round
  - image: x=73.2 y=16.1 w=10.55 h=16 plain
  - text: x=72.7 y=33.5 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Tracks parcel
  - box: x=87.4 y=14.5 w=12.55 h=31.5 fill=soft stroke=accent dash round
  - image: x=88.4 y=16.1 w=10.55 h=16 plain
  - text: x=87.9 y=33.5 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Predicts demand
  - box: x=12.7 y=53.1 w=12.55 h=31.5 fill=paper stroke=grey round
  - image: x=13.7 y=54.7 w=10.55 h=16 plain
  - text: x=13.2 y=72.1 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Confirms address
  - box: x=42.6 y=53.1 w=12.55 h=31.5 fill=paper stroke=grey round
  - image: x=43.6 y=54.7 w=10.55 h=16 plain
  - text: x=43.1 y=72.1 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Packs box
  - box: x=57.6 y=53.1 w=12.55 h=31.5 fill=paper stroke=grey round
  - image: x=58.6 y=54.7 w=10.55 h=16 plain
  - text: x=58.1 y=72.1 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Answers calls
  - box: x=72.2 y=53.1 w=12.55 h=31.5 fill=paper stroke=accent dash round
  - image: x=73.2 y=54.7 w=10.55 h=16 plain
  - text: x=72.7 y=72.1 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Handles returns
  - box: x=87.4 y=53.1 w=12.55 h=31.5 fill=paper stroke=accent dash round
  - image: x=88.4 y=54.7 w=10.55 h=16 plain
  - text: x=87.9 y=72.1 w=11.55 h=11 size=15 plain align=center valign=middle pad=0 | Sets stock levels
  - arrow: x1=18.98 y1=46 x2=18.98 y2=53.1 color=muted width=1.2
  - arrow: x1=48.88 y1=46 x2=48.88 y2=53.1 color=muted width=1.2
  - arrow: x1=63.88 y1=46 x2=63.88 y2=53.1 color=muted width=1.2
  - arrow: x1=78.48 y1=46 x2=78.48 y2=53.1 color=muted width=1.2
  - arrow: x1=93.68 y1=46 x2=93.68 y2=53.1 color=muted width=1.2
  - line: x1=25.25 y1=69 x2=26.52 y2=69 color=muted width=1.2
  - line: x1=26.52 y1=69 x2=26.52 y2=30 color=muted width=1.2
  - arrow: x1=26.52 y1=30 x2=27.8 y2=30 color=muted width=1.2
  - line: x1=70.15 y1=69 x2=71.18 y2=69 color=muted width=1.2
  - line: x1=71.18 y1=69 x2=71.18 y2=30 color=muted width=1.2
  - arrow: x1=71.18 y1=30 x2=72.2 y2=30 color=muted width=1.2
  - line: x1=84.75 y1=69 x2=86.08 y2=69 color=muted width=1.2
  - line: x1=86.08 y1=69 x2=86.08 y2=30 color=muted width=1.2
  - arrow: x1=86.08 y1=30 x2=87.4 y2=30 color=muted width=1.2
  - arrow: x1=40.35 y1=30 x2=42.6 y2=30 color=muted width=1.2
  - line: x1=55.15 y1=69 x2=56.4 y2=69 color=muted width=1.2
  - line: x1=56.4 y1=69 x2=56.4 y2=30 color=muted width=1.2
  - arrow: x1=56.4 y1=30 x2=57.6 y2=30 color=muted width=1.2
  - line: x1=12.7 y1=88 x2=70.2 y2=88 color=ink width=1
  - line: x1=72.2 y1=88 x2=99.95 y2=88 color=ink width=1
  - text: x=12.7 y=89.5 w=57.5 h=9 size=15 plain pad=0 | {accent:**60%**} **of order steps need no staff**
  - text: x=72.2 y=89.5 w=27.7 h=9 size=15 plain pad=0 | **Staff time moves to customers**
source:   placeholder
```

![redraw](swimlane-phases-image-cards.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-process-steps-r16-20`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

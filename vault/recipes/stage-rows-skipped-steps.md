# Stage rows with skipped steps

**Job:** `process-steps` · **Recipe id:** `stage-rows-skipped-steps`

**Use when** two to four models, routes or operating ways run through the same stages, and the point is which steps each one removes.
**Signal words:** fewer steps, skips, cuts out, leaner, shorter flow, model A vs B, hand-offs, removes a step.

## Anatomy
1. Action title naming the leanest model and what it skips
2. Chevron stage header across the top, over a blank block above the row labels, on the same column grid as the steps
3. One row per model: a filled row-label block at left, a soft band across the stages
4. In each band: icon slot and bold one-word label per step, short arrows between neighbours
5. Long arrows that jump over the columns a model skips, leaving the gap empty
6. Two small end icons per row with a one-letter tag (the two kinds of end user)
7. A bold one-line takeaway at the foot, right-aligned, carrying the one size fact behind the point

## Why it works
- Every row shares one column grid, so a missing step shows as a visible gap, not a missing word
- The long arrow reads as "goes straight to", so a row with fewer icons reads as a simpler model without a sentence

## Rules
- 2–4 rows and 4–8 step columns; one-word step labels keep the slide inside the 100-word budget
- A step sits in the same column in every row; never re-space a shorter row
- The focal row (the one the title names) gets the accent label block; other row labels stay muted
- The footer is one sentence with one figure from the source, never a boxed callout
- Add a row: rows are 27 units tall with 1.5 units between (y=9, 37.5, 66); for 4 rows use h=20 and move icons to y+6, labels to y+12. Columns sit every 10.5 units from x=24; drop a column by deleting its icon, label and arrow and lengthening the arrow over the gap

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Model C skips three of seven steps, so it is the leanest model
relationship: sequence
recipe:   stage-rows-skipped-steps
pattern:  canvas
scale:    dense
focal:    The long arrows in the Model C row, where the skipped steps were
visual:
  - box: x=0 y=0 w=19 h=7 fill=muted stroke=none
  - polygon: points=19.5,0 38.8,0 40,3.5 38.8,7 19.5,7 fill=accent stroke=none
  - text: x=20.7 y=0 w=18.1 h=7 size=16 bold color=on-accent align=center valign=middle pad=0 plain | Stage 1
  - polygon: points=40.3,0 59.8,0 61,3.5 59.8,7 40.3,7 41.5,3.5 fill=accent stroke=none
  - text: x=41.5 y=0 w=18.300000000000004 h=7 size=16 bold color=on-accent align=center valign=middle pad=0 plain | Stage 2
  - polygon: points=61.3,0 80.8,0 82,3.5 80.8,7 61.3,7 62.5,3.5 fill=accent stroke=none
  - text: x=62.5 y=0 w=18.300000000000004 h=7 size=16 bold color=on-accent align=center valign=middle pad=0 plain | Stage 3
  - polygon: points=82.3,0 98.8,0 100,3.5 98.8,7 82.3,7 83.5,3.5 fill=accent stroke=none
  - text: x=83.5 y=0 w=15.300000000000002 h=7 size=16 bold color=on-accent align=center valign=middle pad=0 plain | Stage 4
  - box: x=0 y=9 w=19 h=27 fill=muted stroke=none pad=10 size=18 color=on-accent align=center valign=middle | **Model A**
  - box: x=19.5 y=9 w=80.5 h=27 fill=soft stroke=none
  - icon: cx=24 cy=18 w=5 circle
  - text: x=19 y=25.5 w=10 h=6 pad=0 size=15 bold align=center plain | Start
  - icon: cx=34.5 cy=18 w=5 circle
  - text: x=29.5 y=25.5 w=10 h=6 pad=0 size=15 bold align=center plain | Build
  - icon: cx=45 cy=18 w=5 circle
  - text: x=40 y=25.5 w=10 h=6 pad=0 size=15 bold align=center plain | Check
  - icon: cx=55.5 cy=18 w=5 circle
  - text: x=50.5 y=25.5 w=10 h=6 pad=0 size=15 bold align=center plain | Verify
  - icon: cx=66 cy=18 w=5 circle
  - text: x=61 y=25.5 w=10 h=6 pad=0 size=15 bold align=center plain | Route
  - icon: cx=76.5 cy=18 w=5 circle
  - text: x=71.5 y=25.5 w=10 h=6 pad=0 size=15 bold align=center plain | Finish
  - icon: cx=87 cy=18 w=5 circle
  - text: x=82 y=25.5 w=10 h=6 pad=0 size=15 bold align=center plain | End
  - arrow: x1=27.2 y1=18 x2=31.3 y2=18 color=accent width=2
  - arrow: x1=37.7 y1=18 x2=41.8 y2=18 color=accent width=2
  - arrow: x1=48.2 y1=18 x2=52.3 y2=18 color=accent width=2
  - arrow: x1=58.7 y1=18 x2=62.8 y2=18 color=accent width=2
  - arrow: x1=69.2 y1=18 x2=73.3 y2=18 color=accent width=2
  - arrow: x1=79.7 y1=18 x2=83.8 y2=18 color=accent width=2
  - icon: cx=93.3 cy=15.5 w=3.6 circle
  - text: x=96 y=13.5 w=3.5 h=6 pad=0 size=15 bold plain | A
  - icon: cx=93.3 cy=28 w=3.6 circle
  - text: x=96 y=26 w=3.5 h=6 pad=0 size=15 bold plain | B
  - box: x=0 y=37.5 w=19 h=27 fill=muted stroke=none pad=10 size=18 color=on-accent align=center valign=middle | **Model B**
  - box: x=19.5 y=37.5 w=80.5 h=27 fill=soft stroke=none
  - icon: cx=24 cy=46.5 w=5 circle
  - text: x=19 y=54.0 w=10 h=6 pad=0 size=15 bold align=center plain | Start
  - icon: cx=34.5 cy=46.5 w=5 circle
  - text: x=29.5 y=54.0 w=10 h=6 pad=0 size=15 bold align=center plain | Build
  - icon: cx=66 cy=46.5 w=5 circle
  - text: x=61 y=54.0 w=10 h=6 pad=0 size=15 bold align=center plain | Route
  - icon: cx=76.5 cy=46.5 w=5 circle
  - text: x=71.5 y=54.0 w=10 h=6 pad=0 size=15 bold align=center plain | Finish
  - icon: cx=87 cy=46.5 w=5 circle
  - text: x=82 y=54.0 w=10 h=6 pad=0 size=15 bold align=center plain | End
  - arrow: x1=27.2 y1=46.5 x2=31.3 y2=46.5 color=accent width=2
  - arrow: x1=37.7 y1=46.5 x2=62.8 y2=46.5 color=accent width=2
  - arrow: x1=69.2 y1=46.5 x2=73.3 y2=46.5 color=accent width=2
  - arrow: x1=79.7 y1=46.5 x2=83.8 y2=46.5 color=accent width=2
  - icon: cx=93.3 cy=44.0 w=3.6 circle
  - text: x=96 y=42.0 w=3.5 h=6 pad=0 size=15 bold plain | A
  - icon: cx=93.3 cy=56.5 w=3.6 circle
  - text: x=96 y=54.5 w=3.5 h=6 pad=0 size=15 bold plain | B
  - box: x=0 y=66 w=19 h=27 fill=accent stroke=none pad=10 size=18 color=on-accent align=center valign=middle | **Model C**
  - box: x=19.5 y=66 w=80.5 h=27 fill=soft stroke=none
  - icon: cx=24 cy=75 w=5 circle
  - text: x=19 y=82.5 w=10 h=6 pad=0 size=15 bold align=center plain | Start
  - icon: cx=34.5 cy=75 w=5 circle
  - text: x=29.5 y=82.5 w=10 h=6 pad=0 size=15 bold align=center plain | Build
  - icon: cx=76.5 cy=75 w=5 circle
  - text: x=71.5 y=82.5 w=10 h=6 pad=0 size=15 bold align=center plain | Finish
  - icon: cx=87 cy=75 w=5 circle
  - text: x=82 y=82.5 w=10 h=6 pad=0 size=15 bold align=center plain | End
  - arrow: x1=27.2 y1=75 x2=31.3 y2=75 color=accent width=2
  - arrow: x1=37.7 y1=75 x2=73.3 y2=75 color=accent width=2
  - arrow: x1=79.7 y1=75 x2=83.8 y2=75 color=accent width=2
  - icon: cx=93.3 cy=72.5 w=3.6 circle
  - text: x=96 y=70.5 w=3.5 h=6 pad=0 size=15 bold plain | A
  - icon: cx=93.3 cy=85 w=3.6 circle
  - text: x=96 y=83 w=3.5 h=6 pad=0 size=15 bold plain | B
  - text: x=30 y=94 w=70 h=6 pad=0 size=15 bold align=right plain | Takeaway line with the one size fact behind the point
source:   placeholder
```

![redraw](stage-rows-skipped-steps.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-process-steps-r12-10`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

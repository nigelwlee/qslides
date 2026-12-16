# Two linked chains with a branch, a highlighted step and takeaways

**Job:** `process-steps` · **Recipe id:** `two-chains-branch-highlight-takeaways`

**Use when** a main chain of steps feeds a second chain through one branch point, each step carries a measure, and one step is the problem the board should see.
**Signal words:** two chains, feeds into, branch, bottleneck, weak link, shared step, one step lags.

## Anatomy
1. Action title naming the step that lags and why it matters
2. Two rows, each led by a filled row-label block naming the chain
3. Icon slots on light discs, joined by thick light arrows
4. Under each icon: the bold step name, then one measure line written the same way in every step
5. A thick elbow connector dropping from a step of the main chain to the start of the second chain
6. A dashed box around the focal step, with a short note on its bottom edge
7. A soft takeaways panel at bottom right: a bold head and two bullets

## Why it works
- The two rows and the elbow show how the chains connect without a separate diagram
- The dashed box singles out one step while every step keeps the same look, so the comparison stays fair

## Rules
- 3–5 steps per row; one or two measure lines per step, the same in every step (two lines may push past the 100-word budget)
- One dashed box only, around the step the title names, with no arrow into it; its note under 5 words
- Takeaways: two bullets of 6–8 words; measures only as the source prints them
- Add or remove a step: steps sit every 16 units from x=20.5; move its disc, icon, label and the arrows on either side; keep the elbow's vertical leg in the gap after the branch step

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Step 5 serves both chains yet has the lowest measure of any step
relationship: sequence
recipe:   two-chains-branch-highlight-takeaways
pattern:  canvas
scale:    dense
focal:    Step 5 in the dashed box
visual:
  - box: x=0 y=3 w=12 h=38 fill=accent stroke=none pad=10 size=20 bold color=on-accent align=left valign=middle | Chain A
  - box: x=0 y=55 w=12 h=38 fill=accent stroke=none pad=10 size=20 bold color=on-accent align=left valign=middle | Chain B
  - circle: cx=20.5 cy=13 w=8 fill=light stroke=none
  - icon: cx=20.5 cy=13 w=5 circle
  - text: x=12.5 y=23 w=16 h=12 pad=0 size=16 align=center plain | **Step 1** | 60 units
  - circle: cx=36 cy=13 w=8 fill=light stroke=none
  - icon: cx=36 cy=13 w=5 circle
  - text: x=28 y=23 w=16 h=12 pad=0 size=16 align=center plain | **Step 2** | 120 units
  - circle: cx=52.5 cy=13 w=8 fill=light stroke=none
  - icon: cx=52.5 cy=13 w=5 circle
  - text: x=44.5 y=23 w=16 h=12 pad=0 size=16 align=center plain | **Step 3** | 90 units
  - circle: cx=69 cy=13 w=8 fill=light stroke=none
  - icon: cx=69 cy=13 w=5 circle
  - text: x=61 y=23 w=16 h=12 pad=0 size=16 align=center plain | **Step 4** | 70 units
  - circle: cx=86.5 cy=13 w=8 fill=light stroke=none
  - icon: cx=86.5 cy=13 w=5 circle
  - text: x=78.5 y=23 w=16 h=12 pad=0 size=16 align=center plain | **Step 5** | 15 units
  - arrow: x1=25.5 y1=13 x2=31 y2=13 color=light width=8
  - arrow: x1=41 y1=13 x2=47.5 y2=13 color=light width=8
  - arrow: x1=57.5 y1=13 x2=64 y2=13 color=light width=8
  - circle: cx=20.5 cy=65 w=8 fill=light stroke=none
  - icon: cx=20.5 cy=65 w=5 circle
  - text: x=12.5 y=75 w=16 h=12 pad=0 size=16 align=center plain | **Step 6** | 50 units
  - circle: cx=36 cy=65 w=8 fill=light stroke=none
  - icon: cx=36 cy=65 w=5 circle
  - text: x=28 y=75 w=16 h=12 pad=0 size=16 align=center plain | **Step 7** | 40 units
  - circle: cx=52.5 cy=65 w=8 fill=light stroke=none
  - icon: cx=52.5 cy=65 w=5 circle
  - text: x=44.5 y=75 w=16 h=12 pad=0 size=16 align=center plain | **Step 8** | 45 units
  - arrow: x1=25.5 y1=65 x2=31 y2=65 color=light width=8
  - arrow: x1=41 y1=65 x2=47.5 y2=65 color=light width=8
  - line: x1=60.8 y1=13 x2=60.8 y2=48 color=light width=8
  - line: x1=60.8 y1=48 x2=20.5 y2=48 color=light width=8
  - arrow: x1=20.5 y1=47.5 x2=20.5 y2=55.5 color=light width=8
  - box: x=77.5 y=0 w=18 h=50 fill=none stroke=accent width=1.5 dash
  - text: x=77.5 y=44 w=18 h=5.5 pad=0 size=15 color=accent align=center plain | Note on this step
  - box: x=64 y=55 w=36 h=38 fill=soft stroke=none
  - text: x=66 y=59 w=32 h=8 pad=0 size=20 bold plain | Takeaways
  - text: x=66 y=68 w=32.5 h=25 pad=0 size=17 bullet=accent plain | • First takeaway in six to eight words | • Second takeaway, tied to the boxed step
source:   placeholder
```

![redraw](two-chains-branch-highlight-takeaways.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-process-steps-r15-18`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

# Gantt with a three-tier time header and a "we are here" line

**Job:** `roadmap` · **Recipe id:** `gantt-three-tier-here-marker`

**Use when** a multi-month workplan has 8–12 tasks in 2–4 phases and the board needs to see how much has to happen soon, relative to today.
**Signal words:** workplan, next steps, we are here, by quarter, by month, preparation, planning, execution, ongoing.

## Anatomy
1. Action title saying what the timing means (what must start now, or which phase sets the pace)
2. Subtitle naming the workplan, set bold at top left
3. Three-tier time header: year over quarter over month, ruled in ink, month cells in grey
4. Row labels at left, grouped under phase headers, tasks indented beneath; a ruled line between groups
5. One accent bar per task on the month grid; bars that run past the horizon end in an arrowhead
6. An italic sub-note under a phase header when the phase has a staging rule
7. A dashed "we are here" line in a second colour, with an upward pointer and label under the grid

## Why it works
- The three-tier header lets the eye read both the calendar and the month detail without a legend
- The "we are here" line turns a plan into a status: everything right of it is still to do
- Arrowheads say "continues" without stretching the axis

## Rules
- 8–12 task rows, 2–4 phase groups; more rows belong in the appendix or a second slide
- Bars only at the resolution the source gives (month, quarter); never invent dates
- One bar colour; the "we are here" line is the only other colour
- Month labels as numbers or short names; keep task labels to 1–4 words so the slide stays inside the word budget
- To change the horizon: grid runs x=30 to 100; month width = 70 / number of months; year lines span all tiers, quarter lines start at the quarter tier, month lines at the month tier

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Most preparation must finish next quarter for delivery to start on time
relationship: sequence
recipe:   gantt-three-tier-here-marker
pattern:  canvas
scale:    0.72
title-size: small
visual:
  - box: x=0 y=28.80 w=100 h=4.6 fill=light stroke=none
  - box: x=0 y=38.00 w=100 h=4.6 fill=light stroke=none
  - box: x=0 y=53.20 w=100 h=4.6 fill=light stroke=none
  - box: x=0 y=62.40 w=100 h=4.6 fill=light stroke=none
  - box: x=0 y=86.00 w=100 h=4.6 fill=light stroke=none
  - text: x=0 y=0 w=60 h=5 role=body bold | Programme workplan
  - box: x=30 y=8 w=70 h=15 fill=light stroke=none
  - line: x1=30 y1=8 x2=100 y2=8 color=ink width=1
  - line: x1=30 y1=13 x2=100 y2=13 color=ink width=1
  - line: x1=30 y1=18 x2=100 y2=18 color=ink width=1
  - line: x1=30 y1=23 x2=100 y2=23 color=ink width=1
  - text: x=30 y=8.6 w=23.33 align=center role=small bold | Year 1
  - text: x=53.33 y=8.6 w=46.67 align=center role=small bold | Year 2
  - text: x=30 y=13.6 w=11.67 align=center role=small bold | Q3
  - text: x=41.67 y=13.6 w=11.67 align=center role=small bold | Q4
  - text: x=53.33 y=13.6 w=11.67 align=center role=small bold | Q1
  - text: x=65 y=13.6 w=11.67 align=center role=small bold | Q2
  - text: x=76.67 y=13.6 w=11.67 align=center role=small bold | Q3
  - text: x=88.33 y=13.6 w=11.67 align=center role=small bold | Q4
  - text: x=30 y=18.6 w=3.89 align=center size=10 plain | 7
  - text: x=33.89 y=18.6 w=3.89 align=center size=10 plain | 8
  - text: x=37.78 y=18.6 w=3.89 align=center size=10 plain | 9
  - text: x=41.67 y=18.6 w=3.89 align=center size=10 plain | 10
  - text: x=45.56 y=18.6 w=3.89 align=center size=10 plain | 11
  - text: x=49.44 y=18.6 w=3.89 align=center size=10 plain | 12
  - text: x=53.33 y=18.6 w=3.89 align=center size=10 plain | 1
  - text: x=57.22 y=18.6 w=3.89 align=center size=10 plain | 2
  - text: x=61.11 y=18.6 w=3.89 align=center size=10 plain | 3
  - text: x=65 y=18.6 w=3.89 align=center size=10 plain | 4
  - text: x=68.89 y=18.6 w=3.89 align=center size=10 plain | 5
  - text: x=72.78 y=18.6 w=3.89 align=center size=10 plain | 6
  - text: x=76.67 y=18.6 w=3.89 align=center size=10 plain | 7
  - text: x=80.56 y=18.6 w=3.89 align=center size=10 plain | 8
  - text: x=84.44 y=18.6 w=3.89 align=center size=10 plain | 9
  - text: x=88.33 y=18.6 w=3.89 align=center size=10 plain | 10
  - text: x=92.22 y=18.6 w=3.89 align=center size=10 plain | 11
  - text: x=96.11 y=18.6 w=3.89 align=center size=10 plain | 12
  - line: x1=30 y1=8 x2=30 y2=92 color=ink width=1
  - line: x1=33.89 y1=18 x2=33.89 y2=92 color=grey width=1
  - line: x1=37.78 y1=18 x2=37.78 y2=92 color=grey width=1
  - line: x1=41.67 y1=13 x2=41.67 y2=92 color=ink width=1
  - line: x1=45.56 y1=18 x2=45.56 y2=92 color=grey width=1
  - line: x1=49.44 y1=18 x2=49.44 y2=92 color=grey width=1
  - line: x1=53.33 y1=8 x2=53.33 y2=92 color=ink width=1
  - line: x1=57.22 y1=18 x2=57.22 y2=92 color=grey width=1
  - line: x1=61.11 y1=18 x2=61.11 y2=92 color=grey width=1
  - line: x1=65 y1=13 x2=65 y2=92 color=ink width=1
  - line: x1=68.89 y1=18 x2=68.89 y2=92 color=grey width=1
  - line: x1=72.78 y1=18 x2=72.78 y2=92 color=grey width=1
  - line: x1=76.67 y1=13 x2=76.67 y2=92 color=ink width=1
  - line: x1=80.56 y1=18 x2=80.56 y2=92 color=grey width=1
  - line: x1=84.44 y1=18 x2=84.44 y2=92 color=grey width=1
  - line: x1=88.33 y1=13 x2=88.33 y2=92 color=ink width=1
  - line: x1=92.22 y1=18 x2=92.22 y2=92 color=grey width=1
  - line: x1=96.11 y1=18 x2=96.11 y2=92 color=grey width=1
  - line: x1=100 y1=8 x2=100 y2=92 color=ink width=1
  - text: x=0 y=18.6 w=29 role=small bold | Workstream
  - text: x=0 y=24.5 w=29 size=12.5 bold | Phase 1: Prepare
  - text: x=2 y=29.1 w=27 size=12.5 plain | Owners
  - box: x=30 y=30.00 w=7.78 h=2.6 fill=accent
  - text: x=2 y=33.7 w=27 size=12.5 plain | Charter
  - box: x=37.78 y=34.60 w=7.78 h=2.6 fill=accent
  - text: x=2 y=38.3 w=27 size=12.5 plain | Budget
  - box: x=37.78 y=39.20 w=15.56 h=2.6 fill=accent
  - text: x=2 y=42.9 w=27 size=12.5 plain | Approval
  - box: x=45.56 y=43.80 w=15.56 h=2.6 fill=accent
  - line: x1=0 y1=48.1 x2=100 y2=48.1 color=ink width=1
  - text: x=0 y=48.9 w=29 size=12.5 bold | Phase 2: Plan
  - text: x=2 y=53.5 w=27 size=12.5 plain | Design
  - box: x=53.33 y=54.40 w=15.56 h=2.6 fill=accent
  - text: x=2 y=58.1 w=27 size=12.5 plain | Align
  - box: x=68.89 y=59.00 w=15.56 h=2.6 fill=accent
  - text: x=2 y=62.7 w=27 size=12.5 plain | Sign-off
  - box: x=80.56 y=63.60 w=15.56 h=2.6 fill=accent
  - line: x1=0 y1=67.9 x2=100 y2=67.9 color=ink width=1
  - text: x=0 y=68.7 w=29 size=12.5 bold | Phase 3: Deliver
  - text: x=0 y=73.3 w=29 h=8 size=12 plain | {italic:Two waves, each after a funding gate}
  - text: x=2 y=81.7 w=27 size=12.5 plain | Wave 1
  - arrow: x1=68.89 y1=84.20 x2=100 y2=84.20 color=accent width=9 head=16
  - text: x=2 y=86.3 w=27 size=12.5 plain | Wave 2
  - arrow: x1=84.44 y1=88.80 x2=100 y2=88.80 color=accent width=9 head=16
  - line: x1=0 y1=92 x2=100 y2=92 color=ink width=1
  - line: x1=35.83 y1=23 x2=35.83 y2=91.5 color=good dash width=2
  - arrow: x1=35.83 y1=96.8 x2=35.83 y2=92.3 color=good width=2 head=9
  - text: x=36.6 y=92.4 w=14 h=5 size=12 plain | We are here
source:   placeholder
```

![redraw](gantt-three-tier-here-marker.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-roadmap-r9-23`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

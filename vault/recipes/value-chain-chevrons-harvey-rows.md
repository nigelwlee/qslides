# Value-chain chevrons with aligned measure rows and Harvey balls

**Job:** `process-steps` · **Recipe id:** `value-chain-chevrons-harvey-rows`

**Use when** a chain of 5–8 activities is sized on two measures (a range, and a rated band), and the board needs both read across the same chain.
**Signal words:** chain of activities, across the activities, where it sits, rated by step, two measures, by activity.

## Anatomy
1. Action title giving the total and where most of it sits
2. Phase brackets above the chain (`bracket: side=above`), the phase name over each span
3. A chevron chain, one filled chevron per activity, with row labels down the left edge
4. Aligned rows under each chevron, split by thin rules: what it covers (2–4 words), a bold range per activity, a Harvey ball per activity
5. A bold total at the end of the Harvey-ball row
6. A legend with a small marker for each Harvey-ball band, bottom right

## Why it works
- One column per activity carries every measure, so the eye reads down a column or across a row
- Harvey balls show the size of a rated band at a glance where exact numbers would overclaim

## Rules
- 5–8 activities; 2–4 words of coverage per activity keep the slide inside the 100-word budget
- Ranges and bands only as the source prints them; the legend bands must cover every ball shown
- Accent on the chevrons and the balls; only the focal activity's range in the accent, the others in ink
- Harvey balls are a light circle plus a wedge polygon (quarter, half, three-quarter) or a filled circle; regenerate the points when the size moves: x radius = R/9.1, y radius = R/3.78 on a dense canvas with a two-line title
- Add or remove an activity: chevrons sit every 14.6 units from x=12.5, each 14 wide (for 8 use 11 apart, 10.5 wide); move its text, range and ball with it, and stretch the phase bracket (x1, x2) over the new span

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Measure 2 could rise about 15% across all six activities, led by activity E
relationship: sequence
recipe:   value-chain-chevrons-harvey-rows
pattern:  canvas
scale:    dense
focal:    Activity E, the largest on both measures
visual:
  - bracket: x1=12.80 y1=6 x2=26.50 y2=6 side=above color=muted width=1.2 size=16 bold | Phase 1
  - bracket: x1=27.40 y1=6 x2=55.70 y2=6 side=above color=muted width=1.2 size=16 bold | Phase 2
  - bracket: x1=56.60 y1=6 x2=84.90 y2=6 side=above color=muted width=1.2 size=16 bold | Phase 3
  - bracket: x1=85.80 y1=6 x2=99.50 y2=6 side=above color=muted width=1.2 size=16 bold | Phase 4
  - line: x1=0 y1=24 x2=100 y2=24 color=grey width=1
  - line: x1=0 y1=42 x2=100 y2=42 color=grey width=1
  - line: x1=0 y1=55 x2=100 y2=55 color=grey width=1
  - line: x1=0 y1=88 x2=100 y2=88 color=grey width=1
  - text: x=0 y=9 w=11.5 h=13 pad=0 size=15 bold valign=middle plain | Activity
  - text: x=0 y=26 w=11.5 h=15 pad=0 size=15 bold valign=middle plain | What it covers
  - text: x=0 y=43.5 w=11.5 h=10 pad=0 size=15 bold valign=middle plain | Measure 1
  - text: x=0 y=57 w=11.5 h=29 pad=0 size=15 bold valign=middle plain | Measure 2
  - polygon: points=12.50,9 24.90,9 26.50,15.5 24.90,22 12.50,22 14.10,15.5 fill=accent stroke=none
  - text: x=14.50 y=9 w=10.40 h=13 pad=0 size=16 bold color=on-accent valign=middle plain | Activity A
  - text: x=13.00 y=26 w=13.00 h=15 pad=0 size=15 plain | Example tasks
  - text: x=13.00 y=43.5 w=13.00 h=10 pad=0 size=20 bold color=ink valign=middle plain | 8–12%
  - circle: cx=16.50 cy=71.50 w=5.05 fill=light stroke=none
  - polygon: points=16.50,71.50 16.50,65.42 16.94,65.51 17.36,65.78 17.76,66.23 18.12,66.84 18.44,67.59 18.69,68.46 18.88,69.42 18.99,70.44 19.03,71.50 18.99,72.56 18.88,73.58 18.69,74.54 18.44,75.41 18.12,76.16 17.76,76.77 17.36,77.22 16.94,77.49 16.50,77.58 fill=accent stroke=none
  - polygon: points=27.10,9 39.50,9 41.10,15.5 39.50,22 27.10,22 28.70,15.5 fill=accent stroke=none
  - text: x=29.10 y=9 w=10.40 h=13 pad=0 size=16 bold color=on-accent valign=middle plain | Activity B
  - text: x=27.60 y=26 w=13.00 h=15 pad=0 size=15 plain | Example tasks
  - text: x=27.60 y=43.5 w=13.00 h=10 pad=0 size=20 bold color=ink valign=middle plain | 14–18%
  - circle: cx=31.10 cy=71.50 w=5.05 fill=light stroke=none
  - polygon: points=31.10,71.50 31.10,65.42 31.54,65.51 31.96,65.78 32.36,66.23 32.72,66.84 33.04,67.59 33.29,68.46 33.48,69.42 33.59,70.44 33.63,71.50 fill=accent stroke=none
  - polygon: points=41.70,9 54.10,9 55.70,15.5 54.10,22 41.70,22 43.30,15.5 fill=accent stroke=none
  - text: x=43.70 y=9 w=10.40 h=13 pad=0 size=16 bold color=on-accent valign=middle plain | Activity C
  - text: x=42.20 y=26 w=13.00 h=15 pad=0 size=15 plain | Example tasks
  - text: x=42.20 y=43.5 w=13.00 h=10 pad=0 size=20 bold color=ink valign=middle plain | 10–14%
  - circle: cx=45.70 cy=71.50 w=5.05 fill=light stroke=none
  - polygon: points=45.70,71.50 45.70,65.42 46.14,65.51 46.56,65.78 46.96,66.23 47.32,66.84 47.64,67.59 47.89,68.46 48.08,69.42 48.19,70.44 48.23,71.50 fill=accent stroke=none
  - polygon: points=56.30,9 68.70,9 70.30,15.5 68.70,22 56.30,22 57.90,15.5 fill=accent stroke=none
  - text: x=58.30 y=9 w=10.40 h=13 pad=0 size=16 bold color=on-accent valign=middle plain | Activity D
  - text: x=56.80 y=26 w=13.00 h=15 pad=0 size=15 plain | Example tasks
  - text: x=56.80 y=43.5 w=13.00 h=10 pad=0 size=20 bold color=ink valign=middle plain | 4–6%
  - circle: cx=60.30 cy=71.50 w=5.05 fill=light stroke=none
  - polygon: points=60.30,71.50 60.30,65.42 60.74,65.51 61.16,65.78 61.56,66.23 61.92,66.84 62.24,67.59 62.49,68.46 62.68,69.42 62.79,70.44 62.83,71.50 62.79,72.56 62.68,73.58 62.49,74.54 62.24,75.41 61.92,76.16 61.56,76.77 61.16,77.22 60.74,77.49 60.30,77.58 fill=accent stroke=none
  - polygon: points=70.90,9 83.30,9 84.90,15.5 83.30,22 70.90,22 72.50,15.5 fill=accent stroke=none
  - text: x=72.90 y=9 w=10.40 h=13 pad=0 size=16 bold color=on-accent valign=middle plain | Activity E
  - text: x=71.40 y=26 w=13.00 h=15 pad=0 size=15 plain | Example tasks
  - text: x=71.40 y=43.5 w=13.00 h=10 pad=0 size=20 bold color=accent valign=middle plain | 36–40%
  - circle: cx=74.90 cy=71.50 w=5.05 fill=light stroke=none
  - polygon: points=74.90,71.50 74.90,65.42 75.34,65.51 75.76,65.78 76.16,66.23 76.52,66.84 76.84,67.59 77.09,68.46 77.28,69.42 77.39,70.44 77.43,71.50 77.39,72.56 77.28,73.58 77.09,74.54 76.84,75.41 76.52,76.16 76.16,76.77 75.76,77.22 75.34,77.49 74.90,77.58 74.46,77.49 74.04,77.22 73.64,76.77 73.28,76.16 72.96,75.41 72.71,74.54 72.52,73.58 72.41,72.56 72.37,71.50 fill=accent stroke=none
  - polygon: points=85.50,9 97.90,9 99.50,15.5 97.90,22 85.50,22 87.10,15.5 fill=accent stroke=none
  - text: x=87.50 y=9 w=10.40 h=13 pad=0 size=16 bold color=on-accent valign=middle plain | Activity F
  - text: x=86.00 y=26 w=13.00 h=15 pad=0 size=15 plain | Example tasks
  - text: x=86.00 y=43.5 w=13.00 h=10 pad=0 size=20 bold color=ink valign=middle plain | 12–16%
  - circle: cx=89.50 cy=71.50 w=5.05 fill=light stroke=none
  - polygon: points=89.50,71.50 89.50,65.42 89.94,65.51 90.36,65.78 90.76,66.23 91.12,66.84 91.44,67.59 91.69,68.46 91.88,69.42 91.99,70.44 92.03,71.50 fill=accent stroke=none
  - text: x=92.8 y=63 w=7.2 h=17 pad=0 size=17 bold color=accent valign=middle plain | Total | ~15%
  - circle: cx=58.00 cy=94.50 w=1.76 fill=light stroke=none
  - polygon: points=58.00,94.50 58.00,92.38 58.15,92.42 58.30,92.51 58.44,92.67 58.57,92.88 58.67,93.14 58.76,93.44 58.83,93.78 58.87,94.13 58.88,94.50 fill=accent stroke=none
  - text: x=59.40 y=91 w=8 h=7 pad=0 size=14 valign=middle plain | <15%
  - circle: cx=68.50 cy=94.50 w=1.76 fill=light stroke=none
  - polygon: points=68.50,94.50 68.50,92.38 68.65,92.42 68.80,92.51 68.94,92.67 69.07,92.88 69.17,93.14 69.26,93.44 69.33,93.78 69.37,94.13 69.38,94.50 69.37,94.87 69.33,95.22 69.26,95.56 69.17,95.86 69.07,96.12 68.94,96.33 68.80,96.49 68.65,96.58 68.50,96.62 fill=accent stroke=none
  - text: x=69.90 y=91 w=8 h=7 pad=0 size=14 valign=middle plain | 15–30%
  - circle: cx=79.00 cy=94.50 w=1.76 fill=light stroke=none
  - polygon: points=79.00,94.50 79.00,92.38 79.15,92.42 79.30,92.51 79.44,92.67 79.57,92.88 79.67,93.14 79.76,93.44 79.83,93.78 79.87,94.13 79.88,94.50 79.87,94.87 79.83,95.22 79.76,95.56 79.67,95.86 79.57,96.12 79.44,96.33 79.30,96.49 79.15,96.58 79.00,96.62 78.85,96.58 78.70,96.49 78.56,96.33 78.43,96.12 78.33,95.86 78.24,95.56 78.17,95.22 78.13,94.87 78.12,94.50 fill=accent stroke=none
  - text: x=80.40 y=91 w=8 h=7 pad=0 size=14 valign=middle plain | 30–45%
  - circle: cx=89.50 cy=94.50 w=1.76 fill=light stroke=none
  - circle: cx=89.50 cy=94.50 w=1.76 fill=accent stroke=none
  - text: x=90.90 y=91 w=8 h=7 pad=0 size=14 valign=middle plain | >45%
source:   placeholder
```

![redraw](value-chain-chevrons-harvey-rows.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-process-steps-r13-19`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

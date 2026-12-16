# Big number with an arrow to the bars that make it up

**Job:** `single-number` · **Recipe id:** `big-number-arrow-to-grouped-bars`

**Use when** the headline figure is the sum of a few answers in a survey or split, and the reader should see which bars add up to it and what the rest of the answers were.
**Signal words:** of respondents, believe, by, within, expect, vs last survey, in total.

## Anatomy
1. Action title stating the figure and what it means
2. Left panel between two short vertical rules: the big figure in the accent colour, then a sentence with the bold claim and the prior comparison
3. Arrow from the left panel into the chart
4. Chart header: the question asked, its key phrase in the accent colour, then the unit
5. Column chart with a value on top of each bar, category labels under a baseline, no axis or gridlines
6. Dashed box around the bars that sum to the big figure, with a bracket on top showing the sum

## Why it works
- The figure is read first, then the arrow and dashed box show exactly where it comes from
- The remaining bars stay visible, so the reader sees what the figure leaves out
- The accent phrase in the question ties the chart to the claim without a legend

## Rules
- The bars inside the dashed box must add up to the big figure
- 3-6 bars; the grouped bars in the accent colour, the rest grey; a bracket on the dashed box shows the sum
- The left-panel sentence is under 30 words and carries one comparison (prior period or benchmark)
- To change a value: bar h = value x 1.2, y = 85.2 - h; value label y = bar y - 5. Widen the dashed box to cover each bar in the group

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: 58% expect to finish within three years, up from 41% last survey
relationship: one number
recipe:   big-number-arrow-to-grouped-bars
pattern:  canvas
focal:    58%
visual:
  - text: x=29 y=0 w=69 h=10 pad=0 size=13 plain color=muted | When do you expect {accent:**your team to complete the full change**} to the new process?
  - text: x=29 y=11 w=30 h=4 pad=0 size=10 plain color=muted | % of answers
  - line: x1=25.9 y1=5 x2=25.9 y2=37 color=ink width=1
  - line: x1=25.9 y1=66 x2=25.9 y2=97.6 color=ink width=1
  - text: x=0 y=18.4 w=25 h=18.6 pad=0 size=46 plain color=accent | 58%
  - text: x=0 y=43.3 w=21.5 h=40 pad=0 size=13 plain | of respondents **expect to complete the change within three years, vs 41% in the previous survey**
  - arrow: x1=23.7 y1=51.2 x2=27.7 y2=51.2 color=ink width=2
  - box: x=31.6 y=27 w=32.1 h=73 stroke=grey dash fill=none
  - bracket: x1=31.6 y1=26 x2=63.7 y2=26 side=above color=muted | 22% + 36% = 58%
  - box: x=34.7 y=58.8 w=10.3 h=26.4 fill=accent
  - text: x=33 y=53.8 w=13.7 h=4.2 pad=0 size=10 plain color=muted align=center | 22%
  - text: x=32.2 y=86.8 w=15.4 h=10 pad=0 size=11 plain color=muted align=center | Within 1 year
  - box: x=51.4 y=42 w=10.3 h=43.2 fill=accent
  - text: x=49.7 y=37 w=13.7 h=4.2 pad=0 size=10 plain color=muted align=center | 36%
  - text: x=48.9 y=86.8 w=15.4 h=10 pad=0 size=11 plain color=muted align=center | Within 3 years
  - box: x=68 y=49.2 w=10.3 h=36 fill=grey
  - text: x=66.3 y=44.2 w=13.7 h=4.2 pad=0 size=10 plain color=muted align=center | 30%
  - text: x=65.5 y=86.8 w=15.4 h=10 pad=0 size=11 plain color=muted align=center | Later than 3 years
  - box: x=84.6 y=70.8 w=10.3 h=14.4 fill=grey
  - text: x=83 y=65.8 w=13.7 h=4.2 pad=0 size=10 plain color=muted align=center | 12%
  - text: x=82.1 y=86.8 w=15.4 h=10 pad=0 size=11 plain color=muted align=center | Don't know
  - line: x1=31.6 y1=85.2 x2=98.1 y2=85.2 color=grey width=1
source:   placeholder
```

![redraw](big-number-arrow-to-grouped-bars.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-single-number-r5-11`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

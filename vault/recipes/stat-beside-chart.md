# Headline stat beside the chart it comes from

**Job:** `single-number` · **Recipe id:** `stat-beside-chart`

**Use when** one figure carries the message but the board should also see the full spread it is taken from (a survey answer split, a score distribution), so the figure is not read out of context.
**Signal words:** of respondents, % of answers, by when, expect, distribution, average score, only X% say.

## Anatomy
1. Action title stating the figure and its comparison
2. Left panel: the figure, large, with a one-line caption that names its comparison
3. A chevron on the divider pointing from the figure to the chart
4. Right panel: the full answer split, with the columns that add up to the figure shaded and labelled

## Why it works
- The figure is read in a second; the chart beside it shows where it comes from
- The shaded span shows which answers were summed, so the figure can be checked by eye

## Rules
- The figure must be the sum of the shaded columns (45 = 15 + 30 here); if it is not, it is a different figure and needs its own source line
- One figure only on the left; a second figure goes in its caption as the comparison
- Chart-first variant (chart left, one or two stats right): put the `chart` panel first with `width=55%`, then one `panel` + `stat` per figure (at most two)
- Keep the answer order as the source prints it (time, scale), never re-sort it by size

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Fewer than half now expect to finish by Year 3, down from 60% last survey
relationship: one number
recipe:   stat-beside-chart
pattern:  panels
focal:    45%
visual:
  - panel: 1 | The headline | share of respondents | width=32%
  - stat: 45% | expect to finish by Year 3, against 60% in the last survey | focal
  - panel: 2 | When do you expect to finish? | % of respondents | arrow
  - chart: type=column; unit=%; Year 1=15; Year 3=30; Later=40; Not sure=15; span=Year 1>Year 3:By Year 3
source:   placeholder
```

![redraw](stat-beside-chart.png)

**Provenance:** owner-kept vault slides hunt-single-number-r5-11, hunt-single-number-r7-01; layout studied from them, spec and values are ours (placeholders).

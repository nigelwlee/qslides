# Score distribution with an average badge, beside two big stats

**Job:** `single-number` · **Recipe id:** `distribution-average-badge-stats`

**Use when** one rating or score carries the message, its full spread proves it, and two headline percentages from the same survey back it up.
**Signal words:** satisfaction, rating, score out of 10, average, of respondents, reported, survey.

## Anatomy
1. Action title stating the verdict the score supports
2. Left panel header: what was rated and on what scale, then the unit and sample size (N) above a rule
3. Column chart of the distribution, a value on each bar, the scale points as the axis, no gridlines
4. Average badge in the empty corner of the chart: the figure in a filled block, its label in an outlined block below
5. Vertical rule splitting the chart from the stat panel
6. Stat panel: two big percentages in the accent colour, each with a one-line description
7. Footnote with the exact question asked

## Why it works
- The badge gives the one number, the bars show it is not a fluke of the average
- The two stats say why the score is what it is, in the reader's own terms
- The rule keeps evidence (left) and headlines (right) apart, so neither crowds the other

## Rules
- Shares in the distribution add to about 100%; the badge average must match them
- Put the badge where the bars are short, so it never covers a bar or value
- Two stats at most on the right, each description under 15 words, same survey as the chart
- Quote the question in the footnote, not in the header
- Accent only on the badge (the focal number); bars grey, big stats in ink, so the accent stays under the 8% budget

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Users rate the current process low, at 3.6 out of 10
relationship: one number
recipe:   distribution-average-badge-stats
pattern:  canvas
focal:    3.6
title-weight: light
visual:
  - text: x=0 y=0.4 w=50 plain size=20 | Overall rating of the process (1 to 10){sup:1}
  - text: x=0 y=7.8 w=50 plain size=13 | % of respondents, N = 200
  - line: x1=0 y1=13.8 x2=46.7 y2=13.8 color=ink width=1
  - line: x1=50 y1=3.9 x2=50 y2=99.8 color=ink width=1
  - chart: x=0 y=15 w=46.7 h=85 | type=column; unit=%; x=1,2,3,4,5,6,7,8,9,10; Share=30,15,12,10,8,8,7,5,3,2
  - box: x=33.3 y=17.7 w=12 h=14 fill=accent align=center valign=middle plain size=30 color=on-accent | 3.6
  - box: x=33.3 y=31.7 w=12 h=15 stroke=accent fill=paper align=center valign=middle plain size=16 color=accent | Average rating
  - text: x=53.4 y=8.7 w=40 plain size=60 color=ink | 75%
  - text: x=53.6 y=33 w=44 plain size=16 | of respondents had to resubmit three or more times before approval
  - text: x=53.4 y=60.6 w=40 plain size=60 color=ink | 70%
  - text: x=53.6 y=84.5 w=44 plain size=16 | of respondents waited longer than one year for a final decision
source:   placeholder
footnote: 1. Q: Overall, how satisfied or dissatisfied are you with the process? (placeholder question)
footnote-style: plain
scale: dense
```

![redraw](distribution-average-badge-stats.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-single-number-r7-01`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

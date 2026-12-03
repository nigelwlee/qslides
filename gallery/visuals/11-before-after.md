# Before → after: two states and the change

**Use when** the message is a change between two points. **Relationship:** change (two points).
**Rule:** the old state in grey, the new state in the accent, the change written on the arrow. Two values don't need a chart.

## Before
```
### Slide 1
title: Monthly totals: units, value and weighted ASP
body:
  - Table of 9 months × 4 columns: month, units, Money EUR m, weighted ASP EUR
  - Weighted ASP: Jan 26,407; Feb 27,487; Mar 26,934; Apr 27,240; May 27,499; Jun 27,743; Jul 27,655; Aug 27,821; Sep 27,670
  - MoM measures the change from the preceding month
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.7
```

## After
```
### Slide 1
title: Average value per vehicle rose 4.8% from January to September 2026
relationship: change over time
pattern: before-after
focal: Sep value
visual:
  - before: January 2026 | €26,407 | sales-weighted value per vehicle
  - after: September 2026 | €27,670 | a nine-month series; not year on year
  - change: +4.8%
numbers: +4.8% = 27,670 ÷ 26,407 − 1 (derived)
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.7 (CC BY 4.0)
```

**Build it anywhere.** Two text boxes and an arrow shape; the right number in the accent colour. Prompt: *"Two big numbers, left grey '€26,407 January', right blue '€27,670 September', an arrow between them labelled '+4.8%'."*

**Why it works:** the change is the message, so the slide shows only the two ends. The months between go to the appendix. The caveat stays on the slide.

# Annotated columns: the insight sits on the chart

**Use when** a few periods or items are compared and one difference is the point. **Relationship:** change over time, or comparison.
**Rule:** columns from zero, the subject in the accent, and the difference drawn as an arrow with its value (`diff=`) or a value line (`line=`), not described in a bullet. The renderer recomputes every annotation and refuses one that doesn't match the data.

## Before
```
### Slide 1
title: Monthly value
body:
  - January: €3,704.1m
  - February: €3,481.6m
  - March: €3,795.8m
  - Value fluctuates month to month
  - Strongest month was July
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.7
```

## After
```
### Slide 1
title: July was the peak month at €3.90bn, 12% above April's low
relationship: comparison
pattern: chart
focal: Jul
visual:
  - label: Estimated retail value per month, € bn, Jan–Sep 2026
chart_data: type=column; unit=; highlight=Jul; diff=Apr>Jul:+12%; Jan=3.70; Feb=3.48; Mar=3.80; Apr=3.48; May=3.76; Jun=3.80; Jul=3.90; Aug=3.84; Sep=3.83
numbers: +12% = 3,896.6 ÷ 3,476.7 − 1 = 12.1% (derived; April €3,476.7m is just below February €3,481.6m); values rounded from € m
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.7 (CC BY 4.0)
```

**Build it anywhere.** Any column chart with data labels; add the difference as an elbow connector plus a rounded label (think-cell: a difference arrow). Prompt: *"Columns Jan–Sep in € bn, July in blue, others grey; an arrow from April's bar to July's labelled '+12%'."*

**Why it works:** the arrow states the comparison the title makes, right where the eye already is.

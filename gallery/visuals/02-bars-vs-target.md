# Bars vs target: a reference line does the arguing

**Use when** items are compared with a standard, target or benchmark. **Relationship:** vs target.
**Rule:** sort the bars, colour only the one the title names, and draw the target as a labelled dashed line. Short points sit beside the chart, one per bar.

## Before
```
### Slide 1
title: Average time to complete the ADA process by service
body:
  - Army: 33 months on average
  - Air Force: 31 months on average
  - Navy: 17 months, but only for the formal investigation and OSD review phases
  - The FMR timeframe is 15 months and 25 days
  - Lengthy timeframes are a concern
source: GAO-08-941R, p.17, July 2008
```

## After
```
### Slide 1
title: Army and Air Force averaged twice the 15.8-month standard in FY2006–07
relationship: vs target
pattern: chart
focal: Army
visual:
  - label: Average months to complete the ADA process, FY2006–07
chart_data: type=bar; highlight=Army; line=Standard:15.8; Army=33; Air Force=31; Navy=17
side:
  - point: Army 33 months | 2.1× the standard | focal
  - point: Air Force 31 months | 2.0× the standard
  - point: Navy 17 months | two phases only; not comparable
source: GAO-08-941R, p.17, July 2008 (15 months 25 days = 15.8, at 30 days a month)
```

**Build it anywhere.** PowerPoint: a clustered bar chart, sorted; recolour one bar; add a dashed line shape at 15.8 (or a scatter series), with the label at its top. think-cell or Excel: use a value line. Canva: the bar chart element plus a line. Prompt: *"Horizontal bars Army 33, Air Force 31, Navy 17 months; Army in blue, the rest grey; a dashed vertical line at 15.8 labelled 'Standard: 15.8'; three short notes to the right."*

**Why it works:** the gap to the line is the message, so nobody has to do the subtraction.

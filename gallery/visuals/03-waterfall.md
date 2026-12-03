# Waterfall: from a start to an end, step by step

**Use when** a total is built up or broken down into parts. **Relationship:** parts of a whole, or drivers of a change.
**Rule:** solid start and end bars, floating steps, the step the title names in the accent, and the net change in a bracket over the top (checked against the data).

## Before
```
### Slide 1
title: ADA case review
body:
  - GAO reviewed 54 cases that DOD closed in FY2006 and FY2007
  - In 20 of these, investigators found no violation
  - The remaining 34 cases had confirmed violations
  - Confirmed violations were reported to Congress and the President
source: GAO-08-941R, p.10, July 2008
```

## After
```
### Slide 1
title: Of 54 ADA cases DOD closed in FY2006–07, 34 confirmed a violation
relationship: parts of a whole
pattern: chart
focal: Confirmed violations
visual:
  - label: ADA cases closed, FY2006–07
chart_data: type=waterfall; highlight=Confirmed violations; start=Cases closed:54; No violation found=-20; end=Confirmed violations; total=-20
source: GAO-08-941R, p.10, July 2008
```

**Build it anywhere.** PowerPoint 2016+, Google Sheets and Excel have a native waterfall chart; set the first and last points as totals. think-cell: a waterfall with a total difference arrow. Canva: stacked bars with an invisible base. Prompt: *"Waterfall: start 54 'Cases closed', step −20 'No violation found', end 34 'Confirmed violations' in blue; a bracket over the top labelled −20."*

**Why it works:** the eye follows the path from 54 to 34, and the one bar that matters is the only coloured one.

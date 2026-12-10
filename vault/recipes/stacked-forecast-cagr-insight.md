# Stacked columns over time, CAGR, insight panel

**Job:** `forecast-with-history` · **Recipe id:** `stacked-forecast-cagr-insight`

**Use when** the message is growth over time and which segment drives it, often history plus forecast.
**Signal words:** grows, CAGR, a year, to 2030, driven by, led by.

## Anatomy
1. Action title with the growth rate and the driver
2. Chart header: metric, period range, unit
3. Stacked columns per period with bold totals on top
4. The driving segment in the accent colour
5. A checked CAGR label between two periods
6. Side panel: up to 3 points (rate, driver, outlook)

## Why it works
- Totals show the growth; the accent segment shows what drives it
- The CAGR is recomputed from the totals, so a wrong rate is refused, not drawn

## Rules
- State the CAGR to the precision the data gives; the renderer drops it if it disagrees
- Use `forecast=` on a plain column chart when only totals matter; stacked is for "who drives it"

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Demand grows about 30% a year to 2030, led by Segment 1
relationship: over time
recipe:   stacked-forecast-cagr-insight
pattern:  chart
focal:    Segment 1
visual:
  - label: Demand by segment, 2015–2040, units
chart_data: type=stacked; unit=units; highlight=Segment 1; x=2015,2020,2025,2030,2035,2040; Segment 1=50,250,1500,4000,7800,10600; Segment 2=10,30,150,380,600,850; Segment 3=6,8,40,70,120,130; cagr=2020>2030:+31%
side:
  - point: Growth is steep to 2030 | about 30% a year, mostly Segment 1
  - point: Segment 2 adds the rest | small but growing
  - point: The outlook keeps rising | each refresh raises it
source:   placeholder
```

![redraw](stacked-forecast-cagr-insight.png)

**Provenance:** layout studied from `wmf-2022 p3` (private vault, owner-approved). Only the composition is reused; the spec, values and drawing are ours.

# Trend line: the shape over time

**Use when** the message is a trend, a range or a break over many periods. **Relationship:** change over time.
**Rule:** one line, labels on the points or at the end, the axis from zero for counts, and the title states the shape.

## Before
```
### Slide 1
title: Monthly sales dynamics
body:
  - Combined chart: units on the left axis (0–160,000), EUR bn on the right axis (3.2–4.1)
  - Two series, two scales, with a legend below
  - The nine-month series alone cannot establish year-on-year growth
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, pp.6–7
```

## After
```
### Slide 1
title: Mexico sold 127K–141K vehicles every month from January to September 2026
relationship: change over time
pattern: chart
focal: the line
visual:
  - label: Vehicle sales per month, thousands, Jan–Sep 2026
chart_data: type=line; unit=; highlight=Units; x=Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep; Units=140.3,126.7,140.9,127.6,136.9,137.0,140.9,138.1,138.3
numbers: thousands rounded from 140,268; 126,664; 140,929; 127,634; 136,896; 136,963; 140,902; 138,093; 138,322
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.7 (CC BY 4.0)
```

**Build it anywhere.** Any line chart with markers and data labels; delete the second axis and the legend. If value matters too, give it its own small chart below, never a second axis. Prompt: *"One line chart of monthly units in thousands, Jan–Sep, labelled points, y-axis from 0, blue line, no legend."*

**Why it works:** one scale and one series. The dual-axis version invited a correlation the source itself warns against.

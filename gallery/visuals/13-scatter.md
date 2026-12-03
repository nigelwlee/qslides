# Scatter: where two measures disagree

**Use when** the point is how items sit on two measures at once, e.g. share of units against share of value. **Relationship:** correlation, or position on two scales.
**Rule:** both axes start at zero with their units in the axis titles. Label every point directly, with no legend. Give the one point that proves the title the accent; everything else stays grey. Use a reference line only if it is a real threshold.

## Before
```
### Slide 1
title: Market leaders: units and value share
body:
  - Nissan: 16.07% of units, 13.33% of value
  - Chevrolet: 11.21% of units, 9.86% of value
  - Toyota: 7.69% of units, 8.99% of value
  - Ford: 3.16% of units, 5.42% of value
  - Ranked by money; Nissan leads in both
source: Kartashov, Market Atlas: Mexico 2026, p.8
```

## After
```
### Slide 1
title: Ford sells 3.2% of units but takes 5.4% of value, the top 10's biggest premium
relationship: correlation
pattern: chart
focal: Ford
visual:
  - label: Top 10 brands by estimated value, share of units vs share of value, %, Jan–Sep 2026
chart_data: type=scatter; axes=Share of units (%),Share of value (%); highlight=Ford; Nissan=16.07,13.33; Chevrolet=11.21,9.86; Toyota=7.69,8.99; Volkswagen=8.18,6.95; Mazda=6.41,5.70; KIA=6.69,5.60; Ford=3.16,5.42; BYD=4.16,4.27; Ram=3.18,3.19; Honda=2.35,2.79
numbers: Ford value ÷ unit share = 5.42 ÷ 3.16 = 1.72×, the highest of the 10 (next: Honda 1.19×, Toyota 1.17×) (derived)
source: Kartashov, Market Atlas: Mexico 2026, Zenodo 24016445, p.8 (CC BY 4.0)
```

**Build it anywhere.**
- **PowerPoint or Google Slides:** an XY scatter. Turn on data labels from the cell range, and colour the one point blue.
- **think-cell:** a scatter with point labels.
- **Copilot prompt:** *"Scatter of 10 brands, share of units (x) vs share of value (y), both from 0; label each point; Ford in blue, others grey."*

**Why it works:** a ranked list can't show the gap between two measures. The scatter shows it at a glance: Ford sits far above the others for its unit share.

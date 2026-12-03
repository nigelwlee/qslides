# Ranked bars: who is biggest, and by how much

**Use when** the message is a ranking or a leader. **Relationship:** ranking.
**Rule:** horizontal bars sorted largest first, values at the bar ends, the leader in the accent, no legend, no gridlines.

## Before
```
### Slide 1
title: Market leaders: units and value share
body:
  - Table with 10 rows × 6 columns: rank, brand, units, money EUR m, value share, unit share
  - Nissan 197,080 units, €4,479.0m, 13.33%, 16.07%; Chevrolet 137,457, €3,313.2m, 9.86%, 11.21%
  - Toyota 94,278, €3,019.9m, 8.99%, 7.69%; Volkswagen 100,329, €2,333.6m, 6.95%, 8.18% … and 6 more rows
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.8
```

## After
```
### Slide 1
title: Nissan leads Mexico's car market value at 13.3%, 3.5 points ahead of Chevrolet
relationship: ranking
pattern: chart
focal: Nissan
visual:
  - label: Share of estimated retail value, top 6 brands, Jan–Sep 2026, %
chart_data: type=bar; unit=%; highlight=Nissan; Nissan=13.33; Chevrolet=9.86; Toyota=8.99; Volkswagen=6.95; Mazda=5.70; KIA=5.60
numbers: 3.5 pp = 13.33 − 9.86 (derived)
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.8 (CC BY 4.0)
```

**Build it anywhere.** Any bar chart: sort descending, delete the legend and gridlines, add data labels, recolour one bar. Prompt: *"Sorted horizontal bars of value share: Nissan 13.33% (blue), Chevrolet 9.86, Toyota 8.99, Volkswagen 6.95, Mazda 5.70, KIA 5.60 (grey); labels at bar ends."* The full 10-row table moves to the appendix.

**Why it works:** sorting answers "who leads?" before reading a single label.

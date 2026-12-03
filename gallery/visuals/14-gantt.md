# Gantt: periods and phases on one time axis

**Use when** the point is when things happen and how long they run: phases, programmes, budget periods. **Relationship:** sequence over time with durations.
**Rule:** one row per item in time order, dates on top, and bars as long as the period. Give the accent to the rows the title is about. A milestone without a duration is a `timeline`, not a Gantt.

## Before
```
### Slide 1
title: Second Carbon Budget Programme
body:
  - CCAC recommended Carbon Budgets 3 (2031-35) & 4 (provisional 2036-40)
  - Carbon Budget 1 covers 2021-25 and Carbon Budget 2 covers 2026-30
source: CCAC briefing to the Joint Oireachtas Committee, June 2025, p.2
```

## After
```
### Slide 1
title: The Council's proposal sets budgets 3 and 4, covering 2031–40; budget 4 is provisional
relationship: sequence
pattern: chart
focal: CB3 and CB4
visual:
  - label: Ireland's carbon budget periods, five years each
chart_data: type=gantt; highlight=CB3 (2031–35),CB4 (2036–40, provisional); CB1 (2021–25)=2021-01>2025-12; CB2 (2026–30)=2026-01>2030-12; CB3 (2031–35)=2031-01>2035-12; CB4 (2036–40, provisional)=2036-01>2040-12
numbers: periods as printed on p.2; no derived values
source: CCAC, Second Carbon Budget Programme briefing, Zenodo 19205333, p.2 (CC BY 4.0)
```

**Build it anywhere.**
- **PowerPoint or Google Slides:** a stacked bar chart with an invisible first series (the start date), or simply four rectangles on a year grid.
- **think-cell:** a Gantt chart.
- **Copilot prompt:** *"Gantt with 4 rows (CB1–CB4), years 2021–2040 on top; CB3 and CB4 bars in blue, CB1 and CB2 grey."*

**Why it works:** the reader sees at once which periods the proposal covers and that they continue the existing two, a point the source's sentence leaves the reader to work out.

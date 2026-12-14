# Total plus driver panels

**Job:** `drivers-of-change` · **Recipe id:** `total-with-driver-panels`

**Use when** a total changes over time and the reason is two to four underlying drivers, each with its own unit, that moved by different amounts (some up, some down).
**Signal words:** driven by, despite, outweigh, offset by, population and GDP, volume and price, key drivers, underlying trends.

## Anatomy
1. Action title with the total's change and the drivers that explain it (including the one pulling the other way)
2. Left panel, widest: the total by period, last period in the accent, a checked % change bracket
3. A chevron leads into the driver panels
4. One small panel per driver: its name, its unit, the same periods, a checked % change bracket
5. A note line for which periods are projections

## Why it works
- The outcome and its causes sit side by side on the same time axis
- Each driver keeps its own unit, so nothing is forced onto one scale
- Every % change is recomputed from the bars, so the brackets can't contradict the values

## Rules
- Two to four drivers; more belongs in a table or a driver tree
- Same periods in every panel; use short period labels (Y1, 2030) so they don't stagger in narrow panels
- Panel titles 1–2 words; the unit goes in the panel's units slot
- `diff=First>Last:+n%` must match the values (the renderer drops a wrong one); print the source's own % change
- Only the total gets a highlight; drivers stay grey so the accent marks the outcome
- To add or remove a driver, add or delete a `panel:` + `chart:` pair; keep `width=34%` on the total panel (use about 40% with two drivers)

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Demand grows 30% by Year 3, as volume and price growth outweigh a 25% efficiency drag
relationship: drivers
recipe:   total-with-driver-panels
pattern:  panels
focal:    Total demand +30%
visual:
  - panel: 1 | Total demand | units | width=34%
  - chart: type=column; highlight=Y3; Y1=400; Y2=460; Y3=520; diff=Y1>Y3:+30%
  - panel: 2 | Volume | millions | arrow
  - chart: type=column; Y1=7.0; Y2=7.7; Y3=8.4; diff=Y1>Y3:+20%
  - panel: 3 | Price | $ per unit
  - chart: type=column; Y1=10; Y2=12; Y3=15; diff=Y1>Y3:+50%
  - panel: 4 | Efficiency | index, Y1 = 100
  - chart: type=column; Y1=100; Y2=88; Y3=75; diff=Y1>Y3:-25%
footnote: Y = year; Y2 and Y3 are projections
source:   placeholder
```

![redraw](total-with-driver-panels.png)

**Provenance:** owner-kept vault slide hunt-drivers-of-change-r6-05; layout studied from it, spec and values are ours (placeholders).

# Format examples (placeholder values, not data)

Every pattern the renderer supports, with made-up values, so `test_render.py` can check that each one draws.
Use `gallery/visuals/` for real worked examples.

### Slide 1
title:    FORMAT EXAMPLE: options with Harvey balls
pattern:  options
visual:
  - criteria: Cost | Speed | Risk
  - option: Option A | 2 | 3 | 1 | Fast but risky
  - option: Option B | 4 | 3 | 4 | Recommended | focal
  - option: Option C | 1 | 1 | 3 | Too slow
  - scale: worst | best
source:   placeholder

### Slide 2
title:    FORMAT EXAMPLE: 2×2 matrix
pattern:  matrix
visual:
  - axes: Impact | Cost
  - quadrant: Reconsider | Big bets | Quick wins | Fill-ins
  - item: Project A | 8 | 3 | focal
  - item: Project B | 3 | 7
  - item: Project C | high | high
source:   placeholder

### Slide 3
title:    FORMAT EXAMPLE: progress vs target
pattern:  progress
visual:
  - bar: Region A | 62 | 80 | % | focal
  - bar: Region B | 85 | 80 | %
source:   placeholder

### Slide 4
title:    FORMAT EXAMPLE: Mekko
pattern:  chart
chart_data: type=mekko; highlight=Segment 1; x=Product 1:90,Product 2:60,Product 3:30; Segment 1=60,30,20; Segment 2=25,40,30; Segment 3=15,30,50
source:   placeholder

### Slide 5
title:    FORMAT EXAMPLE: columns with CAGR, difference and forecast
pattern:  chart
chart_data: type=column; highlight=2024; forecast=2025,2026; diff=2020>2024:+175%; cagr=2020>2024:+29%; 2020=0.4; 2021=0.5; 2022=0.6; 2023=0.9; 2024=1.1; 2025=1.5; 2026=1.9
source:   placeholder

### Slide 6
title:    FORMAT EXAMPLE: slope
pattern:  chart
chart_data: type=slope; x=2030,2040; highlight=Europe; Europe=0.84>5.4; Rest=0.19>4.5
source:   placeholder

### Slide 7
title:    FORMAT EXAMPLE: text rows (the honest fallback)
pattern:  text-rows
visual:
  - row: Label one | one short line of support
  - row: Label two | one short line of support | focal
source:   placeholder

### Slide 8
title:    FORMAT EXAMPLE: stacked columns with totals and a checked difference (drawn via Vega-Lite)
pattern:  chart
chart_data: type=stacked; unit=€m; highlight=Online; x=2023,2024,2025; Retail=8,8,8; Online=2,3,5; diff=2023>2025:+30%
source:   placeholder

### Slide 9
title:    FORMAT EXAMPLE: 100% stacked (shares)
pattern:  chart
chart_data: type=stacked100; highlight=Online; x=2023,2024,2025; Retail=8,8,8; Online=2,3,5
source:   placeholder

### Slide 10
title:    FORMAT EXAMPLE: heatmap
pattern:  chart
chart_data: type=heatmap; x=Q1,Q2,Q3; North=3,5,4; South=1,2,6; East=2,2,3
source:   placeholder

### Slide 11
title:    FORMAT EXAMPLE: bubble
pattern:  chart
chart_data: type=bubble; axes=Growth (%),Margin (%),Revenue; highlight=B; A=3,7,120; B=8,12,300; C=5,4,60
source:   placeholder

### Slide 12
title:    FORMAT EXAMPLE: escape hatch, a full Vega-Lite spec with inline values
pattern:  chart
vega:
  {"mark": "point", "data": {"values": [{"a": 1, "b": 3}, {"a": 2, "b": 5}, {"a": 3, "b": 4}]},
   "encoding": {"x": {"field": "a", "type": "quantitative"}, "y": {"field": "b", "type": "quantitative"}}}
source:   placeholder

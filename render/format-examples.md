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

### Slide 13
title:    FORMAT EXAMPLE: big number with its comparison on one baseline
pattern:  big-number
visual:
  - number: 42% | of orders now arrive online
  - compare: 18% | three years ago
  - line: Online share more than doubled in three years
source:   placeholder

### Slide 14
title:    FORMAT EXAMPLE: before and after
pattern:  before-after
visual:
  - before: Today | 14 days | manual review of every claim
  - after: With triage | 3 days | only flagged claims reviewed | focal
  - change: −11 days
source:   placeholder

### Slide 15
title:    FORMAT EXAMPLE: flow (chevrons)
pattern:  flow
visual:
  - step: Intake | 2 days | form and checks
  - step: Review | 9 days | the bottleneck | focal
  - step: Decision | 1 day | sign-off
  - step: Payment | 2 days | bank run
  - takeaway: Fix: review is 9 of 14 days
source:   placeholder

### Slide 16
title:    FORMAT EXAMPLE: pillars
pattern:  pillars
visual:
  - top: Three reasons to act now | focal
  - pillar: Cheaper | €40m | lower cost over ten years
  - pillar: Faster | 6 months | to the first results | focal
  - pillar: Safer | proven elsewhere | two peers already run it
source:   placeholder

### Slide 17
title:    FORMAT EXAMPLE: panels, one mini-visual each
pattern:  panels
visual:
  - panel: 1 | Most viewers watch a few shows
  - stat: 86% | of viewing goes to the top 10
  - panel: 2 | Start with anchors
  - tier: 10 anchors | big shows | focal
  - tier: 20-30 regulars | weekly shows
  - panel: 3 | Where we find them
  - row: 1 | already on our platform | one store
  - row: 4 | live elsewhere | four stores
  - how: Next step: sign the 10 anchors first
source:   placeholder

### Slide 18
title:    FORMAT EXAMPLE: timeline
pattern:  timeline
visual:
  - milestone: Jan | Pilot starts | two regions
  - milestone: Apr | First results | cost per case
  - milestone: Jul | Decision | board approves roll-out | focal
  - milestone: Dec | Full roll-out | all regions
source:   placeholder

### Slide 19
title:    FORMAT EXAMPLE: evidence card
pattern:  evidence
visual:
  - quote: We would pay more for *a delivery slot we can trust* than for a faster one.
  - by: Customer interview, retail panel, 2024
source:   placeholder

### Slide 20
title:    FORMAT EXAMPLE: highlight table
pattern:  table
visual:
  - header: Platform | Fee | Authentication
  - row: A | 4% | Every pair over A$140
  - row: B | 8% | None | focal
  - row: C | 6% | On request
source:   placeholder

### Slide 21
title:    FORMAT EXAMPLE: waterfall with a checked total change
pattern:  chart
chart_data: type=waterfall; unit=€m; highlight=Scope change; start=Approved budget:500; Scope change=+120; Delays=+60; Savings=-30; end=Final cost; total=+150
source:   placeholder

### Slide 22
title:    FORMAT EXAMPLE: horizontal bars with a target line
pattern:  chart
chart_data: type=bar; unit=%; highlight=North; line=Target:15; North=22.5; South=14.0; East=11.5; West=9.0; Central and islands=6.5
source:   placeholder

### Slide 23
title:    FORMAT EXAMPLE: line chart
pattern:  chart
chart_data: type=line; unit=%; highlight=Online; x=2019,2020,2021,2022,2023,2024; Online=8,14,17,19,22,25; Stores=92,86,83,81,78,75
source:   placeholder

### Slide 24
title:    FORMAT EXAMPLE: variance bars
pattern:  chart
chart_data: type=bar; unit=pp; highlight=North; North=+3.2; South=-1.5; East=+0.8; West=-2.4
source:   placeholder

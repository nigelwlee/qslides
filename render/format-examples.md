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

## Opt-in chart extras and newer patterns (reference redraws)
Keys below are opt-in: a chart without them draws as before. Free text in `chart_data` (labels, notes, callouts) can hold
commas, colons and digits but never `;` (it separates keys). A run of items is written `First>Last` (hyphens in names are
safe); a list is `A,B,C`. Names resolve like `highlight=` does (any case, unique start).

### Slide 25
title:    FORMAT EXAMPLE: two charts on one slide (panels holding charts)
pattern:  panels
visual:
  - panel: 1 | Share by segment | % of total | width=40%
  - chart: type=stacked100; x=Year 1; Segment A=45; Segment B=15; Segment C=10; Segment D=30
  - panel: 2 | Score by group | index | arrow
  - chart: type=column; highlight=Group A; Group A=55; Group B=60; Group C=40
source:   placeholder
notes:    'panel: n | Chart title | units | width=40% | arrow' then 'chart: <chart_data>'. Widths are shares of the row (the rest split evenly); 'arrow' puts a chevron on the rule before that panel. A chart panel is headed by its title over a muted units line; the number is a list marker and is not drawn. Panels may mix a chart with stat/tier/row/image panels.

### Slide 26
title:    FORMAT EXAMPLE: brackets group a run of columns, subtotal checked
pattern:  chart
visual:
  - label: Share by channel | % of total
chart_data: type=waterfall; unit=%; Channel A=+10; Channel B=+15; Channel C=+10; Channel D=+10; Channel E=+5; Channel F=+50; end=Total; group=Group 1: 25%:Channel A>Channel B; group=Group 2: 25%:Channel C>Channel E; group=Group 3:Channel F
source:   placeholder
notes:    group=Label:First>Last (repeatable) on column, waterfall or bar charts. A subtotal written after ': ' in the label is checked against the run's values; one that doesn't sum is dropped (the chart is drawn). On stacked/stacked100, group=Name:Series A>Series B names neighbouring series and draws a bracket beside every stack with its computed subtotal.

### Slide 27
title:    FORMAT EXAMPLE: bars with banded rows, callouts, groups, a reference line and a second column
pattern:  chart
visual:
  - label: Share by item | % of total
chart_data: type=bar; unit=%; highlight=Item A; Item A=15; Item B=13; Item C=12; Item D=10; Item E=8; Item F=6; ref=Average:10; group=Group 1:Item A>Item C; group=Group 2:Item D>Item F; band=Item B,Item E:Callout on two rows; col2=Rank:1,2,3,4,5,6
source:   placeholder
notes:    band=Item A,Item B:Callout text (repeatable) shades the rows and ties them to a callout box at the right. col2=Header:v1,v2,... adds a second value column (one value per bar, else dropped). ref=Name:value is line=Name:value. group= draws a bracket and label at the left, with a divider between adjacent groups.

### Slide 28
title:    FORMAT EXAMPLE: a waterfall with a big start and small steps breaks its axis
pattern:  chart
visual:
  - label: Total by driver | thousands
chart_data: type=waterfall; unit=k; start=Year 1:1,000; Driver A=+50; Driver B=+20; Driver C=-60; Driver D=-100; Driver E=+110; end=Year 2; total=+20
source:   placeholder
notes:    Automatic when the biggest step is under 20% of the start and every total stays above the break: the scale starts at a round value under the lowest running total, and the start/end bars carry two break strokes. Values are printed as stated. break=<value> sets it; break=none turns it off.

### Slide 29
title:    FORMAT EXAMPLE: subtotal brackets beside 100% stacks
pattern:  chart
visual:
  - label: Share by answer | % of total
chart_data: type=stacked100; x=Band 1,Band 2,Band 3; No=50,60,70; Maybe=40,30,25; Yes=10,10,5; group=Open:Maybe>Yes
source:   placeholder

### Slide 30
title:    FORMAT EXAMPLE: horizontal waterfall with groups, % chips and notes
pattern:  chart
visual:
  - label: Change by item | thousands
chart_data: type=waterfall; orient=h; decreases=bad; start=Year 1:1,000; Item A=-50; Item B=-100; Item C=+50; Item D=+120; end=Year 2; total=+20; chip.Item A=-10%; chip.Item B=-20%; chip.Item C=+10%; chip.Item D=+20%; note.Item A=Note on item A; note.Item B=Note on item B; note.Item C=Note, with 2 parts; note.Item D=Note on item D; group=Group 1:Item A>Item B; group=Group 2:Item C>Item D
source:   placeholder
notes:    orient=h lays any waterfall on its side. note.<Item>=text fills a notes column aligned to the rows (one size, never cut); chip.<Item>=text draws a small chip beside the label. total= is checked and printed beside the end bar.

### Slide 31
title:    FORMAT EXAMPLE: bubbles grouped into named regions
pattern:  chart
visual:
  - label: Measure Y against measure X | %; bubble size = measure Z
chart_data: type=bubble; axes=Measure X (%),Measure Y (%),Size; region=Region 1:A,B,C; region=Region 2:D,E,F; A=20,90,10; B=30,110,20; C=40,95,10; D=60,30,20; E=75,20,10; F=90,40,15
source:   placeholder
notes:    region=Name:A,B,C (repeatable) on scatter or bubble: a soft ellipse around the named points with its name at the top. Bubble labels clear each bubble's own size.

### Slide 32
title:    FORMAT EXAMPLE: horizontal decomposition of a total into its parts
pattern:  chart
visual:
  - label: Size by part | thousands
chart_data: type=waterfall; orient=h; start=Total:1,000; Item A=-350; Item B=-250; Item C=-150; Item D=-100; Item E=-100; Item F=-50; group=Group 1:Item A>Item B; group=Group 2:Item C>Item F; note.Item A=Part A note, kept short; note.Item B=Part B note, kept short; note.Item C=Part C note, kept short; note.Item D=Part D note, kept short; note.Item E=Part E note, kept short; note.Item F=Part F note, kept short
source:   placeholder
notes:    A start whose steps are all decreases ending at zero is a decomposition: no end bar, parts printed as positive values, stepping down from the total.

### Slide 33
title:    FORMAT EXAMPLE: three-circle Venn with callouts
pattern:  venn
visual:
  - set: Set A | Note on set A
  - set: Set B | Note on set B
  - set: Set C | Note on set C
  - overlap: 1+2 | Pair AB
  - overlap: 1+3 | Pair AC | Note on pair AC
  - overlap: 2+3 | Pair BC
  - center: Core | Note on the core | focal
source:   placeholder
notes:    set: name | callout (exactly 3: top, bottom-left, bottom-right); overlap: 1+2 | name | callout; center: name | callout. Callouts go in boxes on the side their region is on, tied by a leader.

### Slide 34
title:    FORMAT EXAMPLE: framework grid of boxes under column headers, with full-width rows
pattern:  framework
visual:
  - column: Column A | Column B | Column C
  - box: 1 | Box one | Line one
  - box: 2 | Box two | Line two | focal
  - box: 3 | Box three | Line three
  - span: Row shared by every column
source:   placeholder
notes:    column: A | B | C (2-5); box: <column number> | header | line (stacked in order); span: header | line runs under all columns.

### Slide 35
title:    FORMAT EXAMPLE: a ten-item agenda (pillars wrap into two rows)
pattern:  pillars
visual:
  - pillar: Item one
  - pillar: Item two
  - pillar: Item three
  - pillar: Item four | focal
  - pillar: Item five
  - pillar: Item six
  - pillar: Item seven
  - pillar: Item eight
  - pillar: Item nine
  - pillar: Item ten
source:   placeholder
notes:    6-10 pillars wrap into two rows of up to five, each a big index number over a short phrase ('3 Pricing' keeps its own number).

### Slide 36
title:    FORMAT EXAMPLE: two quotes, each with its own attribution
pattern:  evidence
visual:
  - quote: The first point, with *a key phrase* in it.
  - by: Interviewee 1
  - quote: The second point, said briefly.
  - by: Interviewee 2
source:   placeholder
notes:    2-3 quote: lines, each paired in order with the by: line after it.

### Slide 37
title:    FORMAT EXAMPLE: crowded matrix, labels placed clear of each other
pattern:  matrix
visual:
  - axes: Measure X | Measure Y
  - quadrant: Quadrant 1 | Quadrant 2 | Quadrant 3 | Quadrant 4
  - item: Item A | 6 | 8.5
  - item: Item B | 6.4 | 7.6
  - item: Item C | 7 | 7.2 | focal
  - item: Item D | 6.6 | 3.2
  - item: Item E | 7.6 | 2.4
source:   placeholder

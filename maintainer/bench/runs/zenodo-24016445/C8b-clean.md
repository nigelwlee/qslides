**Assumptions:** 6 main slides (the length you didn't set; 5–7 is the default), pre-read format, board not named. The decision in the exec summary is my proposal, since the source has no recommendation. The deck uses the source's 10-brand table and its quoted numbers only. The monthly chart on the source's page 6 has no printed values, so it is not charted.

## The deck

```
### Slide 1 (executive summary)
title:        Mexico units fell 1.4% Jan–Sep while value rose 3.3%: growth needs share and mix
so_what:      Plan on flat volume. Judge the market on value per vehicle and share, not unit growth, until year-on-year data is in.
relationship: Governing thought with three proof points
pattern:      pillars
focal:        Pillar B: value outpaces units
label:        Sep vs Jan endpoints, dataset coverage only; value figures are estimated retail values
top:          Scope: 1,226,671 vehicles and €33.59bn estimated retail value within dataset coverage, Jan–Sep 2026
visual:
  - pillar: Volume is flat | 126,664–140,929 units a month, no upward trend
  - pillar: Value outpaces units | +3.3% estimated value vs −1.4% units, Sep vs Jan | focal
  - pillar: Share is concentrated | Nissan 13.3% of value; top 10 brands 66.1%
side:         none
chart_data:   none
numbers:      1,226,671 | units | vehicle sales within dataset coverage | Jan–Sep 2026 | p.5
              €33.59bn | EUR | estimated retail sales value | Jan–Sep 2026 | p.5
              126,664 | units | lowest monthly sales | Jan–Sep 2026 | p.12
              140,929 | units | highest monthly sales | Jan–Sep 2026 | p.12
              −1.4% | % | units, Sep vs Jan | 2026 | p.12
              +3.3% | % | estimated retail value, Sep vs Jan | 2026 | p.12
              13.3% | % | Nissan value share | Jan–Sep 2026 | p.8 (13.33%)
              66.1% | % | top-10 value share | Jan–Sep 2026 | derived: sum of p.8 value shares
source:       Kartashov, Market Atlas: Mexico 2026, Zenodo 24016445 (2026-11-06), pp. 5, 8, 12 of 32
notes:        Lead with the decision. Every number below is evidence. The −1.4% and +3.3% compare two months, not a year. They are not growth rates.
```

```
### Slide 2 (volume)
title:        Monthly units stayed in a 126,664–140,929 band: no trend to plan volume growth on
so_what:      Do not plan volume growth on the nine-month pattern.
relationship: One number that matters, with its comparison
pattern:      big-number
focal:        126,664–140,929
label:        Monthly vehicle units, Jan–Sep 2026, dataset coverage
visual:
  - number: 126,664–140,929 | units a month, lowest to highest | focal
  - compare: −1.4% units, Sep vs Jan (two observations, not year-on-year)
  - line: Monthly series not shown. [DATA NEEDED: monthly unit series as printed values; source p.6 chart has no printed values]
side:         none
chart_data:   none [DATA NEEDED: monthly unit and EUR bn values as printed numbers]
numbers:      126,664 | units | lowest monthly sales | Jan–Sep 2026 | p.12
              140,929 | units | highest monthly sales | Jan–Sep 2026 | p.12
              −1.4% | % | units, Sep vs Jan | 2026 | p.12
source:       Kartashov, Market Atlas, Zenodo 24016445, p.12 (values); p.6 (chart, not used)
notes:        The source says the Jan–Sep comparison is two observations, not a growth rate. Year-on-year needs the same months of 2025. [DATA NEEDED: Jan–Sep 2025 units]
```

```
### Slide 3 (value vs units)
title:        Value rose 3.3% Jan–Sep while units fell 1.4%; average value per vehicle rose 4.8%
so_what:      Value growth comes from value per vehicle, not units. Check mix and exchange-rate effects before relying on it.
relationship: Ranking of changes between two points
pattern:      chart
focal:        Value per vehicle bar (+4.8%)
label:        Change, Sep vs Jan 2026 (%); value figures are estimates
visual:
  - chart: Units −1.4% | Estimated value +3.3% | Value per vehicle +4.8% | focal
side:
  - point: Mix and FX | The source says value depends on volumes, model mix and exchange rates
  - point: Estimates | Price-related measures in the source are estimates
chart_data:   type=bar; unit=% change, Sep vs Jan 2026; highlight=Value per vehicle; Units=-1.4; Estimated value=3.3; Value per vehicle=4.8
numbers:      −1.4% | % | units, Sep vs Jan | 2026 | p.12
              +3.3% | % | estimated retail value, Sep vs Jan | 2026 | p.12
              +4.8% | % | average estimated value per vehicle, Jan–Sep | 2026 | p.12 ("approximately")
              Check: (1.033 ÷ 0.986) − 1 = 4.8%, consistent with the printed figures
source:       Kartashov, Market Atlas, Zenodo 24016445, p.12
notes:        Say "value per vehicle", not "price". The source ties this measure to mix and FX as well as price.
```

```
### Slide 4 (brands)
title:        Nissan leads at 13.3% value share; Ford earns 5.4% of value from 3.2% of units
so_what:      Value is concentrated: the top ten brands hold 66.1% of estimated value.
relationship: Ranking
pattern:      chart
focal:        Ford bar (5.42%)
label:        Share of estimated retail value, top 10 brands, Jan–Sep 2026 (%)
visual:
  - chart: Top-10 value share, sorted, Ford highlighted | focal
side:
  - point: Ford | 3.16% of units, €46,960 value per vehicle
  - point: Other top-10 brands | €22,727–€32,531 value per vehicle
  - point: Top 10 combined | 66.1% of value, 69.1% of units
chart_data:   type=bar; unit=% of estimated value, Jan–Sep 2026; highlight=Ford; Nissan=13.33; Chevrolet=9.86; Toyota=8.99; Volkswagen=6.95; Mazda=5.70; KIA=5.60; Ford=5.42; BYD=4.27; Ram=3.19; Honda=2.79
numbers:      13.33% | % | Nissan value share | Jan–Sep 2026 | p.8
              5.42% | % | Ford value share | Jan–Sep 2026 | p.8
              3.16% | % | Ford unit share | Jan–Sep 2026 | p.8
              46,960 | EUR | Ford value per vehicle | Jan–Sep 2026 | p.8 (= €1,821.9m ÷ 38,796 units)
              22,727 / 32,531 | EUR | lowest / highest value per vehicle, other top-10 brands | Jan–Sep 2026 | p.8
              66.1% | % | top-10 value share | Jan–Sep 2026 | derived: sum of p.8 value shares (checked: €22,204.6m ÷ €33,590m)
              69.1% | % | top-10 unit share | Jan–Sep 2026 | derived: sum of p.8 unit shares (847,486 ÷ 1,226,671)
source:       Kartashov, Market Atlas, Zenodo 24016445, p.8 (top 10 of 60 brands)
notes:        The source table shows the top 10 only. The full table is in the source appendix, which is not in the input. [DATA NEEDED: full brand table, 60 brands]
```

```
### Slide 5 (outlook)
title:        Chinese brands' value share stayed at 15.0–15.9% in Q1–Q3; exits could cut it
so_what:      Treat the plateau as a scenario to monitor each quarter, not a forecast.
relationship: Change over time
pattern:      chart
focal:        Q3 column (15.34%)
label:        Chinese brands' share of estimated value, by quarter, 2026 (%)
visual:
  - chart: Q1 15.00% | Q2 15.91% | Q3 15.34% | focal
side:
  - point: Scenario | The source says the plateau "may persist" and does not establish the long-term trajectory
  - point: Downside | If brands exit and others do not absorb their sales, combined share could decline
  - point: Definition | [DATA NEEDED: list of brands counted as Chinese; the source does not list them]
chart_data:   type=column; unit=% of estimated value; highlight=Q3; Q1=15.00; Q2=15.91; Q3=15.34
numbers:      15.00% | % | Chinese brands value share | Q1 2026 | p.30
              15.91% | % | Chinese brands value share | Q2 2026 | p.30
              15.34% | % | Chinese brands value share | Q3 2026 | p.30
source:       Kartashov, Market Atlas, Zenodo 24016445, p.30
notes:        The axis starts at zero, so the flat pattern shows as flat. BYD (4.27% value share, p.8) is the only Chinese-origin brand visible in the top-10 table. The quarterly figures cannot be reconciled to monthly data in the input.
```

```
### Slide 6 (the ask)
title:        Hold Mexico volume plans flat; judge on value and share until year-on-year data arrives
so_what:      The board is asked to hold the volume assumption and set the value and share measures as the Mexico scorecard.
relationship: Decision (the ask)
pattern:      text-rows
focal:        What
visual:
  - row: What | Hold Mexico volume plans at the Jan–Sep 2026 level; track value per vehicle and share | focal
  - row: How much | [DATA NEEDED: budget or investment amount]
  - row: Return | [DATA NEEDED: target for value or share, with its basis]
  - row: When | [DATA NEEDED: decision date and first review date]
  - row: Who | [DATA NEEDED: accountable owner]
  - row: Main risk | Chinese brands exit without others absorbing their sales, and combined share falls (p.30 scenario)
chart_data:   none
numbers:      none new
source:       Builder's recommendation, based on source pp. 12, 30 (not a source finding)
notes:        Likely board questions: "Is the 2026 level the new base?" The data cannot say yet; it needs Jan–Sep 2025. "What does it cost if we are wrong?" [DATA NEEDED: exposure figure]
```

```
### Appendix A1 (brand table)
title:        Top-10 brands: Ford sells 3.2% of units but earns 5.4% of value
pattern:      table
focal:        Ford row
header:       Rank | Brand | Units | Money EUR m | Value share | Unit share | ASP EUR
row:          1 | Nissan | 197,080 | 4,479.0 | 13.33% | 16.07% | 22,727
row:          2 | Chevrolet | 137,457 | 3,313.2 | 9.86% | 11.21% | 24,103
row:          3 | Toyota | 94,278 | 3,019.9 | 8.99% | 7.69% | 32,032
row:          4 | Volkswagen | 100,329 | 2,333.6 | 6.95% | 8.18% | 23,260
row:          5 | Mazda | 78,654 | 1,913.5 | 5.70% | 6.41% | 24,328
row:          6 | KIA | 82,046 | 1,880.8 | 5.60% | 6.69% | 22,924
row:          7 | Ford | 38,796 | 1,821.9 | 5.42% | 3.16% | 46,960 | focal
row:          8 | BYD | 51,011 | 1,434.4 | 4.27% | 4.16% | 28,120
row:          9 | Ram | 39,003 | 1,070.4 | 3.19% | 3.18% | 27,443
row:          10 | Honda | 28,832 | 937.9 | 2.79% | 2.35% | 32,531
source:       Zenodo 24016445, p.8. Unit shares reconcile to 1,226,671; value shares to €33.59bn.
notes:        ASP = money ÷ units; it reconciles to the printed values. Monetary values are estimated retail values. Full 60-brand table: [DATA NEEDED]
```

```
### Appendix A2 (monthly series)
title:        Monthly units and value: [DATA NEEDED: monthly series as printed values]
pattern:      text-rows
row:          Units by month | [DATA NEEDED: Jan–Sep 2026 values; source p.6 has no printed values]
row:          Estimated value by month | [DATA NEEDED: Jan–Sep 2026 EUR bn values]
row:          Year-on-year comparison | [DATA NEEDED: Jan–Sep 2025 units and value]
source:       Zenodo 24016445, p.6 (chart only)
notes:        Until these exist, the monthly trend chart is withheld, not estimated from the image.
```

```
### Appendix A3 (definitions and coverage)
title:        Definitions: coverage, estimated value and the two-point comparison
pattern:      text-rows
row:          Coverage | 1,226,671 units are within dataset coverage. [DATA NEEDED: total Mexico market size to show coverage]
row:          Estimated value | Retail value is estimated; per-vehicle values are sales-weighted (€33.59bn ÷ 1,226,671 = €27,382)
row:          Comparison | Sep vs Jan values are two observations, not a year-on-year growth rate
row:          Brands | 60 brands / 31 automotive groups in the dataset; top 10 shown in A1
source:       Zenodo 24016445, pp. 5, 8, 12
notes:        The €27,382 reconciles: €33.59bn ÷ 1,226,671 = €27,386 at full precision, which rounds to the printed €33.59bn.
```

## Presenter note

- **Opening line:** "Mexico car units fell 1.4% from January to September while estimated value rose 3.3%. We should judge this market on value per vehicle and share, not unit growth."
- **Three key points:** volume is flat (126,664–140,929 a month); value grows faster than units (value per vehicle +4.8%); share is concentrated (Nissan 13.3%, top 10 66.1%).
- **Ask:** hold volume plans flat and track value and share. Budget, return, owner and date are still missing.
- **Likely board questions:**
  - Is this year-on-year? No. It is January against September. [DATA NEEDED: Jan–Sep 2025]
  - How big is the total market? The source covers only part of it. [DATA NEEDED]
  - Which brands are "Chinese"? [DATA NEEDED]
  - Are the values reliable? They are estimated retail values.

## Working notes

**Gate summary**
- **Gate A (story): FAIL, fixed in one round.** Blocking: the source's outlook title ("a plateau and possible consolidation") stated a scenario as fact and "consolidation" was not shown. The title is now conditional. The original snapshot showed €33.59bn without stating that it covers only part of the market; the coverage label is now in the top banner.
- **Gate B (words and evidence): FAIL, fixed in one round.** Blocking: the original dual-axis monthly chart used values read from the image, which are estimates. The chart is withdrawn and flagged [DATA NEEDED]. Fix: "price" changed to "value per vehicle" (the source ties it to mix and FX). Fix: topic titles replaced with findings. All arithmetic reconciles (ledger below).
- **Gate C (polish): PASS.** Consistent formats (13.3% in the body, 13.33% only in the table). Charts sorted, one highlight each, zero-based bars, source line on every slide.

**Assumptions:** 6 main slides; pre-read; the decision is my proposal; "Chinese brands" is the source's own label, so its membership is open.

**Open issues (DATA NEEDED)**
1. Monthly unit and value series (source p.6 chart has no printed values)
2. Jan–Sep 2025 units and value (for year-on-year)
3. Total Mexico market size (for coverage)
4. List of brands counted as "Chinese" (p.30)
5. Full 60-brand table (source appendix)
6. Ask: budget, return target, owner, decision and review dates, exposure figure

**UNVERIFIED:** none. Nothing outside the input was used. The author and record details are as printed in the source.

**Number ledger**

| Number | Unit / metric | Period | Slide | Source or calculation |
|---|---|---|---|---|
| 1,226,671 | units, dataset coverage | Jan–Sep 2026 | 1, A3 | p.5 |
| €33.59bn | estimated retail value | Jan–Sep 2026 | 1, A3 | p.5 |
| €27,382 | value per vehicle | Jan–Sep 2026 | A3 | p.5; €33.59bn ÷ 1,226,671 reconciles |
| 126,664 / 140,929 | units a month (min / max) | Jan–Sep 2026 | 1, 2 | p.12 |
| −1.4% | units, Sep vs Jan | 2026 | 1, 2, 3 | p.12 |
| +3.3% | value, Sep vs Jan | 2026 | 1, 3 | p.12 |
| +4.8% | value per vehicle, Jan–Sep | 2026 | 3 | p.12; (1.033 ÷ 0.986) − 1 = 4.8% |
| 13.33% / 13.3% | Nissan value share | Jan–Sep 2026 | 1, 4, A1 | p.8; €4,479.0m ÷ €33,590m |
| 5.42% / 5.4% | Ford value share | Jan–Sep 2026 | 4, A1 | p.8 |
| 3.16% / 3.2% | Ford unit share | Jan–Sep 2026 | 4, A1 | p.8; 38,796 ÷ 1,226,671 |
| €46,960 | Ford value per vehicle | Jan–Sep 2026 | 4, A1 | p.8; €1,821.9m ÷ 38,796 |
| €22,727–€32,531 | other top-10 value per vehicle | Jan–Sep 2026 | 4 | p.8 (Nissan low, Honda high) |
| 66.1% | top-10 value share | Jan–Sep 2026 | 1, 4 | derived: sum of p.8 value shares; €22,204.6m ÷ €33,590m |
| 69.1% | top-10 unit share | Jan–Sep 2026 | 4 | derived: sum of p.8 unit shares; 847,486 ÷ 1,226,671 |
| 15.00% / 15.91% / 15.34% | Chinese brands value share, Q1 / Q2 / Q3 | 2026 | 5 | p.30 (printed in text) |
| 15.0–15.9% | Chinese brands value share, range | Q1–Q3 2026 | 5 | derived from p.30 values |

**Cross-slide consistency:** the same value and unit changes appear in slides 1, 2 and 3 with identical values and periods. Value shares are the same in slides 1, 4 and A1.

## Lessons

1. Before charting, check that the values are printed in the source. If they are read from an image, withdraw the chart.
2. Mark scenarios as scenarios in outlook titles; check each title against the source's own caveat wording.
3. Replace topic titles ("Market leaders", "key observations") with findings at storyline stage, not at the title hat.
4. Put coverage limits in the title or top banner whenever a total is shown.
5. Use "value per vehicle" rather than "price" when the source ties the measure to mix and FX.
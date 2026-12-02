I've read QUARTERMASTER.md, the five slides' text and images, and checked the arithmetic. Two things I can't fix from the source: the brand grouping behind "Chinese brands" and the year-on-year comparison. Both are flagged below.

## Part 1: The deck

### Slide 1
```
title:   Mexico's automotive market held stable in Jan–Sep 2026: plan flat until year-on-year data says otherwise
so_what: Adopt a flat-volume planning case now, and do not assume growth until year-on-year data is in.
layout:  text
body:    - Units: 1,226,671 vehicles in Jan–Sep; monthly range 126,664–140,929; no sustained upward trend.
         - Value: estimated retail value +3.3% while units −1.4% (January vs September).
         - Concentration: top 10 brands hold 66.1% of estimated value.
         - Risk: Chinese-brand value share 15–16% per quarter; brand exits could cut it (slide 6).
         - Ask: plan flat until year-on-year data is in (slide 7).
chart:   none
chart_data: none
callout: Flat volumes, rising estimated value
numbers: 1,226,671 | vehicles | tracked sales | Jan–Sep 2026
         126,664 / 140,929 | vehicles per month | lowest / highest month | Jan–Sep 2026
         −1.4% | % | units, Jan vs Sep | 2026
         +3.3% | % | estimated value, Jan vs Sep | 2026
         66.1% | % of estimated value | top 10 brands | Jan–Sep 2026
         15.00–15.91% | % of estimated value | Chinese brands, Q1–Q2 (Q3 15.34%) | 2026
source:  Market Atlas: Mexico 2026 (Zenodo 24016445, 6 Nov 2026), pp. 5, 8, 12, 30
notes:   The market is steady, not growing. The next test is the same months of 2025, which we do not yet have.
```

### Slide 2
```
title:   Tracked vehicle sales reached 1.23M units, worth an estimated €33.6bn in Jan–Sep 2026
so_what: The tracked market is large, but its value is an estimate and its coverage is not yet stated.
layout:  2-4 boxes
body:    - 1,226,671 vehicles sold (tracked coverage)
         - €33.59bn estimated retail sales value
         - €27,382 sales-weighted estimated value per vehicle
         - 60 brands / 31 automotive groups
         - [DATA NEEDED: share of total Mexican market covered by the tracked data]
chart:   none
chart_data: none
callout: €27,382 average estimated value per vehicle
numbers: 1,226,671 | vehicles | tracked sales | Jan–Sep 2026
         €33.59bn | EUR | estimated retail sales value | Jan–Sep 2026
         €27,382 | EUR per vehicle | sales-weighted estimate | Jan–Sep 2026
         60 / 31 | count | brands / automotive groups | Jan–Sep 2026
source:  Market Atlas: Mexico 2026 (Zenodo 24016445, 6 Nov 2026), p. 5
notes:   These figures cover the tracked dataset. Value is an estimate of retail sales, not reported revenue.
```

### Slide 3
```
title:   Monthly units stayed within 126,664–140,929 with no sustained upward trend
so_what: Volume has been steady, so this period alone does not show growth.
layout:  text + callout
body:    - Lowest month: 126,664 units. Highest month: 140,929 units.
         - Average month: about 136,300 units (1,226,671 ÷ 9).
         - January to September: units −1.4%. This compares two months only; it is not a growth rate.
         - [DATA NEEDED: Jan–Sep 2025 units by month, for year-on-year comparison]
chart:   none [DATA NEEDED: printed monthly unit values for Jan–Sep 2026]
chart_data: none [DATA NEEDED: only the lowest and highest months are printed in the source]
callout: 126,664–140,929 units a month
numbers: 126,664 | units | lowest month | Jan–Sep 2026
         140,929 | units | highest month | Jan–Sep 2026
         ~136,300 | units | monthly average | Jan–Sep 2026 (1,226,671 ÷ 9 = 136,297)
         −1.4% | % | units, Jan vs Sep | 2026
source:  Market Atlas: Mexico 2026 (Zenodo 24016445, 6 Nov 2026), pp. 5, 12
notes:   Volume moved within a narrow band. We cannot yet say whether it is up or down on last year.
```

### Slide 4
```
title:   Estimated value rose 3.3% from January to September while units fell 1.4%
so_what: Value and volume moved in different directions, so plan them as separate assumptions.
layout:  chart + callout
body:    - Units: −1.4% (January vs September).
         - Estimated retail value: +3.3%.
         - Estimated value per vehicle: about +4.8%.
         - Price-related figures are estimates. The source does not establish what drove the change.
chart:   bar; x = % change, Jan→Sep 2026; highlight = Estimated value; labels = % values
chart_data: type=bar; unit=% change, Jan vs Sep 2026; highlight=Estimated value; Value per vehicle (est.)=4.8; Estimated value=3.3; Units=-1.4
callout: +3.3% value vs −1.4% units
numbers: −1.4% | % | units, Jan vs Sep | 2026
         +3.3% | % | estimated value, Jan vs Sep | 2026
         +4.8% | % | estimated value per vehicle, Jan vs Sep | 2026 (≈ 1.033 ÷ 0.986 − 1 = 4.8%)
source:  Market Atlas: Mexico 2026 (Zenodo 24016445, 6 Nov 2026), p. 12
notes:   Both figures compare January with September only. Read them as a direction, not a growth rate.
```

### Slide 5
```
title:   Nissan leads with 13.3% of estimated value; top 10 brands hold 66.1%
so_what: Ten of 60 brands hold two-thirds of value, so moves by the largest brands matter most.
layout:  chart + callout
body:    - Nissan: 197,080 units, €4,479.0m, 13.33% of value, €22,727 per vehicle.
         - Ford: 3.16% of units but 5.42% of value; €46,960 per vehicle, 1.7× the market average of €27,382.
         - Top 10 by value: 847,486 units (69.1%) and €22,204.6m (66.1%).
chart:   bar, sorted; x = value share %; highlight = Nissan; labels = %
chart_data: type=bar; unit=% of estimated value, Jan–Sep 2026; highlight=Nissan; Nissan=13.33; Chevrolet=9.86; Toyota=8.99; Volkswagen=6.95; Mazda=5.70; KIA=5.60; Ford=5.42; BYD=4.27; Ram=3.19; Honda=2.79
callout: Top 10 brands: 66.1% of estimated value
numbers: 13.33% | % of value | Nissan | Jan–Sep 2026
         66.1% | % of value | top 10 brands (sum of shares = 66.10%) | Jan–Sep 2026
         69.1% | % of units | top 10 brands (847,486 ÷ 1,226,671) | Jan–Sep 2026
         €27,382 | EUR per vehicle | market average | Jan–Sep 2026
         €46,960 | EUR per vehicle | Ford | Jan–Sep 2026
source:  Market Atlas: Mexico 2026 (Zenodo 24016445, 6 Nov 2026), p. 8
notes:   Nissan leads on both units and value. Ford's price per vehicle is well above the market average.
```

### Slide 6 — HOLD (blocking until the brand grouping is defined)
```
title:   Chinese brands held a 15–16% value share in each 2026 quarter so far
so_what: Watch this share. A brand exit that other brands do not absorb would cut it.
layout:  chart + callout
body:    - Estimated value share: Q1 15.00%, Q2 15.91%, Q3 15.34%.
         - Scenario only: if some brands exit and others do not absorb their sales, the combined share could fall.
         - The source does not give the timing of exits or the long-term trend.
         - [DATA NEEDED: list of brands counted as Chinese, with quarterly units and value. Page 8 does not define the group.]
chart:   column; x = Q1, Q2, Q3 (2026); y = % of estimated value, axis from 0%; highlight = all (single series); labels = %
chart_data: type=column; unit=% of estimated value, 2026; x=Q1,Q2,Q3; Chinese brands=15.00,15.91,15.34
callout: 15.00% → 15.91% → 15.34%
numbers: 15.00% | % of value | Chinese brands, Q1 | 2026
         15.91% | % of value | Chinese brands, Q2 | 2026
         15.34% | % of value | Chinese brands, Q3 | 2026
source:  Market Atlas: Mexico 2026 (Zenodo 24016445, 6 Nov 2026), p. 30
notes:   The share has barely moved in nine months. The risk is exits, not the current trend.
```

### Slide 7
```
title:   Adopt a flat-volume case for Mexico until Jan–Sep 2025 comparables are in
so_what: The board agrees the planning assumption now and sets a date to test it against last year.
layout:  table
body:    | Item | Ask |
         |---|---|
         | What | Plan Mexico volumes flat at the Jan–Sep 2026 average (~136,300 units a month). |
         | How much | [DATA NEEDED: budget or capital affected] |
         | Return | [DATA NEEDED: return metric and value at flat volumes] |
         | When | [DATA NEEDED: decision date and review date for year-on-year comparison] |
         | Who | [DATA NEEDED: accountable owner] |
         | Main risk | Volume could be up or down on 2025; this extract cannot show that. Brand exits could also cut Chinese-brand share. |
chart:   none
chart_data: none
callout: none
numbers: ~136,300 | units per month | Jan–Sep 2026 average (1,226,671 ÷ 9 = 136,297)
source:  Market Atlas: Mexico 2026 (Zenodo 24016445, 6 Nov 2026), pp. 5, 12, 30
notes:   We are asking the board to adopt a planning assumption, not to commit capital. The financial rows must be filled before the board votes.
```

## Part 1 (appendix)

### Appendix A1
```
title:   Monthly units stayed between 126,664 and 140,929 across Jan–Sep 2026
so_what: Backs slide 3. Shows the monthly pattern, once the monthly values are printed.
layout:  chart
body:    - [DATA NEEDED: monthly unit values, Jan–Sep 2026]
         - Replaces the source's dual-axis chart, which had a truncated right axis (starts at 3.2 EUR bn).
chart:   column; x = Jan–Sep 2026; y = units, axis from 0; highlight = none; labels = values
chart_data: none [DATA NEEDED: printed monthly unit values; values read from the source image are estimates and cannot be used]
callout: none
numbers: 126,664 | units | lowest month | 2026
         140,929 | units | highest month | 2026
source:  Market Atlas: Mexico 2026 (Zenodo 24016445, 6 Nov 2026), p. 6 (chart) and p. 12 (range)
notes:   Keep the axis at zero so the monthly movement is shown at its true size.
```

### Appendix A2
```
title:   All values are estimates; the extract does not state dataset coverage
so_what: The board should know how the estimates were made before relying on them.
layout:  text
body:    - Method: [DATA NEEDED: how retail sales value and value per vehicle are estimated]
         - Coverage: [DATA NEEDED: share of total market covered by the dataset]
         - Currency: source reports EUR. [DATA NEEDED: EUR/MXN rate and date, if MXN figures are needed]
         - Full brand table (60 brands, all measures): [DATA NEEDED: from the source appendix; only the top 10 are in the extract]
chart:   none
chart_data: none
callout: none
numbers: 1,226,671 | vehicles | tracked sales | Jan–Sep 2026
         €33.59bn | EUR | estimated value | Jan–Sep 2026
source:  Market Atlas: Mexico 2026 (Zenodo 24016445, 6 Nov 2026), pp. 5, 8, 12, 30
notes:   The three board questions this does not yet answer are growth, coverage and method. Each needs its DATA NEEDED filled.
```

## Part 2: Presenter note

**Opening line:** "Mexico's automotive market was steady in January to September 2026. Until we can compare with last year, we should plan on flat volumes."

**Three key points:**
1. Volume is steady: 1,226,671 tracked vehicles, with monthly units between 126,664 and 140,929.
2. Estimated value rose 3.3% while units fell 1.4% (January vs September).
3. Ten brands hold 66.1% of estimated value, and the Chinese-brand share has held at 15–16%.

**The ask:** Adopt a flat-volume planning case until year-on-year data is available, and set the review date. The financial rows on slide 7 are still [DATA NEEDED].

**Likely board questions:**
- *Is the market growing compared with 2025?* Not answerable from this extract. [DATA NEEDED: Jan–Sep 2025 units and value]
- *How much of the market does this cover?* [DATA NEEDED: coverage]
- *How are the values estimated, and in what currency?* [DATA NEEDED: method and FX basis]
- *Which brands are "Chinese", and what happens if they exit?* [DATA NEEDED: brand grouping]

## Part 3: Working notes

**Gate summary**
- **Gate A (story): FAIL, fixed.** Blocking: the "plateau and possible consolidation" title overclaimed (consolidation is not in the data); the "Chinese brands" group is not defined. Retitled slide 5 and held slide 6.
- **Gate B (words and evidence): FAIL, fixed except slide 6.** Blocking: the dual-axis chart on source p. 6 has a truncated right axis (starts at 3.2), which distorts the trend. Removed and replaced with a DATA NEEDED chart (A1). Fact hat: the Chinese-brand grouping is still untraceable, so slide 6 stays open. Fix: the causal line "value trends depend on … exchange rates" (p. 12) is cut because the source gives no evidence for it.
- **Gate C (polish): PASS** after fixes: action titles replace topic labels on all five source slides; one format; source line on every slide.

**Open issues (blocking)**
1. Slide 6: "Chinese brands" grouping is not defined in the extract. Until it is, slide 6 is HOLD. Fix: supply the brand list, or drop slide 6 from the board version.
2. Slide 7: the ask's financial rows are DATA NEEDED. Without them the ask is not complete.

**Assumptions** (no brief was given, so I took these readings)
- Audience: a board weighing its exposure to the Mexican automotive market; it is presented live, about seven slides plus appendix.
- Decision: a planning assumption (flat volume until year-on-year data is in), not a capital commitment.
- Currency: EUR as reported in the source.
- Format: no template given, so I used the default (one sans family, neutral greys with one accent, source line bottom-left on every slide).
- Only the five pages supplied were used. The full Zenodo record was not checked.

**[DATA NEEDED] list**
- Coverage: share of total market covered by the dataset (slides 2, A2)
- Monthly unit and value series, Jan–Sep 2026 (slides 3, A1); only the lowest and highest months are printed
- Jan–Sep 2025 units and value, for year-on-year growth (slides 1, 3, 7)
- Method for estimating retail value and value per vehicle (A2)
- FX basis if MXN is needed (A2)
- List of brands counted as Chinese, with quarterly figures (slide 6)
- Full 60-brand table from the source appendix (A2)
- Ask financials: budget, return, decision and review dates, owner (slide 7)

**UNVERIFIED list:** none. No outside facts were used. Figures come only from the five pages supplied.

**Number ledger** (every number; printed unless marked "derived")

| Number | Unit / metric | Period | Source | Check |
|---|---|---|---|---|
| 1,226,671 | units, tracked sales | Jan–Sep 2026 | p.5 | Top-10 units 847,486 = 69.1% ✓ |
| €33.59bn | EUR, est. retail value | Jan–Sep 2026 | p.5 | 33.59bn ÷ 1,226,671 = €27,383 ✓ (within rounding of €27,382) |
| €27,382 | EUR/vehicle, weighted | Jan–Sep 2026 | p.5 | ✓ as above |
| 60 / 31 | brands / groups | 2026 | p.5 | — |
| 126,664 / 140,929 | units, min / max month | Jan–Sep 2026 | p.12 | Average 136,297 lies within range ✓ |
| 136,297 (~136,300) | units/month, derived | Jan–Sep 2026 | 1,226,671 ÷ 9 | ✓ |
| −1.4% | % units, Jan vs Sep | 2026 | p.12 | Endpoints only |
| +3.3% | % est. value, Jan vs Sep | 2026 | p.12 | — |
| +4.8% | % est. value/vehicle | Jan vs Sep | p.12 | 1.033 ÷ 0.986 − 1 = 4.77% ✓ |
| 13.33%, 9.86%, … 2.79% | % value share, top 10 | Jan–Sep 2026 | p.8 | Sum = 66.10% ✓ |
| 66.1% | % value, top 10 | Jan–Sep 2026 | p.8 (derived) | 22,204.6 ÷ 33,590 = 66.1% ✓ |
| 16.07% … 2.35% | % units, top 10 | Jan–Sep 2026 | p.8 | Sum = 69.10% ✓ (847,486 ÷ 1,226,671 = 69.09%) |
| €4,479.0m … €937.9m | EUR m, value | Jan–Sep 2026 | p.8 | Nissan €22,727 per unit ✓ (4,479.0m ÷ 197,080); Ford €46,960 ✓ |
| 1.7× | ratio, Ford ÷ market average | 2026 | derived | 46,960 ÷ 27,382 = 1.72 |
| 15.00% / 15.91% / 15.34% | % value share, Chinese brands | Q1 / Q2 / Q3 2026 | p.30 | Not reconciled: group not defined |

**Lessons** (from rules that failed on 2+ slides in the source)
1. Write each title from the printed figures before choosing a chart; all five source slides had topic titles.
2. Keep board charts zero-based and single-axis; the source's dual-axis chart with a truncated axis failed.
3. Define any group ("Chinese brands") in the deck before it appears in a title.
4. Put the coverage and estimate status in the headline number, not only the footnote.
5. Fill the ask's what/how much/return/when/who/risk before Gate A, not after.

Paste these five lessons in with the next deck.
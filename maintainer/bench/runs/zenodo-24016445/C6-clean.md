I ran the QUARTERMASTER gates on the five source slides. The deck has five main slides, with the detail left to notes and an appendix list. Three numbers need your input before the board sees it: the board decision, the definition of "Chinese brands", and the monthly series.

## The deck

### Slide 1
```
title:        Mexico's market is broadly stable; plan on flat volumes until year-on-year data shows growth
so_what:      Plan on flat volumes now, and re-test once a same-period prior-year comparison exists.
relationship: Governing thought (answer first)
pattern:      pillars
focal:        Top line: "plan on flat volumes"
visual:
  - top: Mexico's market is broadly stable; plan on flat volumes until year-on-year data shows growth | focal
  - pillar: Size | €33.59bn estimated retail value and 1,226,671 vehicles, Jan–Sep 2026
  - pillar: Trend | Units −1.4% and estimated value +3.3%, January to September (two observations, not a growth rate)
  - pillar: Brands | Nissan leads on value (13.3%) and units (16.1%); top 10 brands hold 69% of units
  - pillar: Outlook | No sustained acceleration; the Chinese-brand plateau is a scenario, not a forecast
side:         none
chart_data:   none
numbers:      €33.59bn | EUR bn | estimated retail sales value | Jan–Sep 2026 | p.5
              1,226,671 | units | vehicle sales within dataset coverage | Jan–Sep 2026 | p.5
              −1.4% | % | units, Jan→Sep | Jan–Sep 2026 | p.12
              +3.3% | % | estimated retail value, Jan→Sep | Jan–Sep 2026 | p.12
              13.3% | % of estimated value | Nissan | Jan–Sep 2026 | p.8 (4,479.0 ÷ 33,590 = 13.33%)
              16.1% | % of units | Nissan | Jan–Sep 2026 | p.8 (197,080 ÷ 1,226,671 = 16.07%)
              69% | % of units | top 10 brands | Jan–Sep 2026 | p.8 (847,486 ÷ 1,226,671 = 69.1%)
source:       Kartashov, Market Atlas: Mexico 2026, Zenodo 24016445 (2026-11-06), pp. 5, 8, 12, 30
notes:        Monetary figures are estimated retail values, not reported revenue. Coverage is undefined (see DATA NEEDED).
```

### Slide 2
```
title:        Mexico's automotive market was worth an estimated €33.59bn in January–September 2026
so_what:      Use €33.59bn as the Jan–Sep 2026 base. It is an estimate of retail value, not reported revenue.
relationship: One number that matters
pattern:      big-number
focal:        €33.59bn
visual:
  - number: €33.59bn | Estimated retail sales value, Jan–Sep 2026 | focal
  - compare: 1,226,671 vehicles within dataset coverage
  - compare: €27,382 sales-weighted estimated value per vehicle
  - line: 60 brands across 31 automotive groups
side:         none
chart_data:   none
numbers:      €33.59bn | EUR bn | estimated retail sales value | Jan–Sep 2026 | p.5
              1,226,671 | units | vehicle sales within dataset coverage | Jan–Sep 2026 | p.5
              €27,382 | EUR per vehicle | sales-weighted estimate | Jan–Sep 2026 | p.5
                (check: 33.59bn ÷ 1,226,671 = €27,389; with 33.585–33.595bn rounding, range €27,379–27,387; printed €27,382 reconciles)
              60 brands / 31 groups | count | p.5
source:       Kartashov, Market Atlas: Mexico 2026, Zenodo 24016445 (2026-11-06), p. 5
notes:        [DATA NEEDED: what "within dataset coverage" includes (geography, channels, brands in scope)]
```

### Slide 3
```
title:        Units fell 1.4% from January to September while estimated value rose 3.3%
label:        Change, January → September 2026 (price measures are estimates)
so_what:      Volumes are flat. The value gain is estimated and does not show market growth.
relationship: Change between two points
pattern:      chart
focal:        Estimated value bar (+3.3%)
visual:
  - bar: Units | −1.4%
  - bar: Estimated value | +3.3% | focal
  - bar: Value per vehicle | +4.8%
side:
  - range: Monthly units 126,664–140,929 | p.12
  - caveat: Two observations, not a year-on-year rate | p.12
  - gap: Value minus units = 4.7 pp (3.3 − (−1.4))
chart_data:   type=bar; unit=% change Jan→Sep 2026; highlight=Estimated value; Units=-1.4; Estimated value=3.3; Value per vehicle=4.8; diff=Units>Estimated value:+4.7 pp
numbers:      −1.4% | % | units, Jan→Sep | Jan–Sep 2026 | p.12
              +3.3% | % | estimated retail value, Jan→Sep | Jan–Sep 2026 | p.12
              +4.8% | % | value per vehicle (approximately) | Jan–Sep 2026 | p.12
                (check: 1.033 ÷ 0.986 − 1 = 4.77%; matches printed ~4.8%)
              4.7 pp | pp | gap value vs units | Jan–Sep 2026 | calc: 3.3 − (−1.4)
              126,664–140,929 | units per month | range | Jan–Sep 2026 | p.12
source:       Kartashov, Market Atlas: Mexico 2026, Zenodo 24016445 (2026-11-06), p. 12
notes:        Do not call this growth. The source says the Jan→Sep comparison is not a year-on-year rate. [DATA NEEDED: monthly units and EUR value Jan–Sep 2026, for a trend chart; the source's p.6 chart is dual-axis and its values cannot be read exactly.]
```

### Slide 4
```
title:        Nissan leads on value and units; the top 10 brands hold 69% of units
label:        Share of estimated retail value, Jan–Sep 2026 (%)
so_what:      Benchmark against Nissan. The other 50 brands share the remaining 31% of units.
relationship: Ranking
pattern:      chart
focal:        Nissan bar (13.33%)
visual:
  - bar: Nissan | 13.33% | focal
  - bar: Chevrolet | 9.86%
  - bar: Toyota | 8.99%
  - bar: Volkswagen | 6.95%
  - bar: Mazda | 5.70%
  - bar: KIA | 5.60%
  - bar: Ford | 5.42%
  - bar: BYD | 4.27%
  - bar: Ram | 3.19%
  - bar: Honda | 2.79%
side:
  - units: Nissan holds 16.07% of units (197,080)
  - concentration: Top 10 hold 66.1% of value and 69.1% of units
  - outlier: Ford has 3.16% of units but 5.42% of value (ASP €46,960)
chart_data:   type=bar; unit=% of estimated value; highlight=Nissan; Nissan=13.33; Chevrolet=9.86; Toyota=8.99; Volkswagen=6.95; Mazda=5.70; KIA=5.60; Ford=5.42; BYD=4.27; Ram=3.19; Honda=2.79
numbers:      13.33% | % of value | Nissan | Jan–Sep 2026 | p.8 (4,479.0 ÷ 33,590 = 13.33%)
              16.07% | % of units | Nissan | Jan–Sep 2026 | p.8 (197,080 ÷ 1,226,671)
              69.1% | % of units | top 10 | Jan–Sep 2026 | p.8 (847,486 ÷ 1,226,671)
              66.1% | % of value | top 10 | Jan–Sep 2026 | p.8 (22,204.6 ÷ 33,590)
              5.42% | % of value | Ford | Jan–Sep 2026 | p.8 (1,821.9 ÷ 33,590)
              €46,960 | EUR per vehicle | Ford | Jan–Sep 2026 | p.8
source:       Kartashov, Market Atlas: Mexico 2026, Zenodo 24016445 (2026-11-06), p. 8
notes:        The source table is ranked by money value. Full table with all measures is in the source appendix [DATA NEEDED: appendix table not in this export]. The source did not explain Ford's high value-per-unit.
```

### Slide 5
```
title:        Mexico's market shows no sustained acceleration; year-on-year data is needed before assuming growth
so_what:      Plan on flat volumes. Decide on growth only after a same-period prior-year comparison is available.
relationship: Reasons or actions under one claim
pattern:      pillars
focal:        Decision pillar
visual:
  - top: Mexico's market shows no sustained acceleration; year-on-year data is needed before assuming growth
  - pillar: Volumes | Monthly units stay within 126,664–140,929 with no continuous upward trend
  - pillar: Chinese brands (scenario) | Value share 15.00% in Q1, 15.91% in Q2, 15.34% in Q3; a plateau that may persist, or decline if exits are not absorbed
  - pillar: Decision | [DATA NEEDED: board decision, what it commits, amount, expected return, timing, owner, main risk] | focal
side:         none
chart_data:   none
numbers:      126,664–140,929 | units per month | range | Jan–Sep 2026 | p.12
              15.00% / 15.91% / 15.34% | % of value | Chinese brands, Q1 / Q2 / Q3 2026 | p.30 (range +0.91 pp; −0.57 pp)
source:       Kartashov, Market Atlas: Mexico 2026, Zenodo 24016445 (2026-11-06), pp. 12, 30
notes:        The plateau is a scenario from nine months of data. It does not establish the long-term share trend or the timing of brand exits. [DATA NEEDED: which brands count as "Chinese brands", and the quarterly table behind the Q1–Q3 shares.]
```

## Presenter note
- **Opening line:** "Mexico's automotive market was broadly stable from January to September 2026: units down 1.4%, estimated value up 3.3%."
- **Three key points:** (1) the market is about €33.59bn at estimated retail value; (2) volumes are flat, and the value gain is an estimate; (3) Nissan leads, and the top 10 brands hold 69% of units.
- **Ask:** [DATA NEEDED: the decision, with what, how much, return, when, who and main risk.]
- **Likely board questions:**
  - Is this year-on-year? No. It is January to September only, so the prior-year comparison is needed.
  - How reliable are the value estimates? The source calls them estimates and does not document the method.
  - Is the 3.3% value rise price or mix? The source does not split it.
  - What is in "Chinese brands", and what drives the 15% share?
  - Why does Ford's value share exceed its unit share?

## Working notes

**Gate summary**
- **Gate A (story):** FAIL, 1 blocking. The source's outlook title, "a plateau and possible consolidation", overclaimed. "Consolidation" has no support, and the source says the share "could decline" only if exits are not absorbed. Fixed in round 1 and passed.
- **Gate B (words + evidence):** OPEN, 1 blocking. "Chinese brands" is undefined, and the quarterly table behind the Q1–Q3 shares is not in the export. Shown as DATA NEEDED. This stays open until you supply it.
- **Gate C (polish):** PASS after fixes.

**Findings (source slide | severity | issue | fix)**
- S5 | blocking | title overclaims ("plateau", "consolidation") | rewritten to the source's conditional wording
- S5 | blocking | "Chinese brands" undefined | DATA NEEDED; labelled "scenario"
- S2 | fix | monthly values not printed; readable only as estimates | removed from main deck; DATA NEEDED
- S2 | fix | dual axes (units vs EUR) | removed; use two panels if reintroduced
- S1, S3, S4 | fix | topic titles ("Market snapshot", "Brands", "Market dynamics: key observations") | action titles
- S4 | fix | "Value depends on volumes, mix and exchange rates" states drivers the source does not decompose | removed
- S1 | fix | "within dataset coverage" undefined | DATA NEEDED
- S3 | fix | 10-column table; mixed units (€m on p.8, €bn on p.5) | chart; standardised to €bn and %
- S5 | fix | orange line as a second accent | one accent only
- All | fix | no governing thought or ask | added slides 1 and 5

**Number ledger (checks)**
- €27,382 vs €33.59bn ÷ 1,226,671: reconciles within rounding.
- Brand value shares: Nissan 4,479.0 ÷ 33,590 = 13.33% ✓; sum of top 10 = 66.10% ✓.
- Brand unit shares: sum of top 10 = 69.10% ✓; top 10 units 847,486 ÷ 1,226,671 ✓.
- Unit share of brands 11–60: 379,185 ÷ 1,226,671 = 30.9%, rounded to 31%.
- Value per vehicle: 1.033 ÷ 0.986 − 1 = 4.77% ≈ 4.8% ✓.
- Chinese brands: +0.91 pp (Q1→Q2), −0.57 pp (Q2→Q3).
- Ford: 1,821.9 ÷ 33,590 = 5.42% ✓.
- Ranking on p.8 is sorted by money value ✓.

**Assumptions**
- Five main slides, since no length was given. Pre-read format, so the 80-word budget applies. The source has no template, so I used the default format rules.
- The "plan on flat volumes" recommendation in slides 1 and 5 is mine, not the source's. Confirm it or change it.
- Outside facts: none used, so there is no UNVERIFIED list.

**[DATA NEEDED]**
1. Board decision: what, how much, return, timing, owner, main risk.
2. Definition of "Chinese brands" and the quarterly table behind the Q1–Q3 shares.
3. Monthly units and EUR value, Jan–Sep 2026, for a trend chart.
4. Meaning of "within dataset coverage".
5. Prior-year Jan–Sep 2025 comparison, needed to test for growth.
6. Source appendix table with all brand measures.

## Lessons
1. Check title hooks against evidence before Gate A. Four of five source titles were topics.
2. Do not state drivers (price, mix, FX) unless the source decomposes them.
3. Copy the source's conditional wording ("could", "scenario") into outlook titles.
4. Do not chart values that only appear in an image. Mark them DATA NEEDED first.
5. Define every grouped label ("Chinese brands", "coverage") on the slide where it is used.

## Questions for you (4)
1. Who decides, and what decision do you want from the board?
2. Is the deck pre-read or live? I assumed pre-read with five main slides.
3. Do you have the prior-year Jan–Sep 2025 data, so we can test growth?
4. Which brands count as "Chinese brands", and can you share the quarterly table?
I read QUARTERMASTER.md and the five source pages (`input.md` plus `zenodo-24016445/slide-1.png` to `slide-5.png`). The image paths in `input.md` don't resolve, but these files show the same slides. I ran the process: storyline, then three gates, with fixes applied between them. Nothing is invented; gaps are marked `[DATA NEEDED]`.

**Assumptions:** 6 main slides (the length wasn't given, so I used the 5–7 default). Pre-read, so up to 80 words per slide. The board is planning Mexico volume. Q1–Q3 means Jan–Mar, Apr–Jun, Jul–Sep.

## Deck (main)

```
### Slide 1
title:        Mexico's 2026 volumes are flat; plan on stable volume, not growth
so_what:      The board should plan Mexico on flat volume, not a growth case
relationship: Governing thought (answer first)
pattern:      text-rows
focal:        Volume row (units -1.4%, value +3.3%)
visual:
  - row: Market | 1,226,671 vehicles and an estimated €33.6bn at retail, Jan–Sep 2026 (dataset coverage [DATA NEEDED: what the dataset includes]) | focal=no
  - row: Volume | Units fell 1.4% from January to September; monthly sales stayed between 126,664 and 140,929 | focal=yes
  - row: Value | Estimated retail value rose 3.3%; average value per vehicle rose about 4.8% | focal=no
  - row: Brands | Top 10 brands hold 66% of estimated value; Nissan leads with 13.3% | focal=no
  - row: Outlook | Chinese brands held 15.0–15.9% value share in Q1–Q3; exits could lower it | focal=no
  - row: Ask | [DATA NEEDED: decision, amount, return, timing, owner] | focal=no
side:         none
chart_data:   none
numbers:      1,226,671 | vehicles | units | Jan–Sep 2026 | printed p5
              €33.59bn | EUR | estimated retail value | Jan–Sep 2026 | printed p5
              -1.4% units; +3.3% value | Jan to Sep | printed p12
              +4.8% value per vehicle | Jan to Sep | printed p12 (check: 1.033 ÷ 0.986 − 1 = +4.77%)
              66% top-10 value share | calc: 22,204.6 ÷ 33,590 = 66.10%
              13.3% Nissan value share | printed p8 (13.33%)
              15.0–15.9% Chinese brands | Q1–Q3 | printed p30
source:       Zenodo 24016445 (2026-11-06), pp. 5, 6, 8, 12, 30. Jan vs Sep is a two-point comparison, not year-on-year. Values are estimates.
notes:        Opening line: "Volumes are flat through September, and value is rising faster than units, so we should plan on volume, not growth."
```

```
### Slide 2
title:        Jan–Sep 2026: 1.23M vehicles in the dataset, an estimated €33.6bn at retail
so_what:      The market is large, and the value figure is an estimate that depends on dataset scope
relationship: One number that matters
pattern:      big-number
focal:        €33.6bn (accent)
visual:
  - number: €33.6bn | estimated retail value, Jan–Sep 2026 | focal
  - compare: 1,226,671 vehicles | average €27,382 per vehicle (sales-weighted)
  - line: Dataset coverage: [DATA NEEDED: which vehicles and sellers are included, and what share of the Mexican market that is]
side:         none
chart_data:   none
numbers:      €33.59bn | EUR | estimated retail value | Jan–Sep 2026 | printed p5
              1,226,671 | vehicles | units | Jan–Sep 2026 | printed p5
              €27,382 | EUR per vehicle | sales-weighted estimated value | Jan–Sep 2026 | printed p5 (check: 33.59bn ÷ 1,226,671 = €27,383, within rounding)
              60 brands / 31 automotive groups | printed p5
source:       Zenodo 24016445 (2026-11-06), p. 5. Values are estimates.
notes:        The source headline says "within dataset coverage," so I kept that scope in the title. Do not read it as the whole market until coverage is confirmed.
```

```
### Slide 3
title:        Between January and September, units fell 1.4% while estimated value rose 3.3%
so_what:      Value is growing faster than volume, so revenue planning should not assume a volume-led market
relationship: Change between two points
pattern:      panels
focal:        Value panel (+3.3%)
visual:
  - panel: 1 | Units
    - stat: -1.4% | vehicles, January to September | 126,664–140,929 (monthly range)
  - panel: 2 | Estimated retail value
    - stat: +3.3% | EUR, January to September | focal
  - panel: 3 | Average value per vehicle
    - stat: +4.8% | EUR, January to September (approximate)
  - how: Value moves with volume, model mix and exchange rates. The source gives no breakdown of these drivers.
side:         none
chart_data:   none
numbers:      -1.4% | % | units | Jan to Sep | printed p12
              +3.3% | % | estimated value | Jan to Sep | printed p12
              +4.8% | % | value per vehicle | Jan to Sep | printed p12 (calc: 1.033 ÷ 0.986 − 1 = +4.77%, consistent)
              126,664 and 140,929 | vehicles | monthly low and high | Jan–Sep | printed p12
source:       Zenodo 24016445 (2026-11-06), p. 12. Two-point comparison, not a year-on-year rate. Price-related measures are estimates.
notes:        Do not describe the -1.4% as a trend. The source says the Jan-to-Sep comparison is two observations. Year-on-year needs 2025 data (see the appendix).
```

```
### Slide 4
title:        Top 10 brands hold 66% of estimated value; Nissan leads with 13.3%
so_what:      Value is concentrated among the leaders, and Nissan is the largest brand on both units and value
relationship: Ranking
pattern:      chart
focal:        Nissan bar (accent)
visual:
  - chart: Value share by brand, top 10, sorted | 13.33% Nissan | 9.86% Chevrolet | 8.99% Toyota | … | focal=Nissan
side:
  - point: Units | Nissan has 16.07% of units, the largest share
  - point: Ford | 5.42% of value from 3.16% of units; ASP €46,960 vs €27,382 market average
  - point: Top 10 | 66.1% of value (sum of printed shares); €22.2bn of €33.6bn
chart_data:   type=bar; unit=% of estimated value, Jan–Sep 2026; highlight=Nissan; Nissan=13.33; Chevrolet=9.86; Toyota=8.99; Volkswagen=6.95; Mazda=5.70; KIA=5.60; Ford=5.42; BYD=4.27; Ram=3.19; Honda=2.79
numbers:      13.33% Nissan value share | printed p8 (check: 4,479.0 ÷ 33,590 = 13.33%)
              16.07% Nissan unit share | printed p8
              66.1% top-10 value share | calc: 22,204.6 ÷ 33,590 = 66.10%
              €22.2bn top-10 value | calc: sum of 10 money values = €22,204.6m
              5.42% Ford value share; 3.16% unit share | printed p8 (calc: 5.42 ÷ 3.16 = 1.7×)
              €46,960 Ford ASP | printed p8 (check: 1,821.9m ÷ 38,796 = €46,961, rounding)
              €27,382 market average | printed p5
source:       Zenodo 24016445 (2026-11-06), p. 8, Jan–Sep 2026. Values are estimates.
notes:        Ranked by value. The full table with units and ASP is in appendix A2. The source extract covers only 10 of 60 brands.
```

```
### Slide 5
title:        Chinese brands held 15.0–15.9% of value in Q1–Q3; exits could lower it
so_what:      The Chinese-brand share has been steady so far; it falls only if exiting brands' sales are not absorbed
relationship: Change over time (scenario)
pattern:      chart
focal:        Chinese-brand line (accent)
visual:
  - chart: Chinese-brand value share by quarter, 2026 | Q1 15.00% | Q2 15.91% | Q3 15.34% | focal=line
side:
  - point: Scenario, not forecast | the source says the series does not set the long-term trend or exit timing
  - point: Group definition | [DATA NEEDED: which brands count as Chinese]
  - point: Coverage | three quarters of data only
chart_data:   type=line; unit=% of estimated value; x=Q1,Q2,Q3; Chinese brands=15.00,15.91,15.34; highlight=Chinese brands; diff=Q2>Q3:-0.57 pp; y-axis 0–20%
numbers:      15.00% Q1, 15.91% Q2, 15.34% Q3 | % value share | printed p30
              -0.57 pp | Q2 to Q3 | calc: 15.34 − 15.91
              +0.91 pp | Q1 to Q2 | calc: 15.91 − 15.00 (range 0.91 pp)
source:       Zenodo 24016445 (2026-11-06), p. 30. Scenario based on nine months of data.
notes:        Zero-based axis (0–20%) so the change looks as small as it is. The source title said "plateau and possible consolidation." I dropped both: "consolidation" is not defined and the plateau is a scenario.
```

```
### Slide 6
title:        Board ask: plan Mexico on stable volume, not a growth case
so_what:      The board approves a decision with a defined amount, return, timing, owner and risk
relationship: The ask
pattern:      text-rows
focal:        Main risk row
visual:
  - row: What | [DATA NEEDED: the decision the board is asked to take]
  - row: How much | [DATA NEEDED: amount and basis]
  - row: Return | [DATA NEEDED: expected return and how it is measured]
  - row: When | [DATA NEEDED: decision date and rollout timing]
  - row: Who | [DATA NEEDED: accountable owner]
  - row: Main risk | Chinese-brand exits could lower the combined share if other brands do not absorb their sales (source p. 30) | focal
side:         none
chart_data:   none
numbers:      none (the source gives no ask figures)
source:       Zenodo 24016445 (2026-11-06), p. 30 (risk). All other fields need the owner's input.
notes:        The source has no decision. The framing is my assumption; confirm it before circulation.
```

## Appendix

```
### Appendix A1
title:        Monthly units stayed between 126,664 and 140,929 from January to September
so_what:      Monthly volumes show no sustained upward trend
relationship: Range
pattern:      text-rows
focal:        Range row
visual:
  - row: Range | Low 126,664 and high 140,929 vehicles (source p. 12) | focal
  - row: Monthly values | [DATA NEEDED: monthly units and EUR values, Jan–Sep, as printed in a source table]
side:         none
chart_data:   none [DATA NEEDED: monthly units and EUR values, Jan–Sep, as printed in a source table]
numbers:      126,664 | vehicles | monthly low | Jan–Sep | printed p12
              140,929 | vehicles | monthly high | Jan–Sep | printed p12
source:       Zenodo 24016445 (2026-11-06), pp. 6, 12.
notes:        The original dual-axis chart is removed. Its monthly values were read from the image (estimated, not printed), and its EUR axis started at 3.2 (truncated). When printed values exist, use two zero-based column charts, one for units and one for EUR.
```

```
### Appendix A2
title:        Nissan leads the top 10 on units (197,080) and estimated value (€4,479m)
so_what:      The full brand measures behind slide 4
relationship: Exact values
pattern:      table
focal:        Nissan row (accent)
visual:
  - header: Rank | Brand | Units | Value €m | Value share | Unit share | ASP €
  - row: 1 | Nissan | 197,080 | 4,479.0 | 13.33% | 16.07% | 22,727   (highlight)
  - row: 2 | Chevrolet | 137,457 | 3,313.2 | 9.86% | 11.21% | 24,103
  - row: 3 | Toyota | 94,278 | 3,019.9 | 8.99% | 7.69% | 32,032
  - row: 4 | Volkswagen | 100,329 | 2,333.6 | 6.95% | 8.18% | 23,260
  - row: 5 | Mazda | 78,654 | 1,913.5 | 5.70% | 6.41% | 24,328
  - row: 6 | KIA | 82,046 | 1,880.8 | 5.60% | 6.69% | 22,924
  - row: 7 | Ford | 38,796 | 1,821.9 | 5.42% | 3.16% | 46,960
  - row: 8 | BYD | 51,011 | 1,434.4 | 4.27% | 4.16% | 28,120
  - row: 9 | Ram | 39,003 | 1,070.4 | 3.19% | 3.18% | 27,443
  - row: 10 | Honda | 28,832 | 937.9 | 2.79% | 2.35% | 32,531
side:         none
chart_data:   none
numbers:      Top 10 units 847,486 | 69.09% of 1,226,671 (calc; printed unit shares sum to 69.10%, rounding)
              Top 10 value €22,204.6m | 66.10% of €33,590m (calc)
source:       Zenodo 24016445 (2026-11-06), p. 8. Values are estimates. Brands and groups are as reported in the source.
notes:        ASPs spot-checked against money ÷ units for Nissan, Chevrolet, Toyota, Ford, Honda, Ram; all within rounding.
```

```
### Appendix A3
title:        Value figures are estimates; the Jan–Sep comparison is not a growth rate
so_what:      Board members need the scope and basis before they rely on any value figure
relationship: Caveats
pattern:      text-rows
focal:        Year-on-year row
visual:
  - row: Coverage | [DATA NEEDED: what "dataset coverage" includes and what share of the market it covers]
  - row: Value basis | Estimated retail value; [DATA NEEDED: estimation method]
  - row: Currency | [DATA NEEDED: whether values were converted to EUR, and the rate and date used]
  - row: Year-on-year | [DATA NEEDED: Jan–Sep 2025 units and value, so a year-on-year rate can be calculated] | focal
  - row: Chinese brands | [DATA NEEDED: list of brands counted as Chinese, and whether the share uses the same metric as the brand table]
  - row: Source | Zenodo 24016445 (2026-11-06), pp. 5, 6, 8, 12, 30
side:         none
chart_data:   none
numbers:      none
source:       Zenodo 24016445 (2026-11-06).
notes:        Every row above is a question a board member is likely to ask.
```

## Presenter note

- **Opening line:** "Volumes are flat through September, and value is rising faster than units. We should plan on volume, not growth."
- **Key points:**
  1. Volume is flat: units are -1.4% from January to September, within a 126,664–140,929 monthly range.
  2. Value is up 3.3%, and average value per vehicle is up about 4.8%. The source does not split out the drivers.
  3. Concentration and risk: the top 10 brands hold 66% of value. Chinese brands held 15.0–15.9% in Q1–Q3, and exits could lower that.
- **Ask:** [DATA NEEDED: decision, amount, return, timing, owner].
- **Likely board questions:**
  1. "Is this year-on-year?" No. It is a January-to-September comparison. Year-on-year needs 2025 data.
  2. "Is this the whole market?" [DATA NEEDED: dataset coverage].
  3. "How reliable are the values?" They are estimates. [DATA NEEDED: method].
  4. "Which brands are Chinese?" [DATA NEEDED: brand list].
  5. "What do we get for the money?" [DATA NEEDED: return].

## Working notes

**Gate summary**
- **Gate A (story): FAIL, then PASS in round 1.** Blocking: the source slide 5 title "a plateau and possible consolidation" overclaimed. Rewritten to "exits could lower it." Fixes: topic-only titles replaced; the monthly chart without a so-what moved to the appendix; a missing decision marked as `[DATA NEEDED]`.
- **Gate B (words and evidence): FAIL, then PASS in round 1 except one open item.** Blocking: (a) monthly values existed only as chart readings (estimated), and the EUR axis was truncated at 3.2. Chart removed to appendix A1. (b) "Vehicle sales within dataset coverage" had an unknown scope. Title now says "in the dataset", and coverage is `[DATA NEEDED]`. (c) "Chinese brands" is undefined. Still open. Arithmetic checks all pass (see ledger).
- **Gate C (polish): PASS in round 1.** Removed the source's author footer, the section tags, and the page numbers, which are template items. Numbers unified to `1,226,671`, `€33.6bn` and `13.3%` (titles), with `13.33%` in the table. Dual axis removed. 7-column table moved to appendix.

**Assumptions:** 6 main slides, pre-read format. Governing thought assumes a planning decision. Q1–Q3 mapped to calendar quarters. No outside data used, so no web checks were needed. Brand nationality is not used in the deck.

**Open issues (need your data)**
1. The ask: decision, amount, return, timing, owner (slide 6).
2. Dataset coverage (slides 2 and A3).
3. Estimation method, and whether values were converted to EUR (A3).
4. Jan–Sep 2025 for a year-on-year rate (slides 1, 3, A3).
5. The Chinese-brand list, and whether the 15% share uses the same metric as the brand table (slides 5, A3).
6. Monthly values as printed in a table (A1).

**UNVERIFIED:** none used. If you add brand nationality, for example that BYD is the only Chinese-owned brand in the top 10, check it first.

**Number ledger**

| Number | Slide | Source | Check |
|---|---|---|---|
| 1,226,671 vehicles | 1, 2 | p. 5 printed | 9 × 126,664 ≤ total ≤ 9 × 140,929 ✓ |
| €33.59bn | 1, 2 | p. 5 printed | 33.59bn ÷ 1,226,671 = €27,383 ✓ vs €27,382 |
| -1.4% units, +3.3% value | 1, 3 | p. 12 printed | value/vehicle: 1.033 ÷ 0.986 − 1 = +4.77% ≈ +4.8% ✓ |
| 126,664–140,929 | 1, 3, A1 | p. 12 printed | — |
| Top-10 value 66% | 1, 4, A2 | p. 8 shares | 22,204.6 ÷ 33,590 = 66.10% ✓ |
| Top-10 units | A2 | p. 8 | 847,486 ÷ 1,226,671 = 69.09% vs printed sum 69.10% (rounding) ✓ |
| Nissan 13.33% | 4, A2 | p. 8 | 4,479.0 ÷ 33,590 = 13.33% ✓ |
| Ford ASP €46,960 | 4, A2 | p. 8 | 1,821.9m ÷ 38,796 = €46,961 ✓ |
| Ford 5.42% value vs 3.16% units | 4 | p. 8 | 5.42 ÷ 3.16 = 1.7× |
| Chinese share Q1–Q3 | 1, 5 | p. 30 printed | Q2 − Q3 = −0.57 pp ✓ |

## Lessons (paste into the next deck)

1. Never read chart values off an image. Get a printed table first, or the chart is `DATA NEEDED`.
2. At Gate B, check every value axis starts at zero and that there are no dual axes.
3. Scope every headline total (for example "within dataset coverage") before Gate A.
4. Say "between X and Y" for two-point comparisons. Use "growth" only when there is a year-on-year base.
5. At Gate C, strip template items (author footers, section tags) from the source before using it in a board deck.
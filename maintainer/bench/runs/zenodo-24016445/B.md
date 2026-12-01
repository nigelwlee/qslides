# Board deck B: Mexico automotive market, Jan-Sep 2026

Source deck: Zenodo record 24016445, "Market Atlas: Mexico 2026" (Oleksii Kartashov, 6 Nov 2026), 5 slides from original pages 5, 6, 8, 12, 30. Process per QUARTERMASTER.md.

## 1. Gate summary

| Gate | Round 1 | Round 2 | Status |
|---|---|---|---|
| A: Storyline critic | FAIL: topic titles on slides 1-4 (horizontal read fails); no governing thought or decision; "value outpaces units" and "plateau" stated from two points or a scenario; board questions on growth and the ask unanswered | FAIL: items 1-7 now pass. Item 8 still open: the ask's cost, return, timing and owner are not in the source | FAIL after 2 rounds. Open issues listed in section 6 |
| B: Number checker | FAIL: title figures (-1.4%, +3.3%, 15.00-15.91%) lacked a recomputable basis; top-10 unit share rounding (69.09% vs 69.10%) unexplained; monthly chart values not in source | PASS, with 3 figures marked UNVERIFIABLE (quoted from source, cannot be recomputed from primary data) | PASS (2 rounds) |
| C: Formatter | FAIL: dual axis with truncated right axis; 10-row table (density breach); two accents (teal and orange) plus teal on every KPI; mixed number formats ("1 226 671", "197,080", "€27 382"); page numbers and footers from the original (5 / 32) | PASS against the defaults. Your template was not provided, so the defaults below apply | PASS (2 rounds) |

Gate B check against the 5 mechanical rules:
- Parts to totals: top-10 value 22,204.6 / 33,590 = 66.10%. Top-10 units 847,486 / 1,226,671 = 69.09%. Summed rounded shares give 69.10%, a 0.01 pp rounding gap.
- Shares: each brand's value share and unit share recomputes to the source within 0.01 pp.
- ASP: each brand ASP recomputes within EUR 1. Market ASP 33.59bn / 1,226,671 = EUR 27,383 against EUR 27,382 stated; within rounding of the EUR 33.59bn figure.
- Growth: (1.033 / 0.986) - 1 = +4.77%, matches the stated "approximately 4.8%".
- Range: 140,929 - 126,664 = 14,265 units.
- Quarter changes: Q1 to Q2 +0.91 pp; Q2 to Q3 -0.57 pp.

## 2. Assumptions

- A1 (decision, not in source): the board's decision is the planning stance for Mexico. Proposed: adopt a flat base case until year-on-year data shows growth. The deck is built on this and must be confirmed.
- A2 (audience): board pre-read, about 7 slides. Brief questions were not answered and no one was available to answer them, so these are assumed.
- A3 (source): all figures come from the Zenodo atlas. The underlying dataset and its provider are not named in the input, so source lines cite the atlas (record and date), not the primary dataset.
- A4 (scope): "sales" means vehicle sales within the dataset's coverage (60 brands, 31 automotive groups), not the total Mexican market. The coverage share is not given.
- A5 (currency): values are in EUR as stated. The exchange rate and conversion basis are not given.
- A6 (period): January-September 2026 only. The source says this is not a year-on-year comparison. No prior-year data is in the input.
- A7 (reuse): I assumed reuse of the atlas in board materials is permitted. The Zenodo licence is not in the input.
- A8 (Chinese brands): the brands classed as "Chinese" are not listed in the source. No brand is assumed to be Chinese except where the source names one.

## 3. Ledger (every number in the deck)

| # | Value | Unit | Metric | Period | Source | Status |
|---|---|---|---|---|---|---|
| 1 | 1,226,671 | vehicles | Sales within dataset coverage | Jan-Sep 2026 | p.5 | Stated |
| 2 | 33.59bn | EUR | Estimated retail sales value | Jan-Sep 2026 | p.5 | Stated |
| 3 | 27,382 | EUR/vehicle | Sales-weighted estimated value per vehicle | Jan-Sep 2026 | p.5 | Recomputed (27,383, rounding) |
| 4 | 60 / 31 | count | Brands / automotive groups | 2026 | p.5 | Stated |
| 5 | 126,664 / 140,929 | vehicles per month | Monthly min / max | Jan-Sep 2026 | p.12 | Stated; months not given |
| 6 | -1.4% | % | Units, Jan vs Sep | Jan-Sep 2026 | p.12 | UNVERIFIABLE (monthly series not in input) |
| 7 | +3.3% | % | Estimated value, Jan vs Sep | Jan-Sep 2026 | p.12 | UNVERIFIABLE (as above) |
| 8 | +4.8% | % | Value per vehicle, Jan vs Sep | Jan-Sep 2026 | p.12 | Recomputed: 1.033 / 0.986 - 1 = +4.77% |
| 9 | 16.07% / 13.33% | % of units / value | Nissan | Jan-Sep 2026 | p.8 | Recomputed (16.066 / 13.334) |
| 10 | 66.10% | % of value | Top-10 brands | Jan-Sep 2026 | p.8 | Derived: 22,204.6 / 33,590 |
| 11 | 69.09% | % of units | Top-10 brands | Jan-Sep 2026 | p.8 | Derived: 847,486 / 1,226,671 |
| 12 | 46,960 | EUR/vehicle | Ford ASP | Jan-Sep 2026 | p.8 | Recomputed (46,961, rounding) |
| 13 | 15.00% / 15.91% / 15.34% | % of value | Chinese brands, Q1 / Q2 / Q3 | 2026 | p.30 | UNVERIFIABLE (brand list not in input) |
| 14 | +0.91 / -0.57 | pp | Chinese-brand share, Q1-Q2 / Q2-Q3 | 2026 | p.30 | Derived from item 13 |
| 15 | 14,265 | vehicles | Monthly range (max - min) | Jan-Sep 2026 | p.12 | Derived |

Cross-slide consistency: 1.23M (title) = 1,226,671 (body); EUR 33.59bn is the same value everywhere; 16.07% and 13.33% appear identically in slides 1, 4 and the exec summary.

Formats used throughout: thousands with commas (1,226,671); currency with prefix (EUR 27,382, EUR 33.59bn); percentages with 2 decimals for shares and 1 decimal for changes; percentage points "pp".

---

## 4. Slide specs

### Slide 1: Executive summary (new; sources p.5, 8, 12, 30)
title:   Mexico's tracked market was broadly stable in Jan-Sep 2026; plan on a flat base case.
so_what: Plan Mexico on a flat volume base case until year-on-year data shows growth.
layout:  2-4 boxes (Size | Trend | Leaders | Outlook)
body:
- Size: 1,226,671 vehicles and EUR 33.59bn estimated value, Jan-Sep 2026
- Trend: monthly units ranged 126,664 to 140,929; no sustained rise
- Value: Jan to Sep, units -1.4% while estimated value +3.3% (two points, not year-on-year)
- Leaders: Nissan holds 16.07% of units and 13.33% of value
- Outlook: Chinese-brand value share 15.00-15.91% in Q1-Q3; the plateau is a scenario
chart:   none
callout: Decision requested (slide 7): adopt flat base case; cost, return, timing and owner [DATA NEEDED]
numbers: 1,226,671 | vehicles | sales within coverage | Jan-Sep 2026; EUR 33.59bn | EUR | estimated value | Jan-Sep 2026; 126,664 / 140,929 | vehicles/month | min / max | Jan-Sep 2026; -1.4% / +3.3% | % | units / value, Jan to Sep | Jan-Sep 2026 (UNVERIFIABLE); 16.07% / 13.33% | % | Nissan units / value | Jan-Sep 2026; 15.00-15.91% | % of value | Chinese brands | Q1-Q3 2026 (UNVERIFIABLE)
source:  Zenodo 24016445, "Market Atlas: Mexico 2026" (O. Kartashov, 6 Nov 2026), pp. 5, 8, 12, 30
notes:   Mexico's tracked market was broadly stable over the first nine months. Until we have year-on-year data, we recommend planning on a flat base case.

### Slide 2: Market size (source p.5)
title:   Tracked sales were 1.23M vehicles and an estimated EUR 33.59bn in Jan-Sep 2026
so_what: These figures cover the dataset's 60 brands, not the total market; the board needs the coverage share to judge the scale.
layout:  2-4 boxes (four KPI tiles)
body:
- 1,226,671 vehicles sold within dataset coverage
- EUR 33.59bn estimated retail sales value
- EUR 27,382 sales-weighted estimated value per vehicle
- 60 brands in 31 automotive groups
- Coverage against total Mexican market: [DATA NEEDED: coverage share and total-market source]
chart:   none
callout: Average estimated value EUR 27,382 per vehicle
numbers: 1,226,671 | vehicles | sales within coverage | Jan-Sep 2026; EUR 33.59bn | EUR | estimated retail value | Jan-Sep 2026; EUR 27,382 | EUR/vehicle | sales-weighted estimate | Jan-Sep 2026; 60 / 31 | count | brands / groups | 2026
source:  Zenodo 24016445 (6 Nov 2026), p. 5. Underlying dataset: [DATA NEEDED: provider name and licence]
notes:   These are estimates of retail value within the dataset's coverage. They are not reported totals for the whole market.

### Slide 3: Monthly trend (source p.6, 12)
title:   Monthly units stayed between 126,664 and 140,929 with no sustained rise
so_what: Volume has been range-bound this year; a growth assumption needs year-on-year evidence we do not have yet.
layout:  chart+callout
body:
- Range over Jan-Sep: 126,664 to 140,929 vehicles a month (p.12)
- September volumes are close to January levels; monthly changes do not form a continuous trend (p.12)
- Year-on-year comparison needs Jan-Sep 2025 for the same months: [DATA NEEDED: Jan-Sep 2025 monthly units]
chart:   column, monthly vehicle units Jan-Sep 2026; x = month; y = vehicles, single axis from 0; highlight none; direct value labels; source dual axis removed. Data: [DATA NEEDED: monthly units Jan-Sep 2026]
callout: Range of 14,265 vehicles a month (126,664 to 140,929)
numbers: 126,664 | vehicles/month | minimum | Jan-Sep 2026; 140,929 | vehicles/month | maximum | Jan-Sep 2026; 14,265 | vehicles | range | Jan-Sep 2026 (derived)
source:  Zenodo 24016445 (6 Nov 2026), pp. 6, 12. Monthly values: [DATA NEEDED]
notes:   Monthly volume moved within a band of about 14,000 vehicles. It has not trended up this year.

### Slide 4: Brand leaders (source p.8)
title:   Nissan led the tracked market with 16.07% of units and 13.33% of estimated value
so_what: The market is concentrated: the top 10 brands hold two-thirds of value, so Nissan's position matters most for the view.
layout:  chart+callout
body:
- Top 10 brands: 66.10% of estimated value and 69.09% of units (derived from p.8)
- Ford: 5.42% of value on 3.16% of units; estimated value EUR 46,960 per vehicle against EUR 27,382 market average
- Ranked by estimated value; the full table with all measures is in the source appendix
chart:   sorted horizontal bar, top 10 brands by value share (%); x = % of value, zero baseline; highlight Nissan (accent), all others grey; direct labels with % values
callout: Top 10 brands: 66.10% of estimated value
numbers: 13.33% | % of value | Nissan | Jan-Sep 2026; 16.07% | % of units | Nissan | Jan-Sep 2026; 66.10% | % of value | top-10 brands | Jan-Sep 2026 (derived); 69.09% | % of units | top-10 brands | Jan-Sep 2026 (derived); EUR 46,960 | EUR/vehicle | Ford | Jan-Sep 2026; EUR 27,382 | EUR/vehicle | market | Jan-Sep 2026
source:  Zenodo 24016445 (6 Nov 2026), p. 8; market average p. 5
notes:   Nissan leads the ten largest brands on both value and units. Ford earns the highest value per vehicle among them.

### Slide 5: Units against value (source p.12)
title:   From January to September, units fell 1.4% while estimated value rose 3.3%
so_what: Value grew faster than volume, but this is a comparison of two months, not a trend or a year-on-year growth rate.
layout:  chart+callout
body:
- Units -1.4% and estimated retail value +3.3%, January vs September (p.12)
- Value per vehicle +4.8%, derived as 1.033 / 0.986 - 1
- The source says value depends on volumes, model mix and exchange rates; it does not split these drivers
- Year-on-year comparison: [DATA NEEDED: Jan-Sep 2025 units and EUR value]
chart:   horizontal bar, % change January to September; units -1.4% (red, negative), estimated value +3.3% (accent, highlight), value per vehicle +4.8% (grey); zero baseline; direct labels
callout: Value +3.3% against units -1.4%
numbers: -1.4% | % | units change | Jan vs Sep 2026 (UNVERIFIABLE: quoted from p.12); +3.3% | % | estimated value change | Jan vs Sep 2026 (UNVERIFIABLE: quoted from p.12); +4.8% | % | value per vehicle change | Jan vs Sep 2026 (derived +4.77%)
source:  Zenodo 24016445 (6 Nov 2026), p. 12. Price-related measures are estimates per the source.
notes:   Between January and September, units fell about 1.4 percent and estimated value rose about 3.3 percent. These are two points, not a growth rate.

### Slide 6: Chinese-brand value share (source p.30)
title:   Chinese-brand value share held between 15.00% and 15.91% in Q1-Q3 2026
so_what: The share has plateaued over three quarters; it falls only if exiting brands' sales are not taken up by other Chinese brands.
layout:  chart+callout
body:
- Share of estimated value: Q1 15.00%, Q2 15.91%, Q3 15.34% (p.30)
- The plateau is a scenario drawn from nine months of data; it does not establish the long-term trajectory or the timing of brand exits (p.30)
- If some brands exit and others do not absorb their sales, the combined share could decline (p.30)
- Brands included as Chinese: [DATA NEEDED: list of brands and their quarterly value]
chart:   column, Q1 / Q2 / Q3 2026 value share (%); zero baseline, y 0-20%; highlight none; direct labels 15.00%, 15.91%, 15.34%
callout: Quarter-on-quarter: +0.91 pp, then -0.57 pp
numbers: 15.00% / 15.91% / 15.34% | % of value | Chinese brands | Q1 / Q2 / Q3 2026 (UNVERIFIABLE: no brand list); +0.91 pp / -0.57 pp | pp | Q1-Q2 / Q2-Q3 | 2026 (derived)
source:  Zenodo 24016445 (6 Nov 2026), p. 30. Brand classification: [DATA NEEDED]
notes:   The Chinese-brand share has been steady at about 15 percent. The plateau is a scenario, not a forecast, and exits could reduce it.

### Slide 7: Decision requested (source pp.12, 30)
title:   Adopt a flat Mexico base case until year-on-year data confirms growth
so_what: The board confirms the planning stance and asks for year-on-year data before any growth assumption is made.
layout:  table (6 rows, key | value)
body:
- What: adopt a flat-volume base case for Mexico planning (assumption A1; to confirm)
- How much: [DATA NEEDED: budget or investment amount]
- Return: [DATA NEEDED: expected return and its basis]
- When: [DATA NEEDED: decision date and review date]
- Who: [DATA NEEDED: accountable owner]
- Main risk: only nine months are observed and there is no year-on-year comparison; the Chinese-brand share could fall if exits are not absorbed (p.30)
chart:   none
callout: Approve the flat base case now; revisit when year-on-year data is in [DATA NEEDED: date]
numbers: nine months | period | Jan-Sep 2026 | p.12, p.30
source:  Zenodo 24016445 (6 Nov 2026), pp. 12, 30
notes:   We ask the board to adopt a flat base case until year-on-year data is in. The main risk is that nine months cannot show a trend, and the Chinese-brand share could fall.

---

## 5. Presenter note

- Opening line: "Mexico's tracked car market was broadly stable in the first nine months of 2026. We recommend planning on a flat base case until we have year-on-year data."
- Three key points: (1) volumes stayed in a 14,265-vehicle band with no sustained rise; (2) value rose 3.3% against units -1.4% over two months, which is not a trend; (3) the Chinese-brand share plateaued at about 15%, but the plateau is a scenario and exits could reduce it.
- The ask: adopt a flat base case until year-on-year data confirms growth. Cost, return, timing and owner are [DATA NEEDED].
- Likely board questions:
  1. Is the market growing year on year? Not on this evidence. Needs Jan-Sep 2025 for the same months [DATA NEEDED].
  2. How much of the market does this cover? 60 brands in 31 groups. Coverage share [DATA NEEDED].
  3. Why EUR for a Mexican market, and what exchange rate? [DATA NEEDED: rate and conversion basis].
  4. Which brands are "Chinese"? [DATA NEEDED: list].
  5. What does the decision cost and return? [DATA NEEDED].

## 6. Open issues (for the user)

Gate A is not cleared on item 8 because the ask cannot be completed from the source. These are the DATA NEEDED items:
1. The decision itself: confirm assumption A1 (flat base case) or replace it.
2. Cost, return, timing and accountable owner for the decision (slide 7).
3. Jan-Sep 2025 units and value for a year-on-year comparison (slides 3, 5, 7).
4. Monthly units and EUR value, Jan-Sep 2026 (slides 3, 5). Needed to verify the -1.4% and +3.3% figures.
5. Coverage share of the total Mexican market (slide 2).
6. Name and licence of the underlying dataset and its provider; permission to reuse (source line and A3, A7).
7. Exchange rate and conversion basis for EUR values (A5).
8. List of brands classed as Chinese, with quarterly value (slide 6).
9. Your board template or brand standards, to replace the Gate C defaults (font family, accent colour, positions).

Formatter defaults applied: one sans family; title 22pt bold; body 14pt (never below 12pt); source 9pt; sentence case; left-aligned; one neutral grey palette with one teal accent used only for the so-what and highlights; red only for the negative units figure; title, source line (bottom-left) and page number (bottom-right) in the same place on every slide.

Deck is board-ready except the items marked `[DATA NEEDED]` on slide 5 and appendix A1. The source has no decision, cost, return or timing, so the ask is blank. Slide 2 of the source (monthly chart) moves to the appendix because its values are only readable from the image.

### Slide 1
```
title:        Mexico's units are broadly flat while estimated value rose 3.3% in Jan–Sep 2026
so_what:      Mexico is a flat-volume market; the case rests on value and mix, not market growth.
relationship: Reasons under one claim
pattern:      pillars
focal:        Value pillar (+3.3%, +4.8%)
visual:
  - top: Base: 1,226,671 vehicles and €33.6bn estimated retail value in the dataset, Jan–Sep 2026
  - pillar: Units | −1.4% Jan to Sep | monthly range 126,664–140,929
  - pillar: Value | +3.3% Jan to Sep (estimated) | value per vehicle +4.8% | focal
  - pillar: Outlook | Chinese-brand value share 15.00%, 15.91%, 15.34% (Q1–Q3) | plateau is a scenario
side:         none
chart_data:   none
numbers:      1,226,671 | vehicles | sales in dataset, Jan–Sep 2026 | p.5
              €33.59bn → €33.6bn | estimated retail value | Jan–Sep 2026 | p.5
              −1.4% | units, Jan to Sep | p.12
              +3.3% | estimated value, Jan to Sep | p.12
              +4.8% | estimated value per vehicle | p.12; check: 1.033 ÷ 0.986 = 1.048
              126,664–140,929 | vehicles per month | p.12
              15.00% / 15.91% / 15.34% | Chinese-brand value share, Q1 / Q2 / Q3 | p.30
source:       Market Atlas: Mexico 2026, Jan–Sep (Zenodo 24016445, 2026-11-06), pp. 5, 12, 30
notes:        Jan vs Sep compares two single months: a direction, not a trend. Money is estimated retail value, not reported sales. [DATA NEEDED: confirm whether 1,226,671 is the whole market or dataset coverage only]
```

### Slide 2
```
title:        Ford's estimated price per vehicle is 1.7× the market average
so_what:      Price per vehicle, not unit volume, separates Ford from the market leaders.
relationship: Ranking
pattern:      chart (bar, sorted)
focal:        Ford bar (accent)
visual:
  - bar: Ford €46,960 (focal) | Honda, Toyota, BYD … Nissan €22,727 | dashed line = market average €27,382
side:
  - Nissan: leads on units and value, at €22,727 per vehicle
  - Ford: 3.2% of units but 5.4% of estimated value
chart_data:   type=bar; unit=€ estimated value per vehicle; highlight=Ford; line=Market average:27382; Ford=46960; Honda=32531; Toyota=32032; BYD=28120; Ram=27443; Mazda=24328; Chevrolet=24103; Volkswagen=23260; KIA=22924; Nissan=22727
numbers:      €46,960 | € per vehicle | Ford | p.8 (printed)
              €27,382 | € per vehicle | market, sales-weighted | p.5 (printed)
              1.7× | Ford ÷ market | 46,960 ÷ 27,382 = 1.72
              €22,727 | € per vehicle | Nissan | p.8 (printed); −17% vs market (22,727 ÷ 27,382 = 0.83)
              3.16% units / 5.42% value | Ford | p.8 (printed)
source:       Market Atlas: Mexico 2026 (Zenodo 24016445), p.8 (top 10 by estimated value); market average p.5
notes:        Top 10 brands only; full table in appendix A2. Price per vehicle is a model estimate, not transaction prices.
```

### Slide 3
```
title:        Estimated price per vehicle rose 4.8% in Jan–Sep, more than offsetting a 1.4% unit decline
so_what:      Value growth rests on price per vehicle, with volume down.
relationship: Change between two points
pattern:      panels
focal:        Panel 3 (+4.8%)
visual:
  - panel: 1 | Units
    stat: −1.4% | Jan to Sep, vehicles
  - panel: 2 | Estimated retail value
    stat: +3.3% | Jan to Sep
  - panel: 3 | Estimated value per vehicle
    stat: +4.8% | Jan to Sep (1.033 ÷ 0.986) | focal
side:
  - Two single months, not a growth rate.
  - [DATA NEEDED: Jan–Sep 2025 units and value, for year-on-year comparison]
chart_data:   none
numbers:      −1.4%, +3.3%, +4.8% | Jan to Sep 2026 | p.12 (printed); +4.8% also calculated as 1.033 ÷ 0.986 = 1.048
source:       Market Atlas: Mexico 2026 (Zenodo 24016445), p.12
notes:        Monthly range 126,664–140,929 vehicles (p.12) shows a narrow band. The source gives no monthly series in text. Value and price are estimates.
```

### Slide 4
```
title:        Chinese brands' value share held near 15% through Q3; a plateau is a scenario
so_what:      Share falls only if exiting brands' sales are not absorbed by other Chinese brands.
relationship: Change over time (≤8 periods)
pattern:      chart (column, zero baseline)
focal:        Q3 bar (accent)
visual:
  - column: Q1 15.00% | Q2 15.91% | Q3 15.34% (focal)
side:
  - Scenario from nine months of data, not a forecast.
  - Source does not establish long-term share or exit timing.
chart_data:   type=column; unit=% of value share; highlight=Q3; Q1=15.00; Q2=15.91; Q3=15.34
numbers:      15.00%, 15.91%, 15.34% | value share, Chinese brands | Q1, Q2, Q3 2026 | p.30 (printed)
              0.91 pp | range across Q1–Q3 | 15.91 − 15.00
source:       Market Atlas: Mexico 2026 (Zenodo 24016445), p.30. [DATA NEEDED: list of brands counted as "Chinese brands"]
notes:        The source calls the plateau a scenario and says the series does not establish the long-term trajectory or the timing of brand exits.
```

### Slide 5
```
title:        Ask the board to back a value-and-mix plan for Mexico, not volume growth
so_what:      Decide on the Mexico plan; slides 1–4 support value and mix, not volume growth.
relationship: Actions under one claim
pattern:      text-rows
focal:        How much
visual:
  - row: What | [DATA NEEDED: the specific decision and option]
  - row: How much | [DATA NEEDED: budget or investment, currency and period] | focal
  - row: Return | [DATA NEEDED: return measure and target value]
  - row: When | [DATA NEEDED: decision date and rollout dates]
  - row: Who | [DATA NEEDED: accountable owner]
  - row: Main risk | Chinese-brand value share falls if exiting brands' sales are not absorbed (scenario, p.30)
side:         none
chart_data:   none
numbers:      none new; all figures trace to slides 1–4
source:       As slides 1–4
notes:        The title assumes the decision is a value-and-mix plan. Rewrite it if the board decides something else.
```

### Appendix A1
```
title:        Monthly units ranged from 126,664 to 140,929 with no sustained upward trend
so_what:      Supports slide 3; use the monthly series if the board wants the shape.
relationship: Change over time
pattern:      chart (column, zero baseline)
focal:        none
visual:
  - column: Jan–Sep monthly units [DATA NEEDED]
chart_data:   none [DATA NEEDED: monthly vehicle units and estimated value, Jan–Sep 2026, from the source's data tables. The source deck prints only the axes; values read from the chart would be ESTIMATED.]
numbers:      126,664 and 140,929 | vehicles per month | p.12 (printed in text)
source:       Market Atlas: Mexico 2026 (Zenodo 24016445), p.6 (chart) and p.12 (text)
notes:        The source's dual-axis chart (units left, EUR bn right from 3.2 to 4.1) is not used. A non-zero value axis and a line over bars suggest a relationship the data does not show.
```

### Appendix A2
```
title:        Top 10 brands hold 66.1% of estimated value; Ford is the price outlier
so_what:      Full detail behind slides 2 and 3.
relationship: Exact values must stay
pattern:      table (one row highlighted: Ford)
focal:        Ford row
visual:
  - header: Brand | Units | Estimated value €m | Value share | Unit share | Price per vehicle €
  - row: Nissan | 197,080 | 4,479.0 | 13.33% | 16.07% | 22,727
  - row: Chevrolet | 137,457 | 3,313.2 | 9.86% | 11.21% | 24,103
  - row: Toyota | 94,278 | 3,019.9 | 8.99% | 7.69% | 32,032
  - row: Volkswagen | 100,329 | 2,333.6 | 6.95% | 8.18% | 23,260
  - row: Mazda | 78,654 | 1,913.5 | 5.70% | 6.41% | 24,328
  - row: KIA | 82,046 | 1,880.8 | 5.60% | 6.69% | 22,924
  - row: Ford | 38,796 | 1,821.9 | 5.42% | 3.16% | 46,960 | focal
  - row: BYD | 51,011 | 1,434.4 | 4.27% | 4.16% | 28,120
  - row: Ram | 39,003 | 1,070.4 | 3.19% | 3.18% | 27,443
  - row: Honda | 28,832 | 937.9 | 2.79% | 2.35% | 32,531
side:         none
chart_data:   none
numbers:      66.1% | top-10 value share | sum of printed shares 66.10%; check 22,204.6 ÷ 33,590 = 66.1%
              €22,204.6m | top-10 estimated value | sum of rows
source:       Market Atlas: Mexico 2026 (Zenodo 24016445), p.8
notes:        The table is sorted by estimated value. Rows sum to 847,486 units, about 69% of 1,226,671.
```

---

**Presenter note**
- **Opening line:** "Between January and September, Mexico's market was broadly flat in units and up 3.3% in estimated value."
- **Three key points:** (1) units are flat; (2) estimated price per vehicle rose 4.8%, and Ford's price is 1.7× the market; (3) the Chinese-brand plateau is a scenario, not a forecast.
- **Ask:** [DATA NEEDED: what, how much, return, when, who]. Main risk: the Chinese-brand share falls if exiting brands' sales are not absorbed.
- **Likely board questions:**
  - *Is this year-on-year growth?* No. It compares January and September 2026 only. [DATA NEEDED: 2025 comparatives]
  - *Is €33.6bn the whole market?* The source says "within dataset coverage." [DATA NEEDED: coverage]
  - *How reliable are the values?* They are estimated retail values; price figures are estimates.
  - *Which brands are "Chinese"?* [DATA NEEDED: brand list]

---

**Working notes**

**Gate summary**
- **Gate A (story): FAIL, then fixed.** Blocking: the source title "Outlook: a plateau" overclaimed; the source calls it a scenario. Fixed on slide 4. Fix: no governing thought with a decision; topic titles rewritten as claims.
- **Gate B (words + evidence): FAIL, then fixed.** Blocking: source slide 1 "within dataset coverage" could be read as the whole market; the source slide 2 dual axis (EUR axis 3.2–4.1, not zero) distorts the picture, and its monthly values are only readable from the image (ESTIMATED). Fixed: slide 1 note; slide 2 moved to A1 with no chart. Fix: "60 / 31" unlabelled, now "brands/groups" removed; source slide 4 "exchange rates" claim has no evidence in the deck, so dropped.
- **Gate C (polish): PASS after fixes.** Source slide 3's 10-column table moved to A2. Titles now carry "estimated" where values are estimates.

**Assumptions** (you did not answer the brief questions)
- Audience: a board, pre-read (≤80 words per slide).
- Length: 5 main slides plus 2 appendix slides. The source has 5 slides, so this follows your deck.
- The decision: a value-and-mix plan for Mexico. This is my inference from the source and is marked as an assumption in slide 5.
- The money figures are estimates and are labelled that way.
- No outside facts were used. The QUARTERMASTER gallery and chart-craft references were not in the working folder, so I did not consult them.

**Open questions for you** (up to 4)
1. Who decides, and what decision do they make?
2. Pre-read or live, and is 5 main slides right?
3. Can you supply the source's data tables (monthly units and value, 2025 comparatives, the brand list for "Chinese brands", and the dataset coverage)?
4. What are the ask's details (what, how much, return, when, who)?

**Open issues / DATA NEEDED**
- Slide 5: all ask fields.
- Slide 3: Jan–Sep 2025 for a year-on-year view.
- Slide 4: list of "Chinese brands".
- Slide 1: whether 1,226,671 is the whole market or dataset coverage only.
- Appendix A1: monthly series.

**UNVERIFIED:** none. Every number traces to a printed value in the source or a calculation shown above.

**Number ledger** (checked; sums and derived figures reconcile)
- 1,226,671 vehicles; €33.59bn; €27,382 = 33.59bn ÷ 1,226,671 ✓
- −1.4% units; +3.3% value; +4.8% per vehicle = 1.033 ÷ 0.986 − 1 ✓
- Brand values: sum of top 10 = €22,204.6m = 66.1% of €33.59bn ✓; printed value shares sum to 66.10% ✓
- Ford €46,960 ÷ €27,382 = 1.72× ✓; Nissan €22,727 ÷ €27,382 = 0.83 (−17%) ✓; Ford price check 1,821.9m ÷ 38,796 = €46,960 ✓
- Chinese-brand shares 15.00 / 15.91 / 15.34; range 0.91 pp ✓
- 126,664–140,929 is printed in source text; cannot be checked against a monthly table (not in source) ✓ (text only)

---

**Lessons** (rules that failed on 2+ slides)
1. Rewrite topic titles ("Market snapshot", "Market leaders", "Market dynamics") as claims before Gate A.
2. Carry "estimated" into every title and number built on modelled money values.

Paste these into the next deck's brief.
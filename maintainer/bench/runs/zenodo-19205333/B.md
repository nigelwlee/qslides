# Board-ready deck B: Ireland's proposed Second Carbon Budget Programme

Input: `maintainer/bench/runs/zenodo-19205333/input.md` and its five slide images (Zenodo record 19205333, 18 June 2025). Process: QUARTERMASTER core card, stages 0 to 3 with Gates A, B and C. `[DATA NEEDED: ...]` marks anything the input does not supply.

## 1. Gate summary

| Gate | Final verdict | Fix rounds used | Open issues for the user |
|---|---|---|---|
| A Storyline | FAIL | 2 | Cost magnitude (board question 1) |
| B Numbers | FAIL | 2 | CB2 200 Mt label vs bar heights; scenario "300mt" label; energy-related vs total GHG scope; CCAC publication date; Climate Act citation |
| C Formatter | FAIL | 2 | Slides 2 and 3 charts are still six- and three-colour; they need redrawing from source series; slide 1 chart needs redrawing from the four budget totals |

No gate was passed on a conditional basis. Each open issue needs data that is not in the input.

---

## 2. Brief and assumptions

**Stage 0 brief.** No user is available, so the four brief questions are answered by assumption.

1. **Who decides?** The Joint Oireachtas Committee on Climate, Environment and Energy (named in the input title). The approval mechanism under the Climate Act is `[DATA NEEDED: confirm the Oireachtas approval step and its timetable]`.
2. **What decision?** Endorse the recommended Carbon Budget 3 (CB3, 160 Mt, 2031-35) and provisional Carbon Budget 4 (CB4, 120 Mt, 2036-40), and back a long-term plan to end fossil fuel dependence. The input does not state an explicit ask; this is derived from the Council's recommendation (slide 1 chart title) and slide 4's request for a long-term plan.
3. **What data?** Only the deck's own text, chart labels and images. No CCAC budget table, no TIM model output, no text of the Act. Values read from bar heights are approximate and are used only for reconciliation checks, never as deck numbers.
4. **How long, and live or pre-read?** Presented live, five slides, no pre-read version assumed.

**Further assumptions (all to be confirmed):**

- **Units.** Bars on slide 1 are annual Mt CO2eq. Budget labels (295, 200, 160, 120) are five-year totals. This holds for CB1, CB3 and CB4 (bars times five match the labels); it does not hold for CB2 (see Gate B). "Mt" on slides 1 and 3 is read as Mt CO2eq.
- **Presenter.** The Climate Change Advisory Council (CCAC), inferred from the slide 1 chart title ("CCAC recommended") and the source link. Titles say "CCAC recommends", not "we".
- **Model terms.** WEM and WAM are read as "with existing measures" and "with additional measures"; `[DATA NEEDED: confirm model definitions]`.
- **Act.** "The Climate Act" is used as the input names it. Full title and section are `[DATA NEEDED]`.
- **Dates.** Footer changed from "June 25" to "June 2025", the deck date from Zenodo record 19205333 (18 June 2025). Page numbers changed from 2, 6, 9, 10, 13 to 1 to 5.
- **Template.** The orange title style and its rule are the deck's template, so they are kept. Gate C is aimed at charts, density, sources and numbering.

---

## 3. Gate A: storyline critic

### Round 1 (on the input deck)

Verdict: **FAIL** (items 1, 2, 5, 6 and 8 fail; item 7 fails on two titles).

1. **No governing thought with a decision.** Slide 5 ("Conclusion") lists observations, not a decision. Fix: governing thought written (see section 6).
2. **Answer not up front.** Slide 1 is a topic label, and the recommendation appears only at the end. Fix: slide 1 now carries the recommendation and the ask.
3. **Key points mix findings, recommendations and one unsupported finance claim.** Fix: four reasons, one logic type: required (Climate Act and Paris), feasible (technology and demand), cheaper (ambitious path), state-led (markets alone will not deliver).
4. **Claims without evidence (item 6).** Removed as claims, with the missing magnitudes kept as `[DATA NEEDED]`: ">EUR 20bn compliance costs" (slide 3), "will bring many benefits" (slide 4), "far more efficient" and "significantly increase the feasibility" (slide 2), "investment that pays off in long run" (slide 4), "early 2040s" (slide 4 title).
5. **Causal leap (item 5).** "Early action ... lowers long-term costs" is stated as fact. Fix: attributed to the scenario comparison in Daly et al. (2024), with the magnitude left open.
6. **Titles fail horizontal read (item 7).** "Conclusion" and "Current policies will cause large overshoot" carry no quantified message. Fix: rewritten as action titles.
7. **Board question 1 is unanswered (item 8).** "What does doing nothing cost?" is answered only by an unsourced figure.

Re-run: items 1 to 7 PASS (storyline now uses only claims with evidence in the input or the cited model; gaps are placeholders). Item 8 **FAIL**.

### Round 2

Fix: added the one evidenced answer to board question 1, which is directional: the cited modelling finds ambitious budget scenarios less costly than current-policy pathways (Daly et al., 2024). Added the budget cut calculations (-20% and -25%) to slide 1 so the cost ordering is visible. The magnitude remains `[DATA NEEDED]`.

Re-run: item 8 **FAIL**. The question is answered in direction only, with no figure. Gate A is treated as unanswered on this item. Fix rounds exhausted; open issue listed in section 1.

---

## 4. Gate B: number checker

### Round 1 (ledger of the input deck)

Verdict: **FAIL.** Problems found:

1. **Slide 1, CB2.** The label says 200 Mt for 2026-30. Bar heights read about 46 Mt a year, which would total about 230 Mt (5 x 46). CB1, CB3 and CB4 bars reconcile to their labels, so this is a reconciliation check (pixel read, approximate), not an asserted error.
2. **Slide 3, ">EUR 20bn compliance costs".** No source, period or scope.
3. **Slide 4 title, "early 2040s".** A dated title claim with no source.
4. **Slide 2 source, scenario "mitigation_cb2024-300mt".** 300 Mt is not one of the budgets on slide 1 (295, 200, 160, 120). The deck does not say which budget the scenario reflects.
5. **Scope mismatch.** Slide 1 is total greenhouse gas emissions; slide 3 is "energy-related emission scenarios". The two cannot be compared directly, and slide 3's unit ("Total emissions (Mt)") is unclear.
6. **Slide 1 source date.** The CCAC web page has no publication date. "June 25" is the deck footer, not a source date.
7. **Slide 1 emission markers (2021 to 2023).** No source given.
8. **Slide 1 press clipping.** A cropped headline reads "require 67 per..." This figure is not in the deck and has no source.
9. **Footer "June 25"** is ambiguous as a date.

Fix round 1:

1. The 200 Mt label is kept as the official label. The bar-height discrepancy is moved to the open-issues list.
2. The ">EUR 20bn" figure is removed from the body and replaced by `[DATA NEEDED: value, source, period and scope]`.
3. "Early 2040s" is replaced in the slide 4 title by `[DATA NEEDED: target year and source]`.
4. The scenario label is kept only in the slide 2 source line, flagged for reconciliation.
5. Slide 3 is labelled "energy-related" throughout; no comparison with slide 1 is made; reconciliation is `[DATA NEEDED]`.
6. CCAC publication date is `[DATA NEEDED]`.
7. The 2021 to 2023 markers and the 67 per cent press figure are dropped.
8. Footer changed to "June 2025"; "Daly et. al." corrected to "Daly et al.".

Re-run: items 2, 3, 7, 8 and 9 PASS after the fixes. Items 1, 4, 5 and 6 **FAIL**: they need data that is not in the input.

### Round 2

Fix: no new data is available in the input. Added calculation lines to the ledger (below) and marked the three reconciliations as open. The chart-read figures are not used in any title, callout or numbers line.

Re-run: **FAIL**. Open issues: CB2 reconciliation; scenario "300mt"; scope of slide 3 vs slide 1; CCAC publication date.

### Ledger (every number in the blocks in section 5)

| Figure | Unit | Metric | Period | Source | Slides | Check |
|---|---|---|---|---|---|---|
| 295 | Mt CO2eq | CB1 budget | 2021-25 | CCAC proposal (chart label); date `[DATA NEEDED]` | 1 (chart) | Bars about 60 a year x 5 = about 300 (pixel read). Label used. |
| 200 | Mt CO2eq | CB2 budget | 2026-30 | same | 1 (chart, body, callout reference) | Bars about 46 a year x 5 = about 230. Does not reconcile. **OPEN.** |
| 160 | Mt CO2eq | CB3 budget | 2031-35 | same | 1, 5 | Bars about 32 a year x 5 = 160 (pixel read). PASS. |
| 120 | Mt CO2eq | CB4 budget (provisional) | 2036-40 | same | 1, 5 | Bars about 24 a year x 5 = 120 (pixel read). PASS. |
| 20% | % change | CB2 to CB3 cut | 2026-30 to 2031-35 | calc from ledger | 1 (title, body) | (160 - 200) / 200 = -0.20. PASS. |
| 25% | % change | CB3 to CB4 cut | 2031-35 to 2036-40 | calc from ledger | 1 (title, body) | (120 - 160) / 160 = -0.25. PASS. |
| 2021-25, 2026-30, 2031-35, 2036-40 | years | budget periods | n/a | CCAC chart | 1 | Five-year periods, consistent with the labels. PASS. |
| 2015, 2020, 2050 | years | chart axis ends | n/a | chart axes | 2, 3 | Axis labels only, not claims. PASS. |
| 2024 | year | Daly et al. report date | n/a | input source line | 3, 5 | PASS. |
| 2025 | date | Deck date (18 June 2025) | n/a | Zenodo record 19205333 | footer, 4, 5 | PASS. |
| 300 (mt) | Mt (assumed) | Scenario label "cb2024-300mt" | not stated | epmg.netlify.app link | 2 (source line only) | Not one of 295/200/160/120. **OPEN.** |
| >EUR 20bn | EUR | Compliance cost of missing EU target | not stated | none | removed | Unsourced. Replaced by `[DATA NEEDED]`. |
| early 2040s | year | Fossil fuel dependence end | not stated | none | removed | Unsourced. Replaced by `[DATA NEEDED]`. |
| 67 per cent | % | Press headline (cropped) | not stated | press clipping | removed | Not in the deck; unsourced. |
| 2021-23 markers | Mt a year | Emissions points | 2021-23 | none | removed | Unsourced. |

Chart-read values (bar heights, scenario lines, energy totals) are not used anywhere in titles, callouts or numbers lines.

---

## 5. Gate C: formatter

### Round 1 (on the input deck)

Verdict: **FAIL.** Problems found:

1. **Charts breach "neutral plus one accent".** Slide 1 uses blue, teal, green, yellow-green and purple markers. Slide 2 uses six fills. Slide 3 uses purple, grey and black.
2. **Slide 2 red ellipse** highlights an area the bullets do not describe.
3. **No source line on slides 4 and 5.**
4. **Density.** Slide 3 has seven bullet lines (limit five). Slide 4 has ten bullet lines and about 95 body words (limits five and 60). Slide 5 has about 80 body words.
5. **Footer "June 25"** is ambiguous.
6. **Page numbers 2, 6, 9, 10, 13** are not consecutive.
7. **Slide 1 press clippings** are cropped, unsourced and use mixed fonts and sizes.
8. **Slide 5 title "Conclusion"** is not an action title (also a Gate A item).

Fix round 1:

1. Charts respecified: neutral greys plus one accent on the series the title is about, direct labels, no legend. Slide 1 is rebuilt as four budget columns (see spec). Slides 2 and 3 need redrawing from source series (open).
2. Red ellipse removed; the renewables area is the only accent on slide 2.
3. Source line added to every slide (slides 4 and 5 cite the deck record, 18 June 2025).
4. Body trimmed to 60 words or fewer and five bullets or fewer per slide (counted in section 6).
5. Footer changed to "June 2025".
6. Page numbers changed to 1 to 5.
7. Press clippings removed.
8. Slide 5 retitled as the decision (action title).

Re-run: items 3 to 8 PASS. Items 1 and 2 **FAIL** for slides 2 and 3 until the charts are redrawn from source series, which are not in the input. Slide 1's chart is specified as four budget columns, which can be drawn from the labels.

### Round 2

Fix: slide 1 chart reduced to four budget totals, with only CB3 and CB4 in accent, so it no longer depends on the annual bar heights (the CB2 reconciliation stays open). Slide 2 chart specified as renewables in accent with other fuels in greys.

Re-run: **FAIL**. Slides 2 and 3 still use the input images until redrawn. Open issue: redraw from source series.

Template override: orange titles and rule kept as the deck's template.

---

## 6. Stage 3: final

### Executive summary (works on its own)

Ireland's Climate Act requires carbon budgets that align with Paris. The Climate Change Advisory Council recommends Carbon Budget 3 (2031-35) at 160 Mt CO2eq, 20% below CB2's 200 Mt, and a provisional CB4 (2036-40) at 120 Mt, 25% below CB3. Current policies overshoot early budgets and carry the overshoot into later budgets. Ambitious budget scenarios are less costly than current-policy pathways in the cited modelling (magnitude `[DATA NEEDED]`). Renewables and lower demand make the budgets achievable with today's technology, but only with faster action and a state-led plan. **Decision: endorse CB3 and provisional CB4 now, and back a long-term plan to end fossil fuel dependence.**

### The ask

- **What:** Endorse CB3 (160 Mt) and provisional CB4 (120 Mt); back a long-term fossil fuel phase-out plan.
- **How much:** 160 Mt CO2eq (2031-35) and 120 Mt CO2eq (2036-40, provisional).
- **Return:** `[DATA NEEDED: cost of current policy vs recommended budgets; quantified benefits]`.
- **When:** `[DATA NEEDED: decision date and Climate Act approval timetable]`.
- **Who:** The Committee decides; Government and State agencies deliver (assumed).
- **Main risk:** Delay locks in overshoot and reliance on unproven carbon removal technologies (slide 3).

### Governing thought (25 words or fewer)

"Endorse CB3 (160 Mt) and provisional CB4 (120 Mt) now; delay locks in overshoot." (14 words)

### Slide 1 ledger of titles

Horizontal read: "CCAC recommends 20% cut for CB3, 25% more for provisional CB4, aligned with Paris" / "Renewables replace fossil fuels by [DATA NEEDED] as demand falls, making budgets feasible" / "Current policies overshoot early budgets by [DATA NEEDED] and carry it forward" / "Ending fossil fuel dependence by [DATA NEEDED] is achievable with today's technology" / "Endorse CB3 (160 Mt) and provisional CB4 (120 Mt) now; back a long-term phase-out plan". Reads as a complete argument, with the placeholders carrying the open data.

### Slide specs

### Slide 1
title:   CCAC recommends 20% cut for CB3, 25% more for provisional CB4, aligned with Paris
so_what: Endorse CB3 (160 Mt) and provisional CB4 (120 Mt) as the basis of the Second Carbon Budget Programme.
layout:  chart+callout
body:
- Carbon Budget 2 (2026-30): 200 Mt CO2eq.
- Carbon Budget 3 (2031-35): 160 Mt, 20% below CB2.
- Carbon Budget 4 (2036-40, provisional): 120 Mt, 25% below CB3.
- Budgets are five-year totals. CB1 (2021-25) was 295 Mt.
chart:   column (four budget totals); x = budget period; y = Mt CO2eq, five-year total, from zero; highlight CB3 and CB4 in accent, CB1 and CB2 grey; direct labels 295, 200, 160, 120; CB4 labelled "provisional"; no legend, no gridlines; annual CCAC bars and the 2021 to 2023 markers removed.
callout: Ask: endorse CB3 (160 Mt) and provisional CB4 (120 Mt). Decision on slide 5.
numbers: 295 | Mt CO2eq | CB1 budget | 2021-25 ; 200 | Mt CO2eq | CB2 budget | 2026-30 (reconciliation OPEN) ; 160 | Mt CO2eq | CB3 budget | 2031-35 ; 120 | Mt CO2eq | CB4 budget (provisional) | 2036-40 ; 20% | % change | CB2 to CB3 | (160-200)/200 = -20% ; 25% | % change | CB3 to CB4 | (120-160)/160 = -25%
source:  Climate Change Advisory Council (CCAC), Carbon Budget Proposal 2031-2040, `[DATA NEEDED: publication date]`; https://www.climatecouncil.ie/carbonbudgets/carbonbudgetproposal2031-2040/ ; deck record Zenodo 19205333, 18 June 2025.
notes:   The Council recommends tightening the budget by 20% for CB3, then by a further 25% for provisional CB4, so that Ireland stays aligned with Paris. The Committee is asked to endorse both.

### Slide 2
title:   Renewables replace fossil fuels by `[DATA NEEDED: year]` as demand falls, making budgets feasible
so_what: The budgets are achievable through lower demand and renewables, not through fossil fuels.
layout:  chart+callout
body:
- Primary energy demand falls despite economic growth. Renewables and electrification are more efficient than fuels and combustion. `[DATA NEEDED: efficiency factor; GDP growth assumption]`
- Systems efficiency lowers demand further: public-transport-oriented housing, materials efficiency, right-sizing. `[DATA NEEDED: TWh saving per lever]`
- Lower-demand scenarios increase the feasibility of the budgets. `[DATA NEEDED: budget gap closed, Mt]`
chart:   stacked area, 2020-2050; x = year; y = primary energy, TWh; renewables in the accent colour, oil, natural gas, coal and peat, and bioenergy in neutral greys; direct labels, no legend; red ellipse removed. Redraw from source series `[DATA NEEDED: TIM series]`.
callout: `[DATA NEEDED: renewables share of primary energy, 2020 vs 2050, %]`
numbers: 2020 | year | chart start | 2020 ; 2050 | year | chart end | 2050 ; TWh | unit | primary energy by fuel | 2020-2050 (values not extracted, DATA NEEDED)
source:  TIM carbon-budget model results (August 2024), scenario "mitigation_cb2024-300mt", https://epmg.netlify.app ; `[DATA NEEDED: date accessed; reconcile "300mt" with the budgets on slide 1]`.
notes:   Primary energy demand falls and renewables take over the mix as fossil fuels decline. The scenario label must be reconciled before the figure is shown.

### Slide 3
title:   Current policies overshoot early budgets by `[DATA NEEDED: Mt]` and carry it forward
so_what: Delay locks in overshoot; the ambitious path is less costly than current policy.
layout:  chart+callout
body:
- Under the Climate Act, overshoot is carried into future budgets. `[DATA NEEDED: Act section]`
- Delay locks in carbon and stranded assets, causing early-budget overshoot.
- Consequences: reliance on unproven carbon removal, missed early-transition gains, higher long-term cost and risk.
- Compliance cost of missing the EU target: `[DATA NEEDED: value, source, period, scope]`.
- Ambitious scenarios are less costly than current-policy pathways `[DATA NEEDED: cost gap, EUR, period]`.
chart:   line, 2015-2050; x = year; y = energy-related emissions, Mt (unit to confirm); Historic in dark grey; WEM and WAM in grey dashes, direct labels; CB-aligned path in the accent colour, direct label; purple and black removed; no legend. Chart values are not read as numbers.
callout: `[DATA NEEDED: gap in 2035, Mt, WAM vs CB-aligned path, energy-related scope]`
numbers: 2015 | year | chart start | 2015 ; 2050 | year | chart end | 2050 ; Mt | unit | energy-related emissions | not stated (DATA NEEDED)
source:  Daly et al. (2024), Pathways for Ireland's energy system to 2050: modelling analysis to support the CCAC Second Carbon Budget Programme; https://www.climatecouncil.ie/media/CBWG%20Report%20TIMES-Ireland%20Model.pdf ; scope is energy-related emissions only, not total GHG as on slide 1.
notes:   Current policies exceed the early budgets, and the excess is carried into later ones, so delay costs more. The ambitious path is cheaper in the modelling; the size of the gap still needs a sourced figure.

### Slide 4
title:   Ending fossil fuel dependence by `[DATA NEEDED: year]` is achievable with today's technology
so_what: The transition is possible now, but only with faster action and a state-led plan.
layout:  2-4 boxes
body:
- Achievable: realisable with currently available technologies. Benefits: `[DATA NEEDED: quantified benefits]`.
- Faster: requires massive acceleration; we cannot catch up later.
- State-led: markets and behaviour change alone will not deliver. Government must remove hurdles, finance the transition `[DATA NEEDED: investment, payback]`, phase out fossil fuels actively and align agency mandates.
- Plan: create a long-term vision and plan for ending fossil fuel dependence.
chart:   none
callout: Government must lead: markets alone will not end fossil fuel dependence.
numbers: none quantified; year in title is `[DATA NEEDED]`
source:  Briefing deck to the Joint Oireachtas Committee, Zenodo record 19205333, 18 June 2025; `[DATA NEEDED: analysis behind the ending-by year]`.
notes:   The transition can be made with technology we have now. The risk is delay and relying on markets to act on their own; the State has to drive it.

### Slide 5
title:   Endorse CB3 (160 Mt) and provisional CB4 (120 Mt) now; back a long-term phase-out plan
so_what: The Committee should endorse both budgets now and call for a plan to end fossil fuel dependence.
layout:  table
body:
| Ask | Detail |
|---|---|
| What | Endorse CB3 and provisional CB4; back a long-term phase-out plan |
| How much | CB3 160 Mt (2031-35); CB4 120 Mt (2036-40, provisional) |
| Return | `[DATA NEEDED: cost vs current policy; benefits]` |
| When | `[DATA NEEDED: decision date; Climate Act timetable]` |
| Who | Committee decides; Government delivers (assumed) |
| Main risk | Delay locks in overshoot and unproven carbon removal |
chart:   none
callout: Decision: endorse now. Delay raises long-term cost and risk (slide 3).
numbers: 160 | Mt CO2eq | CB3 budget | 2031-35 ; 120 | Mt CO2eq | CB4 budget (provisional) | 2036-40
source:  CCAC Carbon Budget Proposal 2031-2040 (`[DATA NEEDED: publication date]`); Daly et al. (2024); deck record Zenodo 19205333, 18 June 2025.
notes:   The Council asks the Committee to endorse CB3 and provisional CB4 and to back a plan to end fossil fuel dependence. Delay is the main risk, and the transformation must cover agriculture, transport, buildings, industry, electricity and materials.

---

## 7. Presenter note

- **Opening line:** "Ireland's Climate Act requires carbon budgets that align with Paris. The Council recommends CB3 at 160 Mt and provisional CB4 at 120 Mt. We ask the Committee to endorse them now."
- **Three key points:**
  1. Required: the budgets must align with Paris, and overshoot carries forward (slide 3).
  2. Feasible: renewables and lower demand make the budgets achievable with today's technology, if action is faster (slides 2 and 4).
  3. Cheaper and state-led: the ambitious path costs less in the modelling, but markets alone will not deliver (slides 3 and 4).
- **The ask:** endorse CB3 (160 Mt) and provisional CB4 (120 Mt); back a long-term phase-out plan. Return, timing and cost magnitude are `[DATA NEEDED]`.
- **Likely board questions:**
  1. What does it cost? Directionally less than current policy (Daly et al., 2024); the figure is `[DATA NEEDED]`.
  2. Can we really do this? The deck says yes with current technology, but only with faster action (slide 4).
  3. Why not wait for markets or new technology? The deck says markets alone will not deliver, the budgets cannot be caught up later, and carbon removal is unproven (slides 3 and 4).
  4. Why is CB4 only provisional? The final figure is `[DATA NEEDED]`.
  5. Are the slide 1 and slide 3 figures comparable? No: slide 1 is total GHG and slide 3 is energy-related; reconciliation is `[DATA NEEDED]`.

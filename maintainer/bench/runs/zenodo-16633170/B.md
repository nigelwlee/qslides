# Board-ready deck: Cost vs benefit, the case of Kenya clean cooking

Source deck: Zenodo record 16633170 (2025-07-31), EMP-G. Input: `maintainer/bench/runs/zenodo-16633170/input.md` and slide-1 to slide-5 images.

## Gate summary

| Gate | Round 1 | Round 2 | Status |
|---|---|---|---|
| A: Storyline | FAIL on the original deck (items 1, 2, 3, 5, 6, 7; item 8 unanswered). Ghost deck rewritten. | Re-run: items 1 to 7 PASS. Item 8 FAIL: the cost, sensitivity and affordability board questions cannot be answered from the source. | FAIL, open. 1 of 2 fix rounds used; a second round cannot close item 8 without new data. |
| B: Numbers | FAIL on the original deck (unit labels, a 1-person sum error, a share-basis mismatch, unsourced table values, an unsupported conclusion). Units and labels fixed; ledger rebuilt. | Remaining FAILs need source data: population total, share basis, table source, period for health costs and emissions, cost totals. | FAIL, open. Items listed below. |
| C: Formatter | FAIL on the original deck (two four-chart slides; slide 1 table and map too dense). Rebuilt to one chart or fewer per slide. | PASS at spec level. Final template not supplied, so defaults from the card apply. | PASS (spec), re-check at render. |

Gate A round 1 findings (original deck): no governing thought; answer not up front (the recommendation is absent and "Conclusions" is last); titles are labels ("Scenarios", "Conclusions", "Net Benefit Scenario"); the conclusion that LPG, e-cooking and ethanol give the highest benefits is not supported by the results shown (the net-benefit pathway allocates 0% electricity and 1% ethanol); "poor households are disproportionately affected" has no number behind it.

## Assumptions

1. The board's decision is which stove-mix pathway to plan clean cooking on. The source names no decision, so the ask is inferred. Confirm.
2. The stat-box and chart values on slides 3 and 4 were transcribed from images. The cost/benefit bar chart has no data labels, so no totals are read from it. Total net benefit, investment and fuel costs are `[DATA NEEDED]`.
3. "Deaths avoided ... ppl/yr" is read as deaths avoided per year. Confirm the unit.
4. "BUS$" is read as billion US$, "Mton" as Mt, "h/hh.day" as hours per household per day.
5. The "89" on slide 3 is read as 89%. Check: 89% of 51,525,585 people = 45.9M, which matches the LPG bar (about 45M on the population axis).
6. KNCTS, TSOF, EPC, ICS, FD/ND and e-cooking are undefined in the source. They are used as written, and flagged where they appear. "EPC" is dropped from the board ask because its meaning is unknown.
7. "Biomass ICS (FD)" (slide 3), "Biomass ICS (ND)" (slide 4) and "Collected Improved Biomass" (slide 2) are assumed to be one technology. Confirm.
8. The source of the slide 1 table is not stated. The map caption gives KNBS, 2024. The table is assumed to use the same source; this is unconfirmed.
9. The deck is a pre-read for a board, not presented live. This drives the density limits.
10. No template was supplied, so Gate C uses the card defaults.
11. The "net benefit" in the model is an objective, not a US$ total. The deck never shows a net-benefit total, so the title says "net-benefit pathway" and defines it on slide 4.

## Gate B ledger (mechanical checks, computed with a script)

Calculation lines:

- Population parts: 16,374,954 + 35,150,632 = 51,525,586. Stated total 51,525,585. Difference +1. **FAIL (source)**.
- Population shares: rural 35,150,632 / 51,525,585 = 68.2%; urban 16,374,954 / 51,525,585 = 31.8%. Stated: rural 61.4%, urban 38.6%. **FAIL (basis)**: the stated shares do not follow from the population rows.
- Share basis test against slide 4 blended stove shares, using the target-based shares from slide 2:
  - Using urban = 31.8% (population): Charcoal ICS 4.37% to 4; biomass 3.58% to 4; biogas 2.05% to 2. Matches slide 4 (4 / 4 / 2).
  - Using urban = 38.6% (slide 1 label): Charcoal ICS 4.93% to 5; biomass 3.22% to 3; biogas 1.84% to 2. Does not match slide 4.
  - So slide 4 is consistent with a 31.8% urban basis. The 61.4 / 38.6 labels on slide 1 are not reproduced. Not silently corrected: shown on slide 2 with a DATA NEEDED flag.
- Persons per household: 51,525,585 / 13,886,126 = 3.71. Computed, not sourced; labelled as computed.
- Fuel split: 70 + 30 = 100. **PASS**.
- Urban shares (target-based): 0.50 + 0.30 + 0.10 + 0.10 = 1.00. **PASS**.
- Rural shares (target-based): 0.50 + 0.30 + 0.10 + 0.0175 + 0.0525 + 0.03 = 1.00. **PASS**.
- Net-benefit stove shares: 89 + 7 + 3 + 1 = 100. **PASS**.
- Target-based stove shares (slide 4): 50 + 30 + 10 + 4 + 4 + 2 = 100. **PASS**.
- Deaths avoided: 7,988 − 10,871 = −2,883; −2,883 / 10,871 = −26.5%. Target-based is lower.
- Health costs avoided: 1.58 − 2.18 = −0.60 bn US$; −0.60 / 2.18 = −27.5%. Target-based is lower.
- Time saved: 0.71 − 0.83 = −0.12 h/hh/day; −0.12 / 0.83 = −14.5%. Target-based is lower.
- Emissions avoided: 46.76 − 46.64 = +0.12 Mt; +0.12 / 46.64 = +0.3%. Target-based is marginally higher.
- Conclusion from the deltas: the net-benefit pathway is better on three metrics (deaths, health costs, time). Emissions are effectively equal. It is not better on every metric, so no title says so.
- LPG population check: 0.89 × 51.5M = 45.9M, consistent with the slide 3 bar.

Ledger of every number on the board slides:

| Number | Unit / metric / period | Source | Status |
|---|---|---|---|
| 51,525,585 | people, 2024 | KNBS 2024 (assumed) | Off by 1 from urban + rural |
| 16,374,954; 35,150,632 | people, 2024 | KNBS 2024 (assumed) | As above |
| 13,886,126 | households | KNBS 2024 (assumed) | Sourced, not reconciled |
| 61.4% / 38.6% | share, basis unclear | Source deck p. 2 | FAIL: basis; shown with flag |
| 70% / 30% / 79% | primary fuel / clean access / electrification | Source deck p. 2 | PASS sum; period not stated |
| 0.50, 0.30, 0.10, 0.0175, 0.0525, 0.03 | target-based shares | Source deck p. 4 | PASS sums |
| 89%, 7%, 3%, 1% | net-benefit stove share | Source deck p. 6 | PASS sum; unit fixed to % |
| 10,871 deaths/yr | deaths avoided | Source deck p. 6 | Unit read as deaths/yr (assumption) |
| 2.18 bn US$ | health costs avoided, period | Source deck p. 6 | UNVERIFIABLE: period |
| 46.64 Mt | emissions avoided, period | Source deck p. 6 | UNVERIFIABLE: period |
| 0.83 h/hh/day | time saved | Source deck p. 6 | PASS (unit read) |
| 50%, 30%, 10%, 4%, 4%, 2% | target-based stove share (slide 4) | Source deck p. 7 | PASS sum; basis see above |
| 7,988 deaths/yr; 1.58 bn US$; 46.76 Mt; 0.71 h/hh/day | target-based outcomes | Source deck p. 7 | As above |
| 2,883; 26.5%; 0.60 bn US$; 27.5%; 14.5%; +0.3% | deltas (computed) | Calculated above | PASS |
| 45.9M | LPG population (computed) | 0.89 × 51.5M | Computed |
| 3.7 | persons per household (computed) | 51.5M / 13.9M | Computed |

Gate B round 1 fixes applied: "89" to "89%"; "BUS$" to "bn US$"; "ppl/yr" to "deaths/yr"; "Mton" to "Mt"; "Maximum net-benefit" map heading not used (see issues); conclusion claims on ethanol and electricity removed from the title and the ask; poor-household claim kept only as DATA NEEDED.

Gate B round 2: items still open (cannot be fixed without source data):
1. Population total differs from the sum of urban and rural by 1. Needs the source table.
2. Rural/urban share basis (61.4 / 38.6 vs population-based 68.2 / 31.8). Slide 4 supports the population basis. Needs confirmation.
3. Source of the slide 1 table (KNBS 2024 assumed from map caption).
4. Period for health costs avoided (2.18 / 1.58 bn US$) and emissions avoided (46.64 / 46.76 Mt).
5. Deaths unit "ppl/yr".
6. Total net benefit, investment and fuel cost: none in source.

## Slide specs

Mapping: original slide 1 becomes slide 2; original slide 2 becomes slide 3; original slide 3 becomes slide 4; original slide 4 becomes slide 5; original slide 5 becomes slide 6. Slide 1 is new (executive summary). The map (original slide 1) and the stove-share/wealth charts (original slides 3 and 4) move to backup.

### Slide 1 (new: executive summary; precedes original slide 1)
title:   Net-benefit pathway avoids 10,871 deaths a year, 2,883 more than the target-based mix
so_what: The board should plan clean cooking on the net-benefit pathway, conditional on costs the deck does not yet have.
layout:  2-4 boxes + callout
body:
- Net-benefit pathway: 10,871 deaths avoided a year; 2.18 bn US$ health costs avoided; LPG 89% of stoves.
- Target-based mix (KNCTS targets): 7,988 deaths avoided a year; 1.58 bn US$; LPG 50%.
- Emissions are near-equal: 46.64 vs 46.76 Mt (periods DATA NEEDED).
- Ask: endorse the pathway; investment cost [DATA NEEDED: total investment, US$].
chart:   none
callout: 2,883 fewer deaths avoided a year under the target-based mix (26.5% fewer)
numbers: 10,871 deaths/yr | 7,988 deaths/yr | 2,883 = 10,871 − 7,988 | 26.5% = 2,883 / 10,871 | 2.18 and 1.58 bn US$ (period DATA NEEDED) | 89% and 50% LPG share | 46.64 and 46.76 Mt (period DATA NEEDED)
source:  Zenodo record 16633170 (2025-07-31), EMP-G scenario outputs, source pp. 6 and 7
notes:   The model says the net-benefit pathway avoids about 2,900 more deaths a year than the target mix. We are asking you to plan on it, once costs are in.

### Slide 2 (replaces original slide 1)
title:   70% of Kenyan households still cook with firewood or TSOF, against 30% on clean fuels
so_what: The transition starts from a large gap: most households still rely on biomass.
layout:  2-4 boxes
body:
- 51.5M people and 13.9M households (about 3.7 people per household, computed).
- 70% primary fuel: firewood and TSOF.
- 30% clean-cooking access: LPG, ethanol, e-cooking.
- 79% electrification.
- Rural/urban split: [DATA NEEDED: basis. Source gives 61.4% rural / 38.6% urban; population gives 68.2% / 31.8%].
chart:   none (county map moved to backup; [DATA NEEDED: county table to draw as a sorted bar])
callout: 70% still on firewood or TSOF
numbers: 51,525,585 people (2024) | 16,374,954 urban | 35,150,632 rural (sum 51,525,586: off by 1) | 13,886,126 households | 61.4% / 38.6% stated | 68.2% / 31.8% computed | 70% fuel | 30% clean access | 79% electrification | 3.7 persons per household (computed)
source:  KNBS, 2024 (per map caption; table source not stated: [DATA NEEDED: table source and date])
notes:   Seven in ten households still cook with firewood or TSOF. Clean fuels reach 30%, so the transition starts from a large gap.

### Slide 3 (replaces original slide 2)
title:   Target-based mix fixes LPG at 50% and ethanol at 30%; the model picks 89% LPG
so_what: The two scenarios differ mainly in the stove mix. The comparison shows what letting the model choose the mix changes.
layout:  table
body:
- Net-benefit scenario: the model maximises net benefit and allocates stove shares.
- Target-based scenario: stove shares set from KNCTS targets [DATA NEEDED: define KNCTS].
chart:   none
callout: none
numbers: Target-based shares: urban LPG 0.50, ethanol 0.30, electricity 0.10, charcoal ICS 0.10; rural LPG 0.50, ethanol 0.30, electricity 0.10, charcoal ICS 0.0175, collected improved biomass 0.0525, biogas 0.03 | urban total 1.00 | rural total 1.00 | net-benefit LPG 89% (slide 4)
source:  Zenodo record 16633170 (2025-07-31), scenario definitions, source p. 4
notes:   One scenario lets the model choose the mix, the other follows the targets. Read the next slides for what that choice is worth.

Table:
| Technology | Target-based urban share | Target-based rural share |
|---|---|---|
| LPG | 0.50 | 0.50 |
| Ethanol | 0.30 | 0.30 |
| Electricity | 0.10 | 0.10 |
| Charcoal ICS | 0.10 | 0.0175 |
| Collected improved biomass | – | 0.0525 |
| Biogas | – | 0.03 |
| Total | 1.00 | 1.00 |

### Slide 4 (replaces original slide 3)
title:   Net-benefit pathway is 89% LPG, with 10,871 deaths avoided a year
so_what: LPG supply and affordability are the critical path for the net-benefit pathway.
layout:  chart+callout
body:
- Stove mix: LPG 89%, biogas 7%, biomass ICS (FD) 3%, ethanol 1%; electricity 0%.
- Deaths avoided: 10,871 a year. Time saved: 0.83 h/hh/day.
- Health costs avoided: 2.18 bn US$ (period [DATA NEEDED]).
- Total net benefit, investment and fuel costs: [DATA NEEDED].
chart:   horizontal bar, sorted by share; x = stove share (%); y = technology; highlight LPG in accent, others grey; direct % labels (89%, 7%, 3%, 1%); no legend
callout: LPG 89% of population, about 45.9M people (computed)
numbers: 89% LPG | 7% biogas | 3% biomass ICS (FD) | 1% ethanol | 0% electricity | total 100% | 10,871 deaths/yr | 0.83 h/hh/day | 2.18 bn US$ (period DATA NEEDED) | 51.5M population | 45.9M (0.89 × 51.5M, computed)
source:  Zenodo record 16633170 (2025-07-31), EMP-G net-benefit scenario, source p. 6
notes:   This is the model's choice, not a policy target. The cost chart has no labelled totals, so none is quoted.

### Slide 5 (replaces original slide 4)
title:   Target-based mix avoids 7,988 deaths a year, 26.5% fewer than the net-benefit pathway
so_what: Following the targets gives up about 2,900 deaths avoided a year and 0.6 bn US$ of health benefit.
layout:  chart+callout
body:
- Health costs avoided: 1.58 bn US$ vs 2.18 bn US$ (27.5% lower).
- Time saved: 0.71 vs 0.83 h/hh/day (14.5% lower).
- Emissions avoided: 46.76 vs 46.64 Mt (+0.3%, near-equal).
- Ethanol 30% vs 1%; LPG 50% vs 89%.
chart:   sorted bar, two bars: net-benefit 10,871 (grey) and target-based 7,988 (accent); direct labels; x from zero; no legend
callout: 2,883 fewer deaths avoided a year (26.5%)
numbers: 7,988 deaths/yr | 10,871 deaths/yr | 2,883 = 10,871 − 7,988 | 26.5% = 2,883 / 10,871 | 1.58 and 2.18 bn US$ | 0.60 bn US$ = 2.18 − 1.58 | 27.5% = 0.60 / 2.18 | 0.71 and 0.83 h/hh/day | 14.5% = 0.12 / 0.83 | 46.76 and 46.64 Mt | +0.3% = 0.12 / 46.64 | LPG 50% and 89% | ethanol 30% and 1% | periods for health and emissions DATA NEEDED
source:  Zenodo record 16633170 (2025-07-31), EMP-G custom stove-share scenario (source p. 7) and net-benefit scenario (source p. 6)
notes:   The target mix has more ethanol, which the model does not select. The trade is about 2,900 deaths a year against following the KNCTS targets.

### Slide 6 (replaces original slide 5)
title:   Endorse the LPG-led net-benefit pathway, subject to costed investment and affordability
so_what: The board endorses the pathway as the planning basis and requires costing and affordability work before any funding commitment.
layout:  2-4 boxes
body:
- What: plan on the net-benefit pathway (LPG 89%), not the target mix (LPG 50%).
- Cost and return: [DATA NEEDED: investment, annual cost, net benefit, payback]; 2.18 bn US$ health costs avoided (period DATA NEEDED).
- When and who: [DATA NEEDED: timeline; accountable agency].
- Main risk: LPG affordability for poor households [DATA NEEDED: share able to pay].
chart:   none
callout: Decision: endorse, conditional on costs [DATA NEEDED]
numbers: 89% LPG | 50% LPG | 10,871 deaths/yr | 7,988 deaths/yr | 2.18 bn US$ (period DATA NEEDED) | 1% ethanol (net-benefit) | 0% electricity (net-benefit)
source:  Zenodo record 16633170 (2025-07-31), EMP-G scenarios (source pp. 6 and 7); costs, timing and owner not in source
notes:   Ethanol and electricity are not in the net-benefit pathway, so any subsidy for them needs its own evidence. Deforestation is not yet accounted for (source future work). Future-work items (stove specifications, fuel naming, safety as a benefit) belong in the appendix, not in the board ask.

## Presenter note

- Opening line: "The model says the net-benefit pathway avoids 2,883 more deaths a year than the target-based mix. We are asking you to plan on it, once costs are in."
- Three key points: (1) 70% of households still cook with firewood or TSOF. (2) The net-benefit pathway avoids 10,871 deaths a year, led by LPG at 89%, and is better on deaths, health costs and time; emissions are equal. (3) The cost side is not yet quantified, so the endorsement is conditional.
- The ask: endorse the LPG-led net-benefit pathway as the planning basis; require total investment, fuel and subsidy cost, timeline, owner and affordability analysis before funding.
- Likely board questions:
  1. What does it cost, and who pays? [DATA NEEDED]
  2. How sensitive is the ranking to the assumptions? The source has two scenarios and no sensitivity test. [DATA NEEDED]
  3. Can poor households afford LPG? The source does not quantify this. [DATA NEEDED]
  4. Why does the model pick 89% LPG, and what if LPG supply is constrained?
  5. Why is the ethanol subsidy in the earlier draft when the model selects 1% ethanol?
  6. What does deforestation do to the result? It is not modelled.
  7. Does the 2,883-death gap hold if the health-cost period changes? Period DATA NEEDED.

## Open issues for the user

1. Population total is off by 1 (sum of urban and rural). Confirm the source table.
2. Rural/urban share basis: slide 1 labels (61.4 / 38.6) do not match population (68.2 / 31.8), and slide 4 matches the population basis. Confirm.
3. Source and date of the slide 1 table (KNBS 2024 assumed).
4. Period for the health-cost and emissions figures.
5. Deaths unit: "ppl/yr" read as deaths per year.
6. Total net benefit, investment, fuel and subsidy cost; timeline; owner; affordability for poor households. These are needed for Gate A item 8.
7. Definitions: KNCTS, TSOF, EPC (dropped), ICS, FD/ND; confirm that the three biomass labels are one technology.
8. The original slide 4 map heading "Maximum net-benefit cooking technology" sits on a fixed-share scenario. Confirm whether the map shows the per-location optimum inside fixed shares, or is mislabelled.
9. Electricity and ethanol: the source's conclusions name them as highest-benefit, but the net-benefit pathway allocates 0% and 1%. Per-technology benefit results are needed to support any claim.
10. Typos in the original deck: "Intergrated", "deforetrstaion", "cookstoves/ fuel naming". Fixed in the spec wording; the original deck needs them fixed too.

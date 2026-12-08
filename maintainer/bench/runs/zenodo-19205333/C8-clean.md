Read QUARTERMASTER.md, `input.md`, and all five slide images. The rebuilt deck is below: a cover, six main slides (exec summary, four evidence slides, the ask) and one appendix slide. Gate B is still open on slides 3 and 4 because the source gives no printed values for their charts.

## The deck

**Cover (not counted)**
```
Second Carbon Budget Programme
CCAC recommended budgets for 2031–35 and 2036–40 (provisional)
Briefing to the Joint Oireachtas Committee on Climate, Environment and Energy · June 2025
```

### Slide 1
```
title:        Back the CCAC's recommended budgets now: delay overshoots early budgets and costs more
so_what:      The Committee should back the recommended budgets and require faster action now.
relationship: Governing thought + SCR (exec summary)
pattern:      text-rows
focal:        Ask row
visual:
  - row: Situation | The Climate Act requires budgets aligned with limiting dangerous temperature rise under the Paris Agreement.
  - row: Complication | Current policies would overshoot early budgets; delay locks in carbon and stranded assets.
  - row: Resolution | The CCAC recommends CB3 (2031–35) at 160 Mt CO2e and provisional CB4 (2036–40) at 120 Mt CO2e.
  - row: Feasibility | Realisable with current technology, but needs massive acceleration; markets alone will not deliver it.
  - row: Ask | [DATA NEEDED: decision requested, cost, return, timing, owner, main risk] | focal
side:         none
chart_data:   none
numbers:      160 | Mt CO2e | CB3 budget | 2031–35 | printed label
              120 | Mt CO2e | CB4 budget (provisional) | 2036–40 | printed label
              200 | Mt CO2e | CB2 budget | 2026–30 | printed label
source:       CCAC, Second Carbon Budget Programme presentation, June 2025 (slides 2, 9, 10, 13); climatecouncil.ie/carbonbudgets/carbonbudgetproposal2031-2040/
notes:        Open with the legal requirement, then the tighter budgets. Say "provisional" for CB4 every time.
```

### Slide 2
```
title:        Recommended budgets tighten 40% by 2036–40 (provisional), so cuts must accelerate
so_what:      Each budget is tighter than the last, so emissions must fall faster from now.
relationship: Change over time (budget periods)
pattern:      chart
focal:        CB4 column (accent); other bars grey
visual:
  - column: CB1 2021–25 | 295
  - column: CB2 2026–30 | 200
  - column: CB3 2031–35 | 160
  - column: CB4 2036–40 (provisional) | 120 | focal
side:
  - point: CB3 vs CB2: | 160 vs 200 Mt CO2e (−20%)
  - point: CB4 vs CB3: | 120 vs 160 Mt CO2e (−25%)
chart_data:   type=column; unit=Mt CO2e per five-year budget; highlight=CB4; diff=CB2>CB4:-40%; CB1 2021–25=295; CB2 2026–30=200; CB3 2031–35=160; CB4 2036–40 (provisional)=120
numbers:      295 | Mt CO2e | CB1 | 2021–25 | printed label
              200 | Mt CO2e | CB2 | 2026–30 | printed label
              160 | Mt CO2e | CB3 | 2031–35 | printed label
              120 | Mt CO2e | CB4 (provisional) | 2036–40 | printed label
              −40% | % | CB2→CB4 | 2026–30 to 2036–40 | (120 − 200) ÷ 200 = −40%
              −20% | % | CB2→CB3 | (160 − 200) ÷ 200 = −20%
              −25% | % | CB3→CB4 | (120 − 160) ÷ 160 = −25%
source:       CCAC, Carbon budget proposal 2031–2040, climatecouncil.ie, June 2025 (slide 2). Bar labels as printed; unit per y-axis, Mt CO2e. [DATA NEEDED: confirm the bar labels are five-year totals; CB2 bar looks closer to 225 than 200]
notes:        Emissions for 2021–23 (diamond markers) carry no printed values, so they are not shown. Budgets are CCAC recommendations, not adopted levels.
```

### Slide 3
```
title:        Current policies would overshoot early budgets, and ambitious paths cost less
so_what:      Delay adds risk and cost; the ambitious path is the lower-cost route.
relationship: Consequence chain (delay → overshoot → cost)
pattern:      chart (line)
focal:        CB-aligned path (accent); WEM and WAM in grey
visual:
  - line: Historic | [DATA NEEDED: printed values 2015–2023]
  - line: WEM | [DATA NEEDED: printed values 2024–2050]
  - line: WAM | [DATA NEEDED: printed values 2024–2050]
  - line: CB-aligned band | [DATA NEEDED: printed range] | focal
side:
  - point: Locks in carbon: | Delay locks in carbon and stranded assets.
  - point: Relies on removal: | Increases reliance on unproven carbon-removal technologies.
  - point: Costs more: | Higher long-term costs and risks; >€20bn compliance cost for missing EU target [DATA NEEDED: source, year, EU target].
chart_data:   none [DATA NEEDED: printed annual energy-related emissions 2015–2050 for historic, WEM, WAM and CB-aligned band, from Daly et al. (2024). Until then, the chart cannot be drawn without estimating values.]
numbers:      >€20bn | € | compliance cost for missing EU target | period not stated | [DATA NEEDED]
source:       Daly et al. (2024), Pathways for Ireland's energy system to 2050; modelling for the CCAC Second Carbon Budget Programme. climatecouncil.ie/media/CBWG%20Report%20TIMES-Ireland%20Model.pdf
notes:        These are model scenarios, not forecasts. The board may ask for the size of the overshoot (Mt) and the cost gap (€). Both are DATA NEEDED. Also say that delay "misses out on opportunities of early transition" (source).
```

### Slide 4
```
title:        Lower energy demand makes carbon budgets more feasible as renewables displace fossil fuels
so_what:      Cutting energy demand significantly increases feasibility, so demand measures belong in the plan.
relationship: Change over time (fuel mix)
pattern:      chart (stacked area)
focal:        Renewables (accent); oil, gas, coal and peat and bioenergy in grey
visual:
  - area: Renewables | [DATA NEEDED: printed values] | focal
  - area: Oil | [DATA NEEDED]
  - area: Natural gas | [DATA NEEDED]
  - area: Coal & peat | [DATA NEEDED]
  - area: Bioenergy | [DATA NEEDED]
side:
  - point: Demand falls: | Falling energy demand despite a growing economy.
  - point: Efficiency: | Systems efficiency: public-transport-oriented housing, materials efficiency, "right-sizing".
  - point: Feasibility: | Lower-demand scenarios significantly increase the feasibility of carbon budgets.
chart_data:   none [DATA NEEDED: printed annual primary energy by fuel, 2020–2050, TIM-Carbon-Budget scenario cb2024-300mt. The source chart has no printed values; reading them off the image would be ESTIMATED.]
numbers:      none printed; 2020–2050 period; scenario "mitigation_cb2024-300mt" (from source URL)
source:       TIM-Carbon-Budget (Aug 2024), primary energy by fuel, epmg.netlify.app/TIM-Carbon-Budget-August_2024/results/overview/primary-energy (scenario mitigation_cb2024-300mt); CCAC presentation, June 2025 (slide 6)
notes:        Renewables and electrification are "far more efficient than fuels & combustion" (source). Oil and gas shares fall sharply in the scenario. The "significantly" wording is the source's; it has no number yet.
```

### Slide 5
```
title:        Markets alone will not end fossil dependence; government must remove hurdles
so_what:      The State must act on four levers now, not leave the transition to markets.
relationship: Reasons or actions under one claim
pattern:      pillars
focal:        Phase-out pillar (accent)
visual:
  - top: A long-term vision and plan to end fossil fuel dependence is still needed.
  - pillar: Enablers | Infrastructure, information, habits, knowledge and workforce
  - pillar: Finance | High upfront investment that pays off over the long run
  - pillar: Phase-out | Actively phase out fossil fuels, not just incentivise clean technologies | focal
  - pillar: Alignment | Align State agencies' mandates with climate action, including the economic growth model
side:         none
chart_data:   none
numbers:      none
source:       CCAC, Second Carbon Budget Programme presentation, June 2025 (slide 10)
notes:        The source says "we cannot catch up later". Pair that with the Phase-out pillar. The 2040s target from the original title is not used because its source is not in the deck.
```

### Slide 6
```
title:        Back CCAC budgets for 2031–40 and call for a plan to end fossil fuel dependence
so_what:      The Committee should endorse the budgets and call for the plan. [Decision assumed; confirm.]
relationship: Ask
pattern:      text-rows
focal:        Decision row
visual:
  - row: Decision | Endorse CCAC CB3 (2031–35, 160 Mt CO2e) and provisional CB4 (2036–40, 120 Mt CO2e) | focal
  - row: Plan | Call for a long-term vision and plan to end fossil fuel dependence
  - row: How much | [DATA NEEDED: cost of the transition]
  - row: Return | [DATA NEEDED: avoided costs, €, with source]
  - row: When | [DATA NEEDED: decision date and plan timetable]
  - row: Who | [DATA NEEDED: accountable department or body]
  - row: Main risk | [DATA NEEDED: main risk and mitigation]
side:         none
chart_data:   none
numbers:      160 | Mt CO2e | CB3 | 2031–35 | printed label
              120 | Mt CO2e | CB4 (provisional) | 2036–40 | printed label
source:       CCAC, Carbon budget proposal 2031–2040, climatecouncil.ie, June 2025
notes:        Likely board questions: (1) What does meeting CB3 and CB4 cost, compared with the current-policy path? [DATA NEEDED] (2) Is current technology enough for a provisional CB4? (Source says "realisable" with no cost or timing.) (3) What is the Government's own position? [DATA NEEDED]
```

### Appendix A1
```
title:        Climate Act alignment needs transformation, not transition, across six sectors
so_what:      Context for the Committee: the Climate Act sets the test, and the sector list shows its scope.
relationship: Detail (appendix)
pattern:      text-rows
focal:        Transformation row
visual:
  - row: Legal basis | The Climate Act requires budgets aligned with limiting dangerous temperature rise under the Paris Agreement and climate justice.
  - row: Sectors | Agriculture, transport, buildings, industry, electricity and materials.
  - row: Early action | Brings greater benefits and lowers long-term costs.
  - row: Pace | Solutions are available, but need a step-change in ambition and departure from the status quo.
  - row: Context | Geopolitical crises call for strengthening, not backtracking, on commitments and ambition.
side:         none
chart_data:   none
numbers:      six sectors (count of listed sectors)
source:       CCAC, Second Carbon Budget Programme presentation, June 2025 (slide 13)
notes:        Source says "crises is"; corrected to "crises call". "Early action lowers long-term costs" is the source's claim, not quantified.
```

---

## Presenter note

**Opening line:** "The Climate Act requires carbon budgets aligned with the Paris goal. The Council now recommends tighter budgets: 160 Mt CO2e for 2031–35 and 120 Mt CO2e for 2036–40, the latter provisional."

**Three key points**
1. The budgets tighten 40% from CB2 to CB4 (slide 2).
2. Current policies would overshoot early budgets, and delay costs more (slide 3). Cost figures are DATA NEEDED.
3. The budgets are achievable with current technology, but only with faster action and a government-led plan (slides 4–5).

**Ask:** Endorse CB3 and provisional CB4, and call for a plan to end fossil fuel dependence. The "how much / return / when / who / main risk" fields are still DATA NEEDED, so the ask is not yet complete.

---

## Working notes

**Gate summary**
- **Gate A (story): FAIL → fixed.** Blocking items: slide 3 "will cause" overclaimed a scenario result, and "ambitious paths cost less" and ">€20bn" had no number or source in the deck. Fixed by adding "would", a DATA NEEDED flag on each figure, and an exec summary that carries the recommendation up front. Topic titles ("Conclusion", "Energy transition aligned with carbon budgets") were rewritten as claims. Checkers were run as hats in one pass, not as separate reviewers.
- **Gate B (words + evidence): OPEN on slides 3 and 4.** Their charts have no printed values. Drawing them would mean estimating from the image, which is blocking. Slide 2 arithmetic checked (see ledger). Fact hat: €20bn, the WEM/WAM definitions and the "early 2040s" title are not traceable in the source.
- **Gate C (polish): PASS with notes.** Removed the three press screenshots from the original slide 1 (Business Post, Irish Times, RTÉ). They are media headlines, not evidence, and they would crowd the slide. Single orange accent used only for the focal element, per the source template. Sentence case, consistent source lines and page numbers. Original slide 2 (energy) is now slide 4, and original slide 1 (budgets) is now slide 2.

**Assumptions** (no answers to the four brief questions were given, so these are stated instead)
1. Decision: the Committee endorses CCAC CB3 and CB4 and calls for a plan (taken from the source's last bullet, "create a long-term vision and plan"). Confirm.
2. Pre-read, so up to 80 words per slide. If the deck is presented live, the budget drops to 30 words and slides 1, 5 and 6 need trimming.
3. Length: six main slides plus one appendix (within the 5–7 default).
4. Bar labels are five-year budget totals in Mt CO2e (the chart axis is greenhouse gas emissions, and 5 × annual bar height matches the CB3 and CB4 labels).
5. The source is dated June 2025. Today is 8 December 2026, and I have not checked whether the proposal has been adopted, changed or superseded.

**Open issues**
- Slide 3: needs printed scenario values (Daly et al. 2024), the source and period for >€20bn, and the cost comparison behind "cost less". Blocking until supplied.
- Slide 4: needs printed fuel-mix values for scenario cb2024-300mt. Blocking until supplied.
- Slide 2: confirm the CB2 label (200) against the CCAC source; its bar looks nearer 225.
- Slide 6 and the exec summary: the ask has six DATA NEEDED fields. The deck is not board-ready until they are filled.
- Original slide 4 title, "by the early 2040s": no source in the deck. Not used in the rebuilt titles.

**DATA NEEDED**
1. Slide 3: annual emissions 2015–2050 (historic, WEM, WAM, CB-aligned band).
2. Slide 3: source, year and scope of the >€20bn EU compliance cost.
3. Slide 3: definitions of WEM and WAM scenarios.
4. Slide 3: cost comparison in € (current policy vs ambitious path).
5. Slide 4: annual primary energy by fuel, 2020–2050.
6. Slide 6: cost of transition; avoided costs (€, sourced); decision date and timetable; accountable body; main risk.
7. Slide 2: confirm bar-label units and the CB2 value.
8. Current status of the programme as of December 2026.

**UNVERIFIED** (not checked against the sources or the web; I have no web access in this session)
- Daly et al. (2024) reference details, as written in the input.
- Whether CB2 is adopted and in force.
- The programme's current status.
- The external URLs were not opened.

**Number ledger**

| Slide | Number | Unit | Metric | Period | Source / calc |
|---|---|---|---|---|---|
| Exec, 2, 6 | 160 | Mt CO2e | CB3 budget | 2031–35 | printed label (slide 1) |
| Exec, 2, 6 | 120 | Mt CO2e | CB4 budget (provisional) | 2036–40 | printed label (slide 1) |
| Exec, 2 | 200 | Mt CO2e | CB2 budget | 2026–30 | printed label (slide 1) |
| 2 | 295 | Mt CO2e | CB1 budget | 2021–25 | printed label (slide 1) |
| 2 | −40% | % | CB2→CB4 | 2026–30 to 2036–40 | (120 − 200) ÷ 200 |
| 2 | −20% | % | CB2→CB3 | | (160 − 200) ÷ 200 |
| 2 | −25% | % | CB3→CB4 | | (120 − 160) ÷ 160 |
| 3 | >€20bn | € | compliance cost, missing EU target | not stated | source text (no citation) |
| 6 | 2031–40 | year | budget horizon | | derived from CB3 and CB4 periods |

Cross-slide check: 160, 120 and 200 match across the exec summary, slide 2 and the ask. Percentages and the title "40%" match the calculation.

---

## Lessons (paste into the next deck)
1. Never chart a value read off a source image. Get the printed numbers first, or flag `[DATA NEEDED]` before Gate B.
2. Every € or % figure needs a source line with a page or table, including one from a body bullet.
3. Titles of "Conclusion" or "Energy transition aligned with…" are topics. Rewrite them as a claim with a number before Gate A.
4. Scenario results are conditional. Titles say "would", not "will", unless the source states an outcome as certain.
5. Remove press screenshots from board decks. Cite the primary source instead.
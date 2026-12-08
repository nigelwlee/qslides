I have the text and all five slide images, so I can build the deck. The image paths in the input were wrong, but the images sit in `zenodo-19205333/`.

## Deck

### Slide 1
```
title:        Endorse CCAC budgets CB3 and CB4: delay would overshoot them and raise costs
so_what:      Committee should back the CB3 and CB4 budgets and a plan to end fossil fuel dependence.
relationship: Governing thought (decision)
pattern:      text-rows
focal:        The word "Endorse" in the title (accent)
visual:
  - row: Recommendation | CCAC recommends Carbon Budget 3 (2031–35) and CB4 (provisional 2036–40)
  - row: Risk of delay | Current policies overshoot carbon budgets; overshoot must be carried forward
  - row: Why act now | Early action brings greater benefits and lowers long-term costs
  - row: Ask | Endorse CB3 and CB4, and a long-term plan to end fossil fuel dependence | focal
side:         none
chart_data:   none
numbers:      CB3 = 160 | Mt CO2e | budget | 2031–35 | printed label
              CB4 = 120 | Mt CO2e | budget | 2036–40 (provisional) | printed label
              Cost of delay | [DATA NEEDED: cost of delay or of the CB3/CB4 pathway, €bn, with source]
source:       Zenodo 19205333 (CCAC briefing to Joint Oireachtas Committee, June 2025), slides 2, 3, 5 (orig. pp. 2, 9, 13)
notes:        Source is a CCAC proposal, not a committee decision. We assume the committee is the audience and endorsement is the ask. Cost and return figures are not in the source; the board will ask for them.
```

### Slide 2
```
title:        Proposed CB4 budget of 120 Mt is 40% below CB2's 200 Mt
so_what:      The budgets tighten sharply, so the reduction from today's path is large, not incremental.
relationship: Change between two points
pattern:      chart (column)
focal:        CB4 bar (accent)
label:        Carbon budget totals, Mt CO2e (unit to confirm against source)
visual:
  - column: CB1 (2021–25) | 295 | budget
  - column: CB2 (2026–30) | 200 | budget
  - column: CB3 (2031–35) | 160 | budget
  - column: CB4 (2036–40, provisional) | 120 | budget | focal
side:
  - point: Halving the pace | CB4 is 60% of CB2's total over 5 fewer years (see note)
chart_data:   type=column; unit=Mt CO2e; highlight=CB4; diff=CB2>CB4:-40%; CB1=295; CB2=200; CB3=160; CB4=120
numbers:      CB1 = 295 | Mt CO2e | budget | 2021–25 | printed label
              CB2 = 200 | Mt CO2e | budget | 2026–30 | printed label
              CB3 = 160 | Mt CO2e | budget | 2031–35 | printed label
              CB4 = 120 | Mt CO2e | budget | 2036–40 (provisional) | printed label
              CB2 → CB4 change | % | (120 − 200) ÷ 200 = −40% | 2026–30 to 2036–40
source:       Zenodo 19205333, slide 1 (orig. p. 2), CCAC carbon budget proposal: https://www.climatecouncil.ie/carbonbudgets/carbonbudgetproposal2031-2040/
notes:        I drew the chart from the printed budget totals, not the bar heights. In the source image the CB2 bars look like about 45 Mt a year (≈225 over five years), not the printed 200. That is a chart error until checked. Side point: drop it if the check fails. Units ("Mt CO2e") read from a small axis label; confirm before the board.
```

### Slide 3
```
title:        Current policies would overshoot carbon budgets and lock in stranded assets
so_what:      Delay does not just miss a target; it locks in carbon and stranded assets.
relationship: Change over time (scenario comparison)
pattern:      chart (line), source image
focal:        CB-aligned path (accent)
label:        Energy-related CO2 emissions by scenario, Mt (axis label read from image)
visual:
  - line: Historic | to 2022 | grey
  - line: WEM and WAM (current policies) | above CB-aligned after 2025 | grey
  - line: CB-aligned | falls to near zero by ~2045 | focal
side:
  - point: Overshoot carried forward | Climate Act requires it to be carried into later budgets
  - point: Costs of delay | Higher long-term costs and risks (per source)
  - point: Compliance cost | [DATA NEEDED: €20bn figure source and scope]
chart_data:   none [DATA NEEDED: annual series for Historic, WEM, WAM and CB-aligned, with the carbon budgets overlaid; values are not printed in the source]
numbers:      Compliance cost for missing EU target | €bn | >20 | [DATA NEEDED: year, scope, source]
source:       Daly et al. (2024), Pathways for Ireland's energy system to 2050; CBWG report, TIMES-Ireland Model (orig. p. 9)
notes:        The chart does not show the carbon budgets, so it cannot itself prove overshoot. Add the budget lines before the board. "Would" replaces "will" because the result is a modelled scenario. The ambitious-scenario cost claim was removed from the body (see appendix).
```

### Slide 4
```
title:        In the carbon-budget scenario, renewables and electrification replace fossil fuels
so_what:      The fossil fuel phase-out is a supply switch to renewables, not just a demand cut.
relationship: Parts of a total over time
pattern:      chart (stacked area), source image
focal:        Renewables band (accent)
label:        Primary energy consumption by fuel, TWh, 2020–2050
visual:
  - area: Renewables | grows to become the largest band | focal
  - area: Oil, natural gas, coal and peat | shrink to small shares by 2040s | grey
  - area: Bioenergy | small, roughly flat | grey
side:
  - point: Efficiency | Renewables and electrification use less energy than fuels and combustion
  - point: Demand | Systems efficiency and right-sizing lower demand further
  - point: Feasibility | Lower-demand scenarios make carbon budgets more feasible
chart_data:   none [DATA NEEDED: primary energy by fuel, 2020–2050, TWh, exported from the TIM-Carbon-Budget model scenario; values are not printed in the source]
numbers:      Scenario | none | mitigation, "cb2024-300mt" (from source URL) | [DATA NEEDED: confirm which carbon budget this scenario uses, since it is 300 Mt and CB2 is 200 Mt]
source:       Zenodo 19205333, slide 2 (orig. p. 6); TIM Carbon Budget model, scenario results: https://epmg.netlify.app/TIM-Carbon-Budget-August_2024/results/overview/primary-energy
notes:        I dropped "falling energy demand". The chart shows total demand falling to about 2035 and then edging back up to 2050. The scenario URL names a 300 Mt budget, which does not match the 200 Mt CB2 figure on slide 2. Resolve before the board.
```

### Slide 5
```
title:        Ending fossil dependence by the early 2040s is realisable with current technology
so_what:      The target is achievable now; the binding constraint is government action and speed.
relationship: Reasons or actions under one claim
pattern:      pillars
focal:        "Government's role" pillar (accent)
label:        What government must do to end fossil fuel dependence
visual:
  - top: Markets and behaviour change alone will not deliver this; government must act
  - pillar: Infrastructure and capability | Infrastructure, information, habits, knowledge, workforce
  - pillar: Finance | Energy transition needs high upfront investment that pays off long term
  - pillar: Phase out fossil fuels | Actively phase out fossil fuels, not just incentivise clean technology | focal
  - pillar: Align State agencies | Align agency mandates with climate action and economic growth
side:         none
chart_data:   none
numbers:      Target year | year | early 2040s | source wording
              Investment | €bn | [DATA NEEDED: investment required, period and source]
source:       Zenodo 19205333, slide 4 (orig. p. 10)
notes:        The source says "massive acceleration is needed; we cannot catch up later". Use that line when asked about timing. The title says "realisable", as the source does, not "will be delivered".
```

### Slide 6
```
title:        Endorse CB3 and CB4 now: early action lowers long-term costs
so_what:      The committee should endorse the budgets now, since early action is cheaper than late action.
relationship: Resolution (ask)
pattern:      text-rows
focal:        The ask row (accent)
label:        The decision for the committee
visual:
  - row: What | Endorse CCAC carbon budgets CB3 (2031–35, 160 Mt) and CB4 (2036–40, provisional 120 Mt) | focal
  - row: How much | [DATA NEEDED: cost of the CB3/CB4 pathway, €bn, by period]
  - row: Return | Early action brings greater benefits and lowers long-term costs; quantified return [DATA NEEDED]
  - row: When | Decision now, so the 2031–35 budget can be met
  - row: Who | Government, with State agencies aligned to climate action (per source)
  - row: Main risk | Delay leads to overshoot, reliance on unproven carbon removal, and stranded assets
side:         none
chart_data:   none
numbers:      CB3 = 160 | Mt CO2e | 2031–35 | printed label
              CB4 = 120 | Mt CO2e | 2036–40 (provisional) | printed label
source:       Zenodo 19205333, slides 3 and 5 (orig. pp. 9, 13); CCAC proposal
notes:        "Who decides" is not stated in the source; assumed to be the committee. Cost and return are the board's first two questions and are not in the source.
```

### Appendix A1
```
title:        Board needs cost and scenario evidence before it endorses the budgets
so_what:      Four claims in the original deck lack evidence in the source; they are listed here, not in the main deck.
relationship: Exact values must stay
pattern:      table
focal:        Row 1, cost evidence (accent)
label:        Evidence gaps to close before the board
visual:
  - table header: Item | Status
  - row: Cost of delay and of CB3/CB4 pathway | [DATA NEEDED: €bn, period, scenario, source]
  - row: "Ambitious scenarios are less costly than current policy pathways" | [DATA NEEDED: cost comparison figures; claim removed from body]
  - row: ">€20bn compliance costs for missing EU target" | [DATA NEEDED: year, scope, source; UNVERIFIED]
  - row: Scenario definitions (WEM, WAM, CB-aligned) | [DATA NEEDED: definitions and assumptions]
  - row: CB2 bar heights vs printed 200 Mt | [DATA NEEDED: confirm against CCAC source; see slide 2]
  - row: Scenario budget "300 Mt" vs CB2 "200 Mt" | [DATA NEEDED: confirm budget used in scenario]
  - row: Currency of current status | [DATA NEEDED: whether the CCAC proposal has since been adopted or revised; source is dated June 2025]
  - row: Carbon budget units | [DATA NEEDED: confirm Mt CO2e vs Mt CO2e per year on axis]
side:         none
chart_data:   none
numbers:      none beyond the items above
source:       Zenodo 19205333 (June 2025)
notes:        The source is 18 months old. Confirm current status before presenting.
```

## Presenter note

- **Opening line:** "We are asking you to endorse the CCAC's carbon budgets CB3 and CB4 now, because delay means higher costs and overshoot."
- **Three key points:** (1) The budgets tighten 40% from CB2 to CB4 (200 to 120 Mt, printed values). (2) Current policies would overshoot; the modelled path shows delay locks in stranded assets. (3) Ending fossil dependence by the early 2040s is realisable with current technology, but needs government action now.
- **The ask:** Endorse CB3 and CB4 and a long-term plan to end fossil fuel dependence. Cost, return and the owner of the plan are not yet in the source.
- **Likely board questions:** "What does it cost?" (DATA NEEDED). "Is this still the current proposal?" (Source is June 2025; confirm.) "What if we miss the budget?" (Source says overshoot is carried forward under the Climate Act.) "Why is CB2 200 Mt when the scenario says 300 Mt?" (Open, see A1.)

## Working notes

**Gate summary:**
- **Gate A (story):** FAIL, fixed. Original slide 3 title "will cause" overclaimed a modelled result; changed to "would". Original slide 4 title stated a 2040s target as achieved; now "is realisable". Original slide 5 "Conclusion" was a topic title; replaced with an action title and the ask. The "less costly" claim had no evidence in the deck; removed from body. Original slide 1 (press screenshots) dropped: headlines are not evidence.
- **Gate B (words + evidence):** FAIL, fixed. The slide 2 bar heights do not match the printed CB2 value; chart rebuilt from printed totals. Slide 3 chart does not show budgets; flagged as open. Slide 4 "falling demand" was not supported by the chart; removed.
- **Gate C (polish):** PASS after the edits above. One accent (orange), grey elsewhere; source line and page number on every slide.

**Assumptions:**
- The committee is the audience and "endorse" is the ask. The source gives no explicit decision.
- Length: you did not give one. I used 6 main slides plus one appendix.
- Presented live; the 4 brief questions were not asked, so these assumptions stand until you say otherwise.

**Open issues (blocking until resolved):**
1. Slide 2 CB2 bar heights (~45 Mt/yr, ≈225 over five years) do not match the printed 200 Mt. Check against the CCAC source.
2. Slide 4 scenario is labelled 300 Mt; CB2 is 200 Mt. Confirm which budget the scenario uses.

**Number ledger:**

| Slide | Value | Unit | Metric | Period | Calculation | Source |
|---|---|---|---|---|---|---|
| 1, 2, 6 | 295, 200, 160, 120 | Mt CO2e | Budget totals | 2021–25, 2026–30, 2031–35, 2036–40 | printed | slide 2 (orig. p.2) |
| 2 | −40% | % | CB2 → CB4 | 2026–30 → 2036–40 | (120 − 200) ÷ 200 | derived |

**`[DATA NEEDED]` list:** cost of delay and of the CB3/CB4 pathway (€bn); return; owner of the plan; compliance-cost figure (>€20bn) source and scope; scenario series for chart; budget overlay for slide 3; energy-by-fuel series for slide 4; investment figure for slide 5; current status of the proposal.

**UNVERIFIED:** ">€20bn compliance costs for missing EU target"; "Ambitious scenarios are less costly". Both come from the source only; I did not check them outside.

## Lessons (paste with the next deck)
1. Check chart bar heights against labelled totals before using a chart; if they differ, rebuild from the printed values.
2. Do not title a target or scenario as achieved; use "would" or "is realisable".
3. Check that a scenario's budget number matches the budget the deck uses before the chart goes in.
4. Remove any claim whose evidence is not in the deck, and move it to the appendix as DATA NEEDED.
5. Check the source date against today's date before presenting; flag stale status.
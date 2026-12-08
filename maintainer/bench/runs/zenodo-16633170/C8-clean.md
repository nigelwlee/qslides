I read QUARTERMASTER.md, the input text, and all five slide images. Several source values don't reconcile, so the deck flags them rather than repeating them.

**Assumptions (no answers were given):** pre-read, not presented live; 5 main slides plus appendix; decision owner and model horizon unknown. Gates run inline as my own checks, not separate checker agents.

## Main deck

### Slide 1
```
title:        A net-benefit mix led by LPG avoids 36% more deaths than KNCTS-target shares
so_what:      Plan the transition around the net-benefit mix, once its investment cost is known.
relationship: One number that matters
pattern:      big-number
focal:        +36%
visual:
  - number:  +36% | deaths avoided, net-benefit mix vs KNCTS-target mix | focal
  - compare: 10,871 vs 7,988 deaths avoided per year [DATA NEEDED: unit; source reads "pp/yr"]
  - line:    Investment cost per scenario: [DATA NEEDED: not printed in source]
side:         none
chart_data:   none
numbers:      +36% | % | deaths avoided | [DATA NEEDED: model year] | 10,871 ÷ 7,988 − 1 = +36.1%
source:       EMP-G 2025, Net Benefit Scenario (p.6) and Custom Stove Share Scenario (p.7); Zenodo 16633170, 2025-07-31
notes:        The ratio is unit-free, but the title's word "deaths" depends on the unit being confirmed. Net-benefit totals are not printed in the source.
```

### Slide 2
```
title:        Seven in ten Kenyan households still cook mainly with firewood or TSOF
so_what:      Most households are not yet on clean fuels, so scale-up is the core task.
relationship: One number that matters
pattern:      big-number
focal:        70%
visual:
  - number:  70% | firewood or TSOF | focal
  - compare: 30% | clean fuels (LPG, ethanol, e-cooking)
side:         none
chart_data:   none
numbers:      70% | % | primary cooking fuel | [DATA NEEDED: year] | 70 + 30 = 100 ✓
source:       Zenodo 16633170, Kenya's Household Cooking Landscape (p.2); KNBS 2024
notes:        [DATA NEEDED: confirm the base is households, not population; the title depends on it]. "TSOF" is not defined in the source ([DATA NEEDED: define TSOF]).
```

### Slide 3
```
title:        Net-benefit mix beats KNCTS-target shares on health and time, with near-equal emissions
so_what:      The optimised mix gives larger health and time gains for near-identical emissions. Its cost is not yet shown.
relationship: Change between two points, across four metrics
pattern:      panels
focal:        Health costs avoided +38%
label:        Net-benefit mix vs KNCTS-target (custom) mix, change in each metric
visual:
  - panel: 1 | Deaths avoided
    stat:  +36% | 10,871 vs 7,988 per year [unit DATA NEEDED]
  - panel: 2 | Health costs avoided
    stat:  +38% | US$2.18bn vs US$1.58bn | focal
  - panel: 3 | Time saved
    stat:  +17% | 0.83 vs 0.71 h/household/day
  - panel: 4 | Emissions avoided
    stat:  −0.3% | 46.64 vs 46.76 Mt [unit DATA NEEDED]
side:         none
chart_data:   none
numbers:      10,871 vs 7,988 deaths/yr → +36% (10,871 ÷ 7,988 − 1)
              2.18 vs 1.58 US$bn → +38% (2.18 ÷ 1.58 − 1); "BUS$" read as US$bn, confirm
              0.83 vs 0.71 h/hh/day → +17% (0.83 ÷ 0.71 − 1)
              46.64 vs 46.76 Mt → −0.3% (46.64 ÷ 46.76 − 1)
source:       EMP-G 2025, Net Benefit Scenario (p.6) and Custom Stove Share Scenario (p.7); Zenodo 16633170
notes:        Net-benefit totals and investment costs are not printed, so the net gain is unverified: [DATA NEEDED: total net benefit and investment per scenario].
```

### Slide 4
```
title:        Scaling clean cooking needs subsidies and rural LPG and electricity infrastructure
so_what:      The source proposes four actions. It does not cost or model them, so treat them as directions, not forecasts.
relationship: Reasons or actions under one claim
pattern:      pillars
focal:        Subsidies
top:          Source-proposed actions, not modelled in either scenario
visual:
  - pillar: Targeted subsidies | clean cookstoves and fuels (LPG, ethanol, EPC [DATA NEEDED: define EPC]) | focal
  - pillar: Rural infrastructure | expand LPG and electricity, especially rural areas
  - pillar: National energy planning | integrated planning is key to a Just Transition
  - pillar: Awareness | nationwide campaigns on health impacts of biomass
side:         none
chart_data:   none
numbers:      none
source:       EMP-G 2025, Conclusions and policy recommendations (p.8); Zenodo 16633170
notes:        The source's recommendation lists "EPC"; its conclusions list "e-cooking". Confirm which is meant before the board sees either term.
```

### Slide 5
```
title:        Approve costing of an LPG-led transition before committing funds
so_what:      The board decides whether to fund costing now. Funding cannot be sized until investment and timing data exist.
relationship: The ask
pattern:      text-rows
focal:        What
visual:
  - row: What       | Commission investment and cost analysis for the net-benefit mix, then return to the board. | focal
  - row: How much   | [DATA NEEDED: investment cost per scenario and costing budget]
  - row: Return     | +36% deaths avoided and +38% health costs avoided vs the KNCTS-target mix
  - row: When       | [DATA NEEDED: decision date and model horizon]
  - row: Who        | [DATA NEEDED: accountable owner]
  - row: Main risk  | Deforestation is not accounted for, and safety is not counted as a benefit
side:         none
chart_data:   none
numbers:      +36% and +38% (see slides 1 and 3)
source:       Zenodo 16633170, Scenarios (p.4), results (pp.6–7), future work (p.8)
notes:        The source gives no investment or timing data, so the ask is limited to commissioning that analysis. This is my choice of ask, not one stated in the source.
```

## Appendix

### Appendix A1
```
title:        Printed rural and urban shares conflict with population counts; verify before quoting
label:        Kenya population 2024, shares of 51,525,585
pattern:      table
focal:        Rural row
visual:
  - header: Area | Count | Computed share | Printed share
  - row:    Rural | 35,150,632 | 68.2% | 61.4% | focal
  - row:    Urban | 16,374,954 | 31.8% | 38.6%
  - row:    Total | 51,525,586 (sum) vs 51,525,585 printed | 100% | —
chart_data:   none
numbers:      35,150,632 ÷ 51,525,585 = 68.2%; 16,374,954 ÷ 51,525,585 = 31.8%; sum differs by 1 (rounding)
source:       Zenodo 16633170, p.2, KNBS 2024
notes:        [DATA NEEDED: confirm whether printed shares are for households or another base]. The main deck does not use either share.
```

### Appendix A2
```
title:        The net-benefit scenario optimises stove shares; the custom scenario fixes them to KNCTS targets
pattern:      table
focal:        Custom scenario row
visual:
  - header: Scenario | Description | Key assumptions
  - row: Net benefit | Net benefit and investment for transition | Model maximises net benefit and allocates shares
  - row: Custom share | Shares between rural and urban based on KNCTS targets | Urban: Charcoal ICS 0.10, LPG 0.50, Electricity 0.10, Ethanol 0.30. Rural: Collected Improved Biomass 0.0525, Charcoal ICS 0.0175, LPG 0.50, Electricity 0.10, Biogas 0.03, Ethanol 0.30 | focal
chart_data:   none
numbers:      Urban shares: 0.10 + 0.50 + 0.10 + 0.30 = 1.00 ✓; rural: 0.0525 + 0.0175 + 0.50 + 0.10 + 0.03 + 0.30 = 1.00 ✓
source:       Zenodo 16633170, Scenarios (p.4)
notes:        none
```

### Appendix A3
```
title:        KNCTS-target mix gives LPG half of the stove share and ethanol 30%
label:        Stove share by technology, custom scenario (%)
pattern:      chart
focal:        LPG
chart_data:   type=bar; unit=% (printed labels); highlight=LPG; LPG=50; Ethanol=30; Electricity=10; Charcoal ICS=4; Biomass ICS (ND)=4; Biogas=2
numbers:      50 + 30 + 10 + 4 + 4 + 2 = 100 ✓
source:       EMP-G 2025, Custom Stove Share Scenario (p.7)
notes:        [DATA NEEDED: the chart's x-axis reads "Population (Millions)" but the labels are %. Confirm the unit before use.]
```

### Appendix A4
```
title:        Cost and benefit totals are not printed, so the net gain cannot be verified
pattern:      table
focal:        Net benefit row
visual:
  - header: Scenario | Health costs avoided | Investment costs | Fuel and O&M | Net benefit
  - row: Net benefit scenario | 2.18 (US$bn, unit to confirm) | [DATA NEEDED] | [DATA NEEDED] | [DATA NEEDED] | focal
  - row: Custom share scenario | 1.58 (US$bn, unit to confirm) | [DATA NEEDED] | [DATA NEEDED] | [DATA NEEDED]
chart_data:   none
numbers:      none beyond those in slide 3
source:       EMP-G 2025, Net Benefit (p.6) and Custom (p.7) cost-benefit charts
notes:        The cost-benefit bars have no printed values, so I did not estimate them from the image. Chart values read off the image would be ESTIMATED.
```

### Appendix A5
```
title:        Deforestation and safety are not yet counted in the benefit totals
pattern:      text-rows
focal:        Deforestation
visual:
  - row: Deforestation | Source lists "account for deforestation" as future work.
  - row: Safety | Source asks how safety could count as a benefit.
  - row: Naming | Source asks for standard cookstove and fuel naming, which the model needs to compare options.
chart_data:   none
numbers:      none
source:       Zenodo 16633170, Future work (p.8)
notes:        Source text contains typos ("deforetrstaion", "Intergrated"); corrected here.
```

## Presenter note
- **Opening line:** "A mix led by LPG avoids 36% more deaths than the KNCTS-target mix. We need its cost before we commit."
- **Three key points:** (1) Seven in ten households still cook with firewood or TSOF. (2) The net-benefit mix beats the KNCTS-target mix on health and time, with near-equal emissions. (3) The source proposes four actions, none yet costed.
- **Ask:** Approve commissioning of the investment and cost analysis for the net-benefit mix.
- **Likely board questions:**
  - *Is the net-benefit mix cheaper?* Not known. Investment totals are not in the source.
  - *What does "deaths avoided" mean and over what period?* The unit and period need confirming.
  - *Why is ethanol recommended?* The source's conclusions call ethanol high-benefit, but the net-benefit mix allocates it little. Resolve before presenting.

## Working notes

**Gate summary**
- **Gate A (story):** Blocking findings fixed. The source's conclusion that ethanol is high-benefit conflicts with the net-benefit result. The main deck now says only what the scenario results show. Conclusions (p.8) were rewritten to match.
- **Gate B (words and evidence):** Blocking findings:
  - Rural and urban shares (61.4/38.6) do not match the source's own populations (68.2/31.8). Removed from the main deck; flagged in A1.
  - LPG "89" on the net-benefit chart: its unit conflicts with the axis and with the other bars. Excluded.
  - Deaths unit ("pp/yr") unreadable. Flagged; title depends on it.
  - "Mt" and "US$bn" units are interpretations. Flagged.
  - Cost-benefit chart has no printed values. Not estimated.
  - Fixes: "TSOF" and "EPC" undefined; "e-cooking" and "EPC" used inconsistently; typos corrected.
- **Gate C (polish):** Words within budget; each main slide has one focal; the ask ends the deck. Format applies the template's defaults, which I could not see.

**Assumptions:** pre-read; 5 main slides; decision owner unknown; model horizon unknown; ask chosen as "commission costing" because no cost data exists.

**[DATA NEEDED]**
1. Investment cost per scenario, and net-benefit totals.
2. Unit of "deaths avoided" ("pp/yr") and period (model year).
3. Unit of "Mt" emissions and "BUS$" health costs.
4. Base for the 70% firewood/TSOF share (households or population).
5. Year of cooking-fuel data.
6. Definitions of TSOF and EPC.
7. Unit of stove-share charts (%, or population in millions).
8. Decision date, owner, and costing budget.

**UNVERIFIED:** I did not check the Zenodo record or the KNBS figures against their original sources. All values come from the input text and images.

**Number ledger**

| Slide | Number | Unit | Period | Source |
|---|---|---|---|---|
| 1, 3, 5 | 10,871 vs 7,988 | deaths avoided/yr (unit TBC) | model year (TBC) | pp. 6–7 |
| 1, 3, 5 | +36% | % | — | 10,871 ÷ 7,988 − 1 |
| 2 | 70% / 30% | % | year TBC | p.2 |
| 3 | 2.18 vs 1.58 → +38% | US$bn (TBC) | — | pp. 6–7 |
| 3 | 0.83 vs 0.71 → +17% | h/hh/day | — | pp. 6–7 |
| 3 | 46.64 vs 46.76 → −0.3% | Mt (TBC) | — | pp. 6–7 |
| A1 | 35,150,632 → 68.2% | people | 2024 | p.2 |
| A2 | Shares sum to 1.00 | — | — | p.4 |
| A3 | 50/30/10/4/4/2 = 100 | % (axis TBC) | — | p.7 |

## Lessons

1. Recompute every printed share from its counts before Gate B.
2. Check chart axis units against the labels before using any value.
3. Test each conclusion against the scenario results before Gate A.
4. Define acronyms (TSOF, EPC) where they first appear.
5. Confirm the decision owner and the investment figure before drafting the ask.

Paste these lessons into your next deck's brief.
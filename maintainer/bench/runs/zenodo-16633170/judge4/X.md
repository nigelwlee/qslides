# Deck: Kenya clean cooking: the case for an LPG-led transition

Main deck: slides 1-6. Appendix: A1-A3.

### Slide 1
title:   LPG-led cooking is projected to avoid 2,883 more deaths a year than the KNCTS-target mix
so_what: Adopt the LPG-led mix as the planning basis. It beats the KNCTS-target mix on deaths and health costs avoided.
layout:  text with callout
body:    - 70% use firewood or TSOF; 30% have clean cooking access. [DATA NEEDED: confirm base is households]
         - LPG-led mix (89% LPG) avoids 2,883 more deaths a year than the KNCTS-target mix (+36%).
         - It avoids 0.60 billion US$ more health costs (+38%); emissions are flat (-0.3%).
         - Costs and investment per scenario: [DATA NEEDED]
chart:   none
chart_data: none
callout: +2,883 deaths avoided a year (+36%) in the net-benefit mix
numbers: 70% | % of households (unverified base) | primary fuel: firewood/TSOF | 2024
         30% | % of households (unverified base) | clean cooking access | 2024
         10,871 vs 7,988 | deaths avoided per year | net-benefit vs KNCTS-target mix | model output
         2,883 | deaths avoided per year | difference | calculated
         +36% | % difference | deaths avoided | calculated: 2,883 / 7,988 = 36.1%
         +38% | % difference | health costs avoided | calculated: 0.60 / 1.58 = 38.0%
         89% | LPG share, net-benefit mix | stove share | model output (unit to confirm)
         -0.3% | % difference | emissions avoided, 46.64 vs 46.76 Mt | calculated: -0.12 / 46.76
source:  KNBS 2024 (household cooking data); scenario outputs from Zenodo record 16633170 (31 Jul 2025), original pp. 4 and 6-7
notes:   The model finds that the LPG-led allocation avoids more deaths and health costs than the KNCTS-target mix. Its emissions are almost the same. The cost totals that decide the case are not in the source yet.

### Slide 2
title:   Seven in ten households still cook with firewood or traditional solid fuels
so_what: Clean cooking access is the gap to close. Only 30% of households have it.
layout:  2-4 boxes
body:    - Box 1: 51.5 million people (total population, 2024)
         - Box 2: 13.9 million households (2024)
         - Box 3: 70% primary fuel: firewood or TSOF [DATA NEEDED: define TSOF; confirm base is households]
         - Box 4: 30% clean cooking access: LPG, ethanol, e-cooking
         - Context: 79% electrification rate
chart:   none
chart_data: none
callout: Only 30% have clean cooking access
numbers: 51.5 million | people | total population | 2024
         13.9 million | households | total households | 2024
         70% | primary fuel share | firewood or TSOF | 2024 (base unverified)
         30% | clean cooking access rate | LPG, ethanol, e-cooking | 2024 (base unverified)
         79% | electrification rate | 2024
source:  KNBS 2024, as reproduced in Zenodo record 16633170 (31 Jul 2025), original p. 2
notes:   Seven in ten households still rely on firewood or traditional solid fuels. Only three in ten have clean cooking access. The map of county-level clean-fuel shares is in the source but its values cannot be read reliably, so it is not used here.

### Slide 3
title:   LPG-led mix is projected to avoid 36% more deaths than the KNCTS-target mix
so_what: The gain is large on deaths and health costs and small on emissions. Board should weigh it against the cost totals still missing.
layout:  chart+callout
body:    - Deaths avoided: 10,871 vs 7,988 a year (+2,883)
         - Health costs avoided: 2.18 vs 1.58 billion US$ (+0.60)
         - Time saved: 0.83 vs 0.71 hours per household per day (+0.12)
         - Emissions avoided: 46.64 vs 46.76 Mt (-0.12); the only metric where the KNCTS-target mix is higher
chart:   variance bars; x=% difference vs KNCTS-target mix; highlight=Deaths avoided; labels direct; ref=0
chart_data: type=bar; unit=% difference vs KNCTS-target mix; Health costs avoided=+38; Deaths avoided=+36; Time saved=+17; Emissions avoided=-0.3; highlight=Deaths avoided; ref=0
callout: +36% deaths avoided a year vs the KNCTS-target mix
numbers: 10,871 vs 7,988 | deaths avoided per year | net-benefit vs KNCTS-target | model output
         2,883 | deaths avoided per year | difference | calculated
         36% | % difference | deaths avoided | calculated: 2,883 / 7,988 = 36.1%
         2.18 vs 1.58 | billion US$ | health costs avoided | model output
         38% | % difference | health costs avoided | calculated: 0.60 / 1.58 = 38.0%
         0.83 vs 0.71 | hours per household per day | time saved | model output
         17% | % difference | time saved | calculated: 0.12 / 0.71 = 16.9%
         46.64 vs 46.76 | Mt | emissions avoided | model output
         -0.3% | % difference | emissions avoided | calculated: -0.12 / 46.76 = -0.26%
source:  Zenodo record 16633170 (31 Jul 2025), original p. 6 (net-benefit) and p. 7 (custom stove share)
notes:   Both scenarios come from the same model. The net-benefit mix is the one the model optimises. The KNCTS-target mix is our comparison base. These are model projections, not observed outcomes.

### Slide 4
title:   Net-benefit mix moves LPG from 50% to 89% and ethanol from 30% to 1%
so_what: The mix with more LPG is also the one with more deaths avoided. The source gives no per-fuel health values, so the cause is not shown.
layout:  chart+callout
body:    - LPG: 50% to 89% (+39 points)
         - Ethanol: 30% to 1% (-29 points)
         - Biogas: 2% to 7%
         - Biomass ICS: 4% to 3% (FD vs ND naming undefined) [DATA NEEDED: define FD and ND]
         - Electricity 10% to 0% and charcoal ICS 4% to 0%: not listed in the net-benefit output [DATA NEEDED: confirm zero]
chart:   slope; x=KNCTS-target mix, Net-benefit mix; highlight=LPG; labels direct
chart_data: type=slope; unit=% of population; x=KNCTS-target mix,Net-benefit mix; LPG=50>89; Ethanol=30>1; Biogas=2>7; Biomass ICS=4>3; Electricity=10>0; Charcoal ICS=4>0
callout: LPG share: 50% to 89%
numbers: 50% -> 89% | % of population | LPG | scenarios compared
         30% -> 1% | % of population | Ethanol | scenarios compared
         2% -> 7% | % of population | Biogas | scenarios compared
         4% -> 3% | % of population | Biomass ICS (FD/ND naming unclear) | scenarios compared
         10% -> 0% | % of population | Electricity | 0% not confirmed
         4% -> 0% | % of population | Charcoal ICS | 0% not confirmed
source:  Zenodo record 16633170 (31 Jul 2025), original p. 7 (custom stove share, KNCTS-target mix) and p. 6 (net-benefit mix)
notes:   The net-benefit mix is almost all LPG. Ethanol and electricity, which the policy slide names, get little or nothing in it. Explain this before the board asks.

### Slide 5
title:   Subsidies for ethanol and e-cooking need reconciling with the LPG-led mix
so_what: The source recommends ethanol and e-cooking subsidies, but the net-benefit mix gives them little or no share. Decide the subsidy mix before costing it.
layout:  text
body:    - Source recommendation 1: targeted subsidies for clean cookstoves and fuels: LPG, ethanol, EPC [DATA NEEDED: define EPC; subsidy cost]
         - Source recommendation 2: expand LPG and electricity infrastructure, especially rural [DATA NEEDED: capex and timeline]
         - Source recommendation 3: integrated national energy planning for a just transition [DATA NEEDED: lead agency]
         - Source recommendation 4: nationwide awareness campaigns on health impacts of biomass [DATA NEEDED: budget]
         - Reconciliation: the net-benefit mix gives ethanol 1% and electricity 0% (slide 4). [DATA NEEDED: ethanol and e-cooking case under the net-benefit mix]
chart:   none
chart_data: none
callout: none
numbers: 1% | ethanol share, net-benefit mix | slide 4 | model output
         0% | electricity share, net-benefit mix | slide 4 | not confirmed
source:  Zenodo record 16633170 (31 Jul 2025), original p. 8 (conclusions and policy recommendations); shares from original p. 6
notes:   These are the source's recommendations, not scenario outputs. The net-benefit mix gives ethanol and electricity little or no share, so the subsidy list must be reconciled with the LPG-led plan before funding.

### Slide 6
title:   Approve the LPG-led mix as planning basis and reconcile ethanol and e-cooking before funding
so_what: Decide now on the planning basis. Return the costed plan before funds move.
layout:  table
body:    | Item | Ask |
         |---|---|
         | What | Adopt the net-benefit (LPG-led) mix as planning basis; reconcile ethanol and e-cooking subsidies before any funding is released |
         | How much | [DATA NEEDED: total subsidy and infrastructure budget, US$] |
         | Return | 2,883 more deaths avoided a year and 0.60 billion US$ more health costs avoided vs the KNCTS-target mix (model estimates) |
         | When | [DATA NEEDED: start date and milestones] |
         | Who | [DATA NEEDED: lead ministry or agency] |
         | Main risk | [DATA NEEDED: LPG supply, affordability and per-scenario cost totals] |
chart:   none
chart_data: none
callout: none
numbers: 2,883 | deaths avoided per year | difference | calculated
         0.60 | billion US$ | health costs avoided | calculated
source:  Zenodo record 16633170 (31 Jul 2025); model outputs as on slides 3-4
notes:   The return figures are model projections. Ask the board to approve the planning basis now, and the funding only after the costed plan returns.

---

## Appendix

### A1
title:   The net-benefit scenario lets the model choose shares; the custom scenario uses KNCTS-based shares
so_what: Read the comparison knowing the two scenarios differ in method, not only in the mix.
layout:  table
body:    | Stove | Urban share | Rural share |
         |---|---|---|
         | Charcoal ICS | 0.10 | 0.0175 |
         | Collected improved biomass | not listed | 0.0525 |
         | LPG | 0.50 | 0.50 |
         | Electricity | 0.10 | 0.10 |
         | Biogas | not listed | 0.03 |
         | Ethanol | 0.30 | 0.30 |
         | Total | 1.00 | 1.00 |
         Net-benefit scenario: the model maximises net benefit and allocates stove shares. Custom stove share scenario: shares set between rural and urban based on KNCTS targets. "Not listed" is read as 0.
chart:   none
chart_data: none
callout: none
numbers: 1.00 | total share | urban and rural | sums check
source:  Zenodo record 16633170 (31 Jul 2025), original p. 4
notes:   Use this slide if the board asks how the two scenarios were set up.

### A2
title:   Population counts imply a 68.2% rural share, not the 61.4% printed
so_what: The printed rural and urban shares must be reconciled before the deck is used.
layout:  table
body:    | Check | Printed | Recalculated from printed population |
         |---|---|---|
         | Rural share | 61.4% | 35,150,632 / 51,525,585 = 68.2% |
         | Urban share | 38.6% | 16,374,954 / 51,525,585 = 31.8% |
         | Urban + rural | 51,525,585 | 51,525,586 (1 more, rounding) |
         Cross-check with the custom mix (slide 4 values). At 68.2% rural: biogas 0.03 x 0.682 = 2.0%; charcoal ICS 0.10 x 0.318 + 0.0175 x 0.682 = 4.4%; biomass 0.0525 x 0.682 = 3.6%. Printed 2%, 4%, 4%: match. At 61.4% rural: biogas 0.03 x 0.614 = 1.8%; charcoal ICS 0.10 x 0.386 + 0.0175 x 0.614 = 4.9%; biomass 0.0525 x 0.614 = 3.2%. Printed 2%, 4%, 4%: charcoal and biomass do not match. [DATA NEEDED: confirm whether 61.4% is a household-based share]
chart:   none
chart_data: none
callout: none
numbers: 61.4% | printed rural share | source table
         68.2% | rural share | 35,150,632 / 51,525,585 | calculated
         31.8% | urban share | 16,374,954 / 51,525,585 | calculated
source:  KNBS 2024, as reproduced in Zenodo record 16633170, original p. 2; calculations by the author
notes:   If the board asks about the rural figure, the printed 61.4% and the population counts disagree. The model's custom mix supports 68.2%.

### A3
title:   Five gaps must close before the board can rely on the cost case
so_what: Each gap blocks a number on the main slides. Close them in order.
layout:  text
body:    - Gap 1: Total net benefit and transition investment for each scenario are not printed. [DATA NEEDED]
         - Gap 2: Cost and benefit by fuel appear only as charts with no printed values. [DATA NEEDED: table in US$]
         - Gap 3: Units are unclear. "BUS$" read as billion US$; "Mton" gas basis unknown; the "89" label sits on a millions axis. [DATA NEEDED: confirm units]
         - Gap 4: Rural share conflicts with population counts (see A2). [DATA NEEDED]
         - Gap 5: Terms and claims. TSOF, KNCTS, EPC and the ND/FD biomass labels are undefined. "Poor households are disproportionately affected" has no printed evidence. [DATA NEEDED: wealth-index results by income group]
chart:   none
chart_data: none
callout: none
numbers: 89% | LPG share, net-benefit mix | stove share | unit to confirm
source:  Zenodo record 16633170 (31 Jul 2025), original pp. 2, 4, 6-8
notes:   These are the questions the board will ask. Answer them before the vote.

---

## Presenter note

- Opening line: "We are asking you to adopt an LPG-led clean cooking plan as the planning basis. The model shows it avoids 2,883 more deaths a year than the KNCTS-target mix."
- Key points:
  1. Seven in ten households still rely on firewood or traditional solid fuels.
  2. The LPG-led mix avoids more deaths and health costs, with almost no change in emissions.
  3. The policy levers are subsidies and LPG and electricity infrastructure, but they are not yet costed, and the ethanol and e-cooking subsidies need reconciling.
- The ask: approve the planning basis now; return with the costed plan before funds move. [DATA NEEDED: budget, timing, owner, main risk]
- Likely board questions:
  - What does it cost, and is it the cheapest option? [DATA NEEDED: total investment and net benefit per scenario]
  - Why LPG rather than electric cooking? [DATA NEEDED: per-fuel cost and benefit values]
  - Who is affected most, and how do we protect poor households? [DATA NEEDED: wealth-index results]
  - How firm are the model results? [DATA NEEDED: sensitivity or assumption ranges]

---

## Working notes

**Gate summary**
- GATE A (story): PASS after one fix round. Titles reworked to state model outputs (not causal claims); the recommendation moved to slide 1; claims about "highest" e-cooking and ethanol benefits removed because no per-technology values are printed. Slide 4 so_what reworded to co-occurrence; slide 5 retitled to flag the ethanol and e-cooking reconciliation.
- GATE B (words and evidence): FAIL, 4 blocking issues open (listed below). Needs user data or confirmation before it can pass.
- GATE C (polish): PASS with fixes. Typos corrected (intergrated, deforetrstaion); titles made action titles; one focal point per chart; template footer noted (see assumptions).
- Re-checks after the fix pass: title, quant and fact checks run on slides 1, 4, 5 (and 6 for the changed ask). Slide 1 body cut to about 50 words. Slide 4 slope data now sums to 100 on both sides (50+30+10+4+4+2 and 89+7+3+1+0+0). Slide 5 and 6 titles are within 15 words.
- Note: the gates were run as one self-review by the builder, not as separate subagents with fresh context.

**Governing thought (25 words or fewer):** Adopt the LPG-led mix as the planning basis, because the model projects 2,883 more deaths avoided a year than the KNCTS-target mix.

**Assumptions**
1. "BUS$" = billion US$; "Mton" = Mt (gas basis not stated).
2. The stove-share labels (89/7/3/1 and 50/30/10/4/4/2) are % of population. The "89" cannot be millions because total population is 51.5M.
3. Stoves not listed in the net-benefit output (electricity, charcoal ICS) are treated as 0%. Biomass ICS (FD) is printed at 3%. The custom-mix "Biomass ICS (ND)" is assumed to correspond to FD; the naming is undefined.
4. "Biomass ICS (ND)" on the custom-mix chart is taken to match "Collected Improved Biomass" in the scenario table; the FD/ND naming is unclear.
5. Percentage differences use the KNCTS-target (custom) mix as the base.
6. Source footer "ENERGY MODELLING PLATFORM - GLOBAL (EMP-G) 2025" comes from the source template. Keep only if the board template requires it.
7. Deck title changed from "Cost vs benefit: the case of Kenya clean cooking" to match the LPG-led recommendation.

**Open blocking issues (Gate B)**
1. Rural share: printed 61.4% conflicts with population counts (68.2%) and the custom-mix shares. Appears only in A2 and A3; the main deck avoids the printed shares. [DATA NEEDED: confirm]
2. Unit of the stove-share labels: "89" sits on a "Population (Millions)" axis. Used on slides 1 and 4. Treated as %; confirm.
3. Ethanol and e-cooking subsidies (source recommendations, slide 5) conflict with the net-benefit mix (ethanol 1%, electricity 0%, slide 4). Slides 4-6. [DATA NEEDED: reconcile]
4. Original conclusions "LPG, e-cooking and ethanol have the highest health, environmental and time-saving benefits" and "poor households are disproportionately affected" have no printed evidence. Removed from the main deck and moved to A3. [DATA NEEDED: per-fuel benefit table; wealth-index results]

**Fix rounds applied:** one round for titles and claims (Gate A and B), one round for format (Gate C), and one fix pass after the advisor review. No further rounds needed for titles.

**Items not in the source (do not present as fact)**
- Net benefit totals and transition investment per scenario.
- Per-fuel cost and benefit values (only charts).
- Budgets, timeline, owner and risk for the ask.
- Meaning of TSOF, KNCTS, EPC, ND/FD.
- Whether 70% and 30% are household or population shares.

**[DATA NEEDED] list**
- Total net benefit and investment per scenario (US$).
- Per-fuel cost and benefit values (US$).
- Subsidy and infrastructure budget (US$), timeline, lead agency, main risk.
- Confirm rural share (61.4% vs 68.2%) and whether shares are household or population.
- Confirm units: "89", BUS$, Mton gas basis.
- Expand TSOF, KNCTS, EPC; define FD vs ND biomass ICS.
- Confirm zero shares for electricity and charcoal ICS in the net-benefit mix.
- Ethanol and e-cooking case under the net-benefit mix; reconcile with the source's subsidy recommendations.
- Wealth-index results by income group.

**UNVERIFIED**
- Unit of the 89/7/3/1 and 50/30/10/4/4/2 stove shares (population vs households).
- Biomass ICS 4% to 3% mapping (FD vs ND) and the biogas and charcoal ICS mapping, which depends on the rural/urban assumptions above.
- Model results are the source's outputs; no independent check was possible.

**Number ledger**

| Slide | Number | Unit | Metric | Period | Source | Check |
|---|---|---|---|---|---|---|
| 1, 2 | 51,525,585 | people | total population | 2024 | KNBS 2024 | urban + rural = 51,525,586 (+1 rounding) |
| 1, 2 | 13,886,126 | households | total households | 2024 | KNBS 2024 | none |
| 1, 2 | 70% / 30% | % | primary fuel / clean access | 2024 | KNBS 2024 | sums to 100 |
| 1, 2 | 79% | % | electrification | 2024 | KNBS 2024 | none |
| A2, A3 | 61.4% / 38.6% | % | rural / urban share (printed) | 2024 | KNBS 2024 | conflicts with 68.2% / 31.8% |
| 1, 3 | 10,871 / 7,988 | deaths avoided per year | net-benefit / KNCTS | model | Zenodo p. 6 / p. 7 | diff 2,883; +36.1% |
| 1, 3 | 2.18 / 1.58 | billion US$ | health costs avoided | model | Zenodo p. 6 / p. 7 | diff 0.60; +38.0% |
| 3 | 0.83 / 0.71 | h per household per day | time saved | model | Zenodo p. 6 / p. 7 | diff 0.12; +16.9% |
| 1, 3 | 46.64 / 46.76 | Mt | emissions avoided | model | Zenodo p. 6 / p. 7 | diff -0.12; -0.26% |
| 1, 4 | 89 / 7 / 3 / 1 | % of population (assumed) | net-benefit stove shares | model | Zenodo p. 6 | sums to 100 |
| 4 | 50 / 30 / 10 / 4 / 4 / 2 | % of population (assumed) | KNCTS-target stove shares | model | Zenodo p. 7 | sums to 100 |
| 5 | 1% / 0% | % of population | ethanol / electricity, net-benefit | model | Zenodo p. 6 | from the net-benefit output; 0% not confirmed |
| A1 | urban 1.00; rural 1.00 | share | scenario inputs | n/a | Zenodo p. 4 | sums to 1.00 both |
| A2 | 35,150,632 / 51,525,585 | share | rural | 2024 | KNBS 2024 | 68.2% |

**Calculations shown**
- 10,871 - 7,988 = 2,883; 2,883 / 7,988 = 36.1%
- 2.18 - 1.58 = 0.60; 0.60 / 1.58 = 38.0%
- 0.83 - 0.71 = 0.12; 0.12 / 0.71 = 16.9%
- 46.64 - 46.76 = -0.12; -0.12 / 46.76 = -0.26%
- 16,374,954 + 35,150,632 = 51,525,586 (vs 51,525,585)
- 35,150,632 / 51,525,585 = 68.2%; 16,374,954 / 51,525,585 = 31.8%
- Net-benefit mix: 89 + 7 + 3 + 1 + 0 + 0 = 100
- Custom mix: 50 + 30 + 10 + 4 + 4 + 2 = 100
- Cross-check at 68.2% rural: 0.03 x 0.682 = 2.0%; 0.10 x 0.318 + 0.0175 x 0.682 = 4.4%; 0.0525 x 0.682 = 3.6%
- Cross-check at 61.4% rural: 0.03 x 0.614 = 1.8%; 0.10 x 0.386 + 0.0175 x 0.614 = 4.9%; 0.0525 x 0.614 = 3.2%

---

## Lessons

1. Recalculate any printed share from its counts before Gate B; a mismatch (61.4% vs 68.2%) is blocking.
2. Put the unit on every chart label; a bare "89" on a millions axis cannot be checked.
3. Do not claim a technology has the "highest" benefits unless per-technology values are printed.
4. Expand every acronym on first use (KNCTS, TSOF, EPC, ND/FD).
5. Put each missing ask field on the slide as [DATA NEEDED], not only in the notes.

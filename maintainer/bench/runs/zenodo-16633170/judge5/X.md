# Board deck: Cost vs benefit, Kenya clean cooking

Main deck: 6 slides, plus appendix A1–A4. The source's five slides are restructured to answer first, with one message per slide.

## Part 1: The deck

### Slide 1
title:   Prioritise LPG: the net-benefit mix avoids 10,871 deaths a year and 46.64 Mt of emissions
so_what: Approve an LPG-led clean-cooking transition. Cost, timing and owner are still missing (see slide 6).
layout:  text
body:
- Only 30% of households use clean fuels; 70% rely on firewood and other traditional fuels.
- The net-benefit mix makes LPG the main fuel and avoids 10,871 deaths a year.
- The KNCTS-based custom mix avoids 2,883 fewer deaths a year (26.5% fewer).
- Emissions avoided are almost equal in both mixes (46.64 vs 46.76 Mt).
- The model omits deforestation and safety, so benefit totals are incomplete.
chart:   none
chart_data: none
callout: 10,871 deaths avoided per year in the net-benefit mix
numbers: 30% | % of households | clean fuel use | [DATA NEEDED: period]; 70% | % of households | traditional fuel use | [DATA NEEDED: period]; 10,871 | deaths/yr | avoided, net-benefit mix | [DATA NEEDED: model period]; 7,988 | deaths/yr | avoided, custom mix | same; 26.5% | % | fewer deaths, custom vs net-benefit | calc; 46.64 / 46.76 | Mt | emissions avoided | [DATA NEEDED: period, gas basis]
source:  EMP-G scenario outputs, Zenodo 16633170 (2025-07-31); KNBS 2024
notes:   "We ask the board to approve an LPG-led clean-cooking transition. The net-benefit mix avoids 10,871 deaths a year. Cost and timing are not yet in the source, so the ask is incomplete."

### Slide 2
title:   Seven in ten Kenyan households still cook with traditional fuels; only 30% use clean fuels
so_what: Most households still lack clean cooking, so the transition is a large gap to close.
layout:  chart+callout
body:
- Firewood and other traditional fuels (TSOF): 70% of households. [DATA NEEDED: confirm basis (households or population) and define TSOF]
- Clean fuels (LPG, ethanol, e-cooking): 30%. [DATA NEEDED: confirm "use" vs "access"]
- Electrification: 79%. [DATA NEEDED: year and source]
chart:   bar; x=share of households; y=fuel group; highlight=Clean fuels (accent); labels direct
chart_data: type=bar; unit=% of households; Traditional (firewood, TSOF)=70; Clean (LPG, ethanol, e-cooking)=30
callout: 30% of households use clean fuels
numbers: 70% | % of households | traditional fuel use | [DATA NEEDED: period]; 30% | % of households | clean fuel use | [DATA NEEDED: period]; 79% | % | electrification | [DATA NEEDED: period]
source:  KNBS 2024 (as cited in source deck); [DATA NEEDED: source and year of the 70/30 split]
notes:   "Seven in ten households rely on firewood and other traditional fuels. Only 30% use clean fuels. The scenarios test how to close that gap."

### Slide 3
title:   The KNCTS-based custom mix avoids 26.5% fewer deaths than the net-benefit mix
so_what: Following the KNCTS targets gives up about a quarter of avoided deaths and 27.5% of avoided health costs.
layout:  chart+callout
body:
- Deaths avoided per year: 10,871 (net-benefit) vs 7,988 (custom).
- Health costs avoided: US$2.18 bn vs US$1.58 bn.
- Emissions avoided: 46.64 vs 46.76 Mt, almost equal.
- Time saved: 0.83 vs 0.71 hours per household per day.
- Net benefit and investment totals are not in the source. [DATA NEEDED: net benefit and investment per scenario, US$ bn]
chart:   bar; x=scenario; y=deaths avoided per year; highlight=Custom mix; labels direct; sorted
chart_data: type=bar; unit=deaths avoided per year; Net-benefit mix=10871; Custom (KNCTS) mix=7988
callout: 2,883 fewer deaths avoided per year under the custom mix
numbers: 10,871 | deaths/yr | avoided, net-benefit | [DATA NEEDED: period]; 7,988 | deaths/yr | avoided, custom | same; 2.18 / 1.58 | US$ bn | health costs avoided | [DATA NEEDED: period]; 46.64 / 46.76 | Mt | emissions avoided | [DATA NEEDED: period, gas basis]; 0.83 / 0.71 | hours per household per day | time saved | [DATA NEEDED: period]; 26.5% | % | fewer deaths | calc: (10,871 − 7,988) ÷ 10,871
source:  EMP-G scenario outputs, Zenodo 16633170 (2025-07-31)
notes:   "The net-benefit mix avoids the most deaths. The custom mix follows the KNCTS targets and avoids 2,883 fewer deaths a year. The board must decide which trade-off it accepts."

### Slide 4
title:   The net-benefit mix makes LPG the main fuel and leaves ethanol at 1% of stoves
so_what: Support and supply should go to LPG first. The net-benefit mix does not select e-cooking.
layout:  chart+callout
body:
- LPG is the largest share. Biogas is 7%, biomass ICS (FD) 3%, ethanol 1%.
- Electricity (e-cooking) is not selected.
- The custom mix sets these shares as inputs; they are not model findings.
- [DATA NEEDED: confirm the LPG label (89) is a % of stoves. The axis reads "Population (Millions)".]
chart:   bar; x=% of stoves; y=fuel; highlight=LPG; labels direct; sorted
chart_data: type=bar; unit=% of stoves [UNVERIFIED: axis label reads millions]; LPG=89; Biogas=7; Biomass ICS (FD)=3; Ethanol=1
callout: E-cooking (electricity) is not selected in the net-benefit mix
numbers: 89 | % of stoves (unit to confirm) | LPG share | net-benefit mix; 7 / 3 / 1 | % of stoves | biogas / biomass ICS (FD) / ethanol | net-benefit mix
source:  EMP-G scenario outputs, Zenodo 16633170 (2025-07-31)
notes:   "In the net-benefit mix, LPG is the main fuel. Ethanol gets 1%, and e-cooking is not selected. The model does not show ethanol or e-cooking as the highest-benefit fuels."

### Slide 5
title:   The model omits deforestation and safety, so its benefit totals are incomplete
so_what: Treat the totals as partial. The board should ask for these two items before funding.
layout:  2-4 boxes
body:
- Deforestation: not accounted for (listed as future work).
- Safety: not counted as a benefit (listed as an open question).
- Stove specifications: not yet researched (future work).
- Naming: "Biomass ICS (FD)", "Biomass ICS (ND)", "Collected Improved Biomass", "e-cooking" and "Electricity" are used inconsistently. [DATA NEEDED: standard names]
chart:   none
chart_data: none
callout: none
numbers: none
source:  Zenodo 16633170 (2025-07-31), future-work section
notes:   "The model does not yet count deforestation or safety, and stove specifications are not researched. The benefit totals are partial until these are added."

### Slide 6
title:   Approve an LPG-led transition, modelled to avoid 10,871 deaths a year
so_what: Approve the LPG-led path now. Confirm cost, owner and timing before funds are released.
layout:  table
body (table):
| Field | Content |
|---|---|
| What | LPG-led clean-cooking transition: targeted subsidies for clean cookstoves and fuels, led by LPG; rural LPG and electricity supply; integrated national energy planning; awareness campaign on biomass health impacts |
| How much | [DATA NEEDED: total investment, US$] |
| Return | 10,871 deaths avoided per year; US$2.18 bn health costs avoided; 46.64 Mt emissions avoided |
| When | [DATA NEEDED: start date and model horizon] |
| Who | [DATA NEEDED: lead ministry or agency] |
| Main risk | Model omits deforestation and safety; the KNCTS-based mix avoids 26.5% fewer deaths |
chart:   none
chart_data: none
callout: none
numbers: 10,871 | deaths/yr | avoided | [DATA NEEDED: period]; 2.18 | US$ bn | health costs avoided | same; 46.64 | Mt | emissions avoided | same; 26.5% | % | fewer deaths, custom mix | calc
source:  EMP-G scenario outputs, Zenodo 16633170 (2025-07-31)
notes:   "Approve the LPG-led path. Cost, timing and owner are still to be confirmed. Expect: why not the KNCTS mix? It avoids 26.5% fewer deaths, which is the trade-off to decide."

### Appendix A1
title:   Clean-fuel use varies widely by county, KNBS 2024
so_what: Clean-fuel use is uneven across counties, so county targeting may matter. [DATA NEEDED: county values]
layout:  table + map
body (table):
- Total population (2024): 51,525,585
- Urban: 16,374,954 (31.8% of population, calculated)
- Rural: 35,150,632 (68.2% of population, calculated)
- Printed rural/urban shares: 61.4% / 38.6%. These conflict with the population counts. [DATA NEEDED: basis of printed shares]
- Total households: 13,886,126
- Electrification: 79% [DATA NEEDED: year]
- Urban + rural = 51,525,586, one more than the total (rounding). [DATA NEEDED: confirm]
chart:   map (choropleth, % of households relying on clean fuels by county); county values are not legible in source
chart_data: none [DATA NEEDED: county table with values]
callout: none
numbers: as listed above
source:  KNBS 2024; [DATA NEEDED: population source]
notes:   "The map shows clean-fuel use by county. The printed rural share conflicts with the population counts, and we are confirming the basis."

### Appendix A2
title:   Custom scenario sets stove shares from KNCTS targets; net-benefit lets the model choose
so_what: The custom mix is a policy-target input, not a model result.
layout:  table
body (table):
| Scenario | Description | Urban shares | Rural shares |
|---|---|---|---|
| Net-benefit | Determines net benefit and investment for transition; the model maximises net benefit and allocates stove shares | Model output | Model output |
| Custom stove share | Stove shares between rural and urban based on KNCTS targets | Charcoal ICS 0.10; LPG 0.50; Electricity 0.10; Ethanol 0.30 (sums to 1.00) | Collected improved biomass 0.0525; Charcoal ICS 0.0175; LPG 0.50; Electricity 0.10; Biogas 0.03; Ethanol 0.30 (sums to 1.00) |
chart:   none
chart_data: none
callout: none
numbers: shares as listed; sums checked
source:  Zenodo 16633170 (2025-07-31); [DATA NEEDED: expand KNCTS]
notes:   "Custom shares are set from the KNCTS targets. Both urban and rural shares sum to 1.00."

### Appendix A3
title:   Custom mix puts LPG on 50% of stoves and ethanol on 30%
so_what: LPG and ethanol dominate the custom mix. Fuel-level costs are not yet shown.
layout:  chart+callout
body:
- Custom mix: LPG 50%, ethanol 30%, electricity 10%, charcoal ICS 4%, biomass ICS (ND) 4%, biogas 2%.
- [DATA NEEDED: net benefit and investment by fuel, US$ bn, to replace the unlabelled cost-benefit bars]
chart:   bar; x=% of stoves; y=fuel; highlight=LPG; labels direct; sorted
chart_data: type=bar; unit=% of stoves; LPG=50; Ethanol=30; Electricity=10; Charcoal ICS=4; Biomass ICS (ND)=4; Biogas=2
callout: LPG and ethanol make up 80% of stoves in the custom mix
numbers: 50 + 30 = 80 | % of stoves | LPG + ethanol | calc; shares sum to 100 (calc)
source:  EMP-G scenario outputs, Zenodo 16633170 (2025-07-31)
notes:   "The custom mix puts LPG and ethanol on 80% of stoves. Fuel-level costs will follow once the values are confirmed."

### Appendix A4
title:   The wealth-index charts do not yet quantify the poor-household gap
so_what: The claim that poor households are disproportionately affected is not yet supported by a figure.
layout:  text
body:
- The histograms show household counts by relative wealth index (Q1 and Q3 marked) for each mix.
- No share of clean-fuel use by wealth quartile is printed.
- [DATA NEEDED: clean-fuel share of bottom-quartile vs top-quartile households]
chart:   none (histograms in source, values not printed)
chart_data: none [DATA NEEDED: wealth-quartile values]
callout: none
numbers: none
source:  EMP-G scenario outputs, Zenodo 16633170 (2025-07-31)
notes:   "The wealth charts show the distribution, but not the gap. We will add the quartile figures before making the claim."

---

## Part 2: Presenter note

**Opening line:** Kenya cooks mainly with traditional fuels, and the net-benefit mix shows an LPG-led shift avoids the most deaths. We ask you to approve that path once cost and owner are confirmed.

**Three key points**
1. Only 30% of households use clean fuels.
2. The net-benefit mix makes LPG the main fuel and avoids 10,871 deaths a year.
3. The KNCTS-based custom mix avoids 26.5% fewer deaths. The model omits deforestation and safety.

**The ask:** Approve the LPG-led path. Cost, timing and lead agency are [DATA NEEDED].

**Likely board questions**
- *What does it cost?* [DATA NEEDED]
- *Why not the KNCTS mix?* It avoids 26.5% fewer deaths and 27.5% less health cost. The board chooses that trade-off.
- *Why subsidise ethanol if it is 1% of stoves?* The source recommends it, but the net-benefit mix does not select it. This is a decision for the board.
- *Are the numbers reliable?* The model omits deforestation and safety, and stove names are not yet standardised.
- *Who is most affected?* Not yet quantified (Appendix A4).

---

## Part 3: Working notes

**Gate summary:** Gate A (story): FAIL, fixed. Gate B (words and evidence): FAIL, partly open. Gate C (polish): PASS with template caveat. The hats were run by me in one pass, not by independent checkers.

**Findings** (`slide | severity | issue | fix`)

| Slide | Severity | Issue | Fix |
|---|---|---|---|
| Orig 1 | blocking | Printed rural/urban shares 61.4/38.6% conflict with population counts (68.2/31.8%) | Show computed split in A1; flag printed basis |
| Orig 3 | blocking | LPG label "89" has no unit; axis reads millions, and 89 million exceeds total population (51.5M) | Use % only after confirmation; flagged |
| Orig 5 | blocking | "LPG, e-cooking and ethanol have the highest benefits" contradicts the net-benefit mix (ethanol 1%, e-cooking 0%); no per-fuel benefit values printed | Rewritten to "LPG is the main fuel" |
| Orig 5 | blocking | "Poor households are disproportionately affected" has no metric in the deck | Moved to A4 as DATA NEEDED |
| Orig 3, 4 | blocking | "Net benefit" is the scenario's name, but no net-benefit or investment totals are printed | DATA NEEDED on slides 3, 6 |
| Orig 1 | fix | Title is a topic; "access" (table) vs "relying on" (map) for the 30% | Action title; wording flagged |
| Orig 1–5 | fix | Topic titles ("Scenarios", "Conclusions") | Rewritten as action titles |
| Orig 3, 4 | fix | Units "pp/yr", "BUS$", "Mton", "h/hh.day" | Standardised; BUS$ read as US$ bn (assumed) |
| Orig 5 | fix | Typos: "Intergrated", "deforetrstaion", "deforestaion" | Corrected |
| Orig 5 | fix | "How can safety component be considered as benefits?" is a question, not a finding | Moved to caveats (slide 5) |
| Orig 1, 2, 5 | fix | Undefined acronyms: TSOF, KNCTS, EPC, FD/ND | DATA NEEDED flags |

**Open after two fix rounds (need the author):** (1) LPG "89" unit; (2) printed 61.4/38.6 basis; (3) net-benefit and investment totals by scenario and fuel; (4) model period and emissions basis; (5) decision owner and timing; (6) "use" vs "access"; (7) whether EPC and ethanol subsidies stay in the ask.

**Assumptions**
- Audience: a board or steering committee, read as a pre-read. Six main slides plus appendix.
- The decision is between the net-benefit LPG-led mix and the KNCTS-based custom mix. The ask adopts the LPG-led path, subject to cost.
- "Clean fuels" means LPG, ethanol and e-cooking, as the source defines them.
- Units: Mt = megatonnes; BUS$ = billion US$; "pp" read as people.
- The source's own template was not available, so I used the standard format hat (one sans font, neutral plus one accent, source line bottom-left).

**[DATA NEEDED] list:** period for all results; net benefit and investment per scenario (US$ bn); total investment for the ask; start date and horizon; lead agency; definition of TSOF, KNCTS, EPC, FD and ND; basis of the 70/30 split; basis of the printed 61.4/38.6 shares; population source and year; electrification year; county values; wealth-quartile clean-fuel shares; standard stove and fuel names; gas basis of the emissions figure.

**UNVERIFIED:** Meaning of TSOF and KNCTS (not in the source; not confirmed). I did not use any outside facts.

**Number ledger**

| Number | Unit | Metric | Period | Source | Check |
|---|---|---|---|---|---|
| 51,525,585 | people | total population | 2024 | Source slide 1 | Urban + rural = 51,525,586 (diff 1, rounding) |
| 16,374,954 | people | urban | 2024 | Source slide 1 | 31.8% of total (16,374,954 ÷ 51,525,585) |
| 35,150,632 | people | rural | 2024 | Source slide 1 | 68.2% of total (35,150,632 ÷ 51,525,585) |
| 61.4% / 38.6% | % | printed rural/urban share | [DATA NEEDED] | Source slide 1 | **Conflicts** with 68.2/31.8 |
| 13,886,126 | households | total households | 2024 | Source slide 1 | No check |
| 70% / 30% | % | traditional / clean | [DATA NEEDED] | Source slide 1 | 70 + 30 = 100 ✓ |
| 79% | % | electrification | [DATA NEEDED] | Source slide 1 | No check |
| 89 / 7 / 3 / 1 | % of stoves (unit to confirm) | net-benefit stove share | [DATA NEEDED] | Source slide 3 | 89 + 7 + 3 + 1 = 100 ✓ |
| 50 / 30 / 10 / 4 / 4 / 2 | % of stoves | custom stove share | [DATA NEEDED] | Source slide 4 | Sum = 100 ✓ |
| 10,871 / 7,988 | deaths/yr avoided | health | [DATA NEEDED] | Source slides 3, 4 | Difference 2,883; 2,883 ÷ 10,871 = 26.5% ✓ |
| 2.18 / 1.58 | US$ bn | health costs avoided | [DATA NEEDED] | Source slides 3, 4 | Difference 0.60; 0.60 ÷ 2.18 = 27.5% ✓ |
| 46.64 / 46.76 | Mt | emissions avoided | [DATA NEEDED] | Source slides 3, 4 | Difference 0.12 Mt (0.3% of 46.64) |
| 0.83 / 0.71 | h/household/day | time saved | [DATA NEEDED] | Source slides 3, 4 | Difference 0.12 h (14.5% of 0.83) |
| 50 + 30 = 80 | % of stoves | custom LPG + ethanol | — | Derived | Calc ✓ |
| Urban shares | fraction | custom | — | Source slide 2 | 0.10 + 0.50 + 0.10 + 0.30 = 1.00 ✓ |
| Rural shares | fraction | custom | — | Source slide 2 | 0.0525 + 0.0175 + 0.50 + 0.10 + 0.03 + 0.30 = 1.00 ✓ |

**Cross-check (inference, not a model finding):** The custom chart (charcoal ICS 4%, biomass ICS (ND) 4%, biogas 2%) matches the rural/urban inputs when weighted by 68.2/31.8 population shares (4.4%, 3.6%, 2.1%). Weighting by the printed 61.4/38.6 gives 4.9%, 3.2%, 1.8%, which matches less well. This suggests the chart uses population-based weights. The model basis is UNVERIFIED.

---

## Part 4: Lessons

1. Check every printed share against its underlying counts before Gate A (the rural share failed this check).
2. Check chart axis units against magnitudes before using any label (89 "million" exceeds the population).
3. Check conclusions against the chart winners (ethanol at 1% cannot be the highest-benefit fuel).
4. Rewrite every topic title as an action title before Gate A; the source had topic titles on four slides.
5. Define each acronym on first use (TSOF, KNCTS, EPC, FD/ND).

Paste these into the next deck's brief.
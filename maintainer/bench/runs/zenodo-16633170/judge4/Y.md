# Board deck: Cost vs benefit, the case of Kenya clean cooking

**Governing thought:** Direct targeted support to LPG and ethanol first, expand LPG and rural electricity supply, and confirm e-cooking's benefits before scaling it. (20 words)

**Assumptions used (no user available):** the board decides on the direction of clean-cooking support and its subsidies; the deck is a 6-slide pre-read plus one appendix slide; no board template was supplied, so default format applies; slides 3 and 4 carry no text layer, so their figures were read from the slide images and are flagged UNVERIFIED below.

---

## Part 1: Deck

### Slide 1
title:   An LPG-led mix delivers the most modelled benefit; the transition needs targeted support
so_what: Approve the direction now. Release money only once costs, timeline and owner are shown.
layout:  text, with callout
body:
- Today 70% of households cook with firewood or TSOF; 30% have clean access.
- Two scenarios were tested. The net-benefit mix is LPG-led and avoids 10,871 deaths a year; the KNCTS-target mix avoids 27% fewer.
- The KNCTS-target mix avoids 0.3% more emissions (46.76 vs 46.64 Mt).
- Not yet shown: investment and fuel costs, e-cooking results, effect on poor households. [DATA NEEDED: costs by scenario, US$bn]
chart:   none
chart_data: none
callout: 10,871 deaths avoided per year in the net-benefit mix (model)
numbers: 70% | % of households | primary cooking fuel (firewood, TSOF) | not stated; 30% | % of households | clean cooking access | not stated; 10,871 | deaths avoided per year | net-benefit mix | period as printed "pp/yr", unit to confirm; 27% | % fewer deaths | KNCTS vs net-benefit | calc (10,871 − 7,988) ÷ 10,871 = 26.5%; +0.3% | % more emissions | KNCTS vs net-benefit | calc (46.76 − 46.64) ÷ 46.64 = 0.26%
source:  Zenodo 16633170 (2025-07-31), source pp. 2, 4, 6, 7; KNBS 2024 (county map)
notes:   Kenya still cooks mostly with firewood. In the model, an LPG-led mix gives the most benefit. We ask you to approve targeted support now, and to see the costs before funds are released.

### Slide 2
title:   70% of Kenyan households still cook with firewood or TSOF; 30% use clean fuels
so_what: The transition starts from a large gap: most households lack clean cooking access.
layout:  chart+callout
body:
- Population 51.5M (2024): 35.2M rural, 16.4M urban.
- 13.9M households, about 3.7 people each.
- Electrification rate 79%.
- Clean access is LPG, ethanol and e-cooking.
- [DATA NEEDED: rural share. The source prints 61.4% rural and 38.6% urban; the population counts give 68.2% and 31.8%. Confirm which is right.]
- [DATA NEEDED: expand TSOF; state the base of the 79% electrification rate.]
chart:   bar; sorted; highlight = Firewood or TSOF; direct labels; no legend
chart_data: type=bar; unit=% of households; highlight=Firewood or TSOF; Firewood or TSOF=70; Clean fuels (LPG, ethanol, e-cooking)=30
callout: 70% still cook with firewood or TSOF
numbers: 51,525,585 | people | total population | 2024; 35,150,632 | people | rural population | not stated; 16,374,954 | people | urban population | not stated; 68.2% | % of population | rural share, calc 35,150,632 ÷ 51,525,585 (printed 61.4%, CONFLICT); 13,886,126 | households | total households | not stated; 3.7 | people per household | calc 51,525,585 ÷ 13,886,126; 70% | % of households | firewood or TSOF | not stated; 30% | % of households | clean access | not stated; 79% | % | electrification | base not stated
source:  Zenodo 16633170 (2025-07-31), source p. 2; KNBS 2024
notes:   Seven in ten households still cook with firewood or TSOF. That gap is the starting point for any transition plan.

### Slide 3
title:   Optimising for net benefit and meeting KNCTS targets lead to different cooking mixes
so_what: The scenario choice changes the answer, so the board should see both.
layout:  2-4 boxes
body:
- **Net-benefit scenario.** The model maximises net benefit and allocates the stove shares itself. The shares are an output.
- **KNCTS-target (custom share) scenario.** Shares are set by hand from KNCTS targets. Urban: charcoal ICS 10%, LPG 50%, electricity 10%, ethanol 30%. Rural: collected improved biomass 5.25%, charcoal ICS 1.75%, LPG 50%, electricity 10%, biogas 3%, ethanol 30%. Each area sums to 100%.
- [DATA NEEDED: expand KNCTS and cite the target values.]
chart:   none
chart_data: none
callout: none
numbers: 10%, 50%, 10%, 30% | % of urban stove shares | custom scenario | sum 100% (calc); 5.25%, 1.75%, 50%, 10%, 3%, 30% | % of rural stove shares | custom scenario | sum 100% (calc)
source:  Zenodo 16633170 (2025-07-31), source p. 4
notes:   Two scenarios. One lets the model choose the mix; the other follows national targets. The results come next.

### Slide 4
title:   The net-benefit mix is LPG-led and avoids 10,871 deaths a year in the model
so_what: LPG serves 89% of the population in this scenario. The board should test how much the result depends on that.
layout:  chart+callout
body:
- Stove mix: LPG 89%, biogas 7%, biomass ICS (FD) 3%, ethanol 1%.
- Health costs avoided US$2.18bn; emissions avoided 46.64 Mt; time saved 0.83 hours per household per day.
- The cost-benefit bars (investment, fuel, O&M) have no printed values. [DATA NEEDED: totals in US$bn by cost type and net benefit.]
- [DATA NEEDED: confirm "89" is a % share, not millions; the axis is population in millions. Confirm the "pp/yr" unit and the Mt basis (CO2 or CO2e).]
chart:   bar; sorted; highlight = LPG; direct labels; no legend
chart_data: type=bar; unit=% of population (printed label "89" with no % sign; confirm); highlight=LPG; LPG=89; Biogas=7; Biomass ICS (FD)=3; Ethanol=1
callout: 10,871 deaths avoided per year (model)
numbers: 89% | % of population | LPG share | not stated; 7%, 3%, 1% | % | biogas, biomass ICS (FD), ethanol | not stated; sum 100% (calc); 10,871 | deaths avoided per year | net-benefit mix | unit as printed "pp/yr", confirm; 2.18 | US$bn | health costs avoided | period not printed; 46.64 | Mt | emissions avoided | not stated; 0.83 | hours per household per day | time saved | not stated
source:  Zenodo 16633170 (2025-07-31), source p. 6 (EMP-G 2025 model output)
notes:   In the net-benefit mix, LPG serves most households and avoids 10,871 deaths a year in the model. The costs behind that gain are still missing, so the board should not yet read it as a return.

### Slide 5
title:   The KNCTS-target mix avoids 27% fewer deaths but slightly more emissions
so_what: The KNCTS-target mix gives up about a quarter of the deaths avoided, and its emissions result is about the same.
layout:  chart+callout
body:
- KNCTS-target mix: 7,988 deaths avoided a year; US$1.58bn health costs avoided; 46.76 Mt emissions avoided; 0.71 hours saved per household per day.
- Net-benefit mix: 10,871; US$2.18bn; 46.64 Mt; 0.83 hours.
- Gap: deaths −27%; health costs −27.5%; emissions +0.3%; time saved −14.5%.
- [DATA NEEDED: net-benefit totals (benefits minus costs) for both scenarios, to show whether the ranking changes.]
chart:   bar; sorted; each bar = KNCTS mix as % of net-benefit mix; highlight = Deaths avoided; direct labels
chart_data: type=bar; unit=% of net-benefit mix value; highlight=Deaths avoided; Emissions avoided=100.3; Time saved=85.5; Deaths avoided=73.5; Health costs avoided=72.5
callout: 27% fewer deaths avoided (7,988 vs 10,871 a year)
numbers: 7,988 and 10,871 | deaths avoided per year | custom and net-benefit | unit as printed "pp/yr", confirm; 1.58 and 2.18 | US$bn | health costs avoided | period not printed; 46.76 and 46.64 | Mt | emissions avoided | not stated; 0.71 and 0.83 | hours per household per day | time saved | not stated; 27% | calc (10,871 − 7,988) ÷ 10,871 = 26.5%; 27.5% | calc (2.18 − 1.58) ÷ 2.18; +0.3% | calc 0.12 ÷ 46.64 = 0.26%; −14.5% | calc (0.83 − 0.71) ÷ 0.83; chart values 73.5, 72.5, 85.5, 100.3 | calc 7,988÷10,871, 1.58÷2.18, 0.71÷0.83, 46.76÷46.64
source:  Zenodo 16633170 (2025-07-31), source pp. 6 and 7
notes:   The KNCTS-target mix keeps the emissions benefit about the same but gives up roughly a quarter of the deaths avoided. Ask which mix the board prefers, and what each would cost.

### Slide 6
title:   Approve targeted subsidies for LPG and ethanol, and expand LPG and rural electricity supply
so_what: Approve the direction now. Release funds once the costs, timeline and owner are on the table.
layout:  2-4 boxes
body:
- **What.** Targeted subsidies for clean cookstoves and fuels (LPG, ethanol); expand LPG and electricity infrastructure, especially in rural areas. [DATA NEEDED: meaning of "EPC" in the source.] E-cooking is left out of the ask until its benefits are shown on the slides.
- **How much and return.** [DATA NEEDED: subsidy and infrastructure budget, US$.] The net-benefit mix shows US$2.18bn of health costs avoided. [DATA NEEDED: period, and the return net of investment and fuel costs.]
- **When and who.** [DATA NEEDED: timeline and lead agency.] The source calls integrated national energy planning key to a just transition.
- **Main risk.** [DATA NEEDED: main risk.] The results depend on the assumed stove shares; the source shows no sensitivity test.
chart:   none
chart_data: none
callout: none
numbers: 2.18 | US$bn | health costs avoided, net-benefit mix | period not printed; 14 words in title, decision only
source:  Zenodo 16633170 (2025-07-31), source p. 8 (policy recommendations); pp. 6–7 (model results)
notes:   We ask the board to approve targeted support for LPG and ethanol, and expansion of LPG and rural electricity supply. We suggest the costs, timeline, owner and risk come back before funds are released.

### Appendix A1
title:   Five gaps must close before the figures carry a funding decision
so_what: Close these before the board votes on funds.
layout:  text
body:
1. **Shares.** The source prints rural 61.4% and urban 38.6%; the population counts give 68.2% and 31.8%. [DATA NEEDED: confirm.]
2. **Units.** LPG "89" (% or other?); deaths "pp/yr"; emissions basis (CO2 or CO2e); period of US$bn figures. [DATA NEEDED.]
3. **Costs.** Investment, fuel and O&M totals, and net-benefit totals, are not printed. [DATA NEEDED.]
4. **E-cooking and poverty.** The source says e-cooking gives top benefits and poor households are hit hardest; neither is shown. In the custom-mix chart the electricity bar appears to sit below zero (read from image; verify). [DATA NEEDED.]
5. **Definitions.** TSOF, KNCTS, EPC; "Biomass ICS (FD)" on one slide and "(ND)" on another; "e-cooking" in the text vs "Electricity" in the charts. [DATA NEEDED.]
chart:   none
chart_data: none
callout: none
numbers: 61.4% vs 68.2% | % | rural share | conflict; 89 | % or other | LPG share label | unit unconfirmed; 10,871 | deaths avoided per year | unit "pp/yr" unconfirmed
source:  Zenodo 16633170 (2025-07-31), source pp. 2–8
notes:   These are the open items. No figure has been changed to fit a claim.

---

## Part 2: Presenter note

**Opening line:** Kenya still cooks mostly with firewood. In the model, an LPG-led mix gives the most benefit, and we ask you to approve targeted support now.

**Three key points**
1. 70% of households use firewood or TSOF; 30% have clean access.
2. The net-benefit mix is LPG-led (89% of population, as labelled) and avoids 10,871 deaths a year and US$2.18bn of health costs.
3. The KNCTS-target mix avoids 27% fewer deaths, with emissions about the same.

**The ask**
- **What:** targeted subsidies for LPG and ethanol; expand LPG and rural electricity supply.
- **How much:** [DATA NEEDED]
- **Return:** US$2.18bn health costs avoided (net-benefit mix); period and net return [DATA NEEDED].
- **When:** [DATA NEEDED]
- **Who:** [DATA NEEDED]. Integrated national energy planning is the source's suggested route.
- **Main risk:** [DATA NEEDED]

**Likely board questions**
1. *What does it cost, and what is the return?* Not in the source. The US$2.18bn is health costs avoided, with no period and no cost offset. [DATA NEEDED]
2. *Why does the rural share disagree with the counts?* The source conflicts with itself (61.4% printed vs 68.2% from the counts). Confirm before the meeting.
3. *Does this help poor households?* The source says so, but no slide shows it. [DATA NEEDED]
4. *Why is e-cooking in the conclusions?* The source ranks it top, but no e-cooking figures appear. The ask leaves it out until its benefits are shown.

---

## Part 3: Working notes

**Gate summary**
- **Gate A (story): FAIL on first draft, PASS after 1 fix round.** Draft e-cooking claim had no evidence on the slides (blocking). Title "approve" had no cost (blocking). Both rewritten.
- **Gate B (words and evidence): FAIL, open.** The rural share conflict (61.4% vs 68.2%) cannot be resolved from the source. The "89" unit and "pp/yr" unit are unconfirmed. These are listed for the user.
- **Gate C (polish): PASS with notes.** No template supplied; default format used. Not rendered, so layout is unchecked visually.

**Process note:** The gates were run as hat-passes by one builder, not as separate fresh-context subagents as AGENTS.md asks. Treat the gate results as a self-check, not an independent review.

**Assumptions**
1. The board is a funding or policy board; the decision is the direction of clean-cooking support.
2. Slides 3 and 4 have no text layer. Their figures were read from the images.
3. "89" in the LPG bar is a % share, based on the bar length (89% of 51.5M = 45.9M, close to the bar's end on the population axis).
4. "Net benefit" means the source's definition; no external definition was used.
5. No outside facts were used.
6. The rural share is left unresolved, not chosen.

**Open issues (for the user)**
1. Rural and urban share: 61.4%/38.6% printed vs 68.2%/31.8% from the population counts.
2. Unit of LPG "89" (assumed %).
3. Unit of deaths avoided ("pp/yr").
4. Emissions basis (Mt CO2 or CO2e).
5. Period of the US$ health-cost figures.
6. Electricity bar sign on the custom chart (read from image).
7. Whether e-cooking has the top benefits (no e-cooking values on the slides).
8. Poor-household claim has no evidence on the slides.

**[DATA NEEDED] list**
- Expanded TSOF, KNCTS and EPC; KNCTS target values and their source.
- Base of the 79% electrification rate; year for the household and clean-access figures.
- Investment, fuel and O&M totals by scenario; net-benefit totals by scenario.
- Period and units for US$2.18bn and US$1.58bn.
- Subsidy and infrastructure budget; timeline; lead agency; main risk.
- Sensitivity of results to stove-share assumptions.
- Per-technology results for e-cooking and electricity.
- Evidence on poor households' exposure.
- Naming: "Biomass ICS (FD)" vs "(ND)".

**UNVERIFIED list (read from slide images; check against source pp. 6–7)**
- LPG 89, biogas 7, biomass ICS (FD) 3, ethanol 1 (net-benefit mix).
- Custom mix labels 50, 30, 10, 4, 4, 2.
- Deaths avoided 10,871 and 7,988; health costs 2.18 and 1.58 (US$bn); emissions 46.64 and 46.76 Mt; time saved 0.83 and 0.71.
- Electricity bar sign on the custom chart.

**Number ledger**

| Number | Unit | Metric | Period | Source / calc | Check |
|---|---|---|---|---|---|
| 51,525,585 | people | total population | 2024 | p. 2 printed | - |
| 16,374,954 | people | urban population | not stated | p. 2 printed | - |
| 35,150,632 | people | rural population | not stated | p. 2 printed | urban + rural = 51,525,586 vs 51,525,585 (rounding, +1) |
| 13,886,126 | households | total households | not stated | p. 2 printed | - |
| 3.7 | people per household | household size | - | 51,525,585 ÷ 13,886,126 = 3.71 | derived |
| 61.4% / 38.6% | % of population | rural / urban share | not stated | p. 2 printed | CONFLICT |
| 68.2% / 31.8% | % of population | rural / urban share | 2024 counts | 35,150,632 ÷ 51,525,585 = 68.22%; 16,374,954 ÷ 51,525,585 = 31.78% | CONFLICT |
| 70% / 30% | % of households | firewood or TSOF / clean access | not stated | p. 2 printed | 70 + 30 = 100 |
| 79% | % | electrification | not stated | p. 2 printed | base unknown |
| 10%, 50%, 10%, 30% | % of urban shares | custom scenario | - | p. 4 printed (0.10, 0.50, 0.10, 0.30) | sum 1.00 |
| 5.25%, 1.75%, 50%, 10%, 3%, 30% | % of rural shares | custom scenario | - | p. 4 printed (0.0525 etc.) | sum 1.00 |
| 89, 7, 3, 1 | % (assumed) | net-benefit stove share | - | p. 6 image | sum 100; 89% × 51.5M = 45.9M, matches bar length |
| 50, 30, 10, 4, 4, 2 | % | custom stove share | - | p. 7 image | sum 100 |
| Biogas cross-check | % | 3% rural × 68.2% = 2.05% vs 2% shown | - | calc | consistent (rounding) |
| 10,871 / 7,988 | deaths avoided per year ("pp/yr") | net-benefit / custom | not stated | p. 6 / p. 7 image | unit unconfirmed |
| 2.18 / 1.58 | US$bn | health costs avoided | not stated | p. 6 / p. 7 image | period unconfirmed |
| 46.64 / 46.76 | Mt | emissions avoided | not stated | p. 6 / p. 7 image | basis unconfirmed |
| 0.83 / 0.71 | hours per household per day | time saved | not stated | p. 6 / p. 7 image | - |
| 27% | % fewer deaths | custom vs net-benefit | - | (10,871 − 7,988) ÷ 10,871 = 26.5% | rounds to 27% |
| 27.5% | % lower health costs | custom vs net-benefit | - | (2.18 − 1.58) ÷ 2.18 = 27.5% | - |
| +0.3% (+0.12 Mt) | % more emissions | custom vs net-benefit | - | (46.76 − 46.64) ÷ 46.64 = 0.26% | - |
| −14.5% | % less time saved | custom vs net-benefit | - | (0.83 − 0.71) ÷ 0.83 = 14.5% | - |
| 73.5, 72.5, 85.5, 100.3 | % of net-benefit | chart values | - | 7,988÷10,871; 1.58÷2.18; 0.71÷0.83; 46.76÷46.64 | derived for slide 5 chart |

**Dropped from the deck, and why**
- Awareness campaigns on biomass health impacts: no evidence on the slides; add back if the authors supply a figure.
- Future work (stove specifications, deforestation, fuel naming, safety as a benefit): not board-level; can go in a backlog or appendix if the board wants them.
- Poor-household claim: kept only as an open item (A1).

---

## Part 4: Lessons

1. Reconcile printed shares against their counts before titling a slide (the rural share was 61.4% printed vs 68.2% from the counts).
2. Check every chart label against its unit and axis (the LPG label "89" has no % sign, and the axis is in millions).
3. Do not claim a fuel "has the highest benefits" unless per-fuel values are on the slides (e-cooking).
4. Attach a period and a net-of-cost basis to every return figure before a decision title.
5. Spell out acronyms on first use (TSOF, KNCTS, EPC) and keep names identical across charts ("Biomass ICS (FD)" vs "(ND)").

# Part 1: Board deck

### Slide 1
title:   Model-optimized stove mix avoids 10,871 deaths a year; we ask for LPG and ethanol subsidies
so_what: Approve the direction now; cost, timing and owner must be confirmed before funds are released.
layout:  text
body:
- Situation: 70% of households still use firewood and traditional fuels.
- Complication: The net-benefit mix is 89% LPG; a KNCTS-target split avoids 26.5% fewer deaths.
- Resolution: Targeted subsidies for LPG and ethanol, plus rural LPG and electricity expansion.
- Ask: [DATA NEEDED: budget, start date, delivery owner]
- Risk: safety and deforestation effects are not yet counted as benefits.
chart:   none
chart_data: none
callout: 10,871 deaths avoided a year in the net-benefit mix
numbers: 70% | % of households | primary fuel | [DATA NEEDED: period]; 89% | % of population | LPG share, net-benefit scenario | model run; 10,871 | deaths per year | deaths avoided, net-benefit | model run; 26.5% | % fewer deaths avoided | KNCTS-target split vs net-benefit | calculated
source:  Zenodo 16633170 (2025-07-31), orig. pp.2, 6, 7; [DATA NEEDED: model run date]
notes:   Kenya still cooks mostly with traditional fuels. The model's best mix avoids 10,871 deaths a year, but a policy-target mix gives up over a quarter of that. We ask for a decision on LPG and ethanol subsidies once cost and timing are set.

### Slide 2
title:   Seven in ten Kenyan households still cook with traditional fuels; only 30% use clean options
so_what: Clean cooking is the gap; the scenarios test how a clean-cooking push would close it.
layout:  table + map
body:
- Population 51.5M: 16.4M urban, 35.2M rural; 13.9M households, about 3.7 people each
- Rural share is 68.2% of population; the source shows 61.4% [DATA NEEDED: confirm basis]
- Primary fuel: 70% firewood and TSOF [DATA NEEDED: define TSOF]
- Clean cooking access: 30% (LPG, ethanol, e-cooking)
- Poor households: [DATA NEEDED: clean-fuel access by wealth quintile]
chart:   map: clean-fuel household share by county, as in source; the map is the only chart on this slide
chart_data: none [DATA NEEDED: county values from KNBS 2024 table]
callout: 30% of households have clean cooking access
numbers: 51,525,585 | people | total population | 2024; 16,374,954 | people | urban population | 2024; 35,150,632 | people | rural population | 2024; 68.2% | % of population | rural share | calculated; 13,886,126 | households | total households | [DATA NEEDED: period]; 70% | % of households | firewood and TSOF; 30% | % of households | clean cooking access
source:  Zenodo 16633170 (2025-07-31), orig. p.2; map: KNBS (2024); [DATA NEEDED: source for population and household table]
notes:   Seven in ten households still rely on traditional fuels. The rest of this deck asks what a clean-cooking push would be worth.

### Slide 3
title:   Two scenarios test an optimized stove mix against a split built on KNCTS targets
so_what: The only difference is who sets the stove shares: the model or policy targets.
layout:  table
body:
- Net-benefit scenario: the model maximizes net benefit and sets stove shares
- Custom scenario, urban shares: Charcoal ICS 10%, LPG 50%, Electricity 10%, Ethanol 30%
- Custom scenario, rural shares: Collected improved biomass 5.25%, Charcoal ICS 1.75%, LPG 50%, Electricity 10%, Biogas 3%, Ethanol 30%
- KNCTS targets: [DATA NEEDED: expand KNCTS and give the target values]
chart:   none
chart_data: none
callout: none
numbers: 10%, 50%, 10%, 30% | % of urban population | custom scenario | sums to 100%; 5.25%, 1.75%, 50%, 10%, 3%, 30% | % of rural population | custom scenario | sums to 100%
source:  Zenodo 16633170 (2025-07-31), orig. p.4
notes:   In the first case the model chooses the mix; in the second we fix it to policy targets. The next slides show what that choice costs.

### Slide 4
title:   Net-benefit scenario avoids 10,871 deaths a year and $2.18B in health costs
so_what: The model's best-value mix is almost all LPG, so the benefits depend on LPG delivery.
layout:  chart+callout
body:
- Health costs avoided: $2.18B [DATA NEEDED: period]
- Emissions avoided: 46.64 Mt [DATA NEEDED: gas basis and period]
- Time saved: 0.83 hours per household per day
- Net benefit, investment and fuel costs by technology: [DATA NEEDED: model output table]
chart:   bar; x=stove technology; y=share of population; highlight=LPG; labels direct
chart_data: type=bar; unit=% of population; highlight=LPG; LPG=89; Biogas=7; Biomass ICS (FD)=3; Ethanol=1
callout: 10,871 deaths avoided a year
numbers: 10,871 | deaths per year | deaths avoided | model run (source unit "pp/yr"); 2.18 | $B | health costs avoided | [DATA NEEDED: period]; 46.64 | Mt | emissions avoided | [DATA NEEDED: gas basis, period]; 0.83 | hours per household per day | time saved; 89, 7, 3, 1 | % of population | stove share | sums to 100%
source:  Zenodo 16633170 (2025-07-31), orig. p.6; [DATA NEEDED: model run date]
notes:   The model's best mix is almost entirely LPG, so LPG delivery is central to the benefits. The next slide tests what happens if stove shares are set by policy.

### Slide 5
title:   KNCTS-target split avoids 26.5% fewer deaths than the net-benefit mix; emissions are level
so_what: Policy targets give up about 2,900 deaths avoided a year and $0.6B of health benefit, with emissions unchanged.
layout:  chart+callout
body:
- Deaths avoided: 7,988 vs 10,871 per year
- Health costs avoided: $1.58B vs $2.18B
- Emissions avoided: 46.76 Mt vs 46.64 Mt
- Time saved: 0.71 vs 0.83 hours per household per day
- Net value by technology: [DATA NEEDED: model output table]
chart:   bar (variance vs net-benefit); x=metric; y=% change vs net-benefit scenario; highlight=Deaths avoided; labels direct
chart_data: type=bar; unit=% change vs net-benefit scenario; highlight=Deaths avoided; Deaths avoided=-26.5; Health costs avoided=-27.5; Time saved=-14.5; Emissions avoided=+0.3
callout: 2,883 fewer deaths avoided a year
numbers: 7,988 | deaths per year | deaths avoided, KNCTS-target split; 10,871 | deaths per year | deaths avoided, net-benefit; 2,883 | deaths per year | difference | calculated; -26.5% | % | deaths avoided change | calculated; $1.58B vs $2.18B | $B | health costs avoided | difference $0.60B, -27.5%; 46.76 vs 46.64 | Mt | emissions avoided | +0.12 Mt, +0.3%; 0.71 vs 0.83 | hours per household per day | time saved | -0.12, -14.5%
source:  Zenodo 16633170 (2025-07-31), orig. pp.6-7; % changes calculated as (KNCTS-target minus net-benefit) / net-benefit
notes:   Using policy targets gives up about 2,900 deaths avoided a year and $0.6B of health benefit. Emissions barely move, so the trade-off is about health, not climate.

### Slide 6
title:   Approve targeted subsidies for LPG and ethanol, and expand rural LPG and electricity supply
so_what: Approve the direction now; amount, timing and owner must be confirmed before funds are released.
layout:  table
body:
- What: subsidies for LPG and ethanol; rural LPG and electricity expansion
- How much: [DATA NEEDED: subsidy and infrastructure budget]
- Return: 10,871 deaths avoided a year and $2.18B health costs avoided (net-benefit mix)
- When and who: [DATA NEEDED: start date, milestones, lead agency and owner]
- Main risk: safety and deforestation not counted; policy split avoids 26.5% fewer deaths
chart:   none
chart_data: none
callout: none
numbers: 10,871 | deaths per year | net-benefit mix; $2.18B | health costs avoided | net-benefit mix; 26.5% | % fewer deaths avoided | KNCTS-target split
source:  Zenodo 16633170 (2025-07-31), orig. pp.5-7
notes:   We recommend approving the direction now and returning with costs, owner and timing. If asked why not the model's optimum, the answer is slide 5.

# Presenter note

**Opening line:** Seven in ten households still cook with traditional fuels. The model's best mix avoids 10,871 deaths a year, but a policy-target mix avoids 26.5% fewer.

**Three key points**
1. Clean cooking sits at 30%, and that is the gap.
2. The net-benefit mix is LPG-led (89%) and avoids $2.18B in health costs.
3. Setting shares by policy costs about 2,900 deaths avoided a year and $0.6B of health benefit, with emissions unchanged.

**The ask:** Approve the direction of targeted subsidies for LPG and ethanol and rural LPG and electricity expansion. Return with budget, timing and owner. [DATA NEEDED: budget, timing, owner]

**Likely board questions**
- How much will it cost? [DATA NEEDED: investment, fuel and O&M costs by technology]
- Why not the model's optimum? Slide 5: 26.5% fewer deaths avoided under policy targets, with emissions level. [DATA NEEDED: basis of KNCTS targets]
- Does it reach poor households? [DATA NEEDED: clean-fuel access by wealth quintile]
- What do "deaths avoided" and "health costs avoided" count, and over what period? [DATA NEEDED]
- Why does the rural share differ from the earlier 61.4%? Population basis: 68.2%, to be confirmed.

---

# Part 2: Working notes

**Gate summary**
- Gate A, Storyline critic: FAIL after one rewrite. Fixed: the original conclusion that "LPG, e-cooking and ethanol have the highest benefits" is not shown by the model output (electricity has 0% share in the net-benefit run, and its net value is not labelled in the custom run), so it is dropped from titles. The poverty claim had no numeric evidence and is now a [DATA NEEDED]. Still open: the cost question and the poor-household question cannot be answered from the source. Handed to user.
- Gate B, Number checker: FAIL. Open issues: (1) rural share 61.4% on the source slide conflicts with 68.2% computed from its own population figures; (2) unit and period gaps on health costs and emissions; (3) "89" label read as 89%; (4) "Biomass ICS (FD)" vs "(ND)" naming. Ledger below.
- Gate C, Formatter: PASS on defaults (no template supplied). One sans family; the map is the only chart on slide 2; bodies kept to 60 words or fewer; sources on every slide.

**Assumptions**
- The board decides live from a short brief; no answers to the four brief questions were available, so these are stated here.
- Units as given: BUS$ read as $B; Mton as Mt; "pp/yr" as deaths per year; "h/hh.day" as hours per household per day; "89" as 89%.
- Stove shares in the scenario charts are shares of population. This is consistent with the population axis and with the custom shares reproducing on the source chart (below).
- Rural share used in the deck is 68.2%, computed from the population table. Check: with 68.2%/31.8% weights, the custom urban and rural shares give Charcoal ICS 4.4%, Biomass ICS 3.6%, Biogas 2.0%, matching the labels 4%, 4%, 2%. With 61.4%/38.6% they give 4.9% and 3.2%, which would round to 5% and 3%. The 61.4% label is therefore likely wrong, but this is inference, not confirmed.
- TSOF is not expanded in the source; it is treated as traditional solid fuels pending definition.
- The source's "EPC" recommendation is excluded from the ask until it is defined.
- The source's typos ("Intergrated", "deforetrstaion") are corrected in the board text.
- Slides 3 and 4 of the source had four visuals each, which breaks the one-chart rule. The map and the wealth-index histograms are removed from the board deck. They are candidates for an appendix.

**Open issues and [DATA NEEDED] list**
1. Rural share: 61.4% (source) vs 68.2% (computed); confirm the basis.
2. Net-benefit, investment and fuel costs by technology (bar values not readable from the chart).
3. Net value by technology in the custom scenario (electricity's sign not labelled).
4. Cost of the programme: budget for subsidies and infrastructure.
5. Timing: start date, milestones, period for health costs and deaths.
6. Owner: lead agency and delivery owner.
7. Definitions: TSOF, EPC, KNCTS (and its target values), "Biomass ICS (FD)" vs "(ND)" vs "Collected improved biomass".
8. Gas basis for emissions avoided (CO2e or another basis).
9. Model run version and date; the source record date is 2025-07-31.
10. Source for the population and household table (no source stated; only the map cites KNBS 2024).
11. Clean-fuel access by wealth quintile (needed to support the poor-household claim).
12. County values for the map (not readable from the image).
13. Electrification rate of 79%: year and source missing, so it is omitted from the board deck.
14. Safety and deforestation effects are not counted as benefits (the source lists them as future work).

**Number ledger**

| Number on slide | Unit | Metric | Period | Source | Check |
|---|---|---|---|---|---|
| 51,525,585 | people | total population | 2024 | orig. p.2 (no source stated) | urban + rural = 51,525,586; 1-person rounding gap, immaterial |
| 16,374,954 | people | urban population | 2024 | orig. p.2 | part of total |
| 35,150,632 | people | rural population | 2024 | orig. p.2 | part of total |
| 68.2% | % of population | rural share | 2024 | calculated: 35,150,632 / 51,525,585 = 68.22% | conflicts with source 61.4%; OPEN |
| 31.8% | % of population | urban share | 2024 | calculated: 16,374,954 / 51,525,585 = 31.78% | source 38.6%; OPEN |
| 13,886,126 | households | total households | [DATA NEEDED] | orig. p.2 | 3.7 people per household = 51,525,585 / 13,886,126 = 3.71 |
| 70% | % of households | firewood and TSOF | [DATA NEEDED] | orig. p.2 | 70 + 30 = 100 |
| 30% | % of households | clean cooking access | [DATA NEEDED] | orig. p.2; map caption KNBS 2024 | 70 + 30 = 100 |
| 89 / 7 / 3 / 1 | % of population | net-benefit stove share (LPG, Biogas, Biomass ICS (FD), Ethanol) | model run | orig. p.6 | 89 + 7 + 3 + 1 = 100 |
| 10%, 50%, 10%, 30% | % of urban population | custom urban shares | model input | orig. p.4 | 100% |
| 5.25%, 1.75%, 50%, 10%, 3%, 30% | % of rural population | custom rural shares | model input | orig. p.4 | 5.25 + 1.75 + 50 + 10 + 3 + 30 = 100 |
| 10,871 | deaths per year | deaths avoided, net-benefit | model run | orig. p.6 | none |
| 7,988 | deaths per year | deaths avoided, KNCTS-target | model run | orig. p.7 | none |
| 2,883 | deaths per year | difference | calculated | | 10,871 - 7,988 = 2,883; "about 2,900" in text is rounded |
| -26.5% | % | deaths avoided change | calculated | | -2,883 / 10,871 = -26.5% |
| 2.18 | $B | health costs avoided, net-benefit | [DATA NEEDED] | orig. p.6 | none |
| 1.58 | $B | health costs avoided, KNCTS-target | [DATA NEEDED] | orig. p.7 | none |
| 0.60 | $B | difference | calculated | | 2.18 - 1.58 = 0.60; -27.5% = -0.60 / 2.18 |
| 46.64 | Mt | emissions avoided, net-benefit | [DATA NEEDED] | orig. p.6 | none |
| 46.76 | Mt | emissions avoided, KNCTS-target | [DATA NEEDED] | orig. p.7 | difference +0.12 Mt; +0.3% = 0.12 / 46.64 |
| 0.83 | hours per household per day | time saved, net-benefit | model run | orig. p.6 | none |
| 0.71 | hours per household per day | time saved, KNCTS-target | model run | orig. p.7 | -0.12; -14.5% = -0.12 / 0.83 |
| -27.5% | % | health costs avoided change | calculated | | -0.60 / 2.18 |
| -14.5% | % | time saved change | calculated | | -0.12 / 0.83 |
| +0.3% | % | emissions avoided change | calculated | | +0.12 / 46.64 = +0.26% |
| 79% | % | electrification rate | [DATA NEEDED: year, source] | orig. p.2 | omitted from deck |
| 2025-07-31 | date | source record date | n/a | Zenodo 16633170 | none |

Deck-wide format check: $ values as $2.18B and $1.58B; percentages to one decimal where calculated, whole numbers where sourced; counts with thousands separators.

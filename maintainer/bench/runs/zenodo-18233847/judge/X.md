# Board-ready revision: Cost-Benefit Analysis of PLA Sorting

Source of figures: Zenodo record 18233847 (2026-01-13), as shown in the five slides. Figures marked "derived" are arithmetic on numbers already on the slides. Nothing else has been added.

---

## Slide 1: Capital expenditure (CAPEX)

**Title:** Capital cost: €40.55M for a 75,000 tpa PLA sorting plant (24 NIR sorters)

**Key message:** Total investment including contingency is about €40.5M. Equipment is €10.6M (about 29% of total investment cost). The rest is estimated from factors applied to equipment cost.

| Item | Basis | Amount (€) | Source |
|---|---|---|---|
| Equipment costs (subtotal) | Base | 10,622,500 | Slide data |
| Equipment installation | 45% of equipment | 4,780,125 | Peters, 2003 |
| Electrical engineering | 20% of equipment | 2,124,500 | Peters, 2003 |
| Instrumentation and control (automation and control system integration) | 10% of equipment | 1,062,250 | Lang, 1948 |
| Site preparation (grading, drainage) | 5% of equipment | 531,125 | Peters, 2003 |
| Process buildings (platform, substructures) | 12.5% of equipment | 1,327,813 | Peters, 2003 |
| Auxiliary building | 12.5% of equipment | 1,327,813 | Peters, 2003 |
| Service facilities (power, compressed air, utilities, office) | 40% of equipment | 4,249,000 | Peters, 2003 |
| Land (property cost, survey, design) | 6% of equipment | 637,350 | Peters, 2003 |
| Engineering and supervision | 33% of equipment | 3,505,425 | Peters, 2003 |
| Construction expenses (temporary office, insurance, accounting, field tests) | 39% of equipment | 4,142,775 | Peters, 2003 |
| Contractor's fee | 17% of equipment | 1,805,825 | Peters, 2003 |
| Project management | 7% of equipment | 743,575 | Industrial reference |
| **Total investment cost (TIC)** | Equipment plus items above | **36,860,075** | Cimpan et al., 2016a |
| Contingency (unforeseen costs) | 10% of TIC | 3,686,008 | Peters, 2003 |
| **TIC plus contingency** | Derived | **40,546,083** | Derived |
| **Annualized CAPEX** | [DATA NEEDED: interest rate, asset lifetime, and whether annualization uses TIC or TIC plus contingency] | 4,224,087 | Cimpan et al., 2016a |

**Changes from the source slide:**
- Headline changed from "40.6 M" to €40.55M. TIC plus contingency is €40,546,083, which rounds to €40.5M at one decimal, not €40.6M. Confirm the figure to be used.
- Table is no longer a mixed-unit list. Each line shows its basis and its source.

**Footnote:** Abbreviations: CAPEX, capital expenditure; TIC, total investment cost; NIR, near-infrared; tpa, tonnes per annum; PLA, polylactic acid. Cost-estimating factors are from Peters (2003) and Lang (1948).

**Open items:**
- [DATA NEEDED: accuracy class of the estimate, for example ±%]
- [DATA NEEDED: price year and currency basis for all € values]
- [DATA NEEDED: confirm "24 NIR sorter" means 24 sorter units]
- [DATA NEEDED: full citations for Peters (2003), Lang (1948), and Cimpan et al. (2016a)]

---

## Slide 2: Annual operating costs (OPEX)

**Title:** Annual operating cost: €5.9M quantified so far; three cost lines still need values

**Key message:** Labor and maintenance account for most of the quantified operating cost. Electricity, fuel, and residue disposal have formulas but no values in this deck. Total annual OPEX cannot be stated until they are filled in.

| Cost line | Basis | Annual cost (€) | Source |
|---|---|---|---|
| Labor | 50 employees × €56,250 per person per year | 2,812,500 | Industrial reference and expert judgement |
| Repair and maintenance | 6.5% of TIC (€36,860,075) | 2,395,905 | Industrial reference and expert judgement |
| Insurance | 2% of TIC | 737,202 | Industrial reference and expert judgement |
| Electricity | €0.162/kWh × annual consumption | [DATA NEEDED: annual electricity consumption in kWh; slide points to SI Table S14, which is not in this deck] | Industrial reference and expert judgement |
| Fuel | €1,600/m³ × annual fuel volume | [DATA NEEDED: annual fuel volume in m³] | Cimpan et al., 2016a |
| Residue disposal | €140/t × annual residue tonnage | [DATA NEEDED: annual residue tonnage] | Cimpan et al., 2016a |
| **Subtotal, quantified lines** | Labor, repair and maintenance, insurance (derived) | **5,945,607** | Derived |
| **Total annual OPEX** | | [DATA NEEDED: total once electricity, fuel, and disposal are filled in] | |

**Sensitivity:** Costs are country- and case-specific. A ±25% change in cost parameters is tested in the cost-benefit analysis (results on the next slides).

**Changes from the source slide:**
- Electricity unit corrected from "€/kW" to "€/kWh" to match the formula. Confirm.
- "50 employee" corrected to "50 employees".
- Subtotal and formula-based lines are shown separately so missing values are visible.

**Open items:**
- [DATA NEEDED: country or site the cost basis applies to]
- [DATA NEEDED: whether the ±25% test covers every line above or only the three on Slide 4]

---

## Slide 3: Break-even for PLA sorting

**Title:** PLA sorting breaks even at about 2.4% PLA in the MRF input stream

**Key message:** At 3% PLA the net result turns positive (+€83/t). Below about 2.4% PLA, sorting costs more than it returns.

**Net result by input PLA share (values as labelled on the chart):**

| Input PLA | Net result (€/t) |
|---|---|
| 0.12% | -906 |
| 0.41% | -486 |
| 1% | -170 |
| 3% | +83 |
| 5% | +149 |
| 10% | +142 |
| 15% | +180 |
| 20% | +198 |

**Break-even:** 2.4% of PLA at MRF input.

**Changes from the source slide:**
- Net series renamed from "Net PLA sorting cost" to "Net result (revenue minus total cost)". Positive values are gains, so "cost" was misleading. Confirm the definition.
- "MRF" defined as materials recovery facility. "PLA" defined as polylactic acid.

**Open items:**
- [DATA NEEDED: how 2.4% was calculated. Straight-line interpolation between 1% (-170) and 3% (+83) gives about 2.3%. The chart's x-axis is categorical, so the break-even marker is not to scale.]
- [DATA NEEDED: revenue and total cost in €/t at each input level. The bars on the chart are not labelled.]
- [DATA NEEDED: basis of "€/t": per tonne of PLA sorted, or per tonne of MRF input. Slide 4 says "output PLA".]
- [DATA NEEDED: why the net result falls from 5% (+149) to 10% (+142)]

---

## Slide 4: Sensitivity analysis

**Title:** Break-even depends most on sorted PLA price and disposal cost; labor cost has little effect

**Key message:** Three parameters were varied by ±25%. Labor cost moves the break-even least. Sorted PLA market price and residue disposal cost move it most.

| Parameter varied | Change tested | Sensitivity (as reported) |
|---|---|---|
| Labor cost | ±25% | Low (<1%) |
| Market value of sorted PLA | ±25% | High |
| Disposal cost for sorting residue | ±25% | High |

Figure: three panels showing net result against input PLA for each parameter, with the 2.4% base-case break-even marked.

**Changes from the source slide:**
- "Low (<1%)" and "High" are not defined in the source. Replaced with a stated metric once confirmed.

**Open items:**
- [DATA NEEDED: the metric behind "<1%", for example change in break-even share or change in net €/t]
- [DATA NEEDED: break-even at -25% and +25% for market value and disposal cost, so the "High" rating can be checked]
- [DATA NEEDED: whether electricity, fuel, insurance, repair and maintenance, and CAPEX were also tested. If not, say so.]

---

## Slide 5: Key takeaways

**Title:** Key takeaways

**Points for the board:**
1. **PET recycling risk:** At current market share, PLA is unlikely to disrupt PET recycling. [DATA NEEDED: current PLA share and the PET contamination threshold used to support this. Neither is shown in the deck.]
2. **Break-even:** PLA sorting breaks even at about 2.4% PLA in MRF input and is net positive above that level in the modelled cases. The source said "economically viable", which is replaced with a defined term.
3. **Sorting efficiency:** Better sorting efficiency lowers the PLA share needed to break even. [DATA NEEDED: quantified effect of sorting efficiency on the break-even share. No efficiency scenario is shown in this deck.]
4. **Market drivers:** Profitability depends on the market price of sorted PLA and on disposal or gate fees for landfill and incineration. Slide 4 supports this for the market price and disposal cost. [DATA NEEDED: confirm whether the landfill and incinerator gate fee is the same as the €140/t disposal cost used in the model.]

**Decision or next step requested from the board:** [DATA NEEDED: the decision or action being requested]

**Footnote:** Break-even and sensitivity results are from the cost-benefit analysis on Slides 1 to 4. See the open items on each slide before quoting figures.

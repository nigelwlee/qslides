# Board deck: PLA sorting cost-benefit

**Gate summary:** Gate A failed on two take-home claims with no evidence in the deck; both are moved to the appendix. Gate B failed on a 40.6 vs 40.5 total, a chart arrow at 3% instead of 2.4%, and a wrong electricity unit; all are fixed below. Gate C passed after the fixes. Both fix rounds were used on Gate A and Gate B and no issue is open. Gate C is fixed, not re-run.

**Assumptions (no brief answers received):** Audience is the board of an operator considering PLA sorting at a materials recovery facility (MRF). Decision is whether to add PLA sorting there. Length is 6 main slides plus 3 appendix slides, which is the default 5–7. Pre-read, so the budget is ≤80 words per slide. "75,000 tpa" is taken to be our planned line.

---

### Slide 1
title: PLA sorting loses €170–906/t at 0.12–1% of MRF input and breaks even at 2.4%
so_what: Sort PLA only where MRF input is above 2.4%. Below that, sorting costs money.
relationship: Gap to a target (break-even)
pattern: text-rows
focal: The 2.4% break-even figure
visual:
  - Situation: PLA is in the MRF waste stream and can be sorted out. | focal
  - Complication: Net sorting cost is −€906/t at 0.12% and −€170/t at 1% of input. | 
  - Resolution: Sort PLA only above 2.4% of MRF input. Confirm sorted-PLA price and disposal cost before committing capital. |
numbers:
  - 2.4 | % of MRF input | break-even | printed, original p.17
  - −906, −170 | €/t | net PLA sorting cost at 0.12%, 1% | printed chart labels, original p.17
source: Zenodo 18233847, original pp.17 and 21 (input.md slides 3 and 5)
notes: The 2.4% is printed in the source as a single break-even, not a range. Decision owner, capital approval, return and timing are [DATA NEEDED] (see slide 6).

### Slide 2
title: PLA sorting turns net-positive above 2.4% of MRF input, reaching €198/t at 20%
so_what: Sorting pays only once PLA is above 2.4% of MRF input.
relationship: Gap to a target (break-even at zero)
pattern: chart (column)
focal: The 3% column, the first positive value
label: Net PLA sorting cost by share of PLA at MRF input (€/t)
chart_data: type=column; unit=€/t; highlight=3%; line=Break-even:0; 0.12%=-906; 0.41%=-486; 1%=-170; 3%=83; 5%=149; 10%=142; 15%=180; 20%=198
side:
  - Break-even: 2.4% | printed in source; falls between the 1% and 3% columns.
numbers:
  - −906, −486, −170, 83, 149, 142, 180, 198 | €/t | net PLA sorting cost | printed chart labels, original p.17
  - 2.4 | % of MRF input | break-even | printed, original p.17
  - Check: 1% + 2 × 170 ÷ (170 + 83) = 2.34%, consistent with the printed 2.4% (linear interpolation, sanity check only)
source: Zenodo 18233847, original p.17 (chart data labels)
notes: The x-axis is categorical and uneven (0.12% to 20%), so the bars do not imply a linear scale. The revenue and total-cost bars are unlabelled in the source and are not used. The sign convention (positive = net benefit) should be confirmed against the paper.

### Slide 3
title: A 75,000 tpa PLA sorting line costs €40.5M, or €4.2M a year annualized
so_what: The up-front investment is large; the annual charge is what the board should compare against returns.
relationship: One number that matters
pattern: big-number
focal: €40.5M
visual:
  - number: €40.5M | total investment, including 10% contingency
  - compare: €4.2M a year | annualized CAPEX | focal
  - line: 24 NIR sorters, 75,000 tpa, equipment base €10.6M, investment €36.9M before contingency
numbers:
  - 40.5 | €M | total incl. contingency | 36,860,075 + 3,686,008 = 40,546,083 → €40.5M (source header says 40.6 M; see issues)
  - 4.2 | €M/yr | annualized CAPEX | printed €4,224,087, original p.15
  - 10.6 | €M | equipment costs | printed €10,622,500
  - 36.9 | €M | total investment cost (TIC) | printed €36,860,075
  - 10 | % | contingency | printed
source: Zenodo 18233847, original p.15 (input.md slide 1); factors from Peters (2003), Lang (1948); annualization from Cimpan et al. (2016a)
notes: Annualization rate and asset life are not stated: [DATA NEEDED: discount rate and asset life]. Price base year and currency year are [DATA NEEDED]. Investment is not payback; the source does not compute a return.

### Slide 4
title: Labour, repairs and insurance alone cost €5.9M a year; other OPEX is unquantified
so_what: Running cost is incomplete; we cannot yet compare annual cost to revenue.
relationship: Ranking
pattern: chart (bar, sorted)
focal: Labour
label: Annual OPEX with printed values (€/yr)
chart_data: type=bar; unit=€/yr; highlight=Labour; Labour (50 staff)=2812500; Repair and maintenance (6.5% of TIC)=2395905; Insurance (2% of TIC)=737202
visual:
  - bar: Labour | €2.81M | 50 staff × €56,250 | focal
  - bar: Repair and maintenance | €2.40M | 6.5% × TIC
  - bar: Insurance | €0.74M | 2% × TIC
  - note: Electricity, fuel, disposal | [DATA NEEDED: consumption, volume and tonnage]
numbers:
  - 2,812,500 | € | labour | 50 × 56,250, printed
  - 2,395,905 | € | repair and maintenance | 6.5% × 36,860,075 = 2,395,905, printed
  - 737,202 | € | insurance | 2% × 36,860,075 = 737,202, printed
  - 5.9 | €M/yr | three-item subtotal | 2,812,500 + 2,395,905 + 737,202 = 5,945,607
  - 0.162 | €/kWh | electricity price | printed (unit corrected)
  - 1,600 | €/m³ | fuel price | printed; volume [DATA NEEDED]
  - 140 | €/t | disposal cost | printed; tonnage [DATA NEEDED]
source: Zenodo 18233847, original p.16 (input.md slide 2); industrial reference and expert judgement; Cimpan et al. (2016a); SI Table S14 for electricity
notes: Cost is country and case specific. No OPEX total is given in the source, and none is estimated here. The sensitivity of ±25% applies to these cost parameters.

### Slide 5
title: Sorted PLA price and disposal cost move the break-even most; labour cost moves it least
so_what: Plan around the sorted-PLA price and disposal cost. Labour is not the risk to manage.
relationship: Parts / drivers of a total
pattern: pillars
focal: Sorted PLA price
top: Each input changed by ±25% against the 2.4% base case
visual:
  - pillar: Sorted PLA price | High | image=zenodo-18233847/slide-4.png (upper right) | focal
  - pillar: Disposal cost | High | image=zenodo-18233847/slide-4.png (lower right)
  - pillar: Labour cost | Low (<1%) | image=zenodo-18233847/slide-4.png (left)
numbers:
  - ±25 | % | change in each cost parameter | printed, original p.18
  - 2.4 | % of MRF input | base-case break-even | printed, original p.18
  - <1 | unit not stated | labour sensitivity label | [DATA NEEDED: define the metric behind "Low (<1%)"]
source: Zenodo 18233847, original p.18 (input.md slide 4)
notes: The break-even values under each ±25% case are shown only as curves, not printed. [DATA NEEDED: break-even at −25% and +25% for each driver]. The meaning of "Low (<1%)" must be defined before the board sees it.

### Slide 6
title: Approve sorting only at MRF inputs above 2.4% PLA, once sorted-PLA price is confirmed
so_what: The board decides the threshold and the funding gate, not the plant design.
relationship: Choices against criteria
pattern: text-rows
focal: The 2.4% threshold in the What row
visual:
  - What: Sort PLA at MRF input above 2.4%; do not sort below it. | focal
  - How much: €40.5M investment for a 75,000 tpa line; €4.2M a year annualized.
  - Return: [DATA NEEDED: payback or NPV; the source reports break-even only]
  - When: [DATA NEEDED: decision date and build timeline]
  - Who: [DATA NEEDED: budget owner and operator]
  - Main risk: Sorted PLA price and disposal cost (slide 5).
numbers:
  - 2.4 | % of MRF input | threshold | printed
  - 40.5 | €M | investment | slide 3
  - 4.2 | €M/yr | annualized | slide 3
source: Zenodo 18233847, original pp.15–21 (input.md slides 1–5)
notes: The source is a research cost-benefit study. It gives no owner, timeline or return. Likely board questions: What is our current PLA share at MRF input? What is the PET-recycling risk (appendix A3)? What return do we need?

---

### Appendix A1: CAPEX detail
title: Equipment at €10.6M grows to €36.9M investment through 12 cost factors
pattern: table
header: Item | Factor | € | Source
row: Equipment costs | — | 10,622,500 | Peters, 2003 (base)
row: Equipment installation | 45% | 4,780,125 | Peters, 2003
row: Electrical engineering | 20% | 2,124,500 | Peters, 2003
row: Instrumentation and control | 10% | 1,062,250 | Lang, 1948
row: Site preparation | 5% | 531,125 | Peters, 2003
row: Process buildings | 12.5% | 1,327,813 | Peters, 2003
row: Auxiliary building | 12.5% | 1,327,813 | Peters, 2003
row: Service facilities | 40% | 4,249,000 | Peters, 2003
row: Land, survey, design | 6% | 637,350 | Peters, 2003
row: Engineering and supervision | 33% | 3,505,425 | Peters, 2003
row: Construction expenses | 39% | 4,142,775 | Peters, 2003
row: Contractor's fee | 17% | 1,805,825 | Peters, 2003
row: Project management | 7% | 743,575 | Industrial reference
row: Total investment cost (TIC) | — | 36,860,075 | Cimpan et al., 2016a
row: Contingency | 10% | 3,686,008 | Peters, 2003
row: Total incl. contingency | — | 40,546,083 | Calculated
row: Annualized CAPEX | — | 4,224,087 | Cimpan et al., 2016a
numbers: 10,622,500 + 26,237,576 (sum of factors) = 36,860,076 vs printed 36,860,075 (€1 rounding). Factors are percentages of equipment cost, so they do not sum to 100%.
source: input.md slide 1 (original p.15)
notes: The percentages are Peters-style factors on equipment cost, not shares of total, so they should not be summed to 100%.

### Appendix A2: OPEX detail
title: Three OPEX lines are priced; electricity, fuel and disposal need volumes
pattern: table
header: Item | Basis | € | Source
row: Labour | 50 staff × €56,250 | 2,812,500 | Industrial reference and expert judgement
row: Electricity | €0.162/kWh × consumption (kWh) | [DATA NEEDED] | Expert judgement; SI Table S14
row: Repair and maintenance | 6.5% of TIC | 2,395,905 | Industrial reference and expert judgement
row: Insurance | 2% of TIC | 737,202 | Industrial reference and expert judgement
row: Fuel | €1,600/m³ × material load | [DATA NEEDED] | Cimpan et al., 2016a
row: Disposal | €140/t × residue amount (t) | [DATA NEEDED] | Cimpan et al., 2016a
numbers: 2,812,500 + 2,395,905 + 737,202 = 5,945,607 (partial subtotal, not total OPEX)
source: input.md slide 2 (original p.16)
notes: OPEX is case specific; the source applies ±25% sensitivity to these parameters.

### Appendix A3: Caveats in the source's take-home
title: Two take-home claims have no supporting analysis in this deck
pattern: text-rows
visual:
  - PET risk: "PLA is unlikely to disturb PET recycling under the current market share." | No PET analysis in this deck. [DATA NEEDED: PET-contamination evidence and current PLA share]
  - Sorting efficiency: "Improved sorting efficiency lowers the required amount of PLA." | No efficiency sensitivity in this deck. [DATA NEEDED: break-even at different sorting efficiencies]
source: input.md slide 5 (original p.21)
notes: These claims stay in the appendix until the evidence is in hand. They should not appear in the main deck as findings.

---

## Presenter note
- **Opening line:** PLA sorting only pays above 2.4% of MRF input; below that, it loses €170–906 a tonne.
- **Three key points:** (1) break-even at 2.4%, (2) €40.5M investment and €4.2M a year annualized, (3) sorted-PLA price and disposal cost drive the result.
- **Ask:** Approve sorting only above the 2.4% threshold, once the sorted-PLA price is confirmed. Return, timing and owner are still [DATA NEEDED].
- **Likely board questions:** What is our PLA share today? Is the PET risk real? What is the payback?

## Working notes

**Issues log** (slide | severity | issue | fix)

| Slide | Severity | Issue | Fix |
|---|---|---|---|
| 1 (source) | blocking | Header says "40.6 M"; lines sum to €40,546,083, which rounds to 40.5 | Use €40.5M; flag the source header |
| 3 (source) | blocking | Red arrow sits at the 3% category, not the 2.4% break-even | Slide 2 highlights 3% and states 2.4% in text; arrow removed |
| 5 (source) | blocking | "PLA unlikely to disturb PET recycling" has no evidence in the deck | Moved to A3; [DATA NEEDED] |
| 5 (source) | blocking | "Improved sorting efficiency lowers required PLA" has no evidence in the deck | Moved to A3; [DATA NEEDED] |
| 2 (source) | blocking | Electricity unit printed as €/kW while the row says kWh | Corrected to €0.162/kWh |
| 3 (source) | fix | Categorical, uneven x-axis | Noted on slide 2 |
| 4 (source) | fix | "Sensitivity analysis" is a topic title; "Low (<1%)" metric undefined | Rewritten as slide 5; [DATA NEEDED] |
| 2 (source) | fix | "50 employee" | Corrected to 50 employees |
| 1 (source) | fix | "Annualiazed" typo | Corrected |
| All | fix | No decision or owner in source | Slide 6 with [DATA NEEDED] |

**Blocking findings fixed in place:** 4 (number, arrow, unit, and two unsupported take-home claims). Gate A: 1 blocking, fixed. Gate B: 3 blocking, fixed. Gate C: no blocking issues.

**[DATA NEEDED] list:** annualization rate and asset life; price and currency base year; electricity consumption; fuel volume; disposal tonnage; meaning of "Low (<1%)"; break-even under each ±25% case; PET-contamination evidence; PLA sorting-efficiency sensitivity; decision owner; timeline; return (payback or NPV); current PLA share at our MRF.

**UNVERIFIED:** All figures come from the extracted text and slide images of Zenodo 18233847. I did not check them against the original paper or the record online.

**Number ledger** (value | unit | metric | period | source)

| Value | Unit | Metric | Period | Source |
|---|---|---|---|---|
| 2.4 | % of MRF input | Break-even | n/a | Slide 3 / 5 |
| −906 / −486 / −170 | €/t | Net PLA sorting cost | n/a | Slide 3 chart |
| 83 / 149 / 142 / 180 / 198 | €/t | Net PLA sorting cost | n/a | Slide 3 chart |
| 40.5 (40,546,083) | €M | Total incl. contingency | n/a | Calc.; header says 40.6 |
| 4.2 (4,224,087) | €M/yr | Annualized CAPEX | n/a | Slide 1 |
| 36.9 (36,860,075) | €M | TIC | n/a | Slide 1 |
| 2.81 / 2.40 / 0.74 | €M/yr | Labour / repair / insurance | n/a | Slide 2 |
| 5.9 (5,945,607) | €M/yr | Three-item subtotal | n/a | Calc. |
| ±25 | % | Sensitivity range | n/a | Slide 4 |

## Lessons
1. Check every chart marker against its stated value before Gate A. The source's arrow sat at 3% when the break-even is 2.4%.
2. Recompute each headline total from its line items before Gate A. The 40.6 header does not match its lines.
3. Every take-home claim needs a slide that shows it. Otherwise move it to a caveat.
4. Check the unit on every label, not just the numbers. The electricity row said €/kW against kWh.

Paste these lessons into the next deck's brief.
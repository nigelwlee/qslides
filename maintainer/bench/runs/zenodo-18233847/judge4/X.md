# Board deck: Cost-benefit analysis of PLA sorting (rebuilt)

Source: Zenodo record 18233847 (2026-01-13), excerpt of source pages 15–18 and 21 only. Price base year not stated. the method process run in-session; checker hats applied by the builder (no separate subagents).

---

### Slide 1
title:   Sorting PLA pays only above 2.4% of MRF input; gate it on measured PLA share
so_what: Approve PLA sorting only at plants where measured PLA input is above 2.4% of MRF input (proposed rule, see assumption A1).
layout:  chart+callout
body:    - Break-even: 2.4% PLA at MRF input (printed, source p.17).
         - Net value at 0.12% PLA: −€906/t; at 3% PLA: +€83/t (printed labels, basis of "/t" to confirm, A2).
         - Capital: €40.55M for a 75,000 t/yr line (computed; header prints €40.6M, slide 2).
chart:   none
chart_data: none [DATA NEEDED: PLA share at each candidate MRF; not in this excerpt]
callout: 2.4% PLA at MRF input is the break-even
numbers: 2.4% | % PLA at MRF input | break-even | period not stated
         −906 | €/t | net value at 0.12% PLA | period not stated
         +83 | €/t | net value at 3% PLA | period not stated
         75,000 | t/yr | sorting line capacity | source header
         €40.55M | € | total capital, computed from printed lines | price base not stated
         €2.81M | €/yr | labour | annual (A3)
source:  Zenodo 18233847 (2026-01-13), source pp.15–18.
notes:   Sorting only pays above a break-even of about 2.4% PLA at the plant's input. Below it, each tonne loses money. Before we commit capital, we need the measured PLA share at each site.

### Slide 2
title:   Plant costs take €10.6M of equipment to €36.9M total investment, 3.5 times larger
so_what: Capital need is about 3.5 times the equipment bill, so the board should see the full build-up, not the equipment line.
layout:  chart+callout
body:    - Equipment costs: €10.62M (printed sum).
         - Installation, buildings, services, land, engineering, construction and fees: €26.24M (sum of printed lines).
         - Total investment cost (TIC): €36.86M (printed); contingency 10%: €3.69M; total €40.55M (computed).
         - Header prints "40.6 M"; confirm before board use.
         - Scope (whole plant or increment) and annualised CAPEX €4.22M/yr: [DATA NEEDED: scope; discount rate and asset life]
chart:   waterfall; x = cost build-up; y = €M; highlight = Total (€40.55M); labels = each step
chart_data: type=waterfall; unit=€M; Equipment=10.62 (start); Installation, electrical and instrumentation=+7.97; Buildings, site and services=+7.44; Land, engineering, construction and fees=+10.83; Contingency (10%)=+3.69; Total=40.55 (end)
callout: Equipment is 28.8% of TIC; 26.2% of total capital
numbers: 10,622,500 | € | equipment costs | price base not stated
         36,860,075 | € | total investment cost (TIC) | price base not stated
         40.55M | € | total capital, computed | price base not stated (header prints 40.6 M)
         3.47 | × | TIC / equipment (exact) | —
         4,224,087 | € | annualised CAPEX (printed) | basis UNVERIFIABLE
source:  Zenodo 18233847, source p.15 (Peters, 2003; Lang, 1948; Cimpan et al., 2016a; industrial reference).
notes:   Equipment is under a third of the investment. The rest is installation, buildings, engineering and contingency. We need the total checked against the source header before this goes to the board.

### Slide 3
title:   Labour (€2.8M/yr) and maintenance (€2.4M/yr) are the largest quantified running costs
so_what: Labour and maintenance need the most scrutiny; energy, fuel and disposal are still unquantified.
layout:  table
body:    | Item | Basis | €/yr |
         |---|---|---|
         | Labour | €56,250 × 50 staff | 2,812,500 |
         | Maintenance | 6.5% of TIC | 2,395,905 |
         | Insurance | 2% of TIC | 737,202 |
         | Electricity | €0.162/kW × kWh | [DATA NEEDED] |
         | Fuel | €1,600/m³ × m³ | [DATA NEEDED] |
         | Disposal | €140/t × t | [DATA NEEDED] |
chart:   none
chart_data: none [DATA NEEDED: energy, fuel and disposal quantities]
callout: €5.95M/yr from three items; three still missing
numbers: 56,250 | € per person/yr | labour rate | annual
         50 | staff | headcount | not stated
         2,812,500 | €/yr | labour | annual
         2,395,905 | €/yr | repair and maintenance (6.5% × TIC) | annual (A3)
         737,202 | €/yr | insurance (2% × TIC) | annual (A3)
         5,945,607 | €/yr | subtotal, three quantified items | annual
source:  Zenodo 18233847, source p.16. Electricity unit as printed ("€/kW"); see A4.
notes:   Labour is the largest quantified cost. Electricity, fuel and disposal need site data before the running cost is credible. Cost is country and case specific.

### Slide 4
title:   PLA sorting breaks even at 2.4% of MRF input and nets €83/t at 3%
so_what: Below about 2.4% PLA, the net value is negative; above it, positive. The break-even is the decision threshold.
layout:  chart+callout
body:    - Break-even: 2.4% PLA at MRF input (printed, p.17).
         - Net value: −€906/t at 0.12% PLA; +€83/t at 3%; +€198/t at 20%.
         - Dip: 10% (€142/t) reads below 5% (€149/t) as printed. [Confirm.]
         - [DATA NEEDED: revenue and total cost per tonne; basis of "/t"]
chart:   line; x = PLA share of MRF input (evenly spaced categories); y = net value €/t; highlight = zero crossing between 1% and 3% (break-even 2.4%); labels = each point; zero line; no legend
chart_data: type=line; unit=€/t; x=0.12%,0.41%,1%,3%,5%,10%,15%,20%; Net PLA sorting value=-906,-486,-170,83,149,142,180,198
callout: Break-even: 2.4% PLA at MRF input
numbers: 2.4% | % PLA at MRF input | break-even | period not stated
         −906 | €/t | net value at 0.12% | basis A2
         +83 | €/t | net value at 3% | basis A2
         +198 | €/t | net value at 20% | basis A2
source:  Zenodo 18233847, source p.17. Point labels read from the printed chart labels.
notes:   Below the break-even, each tonne loses money; above it, each tonne gains. The main question for each site is its measured PLA share.

### Slide 5
title:   Sorted PLA price and disposal cost rate high impact; labour cost rates low
so_what: The result is most exposed to sorted PLA price and disposal cost, so those two inputs need a range before any commitment.
layout:  table
body:    | Parameter (±25%) | Printed impact |
         |---|---|
         | Sorted PLA market value | High |
         | Disposal cost, sorting residue | High |
         | Labour cost | Low (<1%) |
         - [DATA NEEDED: unit of "<1%"; break-even at ±25% per parameter]
chart:   none
chart_data: none [DATA NEEDED: break-even or profit values at −25% and +25% for each parameter, to draw a tornado chart]
callout: Price and disposal cost: high impact. Labour: low impact.
numbers: 25% | % change | sensitivity step | period not stated
         2.4% | % PLA at MRF input | base break-even (printed on all three panels) | period not stated
source:  Zenodo 18233847, source p.18. Panel labels read at low resolution; re-check before use.
notes:   Two inputs drive most of the uncertainty: the sorted PLA price and the disposal cost. Labour matters much less.

### Slide 6
title:   Proceed with PLA sorting only where input exceeds the 2.4% break-even
so_what: Approval should depend on measured PLA share at each plant, with the sorted PLA price and disposal cost as the main risks.
layout:  table
body:    | Ask | Answer |
         |---|---|
         | What | Sort PLA only where measured input exceeds 2.4% (A1) |
         | How much | €40.55M per 75,000 t/yr line [DATA NEEDED: confirm scope] |
         | Return | +€83/t at 3% [DATA NEEDED: NPV or payback] |
         | When / who | [DATA NEEDED] |
         | Main risk | Sorted PLA price, disposal fees [DATA NEEDED: ranges] |
         - Unsupported here: PET-impact and sorting-efficiency claims [DATA NEEDED]
chart:   none
chart_data: none
callout: Break-even: 2.4% PLA at MRF input
numbers: 2.4% | % PLA at MRF input | threshold for approval (proposed) | period not stated
         +83 | €/t | net value at 3% PLA | basis A2
         €40.55M | € | capital per line (computed) | price base not stated
source:  Zenodo 18233847, source pp.17–18, 21. Proposed decision is the builder's reading of p.21; the source states no decision.
notes:   We ask the board to approve sorting only where measured PLA input clears 2.4%. The return, timing and owner are still open. Those three answers are needed before the vote.

---

## Presenter note

- Opening line: "PLA sorting only pays above a break-even of 2.4% of the plant's input, so the decision is whether each site clears that level."
- Three key points: (1) break-even 2.4% PLA; (2) €40.55M capital for 75,000 t/yr, with labour the largest quantified running cost; (3) sorted PLA price and disposal cost have the highest impact.
- Ask: approve sorting only where measured PLA input is above 2.4% (proposed; A1). Amount, return, timing and owner are [DATA NEEDED].
- Likely board questions:
  1. What is the return, and when does the capital pay back? [DATA NEEDED: slide 6]
  2. What if the sorted PLA price falls by 25%? Answer qualitatively only until break-even shifts are supplied. [DATA NEEDED: slide 5]
  3. The source header says €40.6M, but the lines give €40.55M. Which is right? [Confirm; slide 2]

---

## Working notes

### Gate summary
- Gate A (story): PASS after rewrite. The five original titles were topics ("Economic assessment-CAPEX", "PLA sorting cost + Revenue", "Sensitivity analysis", "Take-Home Message"); all are now action titles. Exec summary and decision slide added. Horizontal read passes.
- Gate B (words + evidence): OPEN. Blocking items the builder cannot resolve: (a) total capital €40.55M vs printed €40.6M, pending user confirmation; (b) basis of the net-value series ("/t") not printed on p.17; (c) the 10%/5% dip is printed as is, pending source check; (d) sensitivity "Low (<1%)" has no unit, so no shift value is claimed. All numbers have a source or a calculation (see ledger).
- Gate C (polish): PASS on specs. No user template was supplied, so default format applies; the source PROSPER branding is not carried over.
- Fix rounds: builder used 1 round on titles and totals; no Gate B item was cleared by a second round because the open items need user data.

### Change log from the input deck
- Titles changed from topics to action titles on all five original slides.
- Added: exec summary (slide 1), decision slide (slide 6).
- Electricity unit printed as in the source ("€/kW") with a flag; the table basis is kWh (A4).
- "Labor" → "Labour"; "Annualiazed" → "Annualised"; "50 employee" → "50 staff".
- Waterfall added for the capital build-up (sums checked).
- Sensitivity panels reduced to a table with printed impact labels, because no shift values are printed.

### Assumptions
- A1. The board decides whether to approve PLA sorting at plants. The proposed rule (above 2.4%) is the builder's reading of the source take-home, stated as a conditional recommendation. Confirm.
- A2. Sign convention: positive values are net gains (source revenue bars sit above zero and cost bars below). The "/t" basis is not stated on p.17. The p.18 y-axis labels read "output PLA" at low resolution; if that is right, values are per tonne of sorted PLA output, not per tonne of MRF input. Every "/t" phrase is written as "€/t" pending confirmation. The series name "Net PLA sorting cost" is kept as printed in the chart data; a rename to "net value" is an assumption.
- A3. Labour is annual (printed per year). Maintenance and insurance are annual (as % of TIC); the basis is assumed.
- A4. Electricity unit printed as "€/kW" in source; table basis is kWh; not corrected silently. [Confirm.]
- A5. The 75,000 t/yr line with 24 NIR sorters (source header) is the unit of the capital figure. Whether it is the whole plant or the PLA-sorting increment is unknown.
- A6. Totals and subtotals are sums of printed line items, not new data.
- A7. Audience: board pre-read or live presentation (not stated); deck works for both.
- A8. Price base year not stated; no year is written.

### Open issues (for the user)
1. Total capital: €40.55M computed vs €40.6M printed (double rounding of 40.546). Decide which total and precision to use deck-wide.
2. Scope of capital: whole plant or PLA-sorting increment; number of lines.
3. Basis of the net-value series (per tonne of MRF input or sorted PLA output).
4. Dip 10% (€142/t) below 5% (€149/t) as printed.
5. Sensitivity: unit of "Low (<1%)" and break-even shifts for each parameter.
6. Return, timing and owner for the ask.
7. Evidence for the PET-recycling and sorting-efficiency claims; current PLA share (not in excerpt).

### [DATA NEEDED] list
1. Confirmed total capital and its scope (slide 2, 6).
2. Annualised CAPEX €4.22M/yr: discount rate and asset life (slide 2).
3. Electricity consumption, kWh/yr (slide 3).
4. Fuel volume, m³/yr (slide 3).
5. Residue amount, t/yr (slide 3).
6. Revenue and total cost per tonne by PLA share (slide 4).
7. Basis of "/t" on p.17 (slide 4).
8. PLA share at each candidate MRF (slide 1).
9. Sensitivity: unit of "<1%"; break-even at ±25% for each parameter; other cost items (slide 5).
10. Price and fee ranges for sorted PLA and disposal (slide 5, 6).
11. Total return, NPV or payback; number of lines; financing (slide 6).
12. Decision date, start-up date, approver and delivery owner (slide 6).
13. Market-share figure and PET impact analysis (slide 6).
14. Sorter efficiency assumption and its effect on break-even (slide 6).

### UNVERIFIED list
- Break-even 2.4% is printed. Linear interpolation between 1% (−170) and 3% (+83) on the chart points gives about 2.34%, so the printed value depends on the underlying curve. Kept as printed.
- Annualised CAPEX €4,224,087: basis UNVERIFIABLE (needs rate and life). Not backed out.
- Cost factors (Peters, 2003; Lang, 1948; Cimpan et al., 2016a): cited as printed, not checked against outside sources.
- Panel labels on p.18 are low resolution; re-check before use.
- Claims on PET recycling and sorting efficiency: not supported in the excerpt.

### Number ledger
| Value | Unit | Metric | Period | Source or calculation | Check |
|---|---|---|---|---|---|
| 10,622,500 | € | Equipment costs | not stated | Printed p.15 | Matches line items |
| 36,860,075 | € | TIC | not stated | Printed p.15 | Equipment + lines = 36,860,076 (€1 rounding) |
| 3.47 | × | TIC / equipment | — | 36,860,075 / 10,622,500 = 3.4700 | Exact |
| 28.8% | % | Equipment share of TIC | — | 10,622,500 / 36,860,075 = 28.82% | Calc |
| 3,686,008 | € | Contingency 10% | — | 36,860,075 × 10% = 3,686,007.5, printed 3,686,008 | Matches |
| 40,546,083 | € | Total capital | not stated | 36,860,075 + 3,686,008 = 40,546,083 → €40.55M | Header prints 40.6 M (open issue 1) |
| 26.2% | % | Equipment share of total | — | 10,622,500 / 40,546,083 = 26.2% | Calc |
| 26,237,576 | € | Non-equipment lines (sum) | — | 11 printed lines | Equals TIC − equipment (€1 rounding) |
| 7.97 / 7.44 / 10.83 | €M | Waterfall groups | — | 7,966,875 / 7,435,751 / 10,834,950 | 10.62+7.97+7.44+10.83+3.69 = 40.55 |
| 2,812,500 | €/yr | Labour | annual | 56,250 × 50 | Matches |
| 2,395,905 | €/yr | Maintenance | annual (A3) | 6.5% × 36,860,075 = 2,395,904.9 | Matches |
| 737,202 | €/yr | Insurance | annual (A3) | 2% × 36,860,075 = 737,201.5 | Matches |
| 5,945,607 | €/yr | Three quantified items | annual | 2,812,500 + 2,395,905 + 737,202 | Subtotal, not OPEX |
| 4,224,087 | € | Annualised CAPEX | not stated | Printed p.15 | UNVERIFIABLE |
| 2.4% | % PLA | Break-even | not stated | Printed p.17 | Interpolation ≈2.34% (UNVERIFIED) |
| −906 / −486 / −170 / 83 / 149 / 142 / 180 / 198 | €/t | Net value at 0.12–20% PLA | not stated | Printed labels p.17 | 10% < 5% dip (open issue 4) |

### Lessons
1. Rewrite every source heading as an action title before building; all five input titles were topics.
2. Recompute printed totals from the line items before the title, and flag any header that disagrees.
3. Carry a unit and basis on every value ("€/kW" vs "€/kWh"; "Low (<1%)" with no unit).
4. Every deck needs an exec summary and a decision slide with the six ask elements, with [DATA NEEDED] where the source is silent.
5. Replace image-only data with chart_data or a table, so every number can be checked.

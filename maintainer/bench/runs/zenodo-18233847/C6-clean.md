I followed QUARTERMASTER.md, read the five source slides and their images, and checked the arithmetic. I assumed a 5-slide main deck plus 2 appendix slides, since you didn't give a length. Three problems would have misled the board, and I fixed them in the specs below: the header total, the break-even marker position, and an undefined sensitivity metric. Several items the board will ask about aren't in the source and are marked `[DATA NEEDED]`.

## Main deck

### Slide 1
```
title:        PLA sorting pays off only above 2.4% of MRF input; below it, sorting loses money
so_what:      Commit to PLA sorting only where input PLA is above 2.4%; the source shows a net loss below that.
relationship: Gap to a target (break-even)
pattern:      big-number
focal:        2.4% break-even share
visual:
  - number: 2.4% | PLA share of MRF input at break-even | focal
  - compare: −€906/t at 0.12% PLA; +€83/t at 3% PLA
  - line: Plant investment €36.9M before contingency; €4.2M a year annualized (Appendix A1)
side:         none
chart_data:   none
numbers:      2.4 | % PLA at MRF input | break-even (printed in source, slide 3)
              −906 | €/t | net value at 0.12% (chart label)
              +83 | €/t | net value at 3% (chart label)
              36.9 | €M | total investment cost (TIC) = 36,860,075 (slide 1)
              4.2 | €M/yr | annualized CAPEX = 4,224,087 (slide 1; basis DATA NEEDED)
source:       Zenodo 18233847 (2026-01-13), slides 1 and 3 (PROSPER)
notes:        The sign convention needs confirming before the board sees it. The legend says "Net PLA sorting cost" but the axis reads "Cost benefit analysis". Ask: [DATA NEEDED: decision owner, investment requested, return, timing, main risk].
```

### Slide 2
```
title:        Sorting breaks even at 2.4% PLA input and nets €83/t at 3%
so_what:      Net value crosses zero between 1% and 3% input PLA, so the threshold is the decision point.
relationship: Gap to a target (zero line)
pattern:      chart
focal:        3% point, where the curve crosses zero
visual:
  - line: Net value (€/t) across input PLA shares | highlight at 3% (focal)
  - marker: Break-even 2.4% between 1% and 3%
side:
  - break-even: 2.4% | Printed in source; the curve crosses zero between 1% and 3%
  - spread: −€906/t to +€198/t | Range across tested input shares
chart_data:   type=line; unit=€/t; x=0.12%,0.41%,1%,3%,5%,10%,15%,20%; Net=-906,-486,-170,83,149,142,180,198; line=Break-even:0; highlight=3%
numbers:      −906, −486, −170, 83, 149, 142, 180, 198 | €/t | net value at each input share (chart labels)
              2.4 | % PLA | break-even (printed)
              198 | €/t | value at 20% (chart label)
source:       Zenodo 18233847, slide 3 (original p.17)
notes:        Linear interpolation between the printed 1% (−170) and 3% (+83) points gives 2.3%, not 2.4%. The printed 2.4% is the source's figure and I cannot reproduce it from the printed points, so the method needs confirming (likely in the SI). The x-axis uses equal spacing for unequal intervals, which flatters the curve's shape.
```

### Slide 3
```
title:        Plant investment totals €36.9M, or €4.2M a year annualized
so_what:      The capital commitment is large, and the annual capital charge is €4.2M before running costs.
relationship: One number that matters
pattern:      big-number
focal:        €36.9M
visual:
  - number: €36.9M | total investment cost, before contingency
  - compare: €4.2M a year | annualized CAPEX (basis DATA NEEDED)
  - line: Contingency (10%) adds €3.7M, giving €40.5M in total
side:         none
chart_data:   none
numbers:      36,860,075 | € | TIC (source sum; equipment €10,622,500 + factors €26,237,576 = €36,860,076, €1 rounding)
              3,686,008 | € | contingency = 10% × TIC (check: 3,686,007.5)
              40,546,083 | € | TIC + contingency = €40.5M (source header says "40.6 M"; this is a correction)
              4,224,087 | € | annualized CAPEX (source; interest rate and lifetime not in extract)
source:       Zenodo 18233847, slide 1 (original p.15), Cimpan et al. 2016a; Peters 2003 (UNVERIFIED, not checked)
notes:        [DATA NEEDED: discount rate and asset lifetime behind the €4.2M annualization]. Confirm whether €40.5M is the investment being requested. Excludes the running costs on slide 2 (appendix A2).
```

### Slide 4
```
title:        Sorted PLA price and disposal cost move break-even most; labour barely does
so_what:      Track the PLA market price and disposal/gate fees; labour is a smaller risk.
relationship: Ranking
pattern:      text-rows
focal:        Sorted PLA price row
visual:
  - row: Sorted PLA price (+25%) | High; break-even figure [DATA NEEDED]
  - row: Disposal cost (+25%) | High; break-even figure [DATA NEEDED]
  - row: Labour cost (±25%) | Low: "<1%" (metric undefined)
side:         none
chart_data:   none [DATA NEEDED: break-even at each ±25% case, with unit and metric for "<1%"]
numbers:      25 | % | change applied to each parameter (source)
              <1 | % | labour sensitivity; metric not defined in source
              2.4 | % PLA | base-case break-even printed on all three panels
source:       Zenodo 18233847, slide 4 (original p.18)
notes:        The three panels each label the break-even as 2.4%, which conflicts with a "high" ranking unless 2.4% is the base case. Only +25% is shown for price and disposal, not −25%. Get the per-case break-evens before presenting.
```

### Slide 5
```
title:        Fund PLA sorting only at MRFs where input PLA exceeds 2.4%
so_what:      Approve sorting only where the 2.4% threshold is met, and watch price and disposal fees.
relationship: Choices against criteria
pattern:      text-rows
focal:        Main risk row
visual:
  - row: What | Sort PLA only at MRFs where input PLA exceeds 2.4%
  - row: How much | €40.5M incl. contingency, if this is the plant in scope [DATA NEEDED: confirm]
  - row: Return | Net value positive above 2.4%; [DATA NEEDED: return metric, e.g. payback or IRR]
  - row: When | [DATA NEEDED: timing]
  - row: Who | [DATA NEEDED: decision owner]
  - row: Main risk | Sorted PLA price and disposal/gate fees; both move break-even most
side:         none
chart_data:   none
numbers:      2.4 | % PLA | threshold
              40.5 | €M | TIC + contingency (see slide 3)
source:       Zenodo 18233847, slides 3–5; the ask is drafted from the source conclusions (see notes)
notes:        The ask is my draft from the source's conclusions, not stated in the source. Dropped from the main deck: "PLA is unlikely to disturb PET recycling" and "improved sorting efficiency lowers the required PLA". The provided slides contain no evidence for either. [DATA NEEDED: evidence for both, or leave them out].
```

## Appendix

### A1
```
title:        Installation and overhead factors lift €10.6M equipment to €36.9M investment
label:        Plant investment build-up (€)
relationship: Exact values must stay
pattern:      table
focal:        Equipment installation row (45%, largest factor)
visual:
  - header: Item | Factor | € | Source
  - row: Equipment costs (sum) | — | 10,622,500 | Source
  - row: Equipment installation | 45% | 4,780,125 | Peters 2003
  - row: Electrical engineering | 20% | 2,124,500 | Peters 2003
  - row: Instrumentation and control | 10% | 1,062,250 | Lang 1948
  - row: Site preparation | 5% | 531,125 | Peters 2003
  - row: Process buildings | 12.5% | 1,327,813 | Peters 2003
  - row: Auxiliary building | 12.5% | 1,327,813 | Peters 2003
  - row: Service facilities | 40% | 4,249,000 | Peters 2003
  - row: Land | 6% | 637,350 | Peters 2003
  - row: Engineering and supervision | 33% | 3,505,425 | Peters 2003
  - row: Construction expenses | 39% | 4,142,775 | Peters 2003
  - row: Contractor's fee | 17% | 1,805,825 | Peters 2003
  - row: Project management | 7% | 743,575 | Industrial reference
  - row: Total investment cost (TIC) | — | 36,860,075 | Cimpan et al. 2016a
  - row: Contingency | 10% | 3,686,008 | Peters 2003
  - row: Total incl. contingency | — | 40,546,083 (€40.5M) | Calculated
  - row: Annualized CAPEX | — | 4,224,087 | Cimpan et al. 2016a
numbers:      Factors sum to 247% of equipment cost. Check: 10,622,500 × 2.47 = 26,237,575; TIC = 10,622,500 + 26,237,576 = 36,860,076 (€1 rounding).
source:       Zenodo 18233847, slide 1 (original p.15)
notes:        Header corrected from "40.6 M" to €40.5M (TIC + contingency = 40,546,083). [DATA NEEDED: interest rate and lifetime for annualization]. Annualized CAPEX is 10.4% of TIC + contingency (4,224,087 ÷ 40,546,083), which I cannot check without those inputs. Fix the "Annualiazed" typo. Peters, Lang and Cimpan are not checked (UNVERIFIED).
```

### A2
```
title:        Labour (€2.8M) and maintenance (€2.4M) are the largest quantified running costs a year
label:        Annual running costs (€/yr)
relationship: Exact values must stay
pattern:      table
focal:        Labour row
visual:
  - header: Item | Basis | € / yr | Source
  - row: Labour | 50 staff × €56,250 | 2,812,500 | Industrial reference & expert judgement
  - row: Repair & maintenance | 6.5% × TIC | 2,395,905 | Industrial reference & expert judgement
  - row: Insurance | 2% × TIC | 737,202 | Industrial reference & expert judgement
  - row: Electricity | €/kWh × kWh [DATA NEEDED] | [DATA NEEDED] | Industrial reference; SI Table S14
  - row: Fuel | €1,600/m³ × load [DATA NEEDED] | [DATA NEEDED] | Cimpan et al. 2016a
  - row: Disposal | €140/t × residue [DATA NEEDED] | [DATA NEEDED] | Cimpan et al. 2016a
  - row: Quantified subtotal (3 lines) | — | 5,945,607 | Calculated
side:         none
chart_data:   none
numbers:      2,812,500 = 50 × 56,250 (check ✓). 2,395,905 = 0.065 × 36,860,075 (check: 2,395,904.9 ✓). 737,202 = 0.02 × 36,860,075 (check: 737,201.5 ✓). Subtotal 5,945,607 (check ✓).
source:       Zenodo 18233847, slide 2 (original p.16)
notes:        Electricity unit is printed as "€/kW"; it should read €/kWh (fix). Cost is country and case specific. Sensitivity: ±25% on cost parameters in the CBA (see slide 4, which shows +25% only).
```

## Working notes

**Gate summary**
- Gate A (story): FAIL on blocking items. The take-home claims on PET recycling and sorting efficiency have no evidence in the provided slides. Fixed by moving them out of the main deck. Titles pass the horizontal read after rewrite.
- Gate B (words, evidence): FAIL on three blocking items, all fixed in round 1: header total (€40.6M vs €40.5M), break-even marker drawn at 3% instead of 2.4%, and "Low (<1%)" with an undefined metric. Open: the sign convention, and the 2.4% break-even not reproducible from printed points (2.3% by interpolation). These need the source authors.
- Gate C (polish): pass after fixes. Electricity unit corrected. Word budgets met on all slides.

**Assumptions**
- 5 main slides and 2 appendix slides; you didn't say how long.
- The ask on slide 5 is my draft from the source's conclusions. The source has no investment decision.
- Titles use "€M" and "€/t" throughout. Labour is UK spelling, matching the source's own mixed usage.

**`[DATA NEEDED]` list**
1. Sign convention of the net-value curve (legend vs axis).
2. Method behind the 2.4% break-even.
3. Break-even under each ±25% sensitivity case, and the metric behind "<1%".
4. Discount rate and asset lifetime for annualized CAPEX.
5. Electricity, fuel, and disposal quantities and prices (OPEX).
6. Decision owner, investment requested, return metric, timing.
7. Evidence for the PET-recycling and sorting-efficiency claims.

**UNVERIFIED:** Peters 2003, Lang 1948, Cimpan et al. 2016a, and the PROSPER attribution. I have not checked these references.

**Number ledger (key figures):** TIC 36,860,075 = 10,622,500 + 26,237,576 (check ✓). Contingency 3,686,008 = 10% × TIC (check ✓). TIC + contingency 40,546,083 → €40.5M (corrects "40.6 M"). Labour 2,812,500 = 50 × 56,250 (check ✓). R&M 2,395,905 = 6.5% × TIC (check ✓). Insurance 737,202 = 2% × TIC (check ✓). Annualized CAPEX 4,224,087 (basis DATA NEEDED).

**Presenter note**
- Opening line: "Below 2.4% PLA at the MRF, sorting loses money; above it, it pays."
- Three key points: the break-even threshold, the cost base, and the sensitivity to price and disposal fees.
- The ask: sort PLA only where input exceeds 2.4%. Likely board questions: what is the investment and return, what sign convention applies, and how much PLA a given MRF actually receives.

**Lessons for next deck**
1. Reconcile every headline total to its components before Gate A.
2. Place chart markers from the title's number before Gate B, not from the chart's category grid.
3. Never show a sensitivity level without its metric and unit.
4. Remove any take-home claim that has no slide behind it before Gate A.

Paste lessons 1–4 into your next deck's brief.
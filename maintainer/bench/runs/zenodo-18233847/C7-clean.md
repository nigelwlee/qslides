**Assumptions (no brief answers given):** audience is the board deciding whether to invest in PLA sorting at a material recovery facility (MRF). Pre-read, not presented live. 5 main slides plus 2 appendix slides. Accent colour = the 2.4% break-even, used on every slide.

## Deck

### Slide 1
```
title:        Proceed with PLA sorting only if PLA exceeds 2.4% of MRF input
so_what:      Do not commit capital unless our own PLA share clears the break-even.
relationship: One number that matters
pattern:      big-number
focal:        2.4%
visual:
  - number: 2.4% | PLA share of MRF input at break-even | focal
  - compare: Our PLA share at MRF input: [DATA NEEDED: site PLA share, % of input by mass, period]
label:        Break-even from the source's cost-benefit model (Slide 3)
numbers:      2.4% | % of MRF input | break-even PLA share | source
source:       Zenodo 18233847 (2026-01-13), input.md slide 3 (orig. p.17)
notes:        The 2.4% is the source's printed break-even. It holds only for the source's cost and price assumptions, which the source says are country- and case-specific. The recommendation is conditional on our PLA share.
```

### Slide 2
```
title:        Estimated €36.9M total investment for a 75,000 tpa sorting line, before contingency
so_what:      Capital is the largest up-front commitment; confirm the total before the board relies on it.
relationship: One number that matters
pattern:      big-number
focal:        €36.9M
visual:
  - number: €36.9M | total investment cost (TIC) | focal
  - compare: With 10% contingency: €40.5M [DATA NEEDED: source headline reads €40.6M; confirm which total is correct]
  - line: Annualised CAPEX: €4.2M/yr [DATA NEEDED: interest rate and asset lifetime]
  - line: Annual OPEX total: [DATA NEEDED: total OPEX; electricity, fuel and disposal inputs missing]
label:        Capacity 75,000 tonnes per year; 24 NIR sorters; € (estimate)
numbers:      €36.9M | € | total investment cost | calc: sum of equipment €10.62M × 3.47 (100% + 247% of factors) = €36.86M
              €40.5M | € | TIC + contingency | calc: €36.86M + €3.69M (10%) = €40.55M
              €4.2M/yr | € per year | annualised CAPEX | source (not recomputed)
source:       Zenodo 18233847, input.md slide 1 (orig. p.15); factors from Peters (2003), Cimpan et al. (2016a)
notes:        Cost factors are industry rules of thumb, not quotes. The 40.6M headline does not reconcile with the printed line items (40.5M).
```

### Slide 3
```
title:        Sorting becomes viable from 2.4% PLA; at 1% it costs €170/t net
so_what:      Viability depends on PLA volume; the sorting line only pays once PLA reaches the break-even share.
relationship: Change over a range (value per tonne vs PLA share)
pattern:      chart
focal:        1% bar (€170/t net cost)
visual:
  - bar: 0.12% | −906 | | | 
  - bar: 0.41% | −486
  - bar: 1% | −170 | focal
  - bar: 3% | +83
  - bar: 5% | +149
  - bar: 10% | +142
  - bar: 15% | +180
  - bar: 20% | +198
side:
  - point: Break-even at 2.4% | Printed in source; the chart crosses zero between 1% and 3%
  - point: Uneven x-axis | Source spacing is categorical; read the crossing as approximate
chart_data:   type=column; unit=€/t; highlight=1%; 0.12%=-906; 0.41%=-486; 1%=-170; 3%=83; 5%=149; 10%=142; 15%=180; 20%=198; line=Break-even:0
numbers:      2.4% | % of MRF input | break-even | source text
              −170 | €/t | net result at 1% PLA | source chart label
              −906 to +198 | €/t | net result range | source chart labels
source:       Zenodo 18233847, input.md slide 3 (orig. p.17); chart values as printed on the source chart
notes:        Sign convention: negative = net cost per tonne, positive = net benefit. The source does not state this explicitly; confirm it. Chart values are printed labels, not estimates.
```

### Slide 4
```
title:        Sorted PLA price and disposal cost move the result most; labour cost least
so_what:      Management should track sorted-PLA price and disposal fees more closely than labour.
relationship: Ranking
pattern:      text-rows
focal:        Sorted PLA price
visual:
  - row: Sorted PLA price (±25%) | High sensitivity: [DATA NEEDED: break-even shift in pp]
  - row: Disposal cost (±25%) | High sensitivity: [DATA NEEDED: break-even shift in pp]
  - row: Labour cost (±25%) | Low sensitivity ("<1%" in source; unit undefined) [DATA NEEDED: confirm unit and value]
chart_data:   none [DATA NEEDED: break-even shift per ±25% case]
numbers:      ±25% | % | parameter change tested | source
              <1% | undefined | labour sensitivity label | source (unit unconfirmed)
source:       Zenodo 18233847, input.md slide 4 (orig. p.18); sensitivity panels
notes:        The source's sensitivity charts show curves for each ±25% case. The source does not print the break-even for each case; the ranking rests on the "Low"/"High" labels alone.
```

### Slide 5
```
title:        Proceed to a site-specific study only if our PLA share at MRF input exceeds 2.4%
so_what:      The board approves a study now and the investment only after the site check passes.
relationship: Ask (decision)
pattern:      text-rows
focal:        What
visual:
  - row: What | Site-specific study of our PLA share, sorting cost and sorted-PLA market price
  - row: How much | [DATA NEEDED: study budget]
  - row: Return | [DATA NEEDED: site-specific net result per tonne, or payback period]
  - row: When | [DATA NEEDED: decision date and study timeline]
  - row: Who | [DATA NEEDED: owner]
  - row: Main risk | Sorted-PLA price and disposal fees (source sensitivity, slide 4)
numbers:      2.4% | % of MRF input | break-even share | source
source:       Zenodo 18233847, input.md slides 3–5 (orig. pp.17–21)
notes:        The study step is my proposed reading of the source conclusion; the board should confirm it. Payback, budget and owner are not in the source. Improved sorting efficiency and PET-impact claims are not shown in this deck (see working notes), so they are not used here.
```

### Appendix A1
```
title:        Equipment-based factors lift the €10.6M equipment base to €36.9M total investment
label:        Capital cost build-up for a 75,000 tpa line (24 NIR sorters)
relationship: Exact values must stay
pattern:      table
focal:        Total investment cost (TIC) row
header:       Item | Factor | € | Source
row:          Equipment costs (base) | 100% | 10,622,500 | Peters (2003)
row:          Equipment installation | 45% | 4,780,125 | Peters (2003)
row:          Electrical engineering | 20% | 2,124,500 | Peters (2003)
row:          Instrumentation and control | 10% | 1,062,250 | Lang (1948)
row:          Site preparation | 5% | 531,125 | Peters (2003)
row:          Process buildings | 12.5% | 1,327,813 | Peters (2003)
row:          Auxiliary building | 12.5% | 1,327,813 | Peters (2003)
row:          Service facilities | 40% | 4,249,000 | Peters (2003)
row:          Land, survey, design | 6% | 637,350 | Peters (2003)
row:          Engineering and supervision | 33% | 3,505,425 | Peters (2003)
row:          Construction expenses | 39% | 4,142,775 | Peters (2003)
row:          Contractor's fee | 17% | 1,805,825 | Peters (2003)
row:          Project management | 7% | 743,575 | Industrial reference
row:          Total investment cost (TIC) | 347% | 36,860,075 | Cimpan et al. (2016a) | focal
row:          Contingency | 10% | 3,686,008 | Peters (2003)
row:          Annualised CAPEX | [DATA NEEDED: rate, lifetime] | 4,224,087 | Cimpan et al. (2016a)
numbers:      347% | % of equipment | TIC factor | calc: 100% + 247% line items
              36,860,075 | € | TIC | calc: 10,622,500 × 3.47; line items sum to 36,860,076 (€1 rounding)
source:       Zenodo 18233847, input.md slide 1 (orig. p.15)
notes:        The 40.6M headline does not match TIC + contingency (€40.55M). Confirm before the board sees it.
```

### Appendix A2
```
title:        Labour (€2.8M/yr) and repairs (€2.4M/yr) are the largest priced OPEX lines
label:        Annual operating cost inputs
relationship: Exact values must stay
pattern:      table
focal:        Labour row
header:       Item | Basis | € per year | Source
row:          Labour | 50 employees × €56,250 | 2,812,500 | Industrial reference & expert judgement
row:          Repair and maintenance | 6.5% of TIC | 2,395,905 | Industrial reference & expert judgement
row:          Insurance | 2% of TIC | 737,202 | Industrial reference & expert judgement
row:          Electricity | €0.162/kWh × consumption | [DATA NEEDED: consumption kWh] | Industrial reference; SI Table S14
row:          Fuel | €1,600/m³ × material load | [DATA NEEDED: material load] | Cimpan et al. (2016a)
row:          Disposal | €140/t × residue tonnes | [DATA NEEDED: residue tonnes] | Cimpan et al. (2016a)
numbers:      2,812,500 | € / yr | labour | calc: 50 × 56,250
              2,395,905 | € / yr | repairs | calc: 6.5% × 36,860,075
              737,202 | € / yr | insurance | calc: 2% × 36,860,075
source:       Zenodo 18233847, input.md slide 2 (orig. p.16)
notes:        Source prints "€0.162/kW"; the formula and unit logic point to €/kWh. Confirm. Costs are country- and case-specific; the source sensitivity is ±25%.
```

## Presenter note
- **Opening line:** "PLA sorting breaks even at 2.4% of MRF input. Whether we should proceed depends on our own PLA share, which we do not yet have."
- **Three key points:** (1) Break-even at 2.4% PLA, with net cost below it. (2) Capital of an estimated €36.9M before contingency. (3) Sorted-PLA price and disposal fees drive the result most.
- **Ask:** Approve a site-specific study. Budget, return, timing and owner are still [DATA NEEDED].
- **Likely board questions:** What is our PLA share? Why does the headline say €40.6M when the items sum to €40.5M? What is the payback? What if sorted-PLA prices fall 25%? [Answers DATA NEEDED except the sensitivity ranking.]

## Working notes

**Gate summary**
- **Gate A (story): FAIL.** Editor item 6 (blocking): "Improved sorting efficiency lowers the required PLA" and "PLA is unlikely to disturb PET recycling" have no supporting data in the input. Removed from the main deck; listed below.
- **Gate B (words + evidence): FAIL.** Quant (blocking): headline €40.6M ≠ €40.55M (TIC + contingency). Chart (blocking): the source's break-even arrow sits at the 3% tick, not 2.4%; the deck uses data labels without the arrow. Fact (blocking): "€/kW" vs the €/kWh the formula needs. Content: source-style wording cut.
- **Gate C (polish): PASS after fixes.** Typo "Annualiazed" corrected. One sans family, consistent €M format, source line on every slide.
- Single fix round. Items that could not be resolved from the input are open.

**Assumptions**
- Board decides whether to invest in PLA sorting at an MRF; pre-read; 5 main + 2 appendix slides.
- Sign convention: negative = net cost per tonne (not stated in source).
- The 2.4% "break-even" is the source's printed value; I did not re-derive it.
- The proposed decision ("study first") is my reading; the board should confirm it.

**Open issues (blocking, resolved by removing or flagging)**
| Slide | Severity | Issue | Fix |
|---|---|---|---|
| Source p.15 | blocking | Headline €40.6M vs computed €40.55M | Flagged on slides 2 and A1; confirm total |
| Source p.17 | blocking | Break-even arrow at 3%, text says 2.4% | Removed arrow; chart shows values only |
| Source p.16 | blocking | Electricity "€/kW" | Corrected to €/kWh pending confirmation |
| Source p.21 | blocking | "Improved sorting efficiency…" unsupported | Removed from main deck; DATA NEEDED |
| Source p.21 | blocking | "PLA unlikely to disturb PET…" no evidence in input | Removed from main deck; DATA NEEDED |

**[DATA NEEDED] list**
1. Our site's PLA share at MRF input (slides 1, 5).
2. Confirmed TIC/headline total: €40.5M vs €40.6M (slide 2, A1).
3. Annualised CAPEX rate and asset lifetime (slide 2, A1).
4. Total annual OPEX; electricity consumption; fuel material load; residue tonnes (A2).
5. Electricity unit confirmation (€/kWh vs €/kW) (A2).
6. Break-even shift in pp for each ±25% sensitivity case; meaning of "Low (<1%)" (slide 4).
7. Study budget, return/payback, timing, owner (slide 5).
8. Evidence for PET-disturbance claim (current PLA market share) and for sorting-efficiency claim.

**UNVERIFIED**
- Cost-factor sources (Peters 2003; Lang 1948; Cimpan et al. 2016a; "industrial reference") were not checked; cited only as printed.
- Labour rate €56,250/yr and electricity €0.162/kWh are source inputs; not checked against market data.

**Number ledger**
| Number | Unit | Metric | Period | Where | Check |
|---|---|---|---|---|---|
| 2.4% | % of MRF input | Break-even PLA | — | S1, S3, S5 | Printed (source p.17) |
| €36.9M | € | TIC | — | S2, A1 | 10,622,500 × 3.47 = 36,860,075 ✓ |
| €40.5M | € | TIC + contingency | — | S2 | 36,860,075 + 3,686,008 = 40,546,083 ✓ (headline €40.6M ✗) |
| €4.2M/yr | € | Annualised CAPEX | — | S2, A1 | Printed; rate unknown → UNVERIFIABLE |
| 347% | % of equipment | TIC factor | — | A1 | 100% + 247% ✓ |
| €2.8M/yr | € | Labour | — | A2 | 50 × 56,250 = 2,812,500 ✓ |
| €2.4M/yr | € | Repairs | — | A2 | 6.5% × 36,860,075 = 2,395,905 ✓ |
| €0.74M/yr | € | Insurance | — | A2 | 2% × 36,860,075 = 737,202 ✓ |
| −170 | €/t | Net at 1% | — | S3 | Printed label |
| +83 | €/t | Net at 3% | — | S3 | Printed label |

**Lessons (for the next deck)**
1. Check every headline total against the sum of its printed line items before Gate A.
2. Confirm that every chart marker sits at the value its text states before Gate B.
3. Check each take-home claim against a slide or table in the deck; drop or flag any that have none.
4. Verify units against the formula that uses them (e.g., €/kW vs €/kWh).
5. Write the sign convention on any net-value chart in the notes.

Paste these lessons into the next deck run.
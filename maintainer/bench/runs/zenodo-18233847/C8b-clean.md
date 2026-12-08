I read QUARTERMASTER.md, the source text, and all five slide images. The source's own numbers check out arithmetically, but three claims and one unit basis need data you haven't given me, so those are marked. I assumed the audience is a board deciding whether to fund PLA sorting, and used 5 main slides plus 3 appendix slides because you didn't state a length.

Gate result: Gate A passed after moving two unsupported take-home claims out of the main deck. Gate B is **FAIL with one open blocking issue**: the €/t basis is not stated (see working notes). Gate C passed.

---

### Slide 1
```
title:        PLA sorting breaks even at 2.4% of MRF input, below which it costs money
so_what:      Sort PLA only above 2.4% of MRF input; below that, sorting is a net cost.
relationship: One number that matters
pattern:      big-number
focal:        2.4%
visual:
  - number: 2.4% | break-even share of PLA at MRF input
  - compare: −€170/t at 1% PLA
  - line: +€83/t at 3% PLA
label:        Break-even share of PLA in MRF input; net result in €/t (basis: [DATA NEEDED: per tonne of MRF input or of PLA])
numbers:      2.4 | % of MRF input | break-even | printed in source
              −170 | €/t | net PLA sorting result | 1% | printed on chart
              +83 | €/t | net PLA sorting result | 3% | printed on chart
source:       Zenodo 18233847, slide 3 (orig. p.17); Take-home, slide 5 (orig. p.21)
notes:        The decision framing is my assumption. The source's take-home says sorting "can be economically viable when it reaches 2.4%". [DATA NEEDED: decision requested, amount, return, timing, owner.]
```

### Slide 2
```
title:        Net sorting result turns positive at 2.4% PLA, from −€906/t at 0.12%
so_what:      Sorting pays only once PLA reaches the break-even; the lowest share loses the most per tonne.
relationship: Change across PLA share (ordered series)
pattern:      chart
focal:        3% bar (first positive value)
visual:
  - series: Net PLA sorting result by input PLA share | −906 to +198 €/t | 3% bar | focal
label:        Net PLA sorting result by share of PLA at MRF input, €/t (basis: [DATA NEEDED])
chart_data:   type=column; unit=€/t; highlight=3%; line=Break-even:0; 0.12%=-906; 0.41%=-486; 1%=-170; 3%=83; 5%=149; 10%=142; 15%=180; 20%=198
numbers:      −906, −486, −170, 83, 149, 142, 180, 198 | €/t | net PLA sorting result | each share | printed data labels
              2.4 | % | break-even | printed in source; linear interpolation of the printed 1% and 3% points gives ~2.3%, consistent
source:       Zenodo 18233847, slide 3 (orig. p.17), chart data labels
notes:        Categories are not to scale (0.12% to 20%). Revenue and total-cost bars have no printed values, so they are not shown. 10% (142) sits below 5% (149); this is the source value.
```

### Slide 3
```
title:        Labour cost matters at low PLA shares; PLA price and disposal cost at high shares
so_what:      Check labour cost first when PLA is scarce; check PLA price and disposal fees when it is plentiful.
relationship: Drivers (2 linked points)
pattern:      text-rows
focal:        Row 1 (labour, below 1%)
visual:
  - row: Below 1% PLA | Labour cost is the parameter to watch (±25% tested)
  - row: Higher PLA shares | Sorted PLA price and disposal cost are the parameters to watch (±25% tested)
label:        Cost parameters tested at ±25% in the cost-benefit analysis
numbers:      ±25 | % | cost change tested | slide 4
              2.4 | % of MRF input | base-case break-even | slide 4 marker
source:       Zenodo 18233847, slide 4 (orig. p.18) and its three ±25% panels
notes:        [DATA NEEDED: break-even range at ±25% for each parameter; definition of "High" (the source gives no threshold).] The panels show shifts but print no break-even values, so I did not chart them. "PLA price" means sorted PLA price.
```

### Slide 4
```
title:        Sorting 75,000 tpa needs €40.6M capital, €4.2M a year annualised
so_what:      Annual capital charge is €4.2M; priced running costs add €5.9M a year before electricity, fuel and disposal.
relationship: One number that matters
pattern:      big-number
focal:        €40.6M
visual:
  - number: €40.6M | total capital for 75,000 tpa
  - compare: €36.9M total investment + €3.7M contingency (10%)
  - line: €4.22M a year annualised CAPEX [method: DATA NEEDED]
label:        Capital cost for a 24-sorter NIR plant, €M
numbers:      40.6 | €M | total capital | calc: 36.86 + 3.69 = 40.55 ≈ 40.6 ✓
              36.86 | €M | total investment cost (TIC) | printed
              3.69 | €M | contingency, 10% of TIC | printed; calc 36.86 × 10% = 3.69 ✓
              4.22 | €M per year | annualised CAPEX | printed; [DATA NEEDED: annuity rate and lifetime]
source:       Zenodo 18233847, slide 1 (orig. p.15); Peters 2003; Cimpan et al. 2016a
notes:        [DATA NEEDED: price base year; equipment cost basis of €10.6M for 24 NIR sorters.] Running costs are in Appendix A2.
```

### Slide 5
```
title:        Approve PLA sorting only at MRFs with at least 2.4% PLA in input
so_what:      The board sets the condition now; the plant needs the gaps below closed before a funding vote.
relationship: Ask
pattern:      text-rows
focal:        Row 1 (condition)
visual:
  - row: What | Sort PLA at an MRF only when input is at least 2.4% PLA
  - row: How much | €40.6M capital for a 75,000 tpa, 24-sorter plant [DATA NEEDED: confirm this is the amount requested]
  - row: Return | [DATA NEEDED: return or NPV; the source gives net result per tonne only]
  - row: When | [DATA NEEDED: timing]
  - row: Who | [DATA NEEDED: accountable owner]
  - row: Main risk | Sorted PLA price, and disposal or gate fees (slide 3)
label:        The ask
numbers:      2.4 | % of MRF input | threshold | slide 1
              40.6 | €M | total capital | slide 4
source:       Zenodo 18233847, slides 1, 3, 4; take-home (orig. p.21)
notes:        The ask is not in the source; the condition comes from its take-home. [DATA NEEDED: return, timing, owner, requested amount.]
```

---

### Appendix A1
```
title:        Factor costs add €26.2M, 71% of total investment, on top of €10.6M equipment
relationship: Exact values must stay
pattern:      table
focal:        Total investment cost row (€36.9M)
visual:
  - header: Line | Factor | € | Source
  - row: Equipment installation | 45% | €4,780,125 | Peters 2003
  - row: Electrical engineering | 20% | €2,124,500 | Peters 2003
  - row: Instrumentation and control | 10% | €1,062,250 | Lang 1948
  - row: Site preparation | 5% | €531,125 | Peters 2003
  - row: Process buildings | 12.5% | €1,327,813 | Peters 2003
  - row: Auxiliary building | 12.5% | €1,327,813 | Peters 2003
  - row: Service facilities | 40% | €4,249,000 | Peters 2003
  - row: Land, survey, design | 6% | €637,350 | Peters 2003
  - row: Engineering and supervision | 33% | €3,505,425 | Peters 2003
  - row: Construction expenses | 39% | €4,142,775 | Peters 2003
  - row: Contractor's fee | 17% | €1,805,825 | Peters 2003
  - row: Project management | 7% | €743,575 | Industrial reference
  - row: Factor costs (sum) | 247% | €26,237,576 | calc: 26.24 ÷ 36.86 = 71%
  - row: Total investment cost (TIC) | equipment €10,622,500 + factors | €36,860,075 | Cimpan et al. 2016a
  - row: Contingency | 10% | €3,686,008 | Peters 2003
  - row: Annualised CAPEX | — | €4,224,087 | Cimpan et al. 2016a
numbers:      26.24 | €M | sum of 12 factor lines | calc: sum of printed lines
              71% | of TIC | 26.24 ÷ 36.86 | calc
              10.62 | €M | equipment cost (SUM, equipment costs) | printed; basis [DATA NEEDED]
source:       Zenodo 18233847, slide 1 (orig. p.15)
notes:        The printed TIC is €36,860,075; the line sum is €36,860,076 (rounding). The "247%" is the sum of the printed factors, which are percentages of equipment cost. The "Annualiazed" typo in the source is corrected to "Annualised".
```

### Appendix A2
```
title:        Priced OPEX is €5.9M a year; electricity, fuel and disposal are still unquantified
relationship: Exact values must stay
pattern:      table
focal:        Priced subtotal (€5.9M)
visual:
  - header: Line | Basis | € per year | Source
  - row: Labour | 50 employees × €56,250 | €2,812,500 | Industrial reference & expert judgement
  - row: Repair and maintenance | 6.5% of TIC | €2,395,905 | Industrial reference & expert judgement
  - row: Insurance | 2% of TIC | €737,202 | Industrial reference & expert judgement
  - row: Priced subtotal | calc: sum of the three rows | €5,945,607 | —
  - row: Electricity | €0.162/kWh (source prints €/kW) × consumption | [DATA NEEDED] | SI Table S14
  - row: Fuel | €1,600/m³ × volume | [DATA NEEDED] | Cimpan et al. 2016a
  - row: Disposal | €140/t × residue tonnes | [DATA NEEDED] | Cimpan et al. 2016a
label:        Operating cost, € per year (basis assumed annual; cost is country- and case-specific)
numbers:      5.95 | €M per year | priced subtotal | calc: 2.81 + 2.40 + 0.74 = 5.95 ✓
              2.40 | €M | repair | calc: 6.5% × 36.86 = 2.396 ✓
              0.74 | €M | insurance | calc: 2% × 36.86 = 0.737 ✓
source:       Zenodo 18233847, slide 2 (orig. p.16)
notes:        Sensitivity: ±25% change in cost parameters (per source). The "€/kW" unit is corrected to "€/kWh" to match the column header; confirm with the author.
```

### Appendix A3
```
title:        Two take-home claims need evidence before the board relies on them
relationship: Exact values must stay
pattern:      text-rows
focal:        Row 1
visual:
  - row: "PLA is unlikely to disturb PET recycling under the current market share" | No analysis or market-share figure in the source. [DATA NEEDED: PET impact analysis; current PLA share]
  - row: "Improved sorting efficiency lowers the required PLA for profitable sorting" | No efficiency sensitivity in the source. [DATA NEEDED: break-even at different sorting efficiencies]
  - row: Sensitivity range | [DATA NEEDED: break-even at ±25% for each parameter]
  - row: Result basis | [DATA NEEDED: €/t per tonne of MRF input or of PLA]
label:        Evidence gaps (removed from the main deck)
source:       Zenodo 18233847, slide 5 (orig. p.21)
notes:        Both take-home claims are removed from the main deck because the source does not support them; they are blocking under the Gate A and B rules.
```

---

### Presenter note
- **Opening line:** "PLA sorting breaks even at 2.4% of MRF input. Below that it costs money, so I am asking you to tie any investment to that threshold."
- **Three key points:** (1) break-even at 2.4%, with the −€906/t result at 0.12%; (2) €40.6M capital and €5.9M a year of priced running costs; (3) labour cost matters at low PLA shares, and PLA price and disposal fees at higher shares.
- **Ask:** approve PLA sorting only at MRFs with at least 2.4% PLA in input, once the return, timing, owner and amount are confirmed.
- **Likely board questions:** What is the return? Is €/t per tonne of input or of PLA? What is our current PLA share? Does PLA affect PET recycling? What do electricity, fuel and disposal cost? What is the price year?

### Working notes
**Gate summary**
- **Gate A (story, titles): PASS after fixes.** Blocking: two take-home claims unsupported by the source (moved to A3). Fix: "Take-Home Message" was a topic title, now replaced with an action title.
- **Gate B (words, evidence, quant, fact, chart): FAIL, one open blocking issue.** The €/t basis is not stated on the chart. The source's sensitivity panels say "output PLA", so the basis may differ between slides. Only the source can settle it. Fixes applied: electricity unit (€/kW → €/kWh, to confirm), "50 employee" → "50 employees".
- **Gate C (format, editor): PASS.** One accent (2.4%), action titles, source line on every slide.

**Assumptions**
- Audience: board. Decision: approve PLA sorting conditional on the 2.4% threshold. Unconfirmed.
- Length: 5 main slides plus 3 appendix; you didn't specify.
- Figures are from the Zenodo record (18233847). I did not check the external sources (Peters 2003, Lang 1948, Cimpan et al. 2016a) — **UNVERIFIED**.
- The source's "gate fees" is treated as the same concept as "disposal cost" — **UNVERIFIED mapping**.
- Annualised CAPEX is taken as printed; the method is not stated.

**Open issues**
1. €/t basis (blocking, unresolved).
2. Sensitivity break-even ranges at ±25% (not printed).
3. "High" threshold on slide 3 (source doesn't define it).
4. Equipment cost basis (€10.6M) and annuity method.
5. Return, timing, owner and requested amount for the ask.

**[DATA NEEDED] list:** return/NPV; timing; owner; requested amount; €/t basis; ±25% break-even ranges; "High" threshold; equipment cost basis; annuity rate and lifetime; price base year; electricity consumption and cost; fuel volume and cost; residue tonnage and disposal cost; PET impact analysis; current PLA market share; break-even at different sorting efficiencies.

**Number ledger (main deck)**

| Value | Unit | Metric | Period | Source | Check |
|---|---|---|---|---|---|
| 2.4 | % of MRF input | break-even | — | slide 3 | interpolated ~2.3%, consistent |
| −906 / −486 / −170 / 83 / 149 / 142 / 180 / 198 | €/t | net result by share | — | slide 3 chart | printed labels |
| 40.6 | €M | total capital | — | slide 1 callout | 36.86 + 3.69 = 40.55 ✓ |
| 36.86 | €M | TIC | — | slide 1 | line sum 36.86 ✓ |
| 4.22 | €M/yr | annualised CAPEX | — | slide 1 | method DATA NEEDED |
| 5.95 | €M/yr | priced OPEX | — | slide 2 | 2.81 + 2.40 + 0.74 ✓ |

### Lessons for the next deck (paste these in)
1. Check take-home claims against slide evidence before Gate A; unsupported claims are blocking.
2. Put the functional unit (per tonne of input or of product) on every €/t axis before Gate B.
3. State the method behind every derived or annualised figure before it reaches a title.
4. Don't chart a sensitivity band unless the source prints the break-even values.
5. Check cost labels ("priced", "fixed") against what each line actually contains.
# Board deck B: Cost-benefit analysis of PLA sorting (Zenodo 18233847)

## 1. Gate summary

| Gate | Verdict | Fix rounds | Notes |
|---|---|---|---|
| A: Storyline critic | FAIL after 2 fix rounds (open issues listed) | 2 | Items 3, 6 fixed. Item 8 open: return, timing and owner cannot be answered from the source. |
| B: Number checker | FAIL after 2 fix rounds (open issues listed) | 2 | Arithmetic errors fixed. Vague sources and the sensitivity/denominator basis need the deck owner. |
| C: Formatter | PASS after 1 fix round | 1 | Round 1 FAIL (mixed fonts, density, 3-panel chart). Round 2 PASS on the specs below. Formatting only; source naming stays in Gate B. |

### Gate A: storyline (round 1 FAIL, round 2 FAIL on item 8)

Round 1 FAIL, with numbered fixes:
1. Items 3 (MECE) and 6 (evidence): the original take-home bullets on PET recycling and on sorting efficiency have no support in the five slides provided. Source pages 19 and 20 were not included. Fix: drop both claims from the key points and carry them as [DATA NEEDED].
2. Item 8 (board questions): the original deck answers none of the three hardest questions. Fix: add an answer or an explicit gap to each question (see below).
3. Item 3 (MECE): the original take-home mixes cost, threshold and market claims. Fix: three key points, one logic type (the three parts of the case: cost, threshold, risk).

Round 2: items 1-7 pass. Item 8 still fails for the return, timing and owner, because the source has none of them. These stay open. Not a fabricated answer.

**Governing thought (19 words, a decision):** Sort PLA only where MRF input exceeds 2.4%, and gate the investment on sorted-PLA price and residue disposal cost.

**Ghost deck (horizontal read):**
1. Sort PLA only where MRF input exceeds 2.4%; sorted-PLA price and disposal cost drive risk.
2. Total investment is €36.9M, or €40.5M with 10% contingency.
3. Labour, maintenance and insurance make €5.9M of annual OPEX before energy, fuel and disposal.
4. Sorting loses €170/t at 1% PLA input and gains €83/t at 3%; break-even is 2.4%.
5. Sorted-PLA price and disposal cost are high-sensitivity inputs; labour cost is low.
6. Adopt a 2.4% PLA-input rule and confirm sorted-PLA price and disposal cost first.

The titles tell the story top to bottom.

**Three hardest board questions:**
- Q1: What is the return (NPV, IRR, payback)? Not in the source. Open: [DATA NEEDED: return metrics]. Addressed on slides 1 and 6.
- Q2: Is the €40.5M for the whole 75,000 tpa plant or only the PLA line? Not stated. Open: [DATA NEEDED: capex scope]. Addressed on slide 2.
- Q3: How much PLA do our MRFs receive, and is 2.4% reproducible? The 2.4% is sourced but not reproducible from the plotted points. MRF PLA share is not in the source. Open: [DATA NEEDED: MRF PLA input] and [DATA NEEDED: break-even model]. Addressed on slide 4.

### Gate B: number ledger (round 1 FAIL, round 2 FAIL on sourcing)

Every number, with its check:

| # | Slide (orig) | Number | Check | Result |
|---|---|---|---|---|
| N1 | Title (orig 1) | "40.6 M" | 36,860,075 + 3,686,008 = 40,546,083 → €40.5M | FAIL round 1, fixed to €40.5M |
| N2 | Equipment | €10,622,500 | Source; sorters: 24 NIR (per title) | Pass |
| N3 | Factor lines (12) | 45+20+10+5+12.5+12.5+40+6+33+39+17+7 = 247% | 10,622,500 × 2.47 = 26,237,575 | Pass (line items sum to 26,237,576 from rounding of 1,327,812.5) |
| N4 | TIC | €36,860,075 | 10,622,500 × 3.47 = 36,860,075 | Pass |
| N5 | Contingency 10% | €3,686,008 | 36,860,075 × 0.10 = 3,686,007.5 → 3,686,008 | Pass |
| N6 | Annualized CAPEX | €4,224,087 | Annuity factor needs rate and life. Not given. | UNVERIFIABLE. Not back-solved. |
| N7 | Labour | €2,812,500 | 56,250 × 50 = 2,812,500 | Pass |
| N8 | Repair | €2,395,905 | 6.5% × 36,860,075 = 2,395,904.9 → 2,395,905 | Pass |
| N9 | Insurance | €737,202 | 2% × 36,860,075 = 737,201.5 → 737,202 | Pass |
| N10 | OPEX partial | €5,945,607 | 2,812,500 + 2,395,905 + 737,202 = 5,945,607 | Pass. Labelled partial, 3 of 6 lines. Not "total OPEX". |
| N11 | Electricity | "0.162 €/kW" | Unit error: an energy price is €/kWh | FAIL round 1, fixed to €0.162/kWh (assumed). Value [DATA NEEDED: kWh]. |
| N12 | Fuel, disposal | formulas only | No values for material load or residue tonnes | [DATA NEEDED] |
| N13 | Net values (orig 3 chart) | −906, −486, −170, 83, 149, 142, 180, 198 €/t at 0.12, 0.41, 1, 3, 5, 10, 15, 20% | Read from source chart labels. Checked against the same labels on the three sensitivity panels (orig 4): match on the base curve. | Pass (thumbnail resolution; re-verify at full size) |
| N14 | Net curve | 149 → 142 between 5% and 10% | Decrease, so no "rises steadily" in any title | Pass. Flagged in body. |
| N15 | Break-even | 2.4% | Linear interpolation between 1% (−170) and 3% (+83) gives 1 + 2 × 170/253 = 2.34%. The x-axis is categorical, so this is approximate. The source states 2.4% on three slides. | UNVERIFIABLE as a calculation. Sourced to orig pp. 17, 18, 21. Kept in titles with source. |
| N16 | Sensitivity | ±25% | Source | Pass. No break-even shift per input given: [DATA NEEDED]. |
| N17 | Rounding | €36.9M vs 10.6 + 26.2 | 10.6 + 26.2 = 36.8, not 36.9 | FAIL round 1 on the €M rounding. Fixed: tables show full euros; titles use €M one decimal from full-euro values. |
| N18 | Share | "2.4% PLA at MRF input" | Matches slide 4 and take-home | Pass |

Round 1 FAIL summary: N1, N11, N17 fixed. Also: the 3% red arrow sits on the 3% tick, not at 2.4%; the source's typo "employee" is fixed to "employees".

Round 2 FAIL (owner-only, not fixable here):
- Vague sources: "Industrial reference & Expert judgement" (labour, repair, insurance, electricity, fuel and disposal rows) and "Industrial reference" (project management). Need named source and date.
- Net-value unit denominator: slide 3 says "€/t" with no basis; slide 4 y-axis says "€/t, output PLA" while the x-axis is "Input PLA". Need one basis.
- Net-value sign and definition: the source label "Net PLA sorting cost" is ambiguous, since positive values are gains.

### Gate C: formatter (round 1 FAIL, round 2 PASS)

Round 1 FAIL:
1. Mixed fonts in the source (serif body text on orig slides 4 and 5). Fix: one sans family.
2. Density: the 14-row CAPEX table and 9-row OPEX table breach limits. Fix: collapse to summary tables with full-euro line items in the ledger (above).
3. Sensitivity slide has three charts (limit: one chart). Fix: replace with a three-row table.
4. Accent colour used in the source for the title band and the bars. Fix: neutral greys and one accent for the so-what only.
5. Break-even chart: x-axis is categorical and uneven (0.12, 0.41, 1, 3, 5, 10, 15, 20%). Fix: flagged in chart spec; should be redrawn on a true scale.

Round 2 PASS: specs below meet font, colour, density and layout rules. Source-line and page-number positions are fixed on every slide. The PROSPER logo is removed (no template supplied; see assumptions).

## 2. Assumptions

1. Audience: the board, reading a pre-read. Decision: whether to adopt a PLA-sorting rule or investment. Not confirmed; no user available.
2. Scope: a 75,000 tpa MRF line with 24 NIR sorters (from source title). Whole plant or PLA line: unknown.
3. Currency €, annual values. Source says "per year" for labour; assumed annual for repair, insurance, electricity, fuel and disposal.
4. Electricity price read as €0.162/kWh (the source's "€/kW" is taken as a typo).
5. Net value = revenue − total cost, as the source's bars suggest. Negative = loss. Assumed.
6. The 2.4% break-even is the source's figure (orig pp. 17, 18, 21). Not recalculated beyond the interpolation check in N15.
7. Original pages 19 and 20 were not provided. Take-home claims on PET recycling and sorting efficiency are dropped.
8. No house template supplied. Gate C uses the default rules.
9. Sensitivity "Low (<1%)" is read as "low sensitivity"; what "<1%" measures is [DATA NEEDED].
10. Tables show full euros; titles and callouts use €M to one decimal.
11. The PROSPER logo is not carried forward.

## 3. Slide specs

Source for every slide unless stated: Zenodo record 18233847 (2026-01-13), "Cost-benefit analysis of bioplastic sorting".

### Slide 1 (new): executive summary
title:   Sort PLA only where MRF input exceeds 2.4%; sorted-PLA price and disposal cost drive risk
so_what: Approve the 2.4% rule as the decision basis, and confirm price and disposal cost before committing capital.
layout:  text
body:
- Cost: total investment €36.9M; €40.5M with 10% contingency. Scope [DATA NEEDED].
- Threshold: net value −€170/t at 1% PLA input, +€83/t at 3%. Break-even 2.4% (sourced; not reproducible from plotted points).
- Risk: sorted-PLA price and residue disposal cost are high-sensitivity; labour cost is low.
- Open: return, timing, owner and MRF PLA share [DATA NEEDED].
chart:   none
callout: Sort PLA only above 2.4% of MRF input.
numbers: €36.9M | € | total investment | at source | €40.5M | € | with contingency | computed | −€170/t | €/t | net value | 1% input | +€83/t | €/t | net value | 3% input | 2.4% | % PLA | break-even | source
source:  Zenodo 18233847 (2026-01-13), orig pp. 15–18, 21
notes:   We are asking for one rule: sort PLA only where input exceeds 2.4%. Price and disposal cost decide whether that rule holds, so we need both checked before capital is committed.
open:    Return, timing, owner, capex scope, MRF PLA share.

### Slide 2 (orig 1): capital cost
title:   Total investment is €36.9M, or €40.5M with 10% contingency
so_what: Capital cost is computed for the stated line; scope and annualised basis must be confirmed before approval.
layout:  table
body:
| Line | € | Basis |
|---|---|---|
| Equipment (24 NIR sorters) | 10,622,500 | Source |
| Installation and indirect factors (12 lines, 247%) | 26,237,575 | 10,622,500 × 2.47 |
| Total investment cost (TIC) | 36,860,075 | 10,622,500 × 3.47 |
| Contingency (10% of TIC) | 3,686,008 | 36,860,075 × 10% |
| Total with contingency | 40,546,083 | TIC + contingency |
| Annualised CAPEX | 4,224,087 | UNVERIFIABLE: rate and life not given |
chart:   none
callout: €40.5M total with contingency
numbers: 10,622,500 | € | equipment | source | 36,860,075 | € | TIC | computed | 3,686,008 | € | contingency | computed | 40,546,083 | € | total | computed | 4,224,087 | € | annualised CAPEX | source, unverified | 24 | sorters | scope | source | 75,000 | tpa | capacity | source
source:  Zenodo 18233847 (2026-01-13), orig p. 15 (Peters 2003; Lang 1948; Cimpan et al. 2016a)
notes:   The line items are in the full ledger; the table shows the totals. The €40.5M is the sum of the TIC and the 10% contingency.
open:    [DATA NEEDED: capex scope, whole plant or PLA line] [DATA NEEDED: rate and lifetime for annualised CAPEX] Sources "Peters 2003" and "Lang 1948" need page references.

### Slide 3 (orig 2): operating cost
title:   Labour, maintenance and insurance make €5.9M of annual OPEX before energy, fuel and disposal
so_what: The annual cost base is only partly known; energy, fuel and disposal must be valued before the break-even can be trusted.
layout:  table + callout
body:
| Cost line | € per year | Basis |
|---|---|---|
| Labour: 50 employees × €56,250 | 2,812,500 | Industrial reference & expert judgement |
| Repair and maintenance: 6.5% of TIC | 2,395,905 | Same |
| Insurance: 2% of TIC | 737,202 | Same |
| Electricity: €0.162/kWh × consumption | [DATA NEEDED: kWh] | SI Table S14 (not provided) |
| Fuel: €1,600/m³ × material load | [DATA NEEDED] | Cimpan et al. 2016a |
| Residue disposal: €140/t × tonnes | [DATA NEEDED] | Cimpan et al. 2016a |
chart:   none
callout: Partial sum €5,945,607 (3 of 6 lines). Not total OPEX.
numbers: 2,812,500 | € | labour | computed | 2,395,905 | € | repair | computed | 737,202 | € | insurance | computed | 5,945,607 | € | partial sum | computed | 56,250 | € | per employee | source | 50 | employees | source | 6.5% | % TIC | source | 2% | % TIC | source | 0.162 | €/kWh | source (unit corrected) | 140 | €/t | source | 1,600 | €/m³ | source
source:  Zenodo 18233847 (2026-01-13), orig p. 16. Vague entries flagged, not fixed.
notes:   These three lines are computed; the other three need data. Sensitivity of ±25% applies to all cost parameters.
open:    Electricity, fuel and disposal values [DATA NEEDED]; total OPEX [DATA NEEDED]; named source and date for "Industrial reference & expert judgement".

### Slide 4 (orig 3): break-even
title:   Sorting loses €170/t at 1% PLA input and gains €83/t at 3%; break-even is 2.4%
so_what: Sorting only pays above the break-even input; below it, the net loss grows quickly as PLA share falls.
layout:  chart+callout
body:
- Net value runs from −€906/t at 0.12% to +€198/t at 20% PLA input.
- The zero crossing lies between 1% (−€170/t) and 3% (+€83/t). Break-even 2.4%.
- Gains flatten: €149/t at 5%, €142/t at 10%, €180/t at 15%, €198/t at 20%. Not a steady rise.
chart:   line; x = input PLA (0.12, 0.41, 1, 3, 5, 10, 15, 20%, categorical, even spacing; redraw on true scale); y = net value (€/t); highlight the 3% point and the zero line in accent; label every point directly; no legend. Bars for revenue and total cost moved to backup.
callout: Break-even 2.4% PLA at MRF input
numbers: −906 | €/t | net value | 0.12% | −486 | €/t | 0.41% | −170 | €/t | 1% | 83 | €/t | 3% | 149 | €/t | 5% | 142 | €/t | 10% | 180 | €/t | 15% | 198 | €/t | 20% | 2.4% | % PLA | break-even | source; linear check gives 2.34% (approximate)
source:  Zenodo 18233847 (2026-01-13), orig p. 17
notes:   Net value is negative below about 2.4% and positive above it. The 3% point is the first positive value we have; the break-even itself sits between the labelled points.
open:    Unit denominator (€/t of input or output PLA); sign convention; break-even model output (UNVERIFIABLE as calculation); MRF PLA share [DATA NEEDED].

### Slide 5 (orig 4): sensitivity
title:   Sorted-PLA price and disposal cost are high-sensitivity inputs; labour cost is low
so_what: The result depends on market price and residue disposal cost more than on labour, so those two must be validated before approval.
layout:  table
body:
| Input (changed ±25%) | Sensitivity (source label) | Break-even shift |
|---|---|---|
| Sorted-PLA price (market value) | High | [DATA NEEDED] |
| Residue disposal cost | High | [DATA NEEDED] |
| Labour cost | Low (<1%) | [DATA NEEDED: define "<1%"] |
chart:   none (three source panels replaced by this table; not read from thumbnails)
callout: ±25% change per cost input; break-even shift not stated in source
numbers: ±25% | % | change in input | source | 2.4% | % PLA | break-even | source | <1% | % | label, undefined | source
source:  Zenodo 18233847 (2026-01-13), orig p. 18
notes:   Price and disposal cost are the two inputs to watch. Labour is low. We have the direction for each input, not the size.
open:    Break-even shift per input; definition of "<1%"; unit basis (€/t of output PLA per source panel label).

### Slide 6 (orig 5): decision
title:   Adopt a 2.4% PLA-input rule and confirm sorted-PLA price and disposal cost first
so_what: The rule stops sorting where it loses money; price and disposal cost are the checks needed before capital is committed.
layout:  2–4 boxes
body:
- What: sort PLA only where MRF input exceeds 2.4%.
- How much: €40.5M total investment for the stated line; scope [DATA NEEDED]. Annualised CAPEX €4.2M (unverified).
- Return: [DATA NEEDED: NPV, IRR or payback].
- When: [DATA NEEDED: timing].
- Who: [DATA NEEDED: owner and decision authority].
- Main risk: sorted-PLA price and residue disposal cost.
chart:   none
callout: Decision: adopt the 2.4% rule; confirm price and disposal cost before capital.
numbers: 2.4% | % PLA | break-even | source | 40.5 | €M | total with contingency | computed | 4.2 | €M | annualised CAPEX | unverified | 5.9 | €M | partial OPEX | computed
source:  Zenodo 18233847 (2026-01-13), orig pp. 15–18
notes:   Ask: adopt the rule now; fund only after the return, scope and price checks are in. The return is not in the source.
open:    Return, timing, owner, scope, price and disposal-cost validation.

## 4. Presenter note

**Opening line:** We are asking for one rule: sort PLA only where MRF input exceeds 2.4%. Price and disposal cost decide whether that holds, so we check both before capital.

**Three key points:**
1. Cost: €36.9M total investment, €40.5M with contingency; €5.9M of annual OPEX is valued so far, with energy, fuel and disposal still open.
2. Threshold: net value is −€170/t at 1% PLA input and +€83/t at 3%; break-even is 2.4%.
3. Risk: sorted-PLA price and residue disposal cost are the high-sensitivity inputs; labour is low.

**The ask:** adopt the 2.4% rule; confirm price and disposal cost before capital; return, timing and owner to follow.

**Likely board questions:**
1. What is the return? [DATA NEEDED]
2. Is €40.5M for the whole plant or only the PLA line? [DATA NEEDED]
3. How much PLA do our MRFs receive? [DATA NEEDED]
4. Is 2.4% reproducible? Partly: sourced, but the plotted points only bracket it.
5. How far can price and disposal cost move the break-even? [DATA NEEDED]

## 5. Open issues (after two fix rounds)

1. Return metrics, timing and owner (Gate A, item 8).
2. Capex scope: whole plant or PLA line. Annualised CAPEX basis: rate and lifetime (Gate B, N6).
3. OPEX values: electricity kWh (SI Table S14), fuel material load, residue tonnes; total OPEX.
4. Vague sources: "Industrial reference & expert judgement" and "Industrial reference" need named source and date. Peters 2003 and Lang 1948 need page references (Gate B).
5. Net-value basis and sign: €/t denominator (input or output PLA) and definition of net value (Gate B).
6. Break-even: 2.4% not reproducible from the eight labelled points; model output needed (Gate B, N15).
7. Sensitivity: break-even shift per ±25% input; definition of "<1%".
8. Net curve dips from €149/t to €142/t between 5% and 10%; explanation needed.
9. Take-home claims on PET recycling and sorting efficiency: evidence in orig pp. 19–20 (not provided).
10. MRF PLA input share: needed to apply the 2.4% rule.

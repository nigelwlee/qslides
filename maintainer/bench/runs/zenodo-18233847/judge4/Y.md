# Board deck: PLA sorting cost-benefit (Zenodo 18233847)

## The deck

### Slide 1
title:   PLA sorting breaks even at 2.4% of MRF input; hold the €40.5M line until then
so_what: Defer the €40.5M, 75,000 tpa line until PLA reaches 2.4% of MRF input, unless today's share already exceeds it.
layout:  2-4 boxes + callout
body:    - Below 2.4% PLA, sorting loses money: −€170/t at 1%.
         - Above 2.4%, it gains: +€83/t at 3%, +€198/t at 20%.
         - Investment €40.5M for 75,000 tpa, including 10% contingency.
         - Disposal cost and sorted PLA price move the result most; labour barely does.
         - Current PLA share of MRF input: [DATA NEEDED: current PLA % of MRF input].
chart:   none
chart_data: none
callout: Break-even: 2.4% PLA at MRF input
numbers: 2.4% | % PLA at MRF input | break-even | source p.17
         −€170/t | €/t | net result at 1% | source p.17
         +€83/t | €/t | net result at 3% | source p.17
         +€198/t | €/t | net result at 20% | source p.17
         €40.5M | € | total investment incl. contingency | calculated (see Slide 2 note)
         75,000 tpa | t per year | plant capacity | source p.15
source:  Zenodo 18233847 (2026-01-13), original pp.15, 17, 21
notes:   We make money on sorted PLA only above 2.4% of input. We do not yet know our share, so that is the first number we need. Until then, the €40.5M line waits.

### Slide 2
title:   Indirect costs add €26.2M to €10.6M of equipment, reaching €40.5M
so_what: Most of the investment is indirect cost, so the estimate depends on the cost factors, not only on the sorter price.
layout:  chart + callout
body:    - Equipment €10.6M: sum of listed items for the 24 NIR sorter.
         - Indirect costs €26.2M, 247% of equipment. Largest: installation €4.8M (45%), service facilities €4.2M (40%), construction €4.1M (39%).
         - Contingency €3.7M: 10% of total investment cost (TIC) of €36.9M.
         - Annualised CAPEX €4.2M. [DATA NEEDED: annualisation rate and asset life]
         - Most indirect items use Peters (2003) factors; see appendix A1.
chart:   waterfall; x=Equipment, Indirect costs, Contingency, Total; highlight=Total; labels=€M
chart_data: type=waterfall; unit=€M; Equipment=10.6; Indirect costs=+26.2; Contingency=+3.7; Total=40.5
callout: €40.5M total investment
numbers: €10.6M | € M | equipment sum | source p.15
         €26.2M | € M | indirect costs (TIC less equipment) | calculated
         247% | % of equipment | indirect factors total | calculated
         €3.7M | € M | contingency, 10% of TIC | source p.15
         €36.9M | € M | total investment cost (TIC) | source p.15
         €4.2M | € M a year | annualised CAPEX | source p.15
         €40.5M | € M | total incl. contingency | calculated
source:  Zenodo 18233847 (2026-01-13), original p.15; cost factors cited as Peters (2003), Lang (1948), Cimpan et al. (2016a)
notes:   The line costs €40.5M. Indirect costs are more than twice the equipment price, so the factors matter as much as the sorter.

### Slide 3
title:   Labour, maintenance and insurance total €5.9M a year; electricity, fuel and disposal costs need volumes
so_what: The known annual base is €5.9M. The full running cost cannot be set until we have volumes.
layout:  chart + callout
body:    - Labour: 50 staff × €56,250 = €2.81M a year.
         - Repair and maintenance: 6.5% of TIC = €2.40M a year.
         - Insurance: 2% of TIC = €0.74M a year.
         - Electricity at €0.162/kWh, fuel at €1,600/m³, disposal at €140/t: annual volumes [DATA NEEDED: kWh, m³ fuel, tonnes of residue].
         - Costs are country- and case-specific. Sensitivity: ±25% on all cost parameters.
chart:   sorted bar; x=cost item; highlight=Labour; labels=€M a year
chart_data: type=bar; unit=€M a year; highlight=Labour; Labour=2.81; Repair and maintenance=2.40; Insurance=0.74
callout: €5.9M a year known base
numbers: €2.81M | € M a year | labour, 50 × €56,250 | source p.16
         €2.40M | € M a year | repair and maintenance, 6.5% of TIC | calculated
         €0.74M | € M a year | insurance, 2% of TIC | calculated
         €5.9M | € M a year | known total | calculated
         €0.162/kWh | € per kWh | electricity price | source p.16 (printed "€/kW")
         €1,600/m³ | € per m³ | fuel price | source p.16
         €140/t | € per tonne | disposal cost | source p.16
source:  Zenodo 18233847 (2026-01-13), original p.16; cost factors as Industrial reference and expert judgement, Cimpan et al. (2016a)
notes:   Labour is the largest known cost, but the break-even barely moves when labour changes. Electricity, fuel and disposal need volumes before we can total them.

### Slide 4
title:   PLA sorting turns profitable at 2.4% of MRF input, from −€170/t at 1%
so_what: Below 2.4%, every tonne sorted loses money. The margin only becomes positive above that point.
layout:  chart + callout
body:    - At 0.12% PLA the net result is −€906/t; at 0.41% it is −€486/t.
         - The line crosses zero between 1% (−€170/t) and 3% (+€83/t), at the printed break-even of 2.4%.
         - From 5% to 20% PLA, the net result stays between €142/t and €198/t.
         - The source also plots revenue and total cost bars with no printed values. They are left out.
chart:   line; x=PLA % of MRF input (proportional spacing); highlight=break-even at 2.4%; labels=printed values
chart_data: type=line; unit=€/t; x=0.12%,0.41%,1%,3%,5%,10%,15%,20%; Net result (+ = gain)=-906,-486,-170,83,149,142,180,198; annotation=break-even 2.4% (printed, not plotted)
callout: Break-even 2.4% of PLA at MRF input
numbers: 2.4% | % PLA at MRF input | break-even | source p.17
         −906 / −486 / −170 / +83 | €/t | net result at 0.12 / 0.41 / 1 / 3% | source p.17
         142 to 198 | €/t | net result at 5 to 20% | source p.17
source:  Zenodo 18233847 (2026-01-13), original p.17 (sensitivity p.18 uses the same base points)
notes:   This is the core result. Below 2.4%, we lose money on each tonne. Above it, we gain, and the gain levels off near €150 to €200 per tonne.

### Slide 5
title:   Sorted PLA price and disposal cost move the curve most; labour cost barely does
so_what: Our margin depends on the market price for sorted PLA and on disposal fees. Labour is not the risk.
layout:  2-4 boxes
body:    - Labour cost ±25%: impact "Low (<1%)" as printed in source.
         - Sorted PLA market value ±25%: impact "High". Break-even at each case: [DATA NEEDED: break-even at −25% and +25%].
         - Disposal cost ±25%: impact "High". Break-even at each case: [DATA NEEDED: break-even at −25% and +25%].
         - The source shows these as curves only, with no printed values for the ±25% cases.
chart:   none (no printed values; a chart would need estimated points)
chart_data: none [DATA NEEDED: break-even at ±25% for each parameter, tabulated in source]
callout: Price and disposal cost matter most
numbers: 25% | % | change tested on each parameter | source p.18
         <1% | % | labour impact, as printed | source p.18
source:  Zenodo 18233847 (2026-01-13), original p.18
notes:   Sorted PLA price and disposal fees drive the result. Labour changes hardly matter. We need the ±25% break-even values before we quote ranges.

### Slide 6
title:   Approve the €40.5M line only once PLA reaches 2.4% of MRF input
so_what: This is the decision: the line waits for the trigger, and the business case gets its return numbers first.
layout:  table
body:    - What: a 75,000 tpa PLA sorting line (24 NIR sorter), approved only when PLA reaches 2.4% of MRF input.
         - How much: €40.5M investment incl. contingency; €5.9M a year known running cost plus [DATA NEEDED: electricity, fuel and disposal costs].
         - Return: break-even at 2.4%. [DATA NEEDED: NPV, IRR or payback period].
         - When: [DATA NEEDED: decision date; expected date PLA reaches 2.4%].
         - Who: [DATA NEEDED: accountable owner].
         - Main risk: sorted PLA price and disposal fees (high sensitivity); PLA share stays below 2.4%.
chart:   none
chart_data: none
callout: Trigger: PLA at or above 2.4% of MRF input
numbers: €40.5M | € M | total investment | calculated
         2.4% | % PLA at MRF input | trigger | source p.17
         €5.9M | € M a year | known running cost | calculated
source:  Zenodo 18233847 (2026-01-13), original pp.15-18, 21
notes:   We ask for a decision, not a pilot: defer now, and approve once PLA reaches 2.4% of input. Likely questions: what is our PLA share today; what is the payback; what if sorted PLA prices fall?

### Appendix A1
title:   Indirect factors reconcile to €36.9M TIC; contingency takes the total to €40.5M
so_what: The CAPEX build-up is internally consistent. The one open issue is the 40.6 figure in the source header.
layout:  table
body:    Item | % of equipment | € | source
         Equipment costs (sum) | — | 10,622,500 | source p.15
         Equipment installation | 45% | 4,780,125 | Peters 2003
         Electrical engineering | 20% | 2,124,500 | Peters 2003
         Instrumentation and control | 10% | 1,062,250 | Lang 1948
         Site preparation | 5% | 531,125 | Peters 2003
         Process buildings | 12.5% | 1,327,813 | Peters 2003
         Auxiliary building | 12.5% | 1,327,813 | Peters 2003
         Service facilities | 40% | 4,249,000 | Peters 2003
         Land (property, survey, design) | 6% | 637,350 | Peters 2003
         Engineering and supervision | 33% | 3,505,425 | Peters 2003
         Construction expenses | 39% | 4,142,775 | Peters 2003
         Contractor's fee | 17% | 1,805,825 | Peters 2003
         Project management | 7% | 743,575 | Industrial reference
         Total investment cost (TIC) | — | 36,860,075 | Cimpan et al. 2016a
         Contingency | 10% of TIC | 3,686,008 | Peters 2003
         Total incl. contingency | — | 40,546,083 | calculated (€40.5M)
         Annualised CAPEX | — | 4,224,087 | Cimpan et al. 2016a; method [DATA NEEDED]
chart:   none
chart_data: none
callout: none
numbers: 10,622,500 | € | equipment sum | source p.15
         36,860,075 | € | TIC | source p.15
         40,546,083 | € | total incl. contingency | calculated
         4,224,087 | € a year | annualised CAPEX | source p.15
source:  Zenodo 18233847 (2026-01-13), original p.15
notes:   Use this slide if a board member asks how the €40.5M is built up.

---

## Presenter note

- **Opening line:** "Sorting PLA pays only once it is at least 2.4% of our MRF input. Our investment case is €40.5M, so we should wait until we are above that line."
- **Three key points:** (1) break-even at 2.4% of input, with losses below it and gains above it; (2) €40.5M investment and €5.9M a year known running cost, with electricity, fuel and disposal still to be quantified; (3) sorted PLA price and disposal fees drive the result, labour does not.
- **Ask:** defer the €40.5M line; approve it once PLA reaches 2.4% of MRF input. Owner, date and return metric are still needed.
- **Likely board questions:**
  1. What is our PLA share of MRF input today? (not in the source)
  2. What is the payback or NPV? (not in the source)
  3. What if sorted PLA prices fall, or disposal fees drop? (sensitivity is shown qualitatively only)

---

## Working notes

**Gate summary:** Gate A PASS after 1 fix round; Gate B PASS after 1 fix round (blocking items resolved in the spec, see below); Gate C PASS, no changes needed beyond format. The hats were run in one pass by the builder, not by fresh-context subagents, so independence is lower than the process intends.

**Assumptions (no user available to answer):**
1. Audience: board of an MRF operator deciding whether to invest in dedicated PLA sorting. Pre-read, six main slides plus one appendix.
2. The recommendation (defer until 2.4%) is the builder's reading of the source's take-home message. It needs the board's agreement and today's PLA share.
3. "€/t" means euro per tonne of output PLA (the source sensitivity axis says so; the break-even slide does not).
4. Positive net result = gain. This follows from the source saying sorting "can be economically viable when it reaches 2.4%". The source labels the line "Net PLA sorting cost", which the deck renames to "Net result (+ = gain)".
5. Repair and maintenance (6.5% of TIC) and insurance (2% of TIC) are annual costs.
6. "0.162€/kW" is read as €0.162 per kWh (the OPEX table already says "electricity consumption (kWh)").
7. Currency is euro; the price base year is not stated.

**Open issues (for the author, not for the board):**
1. BLOCKING, resolved in deck: source header on p.15 says "40.6 M". Printed components sum to €40,546,083 (€40.5M); parts rounded to €10.6M + €26.2M + €3.7M = €40.5M. The deck uses €40.5M. Author to confirm.
2. BLOCKING, resolved in deck: the break-even marker on p.17 sits on the 3% tick, not at 2.4%. The deck redraws the highlight at 2.4%.
3. BLOCKING, resolved in deck: p.17 spaces x-axis points evenly (0.12, 0.41, 1, 3, 5, 10, 15, 20%), which distorts the curve. The deck plots on a proportional axis.
4. Fix: electricity unit printed as "€/kW" on p.16; deck uses €/kWh.
5. Fix: source p.15 labels Contingency "10%" without its base; deck states "10% of TIC" (checked: 10% × €36.9M = €3.69M).
6. Source take-home 1 ("PLA is unlikely to disturb PET recycling under the current market share") has no supporting figure in the source. Removed from the main deck. Needs PLA share data.
7. Source take-home 3 ("Improved sorting efficiency lowers the required amount of PLA") has no supporting analysis in the source. Removed from the main deck. Needs a sorting-efficiency sensitivity.
8. Source p.15 annualised CAPEX (€4,224,087) has no stated annualisation rate or asset life.
9. Source p.18 sensitivity: "Low (<1%)" is printed without a defined base (change in break-even? in cost?). Deck quotes it as printed.
10. Source p.17 shows 10% PLA at €142/t below 5% at €149/t. This is printed and consistent across p.17 and p.18, so it is kept; confirm it is not a transcription error.

**[DATA NEEDED] list:**
- Current PLA share of MRF input (slides 1, 6; take-home 1).
- Annual electricity (kWh), fuel (m³) and residue disposal (tonnes) volumes (slides 3, 6).
- Break-even at −25% and +25% for sorted PLA price, disposal cost and labour (slide 5).
- Annualisation rate and asset life for €4.2M annualised CAPEX (slides 2, A1).
- Return metric: NPV, IRR or payback (slide 6).
- Decision date, expected date PLA reaches 2.4%, and accountable owner (slide 6).
- Price base year (all cost slides).
- Break-even at alternative sorting efficiencies (if the efficiency claim is to return).

**UNVERIFIED:** Peters (2003), Lang (1948) and Cimpan et al. (2016a) are cited as printed in the source and were not checked against outside sources. The "Industrial reference" and "Expert judgement" cost bases are not documented in the source.

**Number ledger (value | unit | metric | period | source | check):**
- 10,622,500 | € | equipment sum | — | p.15 | sum of listed items matches printed total: not re-added (printed); spot-checked 45% × 10,622,500 = 4,780,125 ✓
- Indirect factors | % | 45+20+10+5+12.5+12.5+40+6+33+39+17+7 = 247% | — | p.15 | sum of € items 26,237,576 ≈ 2.47 × 10,622,500 = 26,237,575 ✓ (rounding of two 12.5% items)
- 36,860,075 | € | TIC | — | p.15 | 10,622,500 + 26,237,575 = 36,860,075 ✓
- 3,686,008 | € | contingency | — | p.15 | 10% × 36,860,075 = 3,686,008 ✓
- 40,546,083 | € | TIC + contingency | — | calc | 36,860,075 + 3,686,008 = 40,546,083 → €40.5M; source header "40.6 M" ✗ (open issue 1)
- 4,224,087 | € a year | annualised CAPEX | — | p.15 | equals 10.4% of 40,546,083; method not stated (open issue 8)
- 2,812,500 | € a year | labour | — | p.16 | 50 × 56,250 = 2,812,500 ✓
- 2,395,905 | € a year | R&M | — | p.16 | 6.5% × 36,860,075 = 2,395,905 ✓
- 737,202 | € a year | insurance | — | p.16 | 2% × 36,860,075 = 737,201.5 → 737,202 ✓
- 5,945,607 | € a year | known running cost | — | calc | 2,812,500 + 2,395,905 + 737,202 = 5,945,607 → €5.9M ✓
- Chart waterfall | €M | 10.6 + 26.2 + 3.7 = 40.5 ✓
- −906, −486, −170, +83, +149, +142, +180, +198 | €/t | net result | — | p.17 (and p.18) | printed labels; read as printed, not estimated
- 2.4% | % PLA | break-even | — | p.17, p.21 | printed; straight-line interpolation between 1% and 3% gives 2.34%, consistent with the printed 2.4% ✓
- Revenue and total cost bars (p.17) | €/t | — | — | p.17 | no printed values; not used (estimating them would be ESTIMATED)
- 25%, <1% | %, % | sensitivity | — | p.18 | as printed; ±25% break-evens not printed (DATA NEEDED)

**Gate hat results (condensed):**
- Gate A, editor hat: governing thought states a decision ✓; answer up front ✓; four key points plus the ask cover the business case (investment, running cost, break-even, sensitivity) ✓. Blocking: efficiency and market-share claims had no evidence (editor item 6). Fixed by removing from the main deck and logging in open issues 6-7.
- Gate A, title hat: every title ≤15 words and in the formula ✓. Slide 4 title first drafted as "about 2.4%"; changed to "at 2.4%" because the source prints an exact break-even.
- Gate B, content hat: no AI tells found; no hype. ✓
- Gate B, quant hat: blocking on the 40.6 header (open issue 1). Totals, shares and growth checked in the ledger.
- Gate B, fact hat: all numbers traced to a page of the source. Chart bars with no printed values not used. ±25% break-evens not printed, so marked DATA NEEDED. ✓
- Gate B, chart hat: blocking on the 3% marker and the uneven x-axis (open issues 2-3), fixed in the chart spec. Slide 5 has no chart because its values are not printed.
- Gate C, format hat: one sans family; sentence-case titles; source line on every slide; €M, %, €/t used consistently. ✓
- Gate C, editor hat: the deck proves the governing thought; the main deck is six slides; it ends on a decision, not next steps. ✓

**Lessons (for the next deck):**
1. Re-add every headline total from its printed components before Gate A (the source's 40.6 header is off by rounding).
2. Put each chart highlight on the exact value the title cites (3% marker vs 2.4% title).
3. Plot a break-even curve on a proportional x-axis, never on evenly spaced category labels.
4. Strike any claim with no slide evidence before Gate A (efficiency and market-share claims here).
5. Read source unit labels against the table they belong to (€/kW vs €/kWh).

## Deck

### Slide 1
title:   Sort PLA only where it reaches 2.4% of MRF input; below that, it costs money
so_what: Approve PLA sorting only at or above the 2.4% break-even. Below it, every tonne costs money.
layout:  2-4 boxes
body:    - Investment: a 75,000 tpa NIR sorting line needs €40.5M total investment, including 10% contingency.
         - Running costs: labour, repair and insurance total €5.9M a year. Energy, fuel and disposal are [DATA NEEDED: annual amounts].
         - Break-even: 2.4% PLA at MRF input. At 1% input, the net result is −€170/t.
         - Sensitivity: sorted PLA price and disposal cost matter most; labour cost matters least.
chart:   none
chart_data: none
callout: Break-even: 2.4% PLA at MRF input
numbers: 40.5 | €M | total investment incl. contingency | base case; 5.9 | €M/yr | three priced OPEX items | base case; 2.4 | % | break-even PLA share | base case; −170 | €/t | net result at 1% PLA | base case
source:  Zenodo 18233847 (2026-01-13), slides 1–5 (original pp. 15–21)
notes:   We ask the board to approve sorting where PLA input is at or above 2.4%. Below that, the study shows a net cost on every tonne.

### Slide 2
title:   A 75,000 tpa sorting line needs about €40.5M, including 10% contingency
so_what: Most of the investment is project cost, not the sorter itself. The board commits about €40.5M up front.
layout:  chart+callout
body:    - Equipment costs €10.6M.
         - Indirect and project costs add €26.2M: 12 items, 247% of equipment cost.
         - Contingency adds €3.7M (10%).
         - Annualised CAPEX is €4.2M a year [DATA NEEDED: discount rate and asset life].
chart:   waterfall; x=Equipment, Indirect and project costs, Contingency, Total; y=€M; highlight=Total; labels=values on each bar
chart_data: type=waterfall; unit=€M; Equipment=10.6; Indirect and project costs=+26.2; Contingency=+3.7; Total=40.5
callout: €40.5M total investment (equipment is about 26%)
numbers: 10.6 | €M | equipment costs | base; 26.2 | €M | indirect and project costs | base; 3.7 | €M | contingency (10%) | base; 40.5 | €M | total incl. contingency | base; 247% | % of equipment | indirect items | base; 4.2 | €M/yr | annualised CAPEX | base
source:  Zenodo 18233847, slide 1 (original p. 15); Peters 2003; Cimpan et al. 2016a; industrial reference
notes:   The 40.5 is the sum of the table's lines. The source header says 40.6; see the open issues. Line-by-line detail is in Appendix A1.

### Slide 3
title:   Three costs total €5.9M a year before energy and disposal
so_what: Running costs are led by labour. Energy, fuel and disposal are not yet priced, so this total is a floor.
layout:  chart+callout
body:    - Labour: 50 staff at €56,250 each per year.
         - Repair and maintenance: 6.5% of total investment (TIC).
         - Insurance: 2% of TIC.
         - Not yet priced: electricity (€0.162/kWh), fuel (€1,600/m³), disposal (€140/t). [DATA NEEDED: annual volumes or totals for each]
         - Costs are country- and case-specific. Sensitivity: ±25% on cost parameters.
chart:   bar (sorted horizontal); x=€M per year; y=cost item; highlight=Labour; labels=values
chart_data: type=bar; unit=€M per year; highlight=Labour; Labour (50 staff)=2.8; Repair and maintenance=2.4; Insurance=0.7
callout: €5.9M a year (three priced items)
numbers: 2.8 | €M/yr | labour (56,250 × 50 = 2.81) | base; 2.4 | €M/yr | repair and maintenance (6.5% × 36.86 = 2.40) | base; 0.7 | €M/yr | insurance (2% × 36.86 = 0.74) | base; 5.9 | €M/yr | sum of three items (5,945,607) | base; ±25% | % | sensitivity range | base
source:  Zenodo 18233847, slide 2 (original p. 16); industrial reference and expert judgement; Cimpan et al. 2016a
notes:   Labour is the largest priced cost. Electricity, fuel and disposal are still missing, so the full operating cost is higher than €5.9M.

### Slide 4
title:   Sorting PLA breaks even at 2.4% of MRF input; at 1% it costs €170/t
so_what: Sort only where PLA input reaches the break-even. Below it, each tonne loses money.
layout:  chart+callout
body:    - Net result is negative below 2.4% PLA: −€906/t at 0.12%, −€170/t at 1%.
         - Net result turns positive at 3%: +€83/t, rising to +€198/t at 20%.
         - Revenue and total cost are shown only as bars; their values are not printed.
chart:   line; x=input PLA share (categories, not to scale); y=€/t; highlight=2.4% break-even crossing; labels=values at each point
chart_data: type=line; unit=€/t; x=0.12%,0.41%,1%,3%,5%,10%,15%,20%; Net result=-906,-486,-170,83,149,142,180,198
callout: Break-even: 2.4% PLA at MRF input
numbers: 2.4 | % of PLA at MRF input | break-even | base; −906 | €/t | net result at 0.12% | base; −170 | €/t | net result at 1% | base; +83 | €/t | net result at 3% | base; +198 | €/t | net result at 20% | base
source:  Zenodo 18233847, slide 3 (original p. 17)
notes:   The 2.4% is the study's printed break-even. The x-axis is categorical, so the spacing between points does not show the true gap in PLA share.

### Slide 5
title:   Sorted PLA price and disposal cost move the result most; labour cost least
so_what: Test PLA sale price and disposal fees before committing capital. Labour matters least.
layout:  table
body:    | Parameter | ±25% change | Source rating | Break-even under this case |
         |---|---|---|---|
         | Sorted PLA price | ±25% | High | [DATA NEEDED: break-even at −25% and +25%] |
         | Disposal cost | ±25% | High | [DATA NEEDED: break-even at −25% and +25%] |
         | Labour cost | ±25% | Low | [DATA NEEDED: break-even at −25% and +25%] |
chart:   none
chart_data: none
callout: none
numbers: ±25% | % | sensitivity change applied | base; 2.4 | % | base-case break-even | base
source:  Zenodo 18233847, slide 4 (original p. 18)
notes:   The source's three panels all show 2.4% at the break-even. Per-case values are needed before this slide goes to the board.

### Slide 6
title:   Approve PLA sorting only at MRFs with at least 2.4% PLA input
so_what: The board sets the threshold and the amount. Return, timing and owner must be confirmed before the ask is final.
layout:  2-4 boxes
body:    - What and how much: sort PLA at MRFs where input is at or above 2.4%. Investment is €40.5M for a 75,000 tpa line. [DATA NEEDED: confirm the amount requested]
         - Return: [DATA NEEDED: return metric, such as NPV or payback, with discount rate]
         - When: [DATA NEEDED: start date and build period]
         - Who: [DATA NEEDED: accountable owner and approver]
         - Main risk: sorted PLA market demand and landfill/incinerator gate fees (source take-home message 4)
chart:   none
chart_data: none
callout: Main risk: PLA market demand and gate fees
numbers: 2.4 | % | break-even PLA share | base; 40.5 | €M | total investment | base; 75,000 | tpa | plant capacity | base
source:  Zenodo 18233847, slides 1–5 (original pp. 15–21)
notes:   The threshold and CAPEX come from the study. Return, timing and owner still need the business case before the ask is final.

---

### Appendix A1: CAPEX build-up
title:   Project cost items are 247% of equipment cost, before 10% contingency
layout:  table
body:    | Item | % of equipment | € | Source |
         |---|---|---|---|
         | Equipment costs | 100% | 10,622,500 | Study |
         | Equipment installation | 45% | 4,780,125 | Peters 2003 |
         | Electrical engineering | 20% | 2,124,500 | Peters 2003 |
         | Instrumentation and control | 10% | 1,062,250 | Lang 1948 |
         | Site preparation | 5% | 531,125 | Peters 2003 |
         | Process buildings | 12.5% | 1,327,813 | Peters 2003 |
         | Auxiliary building | 12.5% | 1,327,813 | Peters 2003 |
         | Service facilities | 40% | 4,249,000 | Peters 2003 |
         | Land, survey, design | 6% | 637,350 | Peters 2003 |
         | Engineering and supervision | 33% | 3,505,425 | Peters 2003 |
         | Construction expenses | 39% | 4,142,775 | Peters 2003 |
         | Contractor's fee | 17% | 1,805,825 | Peters 2003 |
         | Project management | 7% | 743,575 | Industrial reference |
         | Total investment cost (TIC) | 347% | 36,860,075 | Cimpan et al. 2016a |
         | Contingency | 10% of TIC | 3,686,008 | Peters 2003 |
         | Total incl. contingency | — | 40,546,083 | Sum |
         | Annualised CAPEX | — | 4,224,087 | Cimpan et al. 2016a; [DATA NEEDED: discount rate and asset life] |
chart:   none
chart_data: none
callout: none
numbers: 247% | % | sum of project items | check; 3.47× | × equipment | TIC; 40.5 | €M | total incl. contingency | rounded from 40,546,083
source:  Zenodo 18233847, slide 1 (original p. 15)
notes:   TIC equals equipment × 3.47; contingency equals 10% of TIC. Both reconcile.

### Appendix A2: Claims still needing evidence
title:   PET-impact and sorting-efficiency claims need evidence not in this deck
layout:  text
body:    - Take-home 1, "PLA unlikely to disturb PET recycling": [DATA NEEDED: PET-stream contamination or market-share evidence]
         - Take-home 3, "Improved sorting efficiency lowers required PLA": [DATA NEEDED: sorting-efficiency sensitivity]
         - Electricity: slide 2 shows €0.162/kW; its table says kWh. Treated as €/kWh. [DATA NEEDED: confirm unit]
         - Sensitivity wording: "Low (<1%)" on the source slide. [DATA NEEDED: clarify meaning]
         - "24 NIR Sorter" on slide 1. [DATA NEEDED: confirm whether 24 is the number of sorters]
chart:   none
chart_data: none
callout: none
numbers: none
source:  Zenodo 18233847, take-home slide (original p. 21)
notes:   These claims are excluded from the main deck until evidence is added.

---

## Presenter note
- **Opening line:** "Sorting PLA pays only above a 2.4% share of MRF input. Below that, every tonne costs money."
- **Three key points:** (1) A 75,000 tpa line needs €40.5M. (2) Break-even is 2.4% PLA at MRF input. (3) Sorted PLA price and disposal fees matter most.
- **Ask:** Approve sorting only at or above 2.4% PLA input. Amount, return, timing and owner are still to be confirmed.
- **Likely board questions:**
  1. What is the return? → [DATA NEEDED]
  2. How firm is 2.4%? → It is the study's figure. Per-case values for the sensitivity runs are needed.
  3. What if PLA is below 1%? → The net result is −€170/t at 1% and −€906/t at 0.12%.

---

## Working notes

**Gate summary**
- **Gate A (Story): PASS after one fix round.** Blocking: the take-home claim that PLA won't disturb PET recycling has no evidence in the source. Moved to Appendix A2. Topic titles rewritten as action titles.
- **Gate B (Words + evidence): FAIL in round 1, open.**
  - Blocking, fixed: the source header says €40.6M, but the table sums to €40,546,083, which rounds to €40.5M. Deck uses €40.5M.
  - Blocking, open: the three sensitivity panels all show 2.4% at break-even. Per-case values are needed.
  - Fix, open: the printed 2.4% is not reproduced by interpolation between the 1% (−170) and 3% (+83) points, which gives about 2.3%. The axis is categorical, so the printed value is kept and flagged for a check against the model.
  - Fix, applied: "€0.162/kW" treated as €/kWh; "50 employee" read as 50 staff.
- **Gate C (Polish): PASS.** One neutral palette with one accent; source line on every slide; consistent number formats; ends on a decision.

**Assumptions**
- Audience: board deciding whether to invest in PLA sorting at a MRF. Presented live, about 10 minutes. No brief was given, so I assumed this.
- The 2.4% threshold framing and the "approve only at or above 2.4%" ask are my recommendation from the study's break-even. Confirm before presenting.
- All numbers come from `input.md` and the slide images. No external facts were added.

**Open issues (blocking)**
1. Sensitivity: per-case break-even values for ±25% on price, disposal and labour.
2. Confirm whether €40.6M (source header) and €40.5M (table sum) are on the same basis.

**[DATA NEEDED] list**
- Annual electricity, fuel and disposal amounts (slide 3).
- Discount rate and asset life behind annualised CAPEX of €4.22M.
- Amount requested, return metric, timing and owner (slide 6).
- Meaning of "Low (<1%)" and "24 NIR Sorter".
- Evidence for the PET and sorting-efficiency take-home claims.

**Number ledger** (sums and checks)
| Number | Calculation | Check |
|---|---|---|
| Percentages of equipment | 45+20+10+5+12.5+12.5+40+6+33+39+17+7 = 247% | ✓ |
| TIC €36,860,075 | 10,622,500 × 3.47 | ✓ |
| Contingency €3,686,008 | 10% × 36,860,075 | ✓ |
| Total €40.5M | 36,860,075 + 3,686,008 = 40,546,083 | ✓ (source header 40.6 ✗) |
| Labour €2.8M | 56,250 × 50 = 2,812,500 | ✓ |
| Repair €2.4M | 6.5% × 36,860,075 = 2,395,905 | ✓ |
| Insurance €0.7M | 2% × 36,860,075 = 737,202 | ✓ |
| OPEX priced €5.9M | 2,812,500 + 2,395,905 + 737,202 = 5,945,607 | ✓ |
| Annualised rate 10.4% | 4,224,087 ÷ 40,546,083 | UNVERIFIABLE without rate and life |
| Break-even 2.4% | Linear interpolation 1%→3% gives ≈2.3% | ⚠ open check |

**UNVERIFIED:** none. All figures are from the source.

---

## Lessons (paste into the next deck)
1. Recompute every headline total from its table before writing the title (the €40.6M vs €40.5M mismatch).
2. Round totals from unrounded values, and check that rounded parts still add up (e.g. 10.6 + 26.2 = 36.8 vs the exact 36.86).
3. Keep take-home claims out of the exec summary unless a slide in the deck proves them.
4. If a sensitivity shows the same break-even in every case, check it before calling that input a driver.
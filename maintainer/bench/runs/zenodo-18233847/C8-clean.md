I read QUARTERMASTER.md, the source text, and all five slide images. The source's headline €40.6M does not reconcile with its own line items (they sum to €40.5M), and I've used €40.5M, flagged below. Each slide is below as a spec block, followed by the presenter note, working notes and lessons.

**Visual system:** neutral greys, one accent (the template green) used only for the focal element. Source line bottom-left, page number bottom-right. Units are €M for totals and €/t for break-even values.

### Slide 1
```text
title:        PLA sorting breaks even at 2.4% of MRF input and loses money below it
so_what:      Sort PLA only where it reaches 2.4% of MRF input; below that, sorting loses money.
relationship: One number that matters
pattern:      big-number
focal:        2.4% (accent)
visual:
  - number:  2.4% | PLA share of MRF input at break-even | focal
  - compare: −€906/t | net result at 0.12% PLA
  - line:    +€198/t | net result at 20% PLA
side:         none
chart_data:   none
numbers:      2.4 | % of PLA at MRF input | break-even | source p.17 (printed)
              −906 | €/t | net result | 0.12% input | source p.17 (printed label)
              +198 | €/t | net result | 20% input | source p.17 (printed label)
source:       Zenodo 18233847 (2026-01-13), original p.17
notes:        Source does not define the sign convention; I read positive as profitable, as the source's take-home states "viable" at 2.4%. Chart basis (plant size) is not stated: [DATA NEEDED: confirm the plant size behind the p.17 chart]. Full CAPEX is on slide 2.
```

### Slide 2
```text
title:        Non-equipment items make up 71% of the €36.9M investment
label:        Capital cost, €M, 75,000 tpa line (24 NIR sorters), before contingency
so_what:      Installation and services drive most of the capital cost, so test those costs first.
relationship: Parts of a total
pattern:      chart
focal:        Non-equipment items (accent)
chart_data:   type=waterfall; unit=€M; highlight=Non-equipment items; start=Equipment:10.62; Non-equipment items=26.24; end=Total investment; total=+26.24
side:
- Contingency: +€3.7M | 10% of investment; €40.5M in total
- Largest lines: €4.8M installation | 45% of equipment cost
- Basis: % factors | Every line is a % of equipment cost (Peters 2003 unless noted), not a quote
numbers:      10.62 | €M | equipment cost | p.15 printed €10,622,500
              26.24 | €M | non-equipment items | calc: 36.86 − 10.62 = 26.24 (sum of 12 factor lines = €26,237,575)
              36.86 | €M | total investment (TIC) | p.15 printed €36,860,075
              71% | % | non-equipment share | calc: 26.24 ÷ 36.86 = 71.2%
              3.69 | €M | contingency (10%) | p.15 printed €3,686,008
              40.5 | €M | total incl. contingency | calc: 36.86 + 3.69 = 40.55 → €40.5M
source:       Zenodo 18233847, original p.15 (CAPEX), 2026-01-13
notes:        The source header prints "40.6 M"; its printed components give €40,546,083 = €40.5M. Annualised CAPEX (€4,224,087) method is not stated: [DATA NEEDED: interest rate and asset life used for annualisation].
```

### Slide 3
```text
title:        Labour is the largest running cost at €2.8M a year, ahead of maintenance at €2.4M
label:        Annual running costs costed so far, €M per year
so_what:      Running costs are not complete; power, fuel and disposal need inputs before a total can be stated.
relationship: Ranking
pattern:      chart
focal:        Labour (accent)
chart_data:   type=bar; unit=€M per year; highlight=Labour; Labour (50 staff)=2.81; Maintenance (6.5% of TIC)=2.40; Insurance (2% of TIC)=0.74
side:
- Not yet costed: [DATA NEEDED: electricity, fuel, disposal] | Need kWh use, fuel load and residue tonnage
- Labour basis: €56,250 × 50 staff | Per person per year; industrial reference and expert judgement
- Sensitivity: ±25% on cost inputs | See slide 5
numbers:      2.81 | €M/yr | labour | p.16 printed €2,812,500 = €56,250 × 50
              2.40 | €M/yr | maintenance | p.16 printed €2,395,905; check: 6.5% × €36.86M = €2.40M
              0.74 | €M/yr | insurance | p.16 printed €737,202; check: 2% × €36.86M = €0.74M
source:       Zenodo 18233847, original p.16 (OPEX), 2026-01-13
notes:        Electricity is printed as "0.162€/kW" but the formula multiplies by kWh; the unit is UNVERIFIED. Fuel (€1,600/m³) and disposal (€140/t) need volumes not in the source. Labour and insurance rest on expert judgement, so they cannot be checked independently.
```

### Slide 4
```text
title:        Net result turns positive at 2.4% PLA and reaches +€198/t at 20%
label:        Net result by PLA share of MRF input, €/t (source: net PLA sorting cost)
so_what:      Below 2.4% PLA, sorting loses money per tonne; above 5%, gains slow down.
relationship: Gap to target (break-even at €0/t)
pattern:      chart
focal:        Crossing of zero at 2.4% (accent)
chart_data:   type=line; unit=€/t; x=0.12%,0.41%,1%,3%,5%,10%,15%,20%; highlight=Net PLA sorting cost; line=Break-even:0; Net PLA sorting cost=-906,-486,-170,83,149,142,180,198
side:
- Break-even: 2.4% | Printed in source; curve crosses zero between 1% and 3%
- Slowing gains: 149 → 198 | €/t from 5% to 20% PLA input
- Worst case: −906 | €/t at 0.12% PLA input
numbers:      2.4 | % | break-even | p.17 printed
              −906, −486, −170, 83, 149, 142, 180, 198 | €/t | net PLA sorting cost | p.17 printed labels
source:       Zenodo 18233847, original p.17, 2026-01-13
notes:        The x-axis is evenly spaced categories, not to scale, so the curve shape is indicative only; the label says so. The source's red arrow sits at the 3% tick although the break-even is 2.4%, so I dropped it. The revenue and total-cost bars are unlabelled; reading them off the image would give estimates, so I did not use them. At 10% the value (142) is below 5% (149): say "slow down", not "rise steadily".
```

### Slide 5
```text
title:        Sorted-PLA price and disposal cost are high-impact drivers; labour is low
label:        Sensitivity of the break-even to ±25% changes in each cost or price input
so_what:      Market price for sorted PLA and disposal (gate) fees move the break-even more than labour; track both.
relationship: Choices against criteria (impact level per driver)
pattern:      panels
focal:        Panel 2, sorted-PLA market value (accent)
visual:
  - panel: 1 | Labour cost ±25%
    tier:  Low (<1%) | [DATA NEEDED: define the "<1%" measure]
  - panel: 2 | Sorted-PLA market value ±25%
    tier:  High | Break-even shift not printed in source | focal
  - panel: 3 | Disposal cost ±25%
    tier:  High | Break-even shift not printed in source
side:         none
chart_data:   none
numbers:      ±25% | % | input change | p.18 printed
              <1% | % | labour impact | p.18 printed; measure undefined
              2.4 | % | break-even shown in each panel | p.18 printed
source:       Zenodo 18233847, original p.18 (sensitivity figures), 2026-01-13
notes:        The source's sensitivity curves show no printed break-even range for panels 2 and 3, so I did not draw them; reading them would be ESTIMATED. Redraw from the model outputs if they exist: [DATA NEEDED: sensitivity values behind each curve].
```

### Slide 6
```text
title:        Commit €40.5M only where PLA reaches 2.4% of MRF input; sorted-PLA price is the risk
label:        Decision requested
so_what:      The board decides whether to fund this line at sites that clear the 2.4% threshold.
relationship: Ask (what, how much, return, when, who, risk)
pattern:      text-rows
focal:        What (accent)
visual:
  - row: What | 75,000 tpa PLA sorting line (24 NIR sorters), only where PLA ≥2.4% of MRF input
  - row: How much | €40.5M capital (€36.9M + 10% contingency); €5.9M/yr labour, maintenance, insurance
  - row: Return | [DATA NEEDED: NPV, payback or annual margin at the target site]
  - row: When | [DATA NEEDED: decision date and start-up timeline]
  - row: Who | [DATA NEEDED: accountable owner and approving body]
  - row: Main risk | Sorted-PLA price and gate fees (high-impact, slide 5)
side:         none
chart_data:   none
numbers:      40.5 | €M | capital incl. contingency | calc: 36.86 + 3.69 (slide 2)
              5.9 | €M/yr | labour, maintenance, insurance | calc: 2.81 + 2.40 + 0.74 = 5.95 → €5.9M; excludes power, fuel, disposal
              2.4 | % | threshold | p.17 printed
source:       Zenodo 18233847 (2026-01-13); figures as on slides 2, 3, 4
notes:        The decision is my assumption (the source has no ask). Confirm before the board sees it.
```

---

### Appendix A1
```text
title:        Twelve cost factors sum to €36.9M; contingency brings the total to €40.5M
pattern:      table
focal:        Total investment row (accent)
header:       Item | % of equipment | € | Source
row:          Equipment costs (base) | 100% | 10,622,500 | p.15
row:          Equipment installation | 45% | 4,780,125 | Peters 2003
row:          Electrical engineering | 20% | 2,124,500 | Peters 2003
row:          Instrumentation and control | 10% | 1,062,250 | Lang 1948
row:          Site preparation | 5% | 531,125 | Peters 2003
row:          Process buildings | 12.5% | 1,327,813 | Peters 2003
row:          Auxiliary building | 12.5% | 1,327,813 | Peters 2003
row:          Service facilities | 40% | 4,249,000 | Peters 2003
row:          Land, survey, design | 6% | 637,350 | Peters 2003
row:          Engineering and supervision | 33% | 3,505,425 | Peters 2003
row:          Construction expenses | 39% | 4,142,775 | Peters 2003
row:          Contractor's fee | 17% | 1,805,825 | Peters 2003
row:          Project management | 7% | 743,575 | Industrial reference
row:          Total investment cost (TIC) | 347% | 36,860,075 | Cimpan et al. 2016a (focal)
row:          Contingency | 10% of TIC | 3,686,008 | Peters 2003
row:          Total incl. contingency | — | 40,546,083 → €40.5M | calc
row:          Annualised CAPEX | — | 4,224,087 | Cimpan et al. 2016a; method [DATA NEEDED]
source:       Zenodo 18233847, original p.15, 2026-01-13
notes:        Factor lines sum to 247% of equipment; TIC is 347%. Printed TIC is €1 different from the recomputed sum (rounding). The source header "40.6 M" is not reproducible.
```

### Appendix A2
```text
title:        Three of six running-cost lines are costed, totalling €5.9M a year
pattern:      table
focal:        Subtotal row (accent)
header:       Cost line | Basis | € per year | Status
row:          Labour | €56,250 × 50 staff | 2,812,500 | Printed
row:          Maintenance | 6.5% of TIC | 2,395,905 | Printed; checked
row:          Insurance | 2% of TIC | 737,202 | Printed; checked
row:          Electricity | €0.162/kW × consumption (kWh) | [DATA NEEDED: consumption] | Not costed
row:          Fuel | €1,600/m³ × fuel load | [DATA NEEDED: load] | Not costed
row:          Disposal | €140/t × residue tonnage | [DATA NEEDED: tonnage] | Not costed
row:          Subtotal, three costed lines | — | 5,945,607 | Not total OPEX
source:       Zenodo 18233847, original p.16, 2026-01-13; SI Table S14 referenced but not provided
notes:        Electricity detail sits in SI Table S14, which is not in the input. Cost is country- and case-specific (source).
```

### Appendix A3
```text
title:        Two of four take-home claims are not yet backed by evidence in this deck
pattern:      text-rows
focal:        Status column (accent)
visual:
  - row: PLA unlikely to disturb PET recycling | [DATA NEEDED: PET contamination or market-share analysis]
  - row: Better sorting efficiency lowers the PLA needed | [DATA NEEDED: efficiency scenarios; not in source]
  - row: Viable from 2.4% PLA at MRF input | Supported: break-even, p.17
  - row: Depends on sorted-PLA demand and gate fees | Supported: sensitivity, p.18
source:       Zenodo 18233847, original p.21 (take-home), 2026-01-13
notes:        The first two claims were removed from the main deck. They can return once their evidence is added.
```

---

## Presenter note

- **Opening line:** "PLA sorting only pays above 2.4% of MRF input. We're asking you to commit capital only at sites that clear that threshold."
- **Three key points:**
  1. Capital is €40.5M for a 75,000 tpa line; 71% is installation and services, not equipment.
  2. Running costs are €5.9M a year so far; power, fuel and disposal are not yet costed.
  3. Break-even is 2.4% PLA; sorted-PLA price and disposal fees are the high-impact risks.
- **The ask:** Commit €40.5M per line only at sites with PLA ≥2.4%. Return, timing and owner are still open.
- **Likely board questions:**
  - *What's the return?* Not in the source: [DATA NEEDED].
  - *Do we have 2.4% PLA at our MRFs?* [DATA NEEDED: our PLA share of input].
  - *Why does this differ from the source's €40.6M?* It is €40.5M from the printed line items.
  - *Does PLA harm PET recycling?* Not evidenced in this deck: [DATA NEEDED].
  - *What if sorted-PLA prices fall?* Sensitivity says this is high-impact; the size is [DATA NEEDED].

---

## Working notes

**Gate summary:**
- **Gate A (story):** Editor item 6 failed: two take-home claims had no evidence (blocking). Moved to A3 with DATA NEEDED. Title hat: source titles were topics ("Economic assessment-CAPEX"); rewritten as action titles. Pass after 1 round.
- **Gate B (words and evidence):** Quant hat blocking: headline €40.6M did not reconcile; restated as €40.5M with calculation. Fact hat: sign convention, "<1%" measure, chart basis, electricity unit, annualisation method all flagged DATA NEEDED/UNVERIFIED. Chart hat: non-proportional x-axis labelled; red arrow removed; unlabelled revenue/cost bars not used. Pass after 1 round.
- **Gate C (polish):** Number formats unified (€M, one decimal; % with one decimal in tables); one accent; sentence case. Pass.

**Assumptions:**
- Presented live: 6 main slides (within 5–7) plus 3 appendix slides.
- The decision is "commit capital to lines at sites ≥2.4% PLA" (not in source; confirm).
- €, 75,000 tpa line, figures as printed in the source.

**Brief questions I could not ask in-line (answer and I'll rerun the brief):**
1. Who decides?
2. What is the decision, and is the €40.5M line the amount in question?
3. Which data do you hold (returns, PLA share at your MRFs, timing, owner)?
4. Is the deck presented live or pre-read, and do you want 5–7 main slides?

**Open issues (DATA NEEDED):**
- Return (NPV, payback, margin) · timing · owner
- Power, fuel and disposal costs (consumption, fuel load, residue tonnage; SI Table S14)
- Sign convention of "net PLA sorting cost" · plant size behind the p.17 chart
- Meaning of "<1%" and break-even shifts for panels 2–3 on p.18
- Annualisation method for €4.22M annualised CAPEX
- Evidence for "PLA unlikely to disturb PET recycling" and "improved efficiency lowers PLA needed"

**UNVERIFIED:** Electricity unit (€/kW vs €/kWh); labour and insurance basis (expert judgement); source "40.6 M" headline (not reproducible from printed items).

**Number ledger (key):**
| Number | Unit | Metric | Period | Source / calc |
|---|---|---|---|---|
| 10.62 | €M | Equipment cost | — | p.15 printed |
| 36.86 | €M | TIC | — | p.15 printed; sum of factors ✓ |
| 3.69 | €M | Contingency 10% | — | p.15; 36.86 × 10% ✓ |
| 40.5 | €M | Total incl. contingency | — | 36.86 + 3.69 = 40.55 → 40.5 (source header 40.6 ✗) |
| 71% | % | Non-equipment share | — | 26.24 ÷ 36.86 ✓ |
| 2.81 / 2.40 / 0.74 | €M/yr | Labour / maintenance / insurance | per year | p.16 printed; checks ✓ |
| 5.9 | €M/yr | Three costed OPEX lines | per year | 5.95 ✓ (partial, not total) |
| 2.4 | % | Break-even PLA | — | p.17 printed |
| −906 … 198 | €/t | Net PLA sorting cost | — | p.17 printed labels |

---

## Lessons (paste into the next deck)

1. Recompute every headline total from its printed components before Gate A; this source's €40.6M header did not reconcile.
2. Label any chart whose x-axis is categorical rather than to scale.
3. Keep take-home claims out of the main deck unless a slide carries their evidence.
4. Check every annotation or arrow against its stated value; the source's arrow sat at 3% while the label said 2.4%.
5. Define every qualitative label ("Low (<1%)") before it goes on a slide.
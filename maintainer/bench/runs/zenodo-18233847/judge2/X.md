# Cost-benefit analysis of PLA sorting: board deck

## Part 1: The deck

### Slide 1
title:   PLA sorting pays only above 2.4% of MRF input; target streams that reach it
so_what: Approve PLA sorting only for input streams at or above the 2.4% break-even share.
layout:  2-4 boxes
body:    - Break-even: PLA must reach 2.4% of MRF input before sorting is net positive.
         - Below break-even, net result is negative: -€906/t at 0.12% PLA, -€170/t at 1%.
         - At 3% PLA and above, net result is positive: +€83/t to +€198/t.
         - PLA is unlikely to disturb PET recycling at current market share. [DATA NEEDED: current PLA share of the PET stream, with source and date]
chart:   none
chart_data: none
callout: Break-even: 2.4% PLA at MRF input
numbers: 2.4% | % of MRF input | break-even share | period not stated in source; -€906/t | €/t | net result | 0.12% PLA; -€170/t | €/t | net result | 1% PLA; +€83/t | €/t | net result | 3% PLA; +€198/t | €/t | net result | 20% PLA
source:  Zenodo record 18233847 (2026-01-13), slides 3 and 5
notes:   Sorting PLA makes money only when it is at least 2.4% of the MRF input. Below that, every tonne sorted loses money, so we should target the streams that reach the threshold.

### Slide 2
title:   Sorting loses up to €906/t below 2.4% PLA and nets €83–198/t above it
so_what: The business case depends on reaching the break-even share; below it, sorting destroys value per tonne.
layout:  chart+callout
body:    - Net result per tonne by PLA share at MRF input.
         - Below 2.4%: -€906/t (0.12%), -€486/t (0.41%), -€170/t (1%).
         - At 3% and above: +€83/t to +€198/t; gains flatten above 10%.
         - Revenue and total cost behind the chart are not in the source. [DATA NEEDED: revenue and total cost, €/t, by PLA share]
chart:   line; x=PLA share at MRF input; y=net result (€/t); highlight=break-even at 2.4% (accent marker, only highlight); labels=direct data labels, no legend
chart_data: type=line; unit=€/t; x=0.12%,0.41%,1%,3%,5%,10%,15%,20%; Net result=-906,-486,-170,83,149,142,180,198
callout: Break-even at 2.4% PLA
numbers: -€906/t | €/t | net result | 0.12% PLA; -€486/t | €/t | net result | 0.41% PLA; -€170/t | €/t | net result | 1% PLA; +€83/t | €/t | net result | 3% PLA; +€198/t | €/t | net result | 20% PLA; 2.4% | % of MRF input | break-even
source:  Zenodo record 18233847 (2026-01-13), slide 3 chart (values from chart data labels)
notes:   Below 2.4 percent, each tonne of PLA sorted loses money, and the loss is largest at the lowest shares. Above the break-even, the gain is modest: between €83 and €198 per tonne.

### Slide 3
title:   A 75,000 tpa sorting plant costs €40.5M in capex, including 10% contingency
so_what: Equipment is about a quarter of the capital cost; installation and indirect items account for most of it.
layout:  chart+callout
body:    - Equipment (24 NIR sorters): €10.6M, 26% of total.
         - Installation, buildings, engineering and other indirect items: €26.2M. Total investment cost (TIC) is €36.9M.
         - Contingency (10% of TIC): €3.7M.
         - Annualised capex: €4.2M per year. [DATA NEEDED: discount rate and asset life used for annualisation]
chart:   waterfall; highlight=total (€40.5M); labels=direct values
chart_data: type=waterfall; unit=€M; Equipment=10.6; Installation and indirect=+26.2; Contingency=+3.7; Total=40.5
callout: €40.5M total capex
numbers: €40.5M | €M | total capex incl. contingency | cost-basis year [DATA NEEDED]; €10.6M | €M | equipment | cost-basis year [DATA NEEDED]; €26.2M | €M | installation and indirect; €36.9M | €M | total investment cost (TIC); €3.7M | €M | contingency, 10% of TIC; €4.2M | €M per year | annualised capex; 75,000 tpa | tonnes per year | plant capacity; 26% | % of total | equipment share
source:  Zenodo record 18233847 (2026-01-13), slide 1 CAPEX table. Cost factors as cited there: Peters (2003), Lang (1948), Cimpan et al. (2016a), industrial reference.
notes:   The modelled plant needs about €40.5 million of capital. Equipment is about a quarter of that; the rest is installation, site work and contingency.

### Slide 4
title:   Labour (€2.8M) and maintenance (€2.4M) are the two largest quantified running costs
so_what: Labour and maintenance set the running-cost base; three cost lines still lack quantities, so total opex is not yet available.
layout:  table
body:    - Labour: 50 employees × €56,250 per year = €2.8M per year
         - Repair and maintenance: 6.5% of TIC = €2.4M per year
         - Insurance: 2% of TIC = €0.7M per year
         - Electricity: €0.162/kWh × [DATA NEEDED: annual kWh]
         - Fuel: €1,600/m³ × [DATA NEEDED: annual m³]
         - Disposal: €140/t × [DATA NEEDED: residue tonnes per year]
chart:   none
chart_data: none [DATA NEEDED: annual electricity, fuel and disposal quantities]
callout: Total opex: [DATA NEEDED]
numbers: €2.8M | €M per year | labour | 50 employees at €56,250; €2.4M | €M per year | maintenance | 6.5% of TIC €36.9M; €0.7M | €M per year | insurance | 2% of TIC; €0.162/kWh | € per kWh | electricity price; €1,600/m³ | € per m³ | fuel price; €140/t | € per tonne | disposal cost; ±25% | % | sensitivity range on cost parameters
source:  Zenodo record 18233847 (2026-01-13), slide 2. Labour and maintenance: industrial reference and expert judgement. Fuel and disposal: Cimpan et al. (2016a). Costs are country- and case-specific. [DATA NEEDED: country and case]
notes:   Labour and maintenance lead the running costs we can quantify. Electricity, fuel and disposal need quantities before we can total opex, and all cost lines are tested at ±25%.

### Slide 5
title:   Sorted PLA price and disposal cost are the high-sensitivity drivers at ±25%
so_what: Before any decision, the assumptions for sorted PLA price and residue disposal cost need the most scrutiny.
layout:  2-4 boxes
body:    - Sorted PLA price: high sensitivity when varied ±25%.
         - Disposal cost for sorting residue: high sensitivity when varied ±25%.
         - Labour cost: low sensitivity below 1% PLA.
         - Break-even shift for each driver at ±25%: [DATA NEEDED: percentage-point change in break-even share]
chart:   none [DATA NEEDED: break-even shift for each driver]
chart_data: none
callout: Sorted PLA price and disposal cost drive the result
numbers: ±25% | % | change in each cost parameter; <1% | % PLA | range where labour cost is low sensitivity; 2.4% | % of MRF input | break-even share
source:  Zenodo record 18233847 (2026-01-13), slide 4 sensitivity panels
notes:   Two drivers matter most: the price we get for sorted PLA and the cost of disposing of the residue. Labour cost has low sensitivity below 1% PLA.

### Slide 6
title:   At current market share, PLA is unlikely to disturb PET recycling
so_what: PET recycling is not at material risk at today's PLA share; the conclusion holds only while that share stays at its current level.
layout:  text
body:    - The source concludes PLA is unlikely to disturb PET recycling under the current market share.
         - Current PLA market share: [DATA NEEDED: PLA share of the relevant plastic stream, with year and source]
         - Share at which PET recycling would be disturbed: [DATA NEEDED: threshold share and basis]
         - Profitability of sorted PLA also depends on sorted-PLA market demand and landfill or incineration gate fees. [DATA NEEDED: current values, with source and date]
chart:   none
chart_data: none
callout: none
numbers: none quantified in source
source:  Zenodo record 18233847 (2026-01-13), slide 5
notes:   PLA is unlikely to hurt PET recycling at today's share. We need the current share figure to show this with numbers.

### Slide 7
title:   Restrict PLA sorting to MRF streams that reach 2.4% PLA
so_what: The board should approve sorting only where the input stream reaches the break-even share, and only with the cost and return confirmed.
layout:  table
body:    - Decision and scope: [DATA NEEDED: what the board approves, and which streams qualify]
         - Cost and return: €40.5M capex for 75,000 tpa (modelled); opex [DATA NEEDED]; net result +€83/t to +€198/t above 2.4% PLA; annual € return [DATA NEEDED]
         - Timing and owner: [DATA NEEDED: decision date, start date, accountable owner]
         - Main risk: sorted PLA price and disposal cost, both high-sensitivity at ±25%
chart:   none
chart_data: none
callout: €40.5M capex; threshold 2.4% PLA
numbers: €40.5M | €M | total capex incl. contingency | cost-basis year [DATA NEEDED]; 75,000 tpa | tonnes per year | modelled capacity; 2.4% | % of MRF input | break-even share; +€83/t to +€198/t | €/t | net result above break-even
source:  Zenodo record 18233847 (2026-01-13), slides 1, 3, 4 and 5
notes:   We are asking the board to fund PLA sorting only where the stream reaches 2.4 percent PLA. The modelled plant costs €40.5 million in capex. The main risk is the price of sorted PLA and the disposal cost.

## Part 2: Presenter note

**Opening line:** PLA sorting only pays when PLA is at least 2.4% of the MRF input, so we should target only the streams that reach that level.

**Three key points**
1. Break-even is 2.4% PLA at MRF input; below it, every tonne sorted loses money (-€906/t at 0.12%).
2. The modelled plant costs €40.5M in capex; labour (€2.8M a year) and maintenance (€2.4M a year) lead the running costs we can quantify.
3. Sorted PLA price and disposal cost are the high-sensitivity risks at ±25%.

**Ask:** Restrict PLA sorting to MRF streams at or above 2.4% PLA. [DATA NEEDED: the amount to approve, the owner, and the start date]

**Likely board questions**
1. What is our PLA share today? Not in source. [DATA NEEDED: current PLA share]
2. What is the annual return? Net result per tonne is shown (+€83/t to +€198/t above break-even), but annual € return is not. [DATA NEEDED: annual return and payback]
3. What if sorted PLA prices fall? Price is a high-sensitivity driver at ±25%; the break-even shift is not quantified. [DATA NEEDED: break-even shift]

## Part 3: Working notes

**Gate summary**
- Gate A (storyline): FAIL on the missing decision and ask in the source; fixed by putting the recommendation on slide 1 and adding an ask slide. PASS with one open item: decision owner.
- Gate B (numbers): FAIL on source errors (see below); fixed in the deck. PASS on the ledger after the fixes, pending author confirmation of the two corrections.
- Gate C (format): PASS against the defaults. No user template was supplied.
- Process note: the three gates were run inline by one reviewer, not as separate fresh-context subagents. A fresh review of this deck would be worth doing before it goes to the board.

**Assumptions**
- Audience is a board; the decision is whether to invest in PLA sorting. The recommendation (restrict to streams at or above 2.4%) is my reading of the break-even result, not a decision stated in the source. Confirm it.
- Currency is € throughout; cost-basis year is not stated.
- Net result is shown with positive = benefit. The source chart is labelled "Net PLA sorting cost" but its values are positive above 2.4%, so the label is inconsistent with the sign.
- "Low (<1%): Labour cost" on the source sensitivity slide is read as low sensitivity below 1% PLA.
- The 2.4% break-even is taken from the source. Interpolating the chart (-170 at 1%, +83 at 3%) gives about 2.3%, consistent with 2.4% given the curve's shape.

**Corrections to the source (please confirm)**
1. Headline "40.6 M" on slide 1 does not match the table. TIC €36,860,075 + contingency €3,686,008 = €40,546,083, which rounds to €40.5M. The deck uses €40.5M.
2. Electricity is labelled "€0.162/kW" but the formula uses kWh. The deck uses €0.162/kWh.
3. The equipment-share line items sum to €36,860,076 against a stated TIC of €36,860,075 (€1 rounding); no effect on the deck.

**Checks passed**
- All 12 percentage lines on the CAPEX slide reproduce from the €10,622,500 equipment base (e.g. 45% = €4,780,125; 12.5% = €1,327,813).
- Labour: 50 × €56,250 = €2,812,500.
- Maintenance: 6.5% × €36,860,075 = €2,395,905.
- Insurance: 2% × €36,860,075 = €737,202 (€737,201.50 rounded).
- Annualised capex €4,224,087 is about 10.4% of €40,546,083; the annuity basis is not given.
- Equipment share: €10,622,500 / €40,546,083 = 26.2%.

**Open issues**
1. Decision, owner, amount, start date and expected annual € return (slides 1, 7; presenter note).
2. Current PLA share and the threshold at which PET recycling is disturbed (slide 6).
3. Revenue and total-cost values behind the slide 2 chart.
4. Break-even shift for each sensitivity driver at ±25% (slide 5).
5. Annual electricity (kWh), fuel (m³) and residue (t) quantities, and total opex (slide 4).
6. Country and case for the cost basis (slide 4).
7. Discount rate and asset life for annualised capex (slide 3).
8. Cost-basis year for all € values.
9. Confirm the €40.5M vs €40.6M headline (correction 1).
10. Confirm electricity unit €/kWh (correction 2).
11. Confirm the sign convention and rename the chart axis or series if needed (slide 2).
12. Check the 10% point (€142/t) against the 5% point (€149/t); it is lower, which may be a reading error or real.
13. Confirm the meaning of the sensitivity heading "Low (<1%)" (slide 5).

**Number ledger** (every number in the deck)

| Number | Unit | Metric | Period | Source | Check |
|---|---|---|---|---|---|
| 2.4% | % of MRF input | break-even PLA share | not stated | Slides 3, 5 | Interpolation ~2.3%, consistent |
| -€906/t, -€486/t, -€170/t | €/t | net result | not stated | Slide 3 chart labels | Read from chart |
| +€83/t, +€149/t, +€142/t, +€180/t, +€198/t | €/t | net result | not stated | Slide 3 chart labels | 10% point is lower than 5%; open issue 12 |
| €10.6M | €M | equipment cost | not stated | Slide 1 | €10,622,500 |
| €26.2M | €M | installation and indirect | not stated | Slide 1 | TIC − equipment = €26,237,575 |
| €36.9M | €M | TIC | not stated | Slide 1 | €36,860,075 |
| €3.7M | €M | contingency, 10% of TIC | not stated | Slide 1 | €3,686,008 |
| €40.5M | €M | total capex | not stated | Slide 1 | €40,546,083; headline says 40.6 M (correction 1) |
| €4.2M | €M per year | annualised capex | not stated | Slide 1 | €4,224,087; basis missing |
| 26% | % | equipment share | not stated | Derived | €10.62M / €40.55M = 26.2% |
| 75,000 tpa | t per year | capacity | not stated | Slide 1 headline | Source value |
| 24 | sorters | NIR sorters | not stated | Slide 1 headline | Source value |
| 50 employees, €56,250 | persons, €/yr | labour | not stated | Slide 2 | 50 × €56,250 = €2,812,500 |
| €2.8M | €M per year | labour | not stated | Slide 2 | €2,812,500 |
| 6.5%, €2.4M | % of TIC, €M per year | maintenance | not stated | Slide 2 | 6.5% × €36,860,075 = €2,395,905 |
| 2%, €0.7M | % of TIC, €M per year | insurance | not stated | Slide 2 | 2% × €36,860,075 = €737,202 |
| €0.162/kWh | €/kWh | electricity price | not stated | Slide 2 | Unit corrected from €/kW (correction 2) |
| €1,600/m³ | €/m³ | fuel price | not stated | Slide 2 | Source value |
| €140/t | €/t | disposal cost | not stated | Slide 2 | Source value |
| ±25% | % | sensitivity range | not stated | Slides 2, 4 | Source value |
| <1% | % PLA | labour low-sensitivity band | not stated | Slide 4 | Interpreted (open issue 13) |
| 10% | % of TIC | contingency | not stated | Slide 1 | Source value |
| 12.5%, 40%, 39%, 33%, 45%, 20%, 17%, 7%, 6%, 5%, 10% | % of equipment | CAPEX factors | not stated | Slide 1 | All reproduce from €10,622,500 |

# Board deck: PV end-of-life materials and circular economy

## Part 1: The deck

### Slide 1 (new): Executive summary
```
title:   Projected European PV waste reaches 4.5–5.4 Mt by 2040; silicon and glass recovery must grow
so_what: Approve silicon and glass recovery as the priority for European PV waste strategy; the ask and open data are on slide 6.
layout:  2-4 boxes
body:    - Volume: projected cumulative end-of-life waste rises from 0.19–0.84 Mt (2030) to 4.5–5.4 Mt (2040).
         - Silicon: diamond-wire kerf is projected to overtake slurry kerf by 2023 and is higher quality.
         - Value: slurry-kerf recycling is uneconomic at €1–2/kg target costs; glass and silicon reuse have room to improve. [DATA NEEDED: glass recovery value evidence]
         - Ask: [DATA NEEDED: budget, return, owner, start date]
chart:   none
chart_data: none
callout: 4.5–5.4 Mt projected cumulative end-of-life PV waste in Europe by 2040
numbers: 0.19 Mt | cumulative end-of-life waste, α=10 | Europe, 2030 | projection
         0.84 Mt | cumulative end-of-life waste, α=5.4 | Europe, 2030 | projection
         4.5 Mt | cumulative end-of-life waste, α=10 | Europe, 2040 | projection
         5.4 Mt | cumulative end-of-life waste, α=5.4 | Europe, 2040 | projection
         €1–2/kg | target cost for slurry-kerf recycling | not dated
source:  Zenodo record 815889 (record date 2017-06-08), original pp. 18, 9; 2030–2040 values are projections from that 2017 study
notes:   PV waste arrives first in Europe. By 2040 cumulative end-of-life volumes reach 4.5–5.4 Mt, and the value we can recover is in silicon and glass.
```

### Slide 2 (was slide 1): Where PV waste arrives
```
title:   PV waste arrives first in Europe, where only the EU legally regulates recycling
so_what: Europe will face PV waste first, and manufacturers do not yet use recycled material systematically.
layout:  2-4 boxes
body:    - Growing wave: PV waste is expected globally, starting in Europe where PV was first installed. [DATA NEEDED: global volumes and timing by region]
         - Regulation: PV waste recycling is legally regulated only in the EU.
         - Materials: solutions are needed to recycle all valuable materials; PV manufacturers do not yet use recycled materials systematically.
chart:   none
chart_data: none
callout: none
numbers: none
source:  Zenodo record 815889 (2017-06-08), original p. 2
notes:   Europe is first and the only regulated market, so recycling capacity and demand will show up there first.
```

### Slide 3 (was slide 4): Cumulative waste volumes
```
title:   Projected cumulative European PV waste rises 6–24× from 2030 to 2040, so plan capacity now
so_what: Plan on the 2040 range now, and narrow the slope-factor uncertainty as collection data arrive.
layout:  chart+callout
body:    - The slope factor is uncertain: α=5.4 and α=10 give very different totals. Better collection data will narrow the range.
         - Premature module replacement within solar plants brings waste forward, adding volume before end of life.
chart:   slope; unit=Mt cumulative; x=2030,2040; α=5.4 vs α=10; highlight=α=5.4 line (upper case); labels=values at each point
chart_data: type=slope; unit=Mt (projected cumulative end-of-life PV waste, Europe); x=2030,2040; α=5.4=0.84>5.40; α=10=0.19>4.50
callout: 6× (α=5.4) to 24× (α=10) projected growth in cumulative waste, 2030 to 2040
numbers: 0.84 Mt | cumulative end-of-life waste, α=5.4 | Europe, 2030 | projection
         0.19 Mt | cumulative end-of-life waste, α=10 | Europe, 2030 | projection
         5.4 Mt | cumulative end-of-life waste, α=5.4 | Europe, 2040 | projection
         4.5 Mt | cumulative end-of-life waste, α=10 | Europe, 2040 | projection
         6× | 5.40 ÷ 0.84 = 6.4 | growth 2030–2040, α=5.4
         24× | 4.50 ÷ 0.19 = 23.7 | growth 2030–2040, α=10
source:  Zenodo record 815889 (2017-06-08), original p. 18; model source not stated on slide [DATA NEEDED: source and date of the waste model]
notes:   The range is wide because of the slope factor. Plan on the 2040 range now, and update it as collection data come in.
```

### Slide 4 (was slide 2): Silicon material flows
```
title:   46% of input polysilicon reaches modules; upstream kerf losses are the recovery target
so_what: Only 46% reaches modules; the rest is recycled or lost, so kerf recovery is the lever.
layout:  steps
body:    - Polysilicon to ingot: closed-loop block-cutting recycling today is 22%.
         - Wafering: of wafering input, 55% becomes wafers and 45% becomes kerf waste. [DATA NEEDED: confirm the 55% split is a yield, and its basis]
         - Modules: 0.36 × I (36% of ingot) ends in modules; end-of-life panels and early loss feed the PV waste stream.
chart:   none
chart_data: none
callout: 46% of input polysilicon becomes modules
numbers: 46% | polysilicon converted to modules | 0.36 ÷ 0.78 = 46.2% | flow
         36% | ingot converted to modules | 0.36 ÷ 1.00 | flow
         22% | block-cutting closed-loop recycling | today | flow diagram
         45% | wafering kerf waste | of wafering input | flow diagram
         55% | converted to wafers | of wafering input | flow diagram
source:  Zenodo record 815889 (2017-06-08), original p. 7; time period not stated on slide [DATA NEEDED: year of flow data]
notes:   This is where silicon goes. Kerf is the main recoverable stream, and the next slide shows its value.
```

### Slide 5 (was slide 3): Silicon kerf: diamond wire overtakes slurry
```
title:   Diamond-wire kerf is projected to overtake slurry kerf by 2023, raising silicon recycling value
so_what: Focus silicon recovery on diamond-wire kerf; slurry-kerf recycling does not pay at current target costs.
layout:  chart+callout
body:    - CABRISS analysis: recycling slurry kerf is uneconomic; target costs are only €1–2/kg given the low-quality silicon metal produced.
         - Industry trends point to diamond-wire kerf growing at the expense of slurry kerf.
         - Diamond-wire kerf is higher in quality and value, which improves silicon recycling.
chart:   line; unit=kt (thousand tonnes); x=2015,2016,2018,2020,2023,2026 (plotted at actual years); series=Slurry-based, Diamond wire; highlight=Diamond wire (accent); labels=2023 values
chart_data: type=line; unit=kt, approximate (read from chart, ±2 kt); x=2015,2016,2018,2020,2023,2026; Slurry-based=97,88,79,70,46,36; Diamond wire=14,23,32,41,66,76
callout: By 2023, diamond-wire kerf ~66 kt vs slurry ~46 kt (projected, approx.)
numbers: ~66 kt | diamond-wire kerf | global, constant 54-GW production | 2023 | projection, approx. from chart
         ~46 kt | slurry-based kerf | global, constant 54-GW production | 2023 | projection, approx. from chart
         4× | wafering vs block-cutting kerf volume | flow basis | p. 7 calc: 0.45 × 0.7 = 0.315 I vs 0.08 I, ratio 3.9
         €1–2/kg | target cost, slurry-kerf recycling | not dated
         54 GW | constant production scenario | chart basis
source:  Zenodo record 815889 (2017-06-08), original p. 9; CEA estimates based on ITRPV figures (as stated on slide). [DATA NEEDED: underlying CEA/ITRPV table to replace approximate chart values]
notes:   Slurry kerf is shrinking and does not pay today. Diamond-wire kerf is projected to grow, and its higher-quality silicon is where the recovery value is.
```

### Slide 6 (was slide 5): Decision
```
title:   Approve silicon and glass recovery as the priority for European PV waste strategy
so_what: Approve the priority now; release funding when the cost, return and timing data below are confirmed.
layout:  table
body:    | Item | Detail |
         | What | Prioritise diamond-wire kerf and glass recovery from end-of-life PV |
         | How much | [DATA NEEDED: budget, €] |
         | Return | [DATA NEEDED: recovered value of glass and silicon, € per tonne] |
         | When | [DATA NEEDED: start date and milestones; projected cumulative waste 0.19–0.84 Mt by 2030] |
         | Who | [DATA NEEDED: owner and funder] |
         | Main risk | Lower European PV production shrinks kerf supply; waste timing is uncertain |
chart:   none
chart_data: none
callout: none
numbers: 0.19–0.84 Mt | cumulative end-of-life waste | Europe | 2030 | projection (timing reference)
source:  Zenodo record 815889 (2017-06-08), original pp. 24, 9, 18
notes:   We are asking for a priority, not a budget line. The return and timing numbers are needed before we release money.
```

---

## Part 2: Presenter note

**Opening line:** PV waste is coming first to Europe. By 2040, projected cumulative end-of-life volumes reach 4.5–5.4 Mt, and the value we can recover is in silicon and glass.

**Three key points**
1. Projected volume grows 6–24× from 2030 to 2040, depending on the slope factor.
2. Diamond-wire kerf is projected to overtake slurry kerf by 2023; slurry-kerf recycling is uneconomic at €1–2/kg.
3. Glass and silicon reuse have room to improve, and manufacturers do not yet use recycled material systematically.

**The ask:** approve silicon and glass recovery as the priority. [DATA NEEDED: how much, return, when, who] Main risk: lower European PV production shrinks the kerf supply, and the waste timing is uncertain.

**Likely board questions**
1. *Which number do we plan on?* The study gives a 4.5–5.4 Mt range for 2040 and does not name a base case. [DATA NEEDED: base-case slope factor]
2. *Does silicon recovery pay?* Slurry kerf does not at €1–2/kg targets. Diamond-wire kerf has higher value, but the source gives no recovery economics. [DATA NEEDED: recovered value per tonne and cost]
3. *Are these projections still valid?* The study is dated 2017. The 2020 values are now in the past, and the 2026 kerf points are model estimates. [DATA NEEDED: current end-of-life panel data by country]

---

## Part 3: Working notes

**Gate summary**
- Gate A (storyline): FAIL in the input (no executive summary, no decision at the end). Fixed by adding slide 1 and making slide 6 the decision. Re-checked: PASS.
- Gate B (numbers): PASS. Every calculation is in the ledger below. Kerf chart values are approximate and flagged. The 4× kerf factor is reproduced from the p. 7 flow (ratio 3.9, stated as 4× in the source).
- Gate C (format): PASS on text rules (sentence case, one accent, source line on every slide). Template fonts and layout were not supplied, so the design rules must be applied in the template.

**Assumptions**
- Board decision: endorse silicon and glass recovery as the priority. Funding details are not in the source.
- The source is a 2017 research deck (CABRISS, EU-funded). Its 2030 and 2040 values are projections.
- Slide order changed: the input's slide 1 is now slide 2, and so on. An executive summary is added as slide 1.
- Reading of p. 7: the 55% and 45% sum to 100% of wafering input, so the 55% is read as wafering yield to wafers, not a slurry-recycling recovery rate. This needs confirming.

**Open issues**
1. Data vintage: the study is from 2017, and today is 2026. The 2020 values are historical, and the kerf chart values are estimates. Updated collection data is needed.
2. Flow reconciliation (p. 7): 0.7 × 0.55 = 0.385 I of wafers against 0.36 I reaching modules. The 0.025 I gap (about 7%) is plausibly cell-stage loss but is not shown on the slide.
3. The waste-model source for the table on original p. 18 is not stated.
4. Slide 2 "global" wave has no volume figure.
5. Europe totals on p. 18 include countries not shown. Country sums are lower than the Europe totals (2040, α=5.4: 4.54 Mt vs 5.40 Mt; 2016 early loss: 2,950 t vs 3,500 t). This is plausible but not stated.
6. The glass value claim rests on the original conclusions only; no figure is on the slides.

**[DATA NEEDED] list**
- Budget (€), return (€/t glass and silicon), start date and milestones, owner and funder (slides 1, 6)
- Evidence for glass recovery value (slide 1)
- Global PV waste volumes and timing by region (slide 2)
- Base-case slope factor and source/date of the waste model (slides 1, 3, presenter note)
- Exact kerf volumes from the CEA/ITRPV table (slide 5)
- Basis of the 55% wafering split (slide 4)
- Year of the silicon flow data (slide 4)
- Current end-of-life panel data by country (presenter note)

**Number ledger**

| Number | Unit | Metric | Period | Source | Check |
|---|---|---|---|---|---|
| 0.19 Mt | Mt | cumulative EoL waste, Europe, α=10 | 2030 | p. 18 | Table value (190 000 t) |
| 0.84 Mt | Mt | cumulative EoL waste, Europe, α=5.4 | 2030 | p. 18 | Table value (840 000 t) |
| 4.5 Mt | Mt | cumulative EoL waste, Europe, α=10 | 2040 | p. 18 | Table value (4 500 000 t) |
| 5.4 Mt | Mt | cumulative EoL waste, Europe, α=5.4 | 2040 | p. 18 | Table value (5 400 000 t) |
| 6× | ratio | 2040 ÷ 2030, α=5.4 | 2030–2040 | calc | 5.40 ÷ 0.84 = 6.43 |
| 24× | ratio | 2040 ÷ 2030, α=10 | 2030–2040 | calc | 4.50 ÷ 0.19 = 23.7 |
| 46% | share | polysilicon to modules | flow | p. 7 | 0.36 ÷ 0.78 = 46.2% |
| 36% | share | ingot to modules | flow | p. 7 | 0.36 ÷ 1.00 = 36% |
| 0.78 + 0.22 | × I | poly-Si split | flow | p. 7 | = 1.00 × I, ties |
| 0.45 + 0.55 | share | wafering input split | flow | p. 7 | = 100%, ties |
| 0.7 × 0.55 | × I | wafers from wafering | flow | p. 7 | = 0.385 I vs 0.36 I to modules; gap flagged |
| 4× | ratio | wafering kerf vs block-cutting kerf | flow basis | p. 7, p. 9 | 0.7 × 0.45 = 0.315 I ÷ 0.08 I = 3.9; source says 4× |
| ~66 / ~46 kt | kt | diamond-wire / slurry kerf | 2023 | p. 9 | Approx. from chart; crossover between 2020 and 2023 |
| €1–2/kg | €/kg | target cost, slurry-kerf recycling | not dated | p. 9 | Source text |
| 54 GW | GW | constant production scenario | chart basis | p. 9 | Source text |
| 3,500 t / 2,000 t / 192 t | t | 2016 early loss / EoL α=5.4 / EoL α=10 | 2016 | p. 18 | Europe totals; countries sum lower, flagged above |
| 2,600 t / 28,300 t | t | yearly EoL, α=10 / α=5.4 | 2020 | p. 18 | Table values; not used in titles |

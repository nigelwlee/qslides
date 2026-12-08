## The deck

Assumptions, which you can redirect: pre-read board paper; six main slides plus two appendix slides; the source has no decision, so the ask is built from its conclusions and the board must confirm it. The deck's data is from a 2017 study.

### Slide 1: Executive summary
```
title:        Projected European PV panel waste reaches 4.5–5.4 Mt by 2040, so recovery needs planning now
label:        Decision requested: approve planning for glass and silicon recovery. [DATA NEEDED: budget, expected return, start date, accountable owner]
so_what:      Approve recovery planning now, ahead of the 2030–2040 rise in panel waste.
relationship: reasons under one claim
pattern:      pillars
focal:        Volume pillar
visual:
  - top: Recovery needs planning now: volume rises, material value is recoverable, and manufacturer demand is not yet systematic
  - pillar: Volume | Cumulative panel waste in Europe: 0.19–0.84 Mt in 2030, 4.5–5.4 Mt in 2040 (2017 projection) | focal
  - pillar: Value | Only 46% of input polysilicon becomes modules; diamond-wire kerf is the better reuse prospect
  - pillar: Barrier | Manufacturers do not systematically use recycled material; only the EU legally regulates PV recycling
side:         none
chart_data:   none
numbers:      4.5–5.4 | Mt | cumulative panel waste, Europe | 2040 | 4,500,000 and 5,400,000 t ÷ 1,000,000 (p.18)
              0.19–0.84 | Mt | cumulative panel waste, Europe | 2030 | 190,000 and 840,000 t ÷ 1,000,000 (p.18)
              46% | % | polysilicon → modules | 2017 process | 0.36 I ÷ 0.78 I = 46% (p.7)
source:       CABRISS deck, Zenodo 815889 (2017-06-08), pp. 2, 7, 9, 18, 24. All volumes are 2017 projections.
notes:        "Europe's PV panel waste is projected to grow sharply to 2040. We need to decide now how to recover glass and silicon." Then the three pillars, then the ask. The ask cannot be costed from this source.
```

### Slide 2: Barriers
```
title:        PV makers do not systematically use recycled material; only the EU legally regulates recycling
label:        Barriers to recovery, as stated in the source (p. 2)
so_what:      Recovered material needs buyers in manufacturing; the source shows no systematic demand yet.
relationship: reasons under one claim
pattern:      pillars
focal:        Demand pillar
visual:
  - top: Recycled material has no systematic market today, and recycling rules cover only the EU
  - pillar: Demand | Manufacturers do not systematically use recycled materials | focal | image=zenodo-815889/slide-1.png
  - pillar: Rules | PV waste recycling is legally regulated only in the EU
  - pillar: Volume | A growing wave of PV waste is expected globally, starting in Europe
side:         none
chart_data:   none
numbers:      none
source:       CABRISS deck p. 2 (Zenodo 815889, 2017). The EU-only rule is the source's statement; see working notes.
notes:        "Systematically" is the source's word; do not read it as "never". The volume case is on slide 3.
```

### Slide 3: Volume
```
title:        Projected cumulative panel waste in Europe rises 6–24× from 2030 to 2040
label:        Cumulative end-of-life panel waste, Europe, Mt; 2017 projection for two slope factors (α)
so_what:      Size recovery capacity for 2040 volumes, not today's, and refine α as national data arrive.
relationship: change over time
pattern:      chart
focal:        α=5.4 line (the higher case in both years)
visual:
  - line: α=5.4 | 0.84 → 5.4 Mt, 2030→2040 | focal
  - line: α=10 | 0.19 → 4.5 Mt, 2030→2040
side:
  - Range: two slope-factor cases, not a confidence band. The source does not define α.
  - Early loss: in 2016, early-loss panels (3,500 t) exceed end-of-life panels (2,000 t at α=5.4), Europe.
  - Data age: 2017 projection. [DATA NEEDED: updated national collection data]
chart_data:   type=line; unit=Mt; highlight=α=5.4; x=2030,2040; α=5.4=0.84,5.4; α=10=0.19,4.5; cagr=2030>2040:+20%
numbers:      6× | multiple | α=5.4, 2030→2040 | 5.4 ÷ 0.84 = 6.4 (p.18)
              24× | multiple | α=10, 2030→2040 | 4.5 ÷ 0.19 = 23.7 (p.18)
              +20%/yr | CAGR | α=5.4, 2030→2040 | (5.4 ÷ 0.84)^(1/10) − 1 = 20.4%
              +37%/yr | CAGR | α=10, 2030→2040 | (4.5 ÷ 0.19)^(1/10) − 1 = 37.2%
              3,500 t | t | Europe early loss | 2016 | p.18
              2,000 t | t | Europe end-of-life, α=5.4 | 2016 | p.18
source:       CABRISS deck p. 18, "Yearly and cumulative panel waste volumes in Europe for two slope factors (tonnes)"; 2017 projection.
notes:        The gap between the two cases is the uncertainty that national collection data can narrow. The 2020 column is left out because the source's header grouping is unclear (appendix A2).
```

### Slide 4: Value in silicon
```
title:        Only 46% of input polysilicon ends up in modules; process losses are the recovery target
label:        Polysilicon to modules, 2017 process flow; I = ingot tonnes
so_what:      The source sees the most room to add value in silicon reuse; start there.
relationship: one number that matters
pattern:      big-number
focal:        46%
visual:
  - number: 46% | of input polysilicon becomes modules | focal
  - compare: 0.36 I modules ÷ 0.78 I polysilicon
  - line: The other 54% goes to recycling loops or waste streams (flow diagram, appendix A1)
side:         none
chart_data:   none
numbers:      46% | % | polysilicon → modules | 2017 | 0.36 ÷ 0.78 = 46.2% (p.7)
              36% | % | ingot → modules | 2017 | 0.36 ÷ 1.00 = 36% (p.7)
              22% | % | polysilicon → ingot, recycling loop | 2017 | 0.22 I; 0.78 + 0.22 = 1.00 I (p.7)
              54% | % | not converted to modules | 2017 | 1 − 0.46 (p.7)
source:       CABRISS deck p. 7, "Silicon PV life cycle and material flows" (2017). Shares 8%, 45% and 55% have no stated basis; see appendix A1.
notes:        Under half of the polysilicon ends up in panels. The remaining 54% is where the source points for recovery. The flow diagram is in the appendix because its labels are dense.
```

### Slide 5: Silicon kerf
```
title:        Slurry kerf recycling looks uneconomic; diamond-wire kerf is the better prospect
label:        Silicon wafering kerf at constant 54 GW production; cost in €/kg; volume in kilotonnes (axis label to confirm)
so_what:      On current economics, direct kerf reuse effort to diamond-wire kerf, not slurry kerf.
relationship: choices against criteria (two linked points)
pattern:      panels
focal:        Panel 2 (diamond-wire)
visual:
  - panel: 1 | Slurry kerf recycling is uneconomic
    - stat: €1–2/kg | target cost for slurry-kerf recycling, given low-quality silicon metal | 1–2
  - panel: 2 | Diamond-wire kerf grows at slurry kerf's expense | focal
    how: [DATA NEEDED: printed annual kerf volumes, slurry vs diamond wire, 2015–2026, from the CEA/ITRPV source table. The chart on p. 9 has no data labels.]
side:
  - Scale: wafering kerf is 4× block-cutting kerf (source text; basis not shown)
  - Quality: diamond-wire kerf is of higher quality and value, per the source
  - Forecast: volumes after 2017 are forecasts
chart_data:   none [DATA NEEDED: printed annual kerf volumes for both series, from CEA/ITRPV]
numbers:      €1–2/kg | €/kg | target cost, slurry-kerf recycling | 2017 analysis (p.9)
              4× | factor | wafering vs block-cutting kerf volume | source text (p.9)
source:       CABRISS deck p. 9, "CABRISS waste streams: silicon kerf"; chart source "CEA estimates based on ITRPV figures".
notes:        The chart shows diamond wire rising and slurry falling. We do not quote the crossover year, because the values are not printed and must be read from the image.
```

### Slide 6: The decision
```
title:        Approve glass and silicon recovery planning now, ahead of the 2030–2040 volume rise
label:        Decision requested today. The source gives no costs or owner.
so_what:      Board decides today whether to start recovery planning; funding follows costed options.
relationship: decision (ask fields)
pattern:      text-rows
focal:        What
visual:
  - row: What | Plan recovery of glass and silicon from end-of-life PV panels, starting with diamond-wire kerf | focal
  - row: How much | [DATA NEEDED: budget for planning and first phase]
  - row: Return | [DATA NEEDED: expected recovered value. The source gives only the €1–2/kg slurry-kerf target cost.]
  - row: When | [DATA NEEDED: start date and milestones. Volumes rise from 0.19–0.84 Mt (2030) to 4.5–5.4 Mt (2040).]
  - row: Who | [DATA NEEDED: accountable owner]
  - row: Main risk | Loss of PV production in Europe has a negative knock-on effect on silicon kerf reuse (source p. 24)
side:         none
chart_data:   none
numbers:      0.19–0.84 Mt | Mt | cumulative Europe waste | 2030 | p.18
              4.5–5.4 Mt | Mt | cumulative Europe waste | 2040 | p.18
source:       CABRISS deck p. 24 (conclusions), pp. 9 and 18.
notes:        Closing line: "Decision: approve planning now, and return with costed options by [DATA NEEDED: date]." The glass claim in the source (p. 24) has no supporting data in this deck.
```

### Appendix A1: Silicon flow
```
title:        Appendix: modules get 0.36 I of 0.78 I polysilicon; three shares lack a stated basis
label:        Source p. 7 flow values; I = ingot tonnes
pattern:      table
header:       Stage | Flow | Check or note
row:          Poly-Si → ingot | 0.78 I in; 0.22 I back via block-cutting recycling | 22% closed loop; 0.78 + 0.22 = 1.00 I
row:          Ingot → wafers | I → 0.7 I | wafering
row:          Wafers → modules | 0.7 I → 0.36 I | 0.36 ÷ 0.7 = 51% of wafers
row:          Modules | 0.36 I | 36% of ingot; 46% of polysilicon
row:          Unexplained | 8%, 45%, 55% conv. | [DATA NEEDED: basis for each share]
source:       CABRISS deck p. 7 (2017). image=zenodo-815889/slide-2.png
```

### Appendix A2: Volume by country
```
title:        Appendix: Germany, Italy, UK, France and Spain make up 84% of 2040 Europe waste (α=5.4)
label:        Panel waste, tonnes, by country and slope factor (α); 2017 projection
pattern:      table (Europe row highlighted)
header:       Country | 2016 early loss | 2016 EoL α=5.4 | 2016 EoL α=10 | 2020 α=5.4 | 2020 α=10 | 2030 α=5.4 | 2030 α=10 | 2040 α=5.4 | 2040 α=10
row:          Germany | 690 | 1,370 | 110 | 17,800 | 1,670 | 427,000 | 121,000 | 2,300,000 | 2,100,000
row:          Italy | 300 | 160 | 20 | 3,200 | 270 | 142,000 | 20,800 | 1,000,000 | 860,000
row:          UK | 1,420 | 10 | 0 | 310 | 1 | 40,000 | 2,700 | 490,000 | 250,000
row:          France | 510 | 60 | 10 | 1,040 | 110 | 47,000 | 7,100 | 410,000 | 280,000
row:          Spain | 30 | 190 | 1 | 3,000 | 60 | 73,500 | 19,300 | 340,000 | 360,000
row (Europe): Europe | 3,500 | 2,000 | 192 | 28,300 | 2,600 | 840,000 | 190,000 | 5,400,000 | 4,500,000
source:       CABRISS deck p. 18 (2017). The source's header groups 2020 under "Cumulative" but labels it "End of life"; confirm whether 2020 is yearly or cumulative. The 84% = 4.54 M ÷ 5.40 M (α=5.4, 2040).
```

## Presenter note
- **Opening line:** "Europe's PV panel waste is projected to grow sharply to 2040. We need to decide now how to recover glass and silicon."
- **Three key points:** (1) Volume: 0.19–0.84 Mt in 2030 rising to 4.5–5.4 Mt in 2040 (2017 projection). (2) Value: under half of polysilicon ends up in modules; diamond-wire kerf is the better prospect. (3) Barrier: manufacturers do not systematically use recycled material, and only the EU legally regulates recycling.
- **Ask:** approve recovery planning now. Budget, return, timing and owner are not in the source and must be supplied before the board can approve funding.
- **Likely board questions:**
  - *Why trust 2017 projections?* They are the only projections in the source. Updated national data is needed [DATA NEEDED].
  - *What is α?* The slope factor for panel failure. The source does not define it or say which case is more likely [DATA NEEDED].
  - *What does it cost?* [DATA NEEDED]
  - *Why act before 2030?* The source's own projection shows volume rising after 2030, with no cost comparison yet.

## Working notes

**Gate summary:** A: PASS after one fix round. B: blocking findings found and fixed (below); quant and fact re-checked by reading. C: PASS. Not run with separate checker agents; I did the hat reviews in one pass.

| Slide | Gate | Severity | Issue | Fix |
|---|---|---|---|---|
| Source titles 1, 3, 4 | A (title) | fix | Topic titles ("PV waste – challenge…") | Rewritten as action titles |
| Kerf | A (title) | blocking | Source says "suggests"; a flat "is uneconomic" would overclaim | Title uses "looks" |
| Exec | A (editor) | fix | No decision in governing thought | Decision stated; ask has DATA NEEDED |
| Deck | A (editor) | fix | Source has no key points or ask | Built volume / value / barrier; ask from conclusions |
| Kerf chart | B (chart, fact) | blocking | Values read from image (ESTIMATED); "crossover year" implied | Removed; chart marked DATA NEEDED |
| Volume, all | B (fact) | blocking | 2017 projections, deck dated Dec 2026, presented as current | Every figure labelled "2017 projection"; update requested |
| Volume | B (quant) | blocking | α undefined; "4.5–5.4 Mt" could read as a confidence band | Explained as two cases, not a band |
| Flow | B (fact) | fix | 8%, 45%, 55% have no stated basis | Excluded from main slide; in A1 with DATA NEEDED |
| Flow | B (fact) | fix | "Factor of 4" has no shown backing | Labelled source text; DATA NEEDED |
| Volume table | B (fact) | fix | 2020 column grouped under "Cumulative" | 2020 left off main chart; flagged in A2 |
| Barriers | C (fact) | fix | EU-only rule and "first installed" are source assertions | Flagged UNVERIFIED (below) |

**Quant checks (by calculation):** 0.36 ÷ 0.78 = 46.2% ✓. 0.78 + 0.22 = 1.00 ✓. Europe ≥ sum of five listed countries in all 9 columns ✓ (2040 α=5.4: 4.54 M ≤ 5.40 M). Multiples 5.4 ÷ 0.84 = 6.4 and 4.5 ÷ 0.19 = 23.7 ✓. Title "6–24×" rounds these ✓. Ending: the board cannot act on the ask yet, so the "what, how much, return, when, who, risk" check is **not met** (open).

**Assumptions:** pre-read; six main slides (length not given); decision inferred from the source's conclusions; highlight on α=5.4 is my choice (upper case, keeps both lines visible); accent = focal and so-what only.

**Open issues:**
- Ask fields (budget, return, timing, owner) cannot be filled from the source.
- Volumes are 2017 projections; no update in the source.
- α is undefined.
- Kerf chart values are not printed.
- Basis of 8%, 45%, 55% unknown.
- Glass-value claim (source p. 24) has no data.

**DATA NEEDED:** decision budget and owner; expected return; start date; updated national collection volumes; definition of α and its likelihood; printed annual kerf volumes (slurry vs diamond wire); basis of €1–2/kg; basis of "factor of 4"; basis of 8%, 45%, 55%; whether 2020 is yearly or cumulative; glass recovery value.

**UNVERIFIED (not checked; no web access here):**
- "PV waste recycling is legally regulated only in the EU" (source p. 2). Check against current legislation before the board sees slide 2.
- "PV was first installed in Europe" (source p. 2).
- The WEEE and Cradle to Cradle logos are not used as evidence.

**Number ledger:**

| Number | Unit | Metric | Period | Source | Calc |
|---|---|---|---|---|---|
| 4.5–5.4 Mt | Mt | Cumulative panel waste, Europe | 2040 | p.18 | 4.5 M and 5.4 M t |
| 0.19–0.84 Mt | Mt | Same | 2030 | p.18 | 0.19 M and 0.84 M t |
| 6×, 24× | multiple | Growth 2030→2040 | — | p.18 | 6.4; 23.7 |
| +20%, +37% per year | % CAGR | Same | 2030→2040 | p.18 | 20.4%; 37.2% |
| 3,500 t vs 2,000 t | t | Europe 2016 early loss vs EoL α=5.4 | 2016 | p.18 | — |
| 46% | % | Polysilicon → modules | 2017 process | p.7 | 0.36 ÷ 0.78 |
| 36% | % | Ingot → modules | 2017 process | p.7 | 0.36 ÷ 1.00 |
| 22% | % | Polysilicon → ingot loop | 2017 process | p.7 | 0.22 I |
| 54% | % | Not converted to modules | 2017 process | p.7 | 1 − 0.46 |
| 4× | factor | Wafering vs block-cutting kerf | 2017 | p.9 | Source text, unshown |
| €1–2/kg | €/kg | Target cost, slurry-kerf recycling | 2017 | p.9 | Source text |
| 84% | % | Five listed countries, Europe 2040 | 2040, α=5.4 | p.18 | 4.54 M ÷ 5.40 M |

## Lessons (paste into the next deck)
1. Check the source's date before using any forecast as current; label projections with their year.
2. Never build numbers from chart images; use printed values or write DATA NEEDED.
3. Check table column headers against their totals before titling a slide.
4. When the source has no decision, write the ask as explicit DATA NEEDED fields rather than filling them in.
5. Match title verbs to the source's own hedges ("suggests" → "looks").
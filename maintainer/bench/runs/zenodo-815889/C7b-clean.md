Read QUARTERMASTER.md, the input and all five slide images (the images are in `zenodo-815889/`, not the path `input.md` lists). No length or decision was given, so I assumed a board decision on PV recycling, a 5-slide main deck with an appendix, and a pre-read. The source is a 2017 study, so every projection carries its date.

## Deck

**Main deck**

### Slide 1
```
title:        Europe should scope PV recycling now: waste could grow over sixfold by 2040
label:        Exec summary. Europe, 2017 projections
so_what:      Board decides: commission a silicon-kerf recycling case now, before waste scales after 2030.
relationship: Answer first (governing thought)
pattern:      pillars
focal:        Volume pillar (the "sixfold" number)
visual:
  - top: Scope PV recycling now: waste grows after 2030 and arrives early
  - pillar: Volume | Cumulative waste rises 6.4x from 2030 to 2040 (α=5.4); 23.7x at α=10
  - pillar: Timing | Early loss already exceeds end-of-life waste: 3,500 vs 2,000 tonnes (2016)
  - pillar: Value | Slurry kerf looks uneconomic at €1–2/kg target; diamond-wire kerf expected to grow | focal
side:         none
chart_data:   none
numbers:      6.4x | multiple | Europe cumulative waste 2030→2040, α=5.4 | 2030–2040 | 5,400,000 ÷ 840,000 = 6.43
              23.7x | multiple | same, α=10 | 2030–2040 | 4,500,000 ÷ 190,000 = 23.7
              3,500 vs 2,000 | tonnes | Europe early loss vs end-of-life, α=5.4 | 2016 | printed
              €1–2/kg | target cost | slurry kerf recycling | printed
source:       Zenodo 815889 (2017), p. 18 (table), p. 9 (kerf), CABRISS/CEA
notes:        These are 2017 projections, not current measurements. Update before the board sees them: [DATA NEEDED: current European waste collection data]. α (slope factor) is the source's term; [DATA NEEDED: its definition].
```

### Slide 2
```
title:        A 2017 projection sees cumulative European PV waste rising over sixfold from 2030 to 2040
label:        Cumulative end-of-life panel waste, Europe, tonnes (slope factor α=5.4)
so_what:      Waste volume rises steeply after 2030, so recycling capacity must be planned before then.
relationship: Change over time
pattern:      chart (column, ≤8 periods)
focal:        2040 bar
visual:
  - chart: Europe cumulative waste, α=5.4 | 2020–2040 | 2040 bar in accent
side:
  - At α=10, 2040 is 4.5 million tonnes, 17% below α=5.4: head | scope range
  - Growth from 2030 is steep under both slope factors: head | 6.4x and 23.7x
  - Projection predates current data: head | [DATA NEEDED: updated waste projection]
chart_data:   type=column; unit=tonnes; highlight=2040; diff=2030>2040:+543%; 2020=28300; 2030=840000; 2040=5400000
numbers:      28,300 | tonnes | Europe cumulative, α=5.4 | 2020 | printed
              840,000 | tonnes | same | 2030 | printed
              5,400,000 | tonnes | same | 2040 | printed
              +543% | growth | 2030→2040 | (5,400,000 − 840,000) ÷ 840,000 = 5.43
              4,500,000 | tonnes | Europe cumulative, α=10 | 2040 | printed
              −17% | change | α=10 vs α=5.4, 2040 | (4,500,000 − 5,400,000) ÷ 5,400,000 = −16.7%
              23.7x | multiple | α=10, 2030→2040 | 4,500,000 ÷ 190,000 = 23.7
source:       Zenodo 815889 (2017), p. 18 (table), Europe row
notes:        These are modelled cumulative figures, not measured waste. The listed countries do not sum to the Europe total (e.g. 2040 α=5.4: 4.54M vs 5.4M); the rest is not itemised [DATA NEEDED: other countries].
```

### Slide 3
```
title:        Prematurely replaced panels already outweigh end-of-life waste: 3,500 vs 2,000 tonnes (2016)
label:        Europe panel waste in 2016, tonnes, by type
so_what:      Recycling capacity is needed earlier than end-of-life curves alone suggest.
relationship: Ranking
pattern:      chart (bar, sorted)
focal:        Early loss bar
visual:
  - chart: 2016 Europe panel waste by type | 3 bars | Early loss bar in accent
side:
  - Early loss is the premature replacement the source describes: head | source p. 18
  - Replacement while plants still run brings waste forward: head | source p. 18
  - Country spread is wide: UK 1,420 early loss vs 10 end-of-life (α=5.4): head | printed
chart_data:   type=bar; unit=tonnes; highlight=Early loss; Early loss=3500; End of life, slope 5.4=2000; End of life, slope 10=192
numbers:      3,500 | tonnes | Europe early loss | 2016 | printed
              2,000 | tonnes | Europe end-of-life, α=5.4 | 2016 | printed
              192 | tonnes | Europe end-of-life, α=10 | 2016 | printed
              1,420 vs 10 | tonnes | UK early loss vs end-of-life, α=5.4 | 2016 | printed
source:       Zenodo 815889 (2017), p. 18, 2016 columns
notes:        We read "early loss" as the source's "premature replacement". [DATA NEEDED: confirm definition with source authors.]
```

### Slide 4
```
title:        Silicon recovery should target diamond-wire kerf, which is expected to gain volume and value
label:        Silicon kerf from wafering: two types and their outlook
so_what:      Target diamond-wire kerf; slurry kerf looks uneconomic at a €1–2/kg target cost.
relationship: Reasons under one claim
pattern:      pillars
focal:        Diamond-wire pillar
visual:
  - top: Silicon recovery should target diamond-wire kerf
  - pillar: Slurry kerf | CABRISS analysis suggests recycling is uneconomic: target cost only €1–2/kg for low-quality silicon
  - pillar: Diamond-wire kerf | Industry trends suggest volume grows at slurry's expense | focal
  - pillar: Value | Quality and value of silicon kerf expected to be higher
side:         none
chart_data:   none [DATA NEEDED: printed kerf volumes (kt) and recovery cost and resale value per kg; source chart values are estimates, not printed]
numbers:      €1–2/kg | target cost | slurry kerf recycling | printed
source:       Zenodo 815889 (2017), p. 9; kerf chart: CEA estimates based on ITRPV figures
notes:        Wafering kerf is 4x block-cutting kerf (printed). We have not compared kerf value with recovery cost: [DATA NEEDED].
```

### Slide 5
```
title:        Commission a silicon-kerf recycling case before end-of-life volumes scale after 2030
label:        Decision requested
so_what:      Board approves the case work now; funding decision by [DATA NEEDED: date].
relationship: Ask
pattern:      text-rows
focal:        What row
visual:
  - row: What | Commission a business case for silicon-kerf recycling | focal
  - row: How much | [DATA NEEDED: budget for case work]
  - row: Return | [DATA NEEDED: expected value recovered, or payback]
  - row: When | [DATA NEEDED: start and decision dates]; waste rises after 2030 (source projection)
  - row: Who | [DATA NEEDED: accountable owner]
  - row: Main risk | Loss of European PV production has a negative knock-on effect (source; not quantified)
side:         none
chart_data:   none
numbers:      2030 | year | start of steep growth in source projection | p. 18
source:       Zenodo 815889 (2017), p. 18 and p. 24 (conclusions)
notes:        Likely board questions: is the 2017 data still valid? Is glass worth a case too? Glass value is not quantified in the source [DATA NEEDED].
```

**Appendix**

### Slide A1
```
title:        Expected PV waste wave starts in Europe, the only region with legal recycling rules (2017)
label:        Context from the source
relationship: Situation (SCR)
pattern:      text-rows
focal:        Rules row
visual:
  - row: Waste wave | Expected globally, starting in Europe where PV was first installed
  - row: Rules | PV recycling legally regulated only in the EU (2017 source; 2026 status UNVERIFIED) | focal
  - row: Practice | Manufacturers do not yet systematically use recycled materials
  - row: Need | Solutions to recycle all valuable materials are needed
side:         none
chart_data:   none
numbers:      none
source:       Zenodo 815889 (2017), p. 2
notes:        Regulatory status is from a 2017 source and is UNVERIFIED for 2026.
```

### Slide A2
```
title:        About 46% of input polysilicon reaches modules, so recovering the rest matters
label:        Silicon PV life cycle, 2017 source (I = [DATA NEEDED: definition of I])
relationship: Parts of a total
pattern:      text-rows
focal:        Calculation row
visual:
  - row: Input | 0.78 × I tonnes polysilicon
  - row: Modules | 0.36 × I tonnes reach back-end processing (36% of ingot) | 
  - row: Calculation | 0.36 ÷ 0.78 = 46%, matches the printed 46% | focal
  - row: Recycling today | Closed-loop block cutting 22%; slurry recycling 55% to wafers (diagram)
side:         none
chart_data:   none
numbers:      46% | share | polysilicon to modules | 0.36 ÷ 0.78 = 46.2%
source:       Zenodo 815889 (2017), p. 7
notes:        Diagram values are shown as printed. Flow values are not drawn.
```

### Slide A3
```
title:        Wafering kerf is four times block-cutting kerf, and diamond-wire kerf is growing
label:        Global silicon wafering kerf at constant 54 GW production (values not printed)
relationship: Trend
pattern:      text-rows (with source image)
focal:        Trend row
visual:
  - row: Ratio | Wafering kerf volume is 4x block-cutting kerf (printed)
  - row: Trend | Source chart: slurry kerf falls, diamond-wire kerf rises, 2015–2026 | focal | image=zenodo-815889/slide-3.png
side:         none
chart_data:   none [DATA NEEDED: printed values behind the source kerf chart]
numbers:      4x | ratio | wafering vs block-cutting kerf | printed
source:       Zenodo 815889 (2017), p. 9; CEA estimates based on ITRPV figures
notes:        Chart values are estimates and cannot be redrawn as data.
```

### Slide A4
```
title:        Europe's 2040 cumulative panel waste is 4.5–5.4 million tonnes, depending on slope factor
label:        Panel waste by country, tonnes (2017 projection)
relationship: Exact values
pattern:      table
focal:        Europe row
visual:
  - header: Country | 2016 early loss | 2030 cumulative, α=5.4 | 2040 cumulative, α=5.4 | 2040 cumulative, α=10
  - row: Germany | 690 | 427,000 | 2,300,000 | 2,100,000
  - row: Italy | 300 | 142,000 | 1,000,000 | 860,000
  - row: UK | 1,420 | 40,000 | 490,000 | 250,000
  - row: France | 510 | 47,000 | 410,000 | 280,000
  - row: Spain | 30 | 73,500 | 340,000 | 360,000 | [DATA NEEDED: confirm; printed α=10 exceeds α=5.4 here, unlike every other row]
  - row: Europe | 3,500 | 840,000 | 5,400,000 | 4,500,000 | focal
side:         none
chart_data:   none
numbers:      all values printed in source p. 18; Spain 2040 flagged
source:       Zenodo 815889 (2017), p. 18
notes:        Listed countries do not sum to the Europe row; other countries are not itemised.
```

### Slide A5
```
title:        Value gains depend on glass and silicon reuse; falling European PV output is a risk
label:        Conclusions from the source
relationship: Implications
pattern:      text-rows
focal:        Risk row
visual:
  - row: Value | Considerable room to improve value of end-of-life materials, especially glass and silicon reuse
  - row: Data | Future collection data will refine the timing of end-of-life waste
  - row: Silicon kerf | Promising reuse inside and outside PV, as above
  - row: Risk | Loss of European PV production has a negative knock-on effect | focal
side:         none
chart_data:   none
numbers:      none
source:       Zenodo 815889 (2017), p. 24
notes:        The source does not quantify the glass opportunity [DATA NEEDED].
```

## Presenter note

- **Opening line:** "Waste from European PV could grow over sixfold by 2040, and some of it arrives early. We need a case for silicon recycling before it does."
- **Three key points:** (1) Volume: cumulative waste rises 6.4x from 2030 to 2040 (2017 projection). (2) Timing: early loss already exceeds end-of-life waste (3,500 vs 2,000 tonnes, 2016). (3) Value: diamond-wire kerf is the better silicon stream; slurry kerf looks uneconomic at €1–2/kg.
- **Ask:** commission a silicon-kerf recycling case now. Budget, return, dates, owner: [DATA NEEDED].
- **Likely board questions:**
  - *Is 2017 still valid?* Not verified. Update before use.
  - *What about glass?* The source gives no glass number. [DATA NEEDED]
  - *What does recycling cost versus kerf value?* Not in the source. [DATA NEEDED]
  - *Why does Spain's 2040 α=10 exceed α=5.4?* Flagged for source check.

## Working notes

**Gate summary:**
- **Gate A (story):** FAIL, fixed in one round. Blocking: the source's "suggests" became "is uneconomic" (overclaim); the deck had no decision, so I added the ask. Editor check: pass after fixes.
- **Gate B (words + evidence):** FAIL, fixed in one round. Blocking: kerf chart values are estimates, so I did not redraw them (`chart_data: none`). Blocking: Spain 2040 α=10 (360,000) exceeds α=5.4 (340,000); flagged, not corrected. Quant: 46% (0.36 ÷ 0.78) checks; +543%, −17%, 6.4x and 23.7x checked.
- **Gate C (polish):** pass. Each main slide has one focal, one pattern and a source line.

**Findings on the input deck:**

| Slide | Severity | Issue | Fix |
|---|---|---|---|
| All | blocking | Topic titles, not action titles | Rewritten |
| 3 (orig.) | blocking | "Uneconomic" stated as fact; source says "suggests" | "Looks uneconomic" |
| 4 (orig.) | blocking | Spain 2040 α=10 > α=5.4, unlike other rows | Flagged |
| All | blocking | 2017 data presented undated | Date in every title/source line |
| 2 (orig.) | fix | Kerf chart not drawable from printed numbers | `chart_data: none` |
| 5 (orig.) | fix | No decision or ask | Added ask slide |

**Assumptions:**
- Board decides on PV recycling in Europe.
- 5 main slides plus appendix; pre-read.
- Source data used as printed, dated 2017.
- "Early loss" equals the source's "premature replacement."
- Numbers in comma format; "Mt" avoided.

**Open questions for you** (brief questions I could not ask first):
1. Who decides, and what decision exactly?
2. What budget, return and owner are available?
3. Is this a pre-read or live, and do you want 5 or 7 main slides?
4. Can we get updated 2026 waste data to replace the 2017 projections?

**[DATA NEEDED] list:** budget; return; funding date; owner; current waste data; printed kerf values and recovery/resale costs; glass value; definitions of α and I; other countries in Europe total; Spain 2040 confirmation; updated projection.

**UNVERIFIED:** 2026 status of EU-only PV recycling rules (source is 2017). I had no web check and did not confirm it from memory.

**Number ledger:**

| Number | Unit | Metric | Period | Source / calc |
|---|---|---|---|---|
| 28,300 / 840,000 / 5,400,000 | t | Europe cumulative, α=5.4 | 2020/2030/2040 | p. 18 |
| 4,500,000 | t | Europe cumulative, α=10 | 2040 | p. 18 |
| 190,000 | t | Europe cumulative, α=10 | 2030 | p. 18 |
| 6.4x / 23.7x | multiple | 2030→2040 | α=5.4 / α=10 | 5.40M/0.84M; 4.5M/0.19M |
| +543% | % | growth 2030→2040, α=5.4 | | (5.4M−0.84M)/0.84M |
| −17% | % | 2040, α=10 vs α=5.4 | | (4.5M−5.4M)/5.4M |
| 3,500 / 2,000 / 192 | t | Europe 2016 early loss / EoL α=5.4 / EoL α=10 | 2016 | p. 18 |
| 46% | % | polysilicon to modules | | 0.36/0.78 |
| 4x | ratio | wafering vs block-cutting kerf | | p. 9 (printed) |
| €1–2/kg | € | slurry kerf target cost | | p. 9 (printed) |

**Lessons for next deck:**
1. Rewrite every topic title as an action title before building; the input deck failed this on all five slides.
2. Never redraw a chart from values read off an image; show the image and flag the gap.
3. Stamp the study year on titles and source lines for any dated projection.
4. Check table rows against stated totals and trends before building (the Spain 2040 row failed this).
5. Every ask needs what, how much, return, when, who and main risk; use DATA NEEDED for the gaps.

Paste these lessons in with the next deck.
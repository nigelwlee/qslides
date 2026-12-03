**Status:** The deck is restructured for a board, but it is not decision-ready until the `[DATA NEEDED]` items are filled. The biggest gaps are the budget, return, owner and start date. The source is also from 2017, so its forecasts need a caveat.

**Assumptions** (you didn't answer the brief questions): the decision is whether to prioritise recovery streams. The deck is a pre-read (≤80 words per slide). The main deck has 4 slides, with 4 appendix slides. Main-deck length is below the 5–7 default because only two key points have evidence in the source. A value-levers point is in the appendix until its numbers exist.

---

## The deck

### Slide 1
title:        Prioritise panel and diamond-wire recovery; defer slurry-kerf recycling, which CABRISS suggests is uneconomic
so_what:      Approve the two priorities. The budget and owner are still missing.
relationship: Summary of the governing thought
pattern:      text-rows
focal:        Ask row
visual:
  - row: Situation | Only the EU regulates PV waste recycling; manufacturers do not systematically use recycled material.
  - row: Complication | Europe's cumulative end-of-life panel waste is forecast to rise from 0.19–0.84 Mt (2030) to 4.5–5.4 Mt (2040).
  - row: Silicon | Diamond-wire kerf is projected to grow; slurry-kerf recycling looks uneconomic at €1–2/kg target costs.
  - row: Ask | Approve panel and diamond-wire recovery as priorities, subject to budget and owner. | focal
side:         none
chart_data:   none
numbers:      0.19–0.84 Mt | tonnes, Europe cumulative EoL panel waste | 2030 | α=10 to α=5.4 (190,000 t; 840,000 t)
              4.5–5.4 Mt | same | 2040 | α=10 to α=5.4 (4,500,000 t; 5,400,000 t)
              €1–2/kg | target cost, slurry-kerf recycling | — | source slide 9 text
source:       CABRISS, Zenodo 815889 (2017-06-08), slides 1, 3, 9, 18
notes:        The slurry-kerf finding is CABRISS's own analysis, not a settled result. The board can ask for the cost model.

### Slide 2
title:        Europe's end-of-life panel waste is forecast to rise 6–24× from 2030 to 2040
so_what:      Plan recovery capacity for the 2030s. The forecast depends on the slope factor, so validate it before committing capital.
relationship: Change between two points
pattern:      before-after
focal:        After: 2040 values
visual:
  - before: 2030 cumulative | 0.19–0.84 Mt
  - after: 2040 cumulative | 4.5–5.4 Mt | focal
  - change: 6–24× | low = α=5.4 case (6.4×); high = α=10 case (23.7×)
side:
  - Slope factor: α=10 gives the low case; α=5.4 gives the high case.
  - Premature replacement: adds panel waste, not quantified in the source.
  - 2016 and 2020 yearly values not used; they are past forecasts.
chart_data:   none
numbers:      190,000 t | Europe cumulative EoL panel waste | 2030 | α=10 (slide 18)
              840,000 t | same | 2030 | α=5.4
              4,500,000 t | same | 2040 | α=10
              5,400,000 t | same | 2040 | α=5.4
              6.4× | growth 2030→2040 | α=5.4 | 5,400,000 ÷ 840,000 = 6.43
              23.7× | growth 2030→2040 | α=10 | 4,500,000 ÷ 190,000 = 23.7
label:        Cumulative end-of-life panel waste, Europe (Mt); range spans slope factor α=10 (low) to α=5.4 (high)
source:       CABRISS, Zenodo 815889, slide 18 (cumulative columns, Europe row). Model source not stated [DATA NEEDED].
notes:        The range comes from two slope-factor scenarios, not from observed data. Premature replacement would add to these figures.

### Slide 3
title:        CABRISS suggests slurry-kerf recycling is uneconomic; focus on diamond-wire kerf
so_what:      Put recovery effort into diamond-wire kerf. On current analysis, slurry-kerf recycling does not pay.
relationship: Reasons under one claim
pattern:      pillars
focal:        Diamond-wire pillar
visual:
  - top: Focus recovery on diamond-wire kerf
  - pillar: Volume | Wafering kerf is 4× block-cutting kerf, and finer in granularity
  - pillar: Slurry kerf | Recycling looks uneconomic: target cost only €1–2/kg
  - pillar: Diamond-wire kerf | Volumes projected to grow at slurry's expense; quality and value projected higher | focal
side:         none
chart_data:   none [DATA NEEDED: printed values for the slide 9 kerf chart. The chart values are estimates read from the image, so they are not used.]
numbers:      4× | wafering kerf vs block-cutting kerf volume | not stated | source text ("exceeds … by a factor of 4")
              €1–2/kg | target recycling cost, slurry kerf | not stated | source text
source:       CABRISS, Zenodo 815889, slide 9 (text; chart: CEA estimates based on ITRPV figures)
notes:        The chart shows slurry kerf falling and diamond-wire kerf rising, 2015–2026, at constant 54 GW production. Its values are not printed in the extract. The 8% and 45% silicon-waste shares on source slide 7 do not reconcile with the 4× factor (45 ÷ 8 = 5.6), so they are excluded [DATA NEEDED: basis].

### Slide 4
title:        Approve panel and diamond-wire recovery as priorities, subject to budget and owner
so_what:      The board sets the priorities now. Budget, owner and timing become conditions of approval.
relationship: Summary of the ask (no scored options)
pattern:      text-rows
focal:        What row
visual:
  - row: What | Prioritise end-of-life panel and diamond-wire kerf recovery; defer slurry-kerf recycling. | focal
  - row: How much | [DATA NEEDED: budget for the priority programme]
  - row: Return | [DATA NEEDED: value recovered per year and payback period]
  - row: When | [DATA NEEDED: start date and milestones]
  - row: Who | [DATA NEEDED: accountable owner]
  - row: Main risk | Waste forecasts come from a 2017 model with an undefined slope factor α.
side:         none
chart_data:   none
numbers:      none new (see slide 2)
source:       Slides 1–3 of this deck; CABRISS, Zenodo 815889
notes:        Likely board questions: (1) How firm is 6–24×? (2) What does it cost and return? (3) Is 2017 data still valid? (4) What if European PV production shrinks? Question 4 is a source conclusion with no figures (see A1).

### Appendix A1
title:        CABRISS concludes panels have considerable room to add value, mainly in glass and silicon
so_what:      The value case is the source's conclusion without numbers. Quantify it before using it for investment.
relationship: Claim needing evidence
pattern:      text-rows
focal:        Glass row
visual:
  - row: Glass | Value improvement claimed. [DATA NEEDED: value per tonne, current vs improved] | focal
  - row: Silicon reuse | Reuse of kerf inside and outside PV is "promising." [DATA NEEDED: volumes and value]
  - row: European production | Loss of PV production in Europe would have a negative knock-on effect. [DATA NEEDED: size of effect]
  - row: Timing | Collection data over the next few years should refine waste timing. [DATA NEEDED: date of data]
side:         none
chart_data:   none
numbers:      none
source:       CABRISS, Zenodo 815889, slide 5 (conclusions). No supporting figures in the extract.
notes:        Move this back into the main deck once the glass and silicon numbers exist.

### Appendix A2
title:        About 46% of input polysilicon is converted into modules, per CABRISS's flow model
so_what:      Only about half of input silicon reaches modules. Confirm the flow basis before quoting shares.
relationship: Exact values must stay
pattern:      table
focal:        Share row
visual:
  - header: Item | Value | Basis
  - row: Polysilicon input | 0.78 × I tonnes | printed
  - row: Modules output | 0.36 × I | printed ("~0.36 x I")
  - row: Share converted | 46% | calc: 0.36 ÷ 0.78 = 46.2% | focal
  - row: Ingot basis | 36% of ingot | printed (0.36 × I ÷ I)
side:         none
chart_data:   none
numbers:      46% | share of input polysilicon into modules | — | 0.36 ÷ 0.78 = 46.2%
              36% | modules as share of ingot | — | printed
source:       CABRISS, Zenodo 815889, slide 7 (flow diagram and text)
notes:        "I" is the ingot quantity unit used in the diagram. The 8% and 45% kerf shares do not reconcile with the 4× factor; see slide 3 notes.

### Appendix A3
title:        Both slope-factor cases push European cumulative panel waste above 4.5 Mt by 2040
so_what:      The 2040 range holds under both scenarios. The 2030 range is where the scenarios differ most.
relationship: Exact values must stay
pattern:      table
focal:        2040 columns
visual:
  - header: Europe, cumulative EoL panel waste (t) | 2030 α=5.4 | 2030 α=10 | 2040 α=5.4 | 2040 α=10
  - row: Europe total | 840,000 | 190,000 | 5,400,000 | 4,500,000 | focal
side:         none
chart_data:   none
numbers:      840,000 t; 190,000 t; 5,400,000 t; 4,500,000 t | tonnes | cumulative EoL panel waste | 2030, 2040 | source slide 18
source:       CABRISS, Zenodo 815889, slide 18 (country rows are on the same slide)
notes:        Country rows are omitted here. Germany is 2.3 Mt of the 5.4 Mt total at α=5.4 in 2040 (43%).

### Appendix A4
title:        Waste forecasts come from a 2017 model with an undefined slope factor
so_what:      Treat the 2030–2040 figures as a scenario range, not a forecast to bank.
relationship: Caveats
pattern:      text-rows
focal:        Slope factor row
visual:
  - row: Age | Source dated 8 June 2017. Forecasts run to 2040 and are not observed data.
  - row: Slope factor | α=5.4 and α=10 drive the range. [DATA NEEDED: definition and basis of α] | focal
  - row: Premature replacement | Adds panel waste, "brought forward." [DATA NEEDED: quantity]
  - row: Early loss | The "early loss" column is not defined. [DATA NEEDED: confirm it is premature-replacement waste]
  - row: Current law | EU-only PV recycling rules are UNVERIFIED for 2026.
  - row: Model source | [DATA NEEDED: who produced the slide 18 table]
side:         none
chart_data:   none
numbers:      none
source:       CABRISS, Zenodo 815889 (2017-06-08), slides 1, 4, 18

---

## Presenter note

- **Opening line:** "Europe's end-of-life panel waste rises sharply after 2030. We need to decide where recovery effort goes now."
- **Three key points:** (1) The waste wave: 6–24× from 2030 to 2040 in a 2017 model. (2) Diamond-wire kerf is the better recovery stream; slurry kerf looks uneconomic. (3) Value in glass and silicon is claimed but not yet quantified (appendix).
- **Ask:** Approve panel and diamond-wire recovery as priorities, subject to budget and owner.
- **Likely board questions:** How firm is the 6–24× range? What does the programme cost and return? Is 2017 data still valid? What if European PV production falls?

---

## Working notes

**Gate summary**
- **Gate A (story): FAIL, fixed.** Blocking: key point 3 (value) had no evidence in the source extract. Moved to appendix A1, and its title is attributed to CABRISS. Slurry-kerf title softened to "suggests."
- **Gate B (words and evidence): FAIL, fixed.** Blocking: (a) slide 9 chart values are estimates read off the image, so the chart is removed; (b) the 4× kerf factor and the 8%/45% shares don't reconcile, so the shares are excluded; (c) 2020 values are past forecasts, so only 2030 and 2040 are used. Quant and fact hats re-run on the changed slides: pass.
- **Gate C (polish): PASS with fixes.** Format: one accent, source line and page on each slide. Editor: main deck is 4 slides, below the 5–7 default, for the reason stated above.

**Assumptions:** pre-read; decision is recovery-stream priorities; the 2017 source is current enough to present with caveats (A4).

**Open issues**
- The ask has no budget, return, owner or start date.
- The slide 9 kerf values must come from the printed data table.
- The 4× factor and the 8%/45% shares need a stated common basis.
- The α definition and the source of the slide 18 table are missing.

**DATA NEEDED**
1. Budget, return and payback for the priority programme (slides 1, 4)
2. Start date, milestones and accountable owner (slide 4)
3. Printed values for the slide 9 kerf chart (slide 3)
4. Basis of the 8% and 45% kerf shares, and the meaning of "I" (A2)
5. Definition and basis of α; source of slide 18 table (slide 2, A4)
6. Quantity of premature-replacement waste; meaning of "early loss" (A4)
7. Glass and silicon value per tonne, and size of the European production effect (A1)

**UNVERIFIED**
- "PV waste recycling is legally regulated only in the EU" (2017 claim; check current EU rules).
- "Up to now, PV manufacturers are not systematically using recycled materials" (2017 claim).

**Number ledger**

| Value | Unit | Metric | Period | Source | Check |
|---|---|---|---|---|---|
| 190,000 / 840,000 | t | Europe cumulative EoL panel waste | 2030 (α=10 / α=5.4) | slide 18 | printed |
| 4,500,000 / 5,400,000 | t | same | 2040 (α=10 / α=5.4) | slide 18 | printed |
| 6.4× / 23.7× | × | growth 2030→2040 | α=5.4 / α=10 | derived | 5.4÷0.84; 4.5÷0.19 |
| 6–24× | × | growth range (rounded) | 2030→2040 | derived | from above |
| 46% | % | polysilicon into modules | — | slide 7 | 0.36÷0.78 = 46.2% ✓ |
| 36% | % | modules as share of ingot | — | slide 7 | printed ✓ |
| 4× | × | wafering vs block-cutting kerf | — | slide 9 text | does not reconcile with 45÷8 |
| €1–2/kg | €/kg | target recycling cost, slurry kerf | — | slide 9 text | printed |
| Europe ≥ Σ countries | t | all nine table columns | 2016–2040 | slide 18 | ✓ (each column checked) |

---

## Lessons for the next deck

1. Before Gate A, check that each key point has a number in the source. If not, move it to the appendix.
2. Never chart values read off an image. Ask for the printed table, or show `chart_data: none`.
3. Check forecast years against today's date and label older-model forecasts.
4. Reconcile ratios that appear on two slides (e.g. "4×" vs "45 ÷ 8") before Gate B.

Paste these lessons in with the next deck.

---

**One question to finish:** who is the board and what decision do they face? If you tell me the budget, owner and start date, I will fill slides 1, 4 and A4 directly.
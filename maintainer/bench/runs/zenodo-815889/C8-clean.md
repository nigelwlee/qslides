**Open issues first:** this deck is not yet board-ready. The source has no ask (amount, return, owner, timing), and its figures are 2017 projections, including a 2020 column that is now in the past. I've flagged both as `[DATA NEEDED]`. Everything else below passed my checks.

I ran the process as one builder pass with gate self-checks. I'm not an independent reviewer, so have a second person check Gate B before this goes to the board.

**Assumptions (no answers from you yet):** pre-read, not live; 5 main slides plus 1 appendix (the source has 5 slides); the board's decision is whether to back glass and silicon reuse. That decision is my inference from the source's conclusions, not something the source recommends.

---

### Slide 1
```
title:        Europe's panel waste could reach 4.5–5.4 Mt by 2040; most arrives after 2030
so_what:      Europe should act on glass and silicon reuse before the post-2030 volume arrives.
relationship: Reasons under one claim
pattern:      pillars
focal:        Timing pillar (84–96%)
label:        Cumulative end-of-life panel waste, Europe, tonnes converted to Mt (million tonnes); two slope factors (α)
visual:
  - top: Volume, timing and value behind the recommendation | the ask is on slide 5
  - pillar: Volume | 4.5–5.4 Mt | cumulative Europe panel waste by 2040, α=10 to α=5.4
  - pillar: Timing | 84–96% | of 2040 volume arrives after 2030 | focal
  - pillar: Value | 46% | of input polysilicon becomes modules; glass and silicon reuse has room to add value [DATA NEEDED: value per tonne of recovered glass and silicon]
side:         none
chart_data:   none
numbers:
  - 4.5–5.4 | Mt | cumulative panel waste, Europe, 2040 | printed: 4,500,000 (α=10), 5,400,000 (α=5.4)
  - 84% | share | 2040 volume after 2030, α=5.4 | (5.4 − 0.84) ÷ 5.4 = 84%
  - 96% | share | 2040 volume after 2030, α=10 | (4.5 − 0.19) ÷ 4.5 = 96%
  - 46% | share | polysilicon converted to modules | 0.36 ÷ 0.78 = 46%
source:       CABRISS, Zenodo record 815889 (2017-06-08): original p.2 (challenge), p.7 (silicon flows), p.18 (Europe row of volume table)
notes:        Say it plainly: these are 2017 projections, not measured volumes. Source p.2: PV waste recycling is legally regulated only in the EU (UNVERIFIED, not checked against current regulation). Source p.2: PV manufacturers are not systematically using recycled materials.
```

### Slide 2
```
title:        About 46% of input polysilicon ends up in modules, so silicon recovery matters
so_what:      Most input silicon does not reach a module, so recovering it is a real lever.
relationship: Sequence or method (chain with losses at each step)
pattern:      flow
focal:        Modules step (~0.36 × I)
label:        Silicon PV chain; I = ingot tonnes (source notation)
visual:
  - step: Polysilicon | 0.78 × I tonnes
  - step: Ingot | I tonnes
  - step: Wafers | 0.7 × I
  - step: Modules | ~0.36 × I | focal
takeaway:     46% of polysilicon input reaches modules; the rest leaves as kerf, waste or recycled material.
side:         none
chart_data:   none
numbers:
  - 46% | share | polysilicon to modules | 0.36 ÷ 0.78 = 46%
  - 0.78 × I | tonnes | polysilicon input | printed
  - 0.36 × I | tonnes | modules | printed as ~0.36 × I
  - 0.7 × I | wafers | printed
  - 22%, 55%, 8%, 45% | recycling flow shares | printed on diagram, not on slide [DATA NEEDED: what base each share uses]
source:       CABRISS, Zenodo 815889, original p.7 (silicon life cycle and material flows)
notes:        The source's "36% of the ingot" equals 0.36 × I, which is consistent with the 46% figure. The recycling shares (22%, 55%, 8%, 45%) are left off because the source does not define their base. The source flow diagram is too dense to use as an image, so the chain is redrawn from the printed values.
```

### Slide 3
```
title:        Slurry kerf recycling looks uneconomic, while diamond-wire kerf is expected to be worth more
so_what:      Slurry kerf is the weak recycling stream; diamond-wire kerf is where the value is expected to be.
relationship: Parts of a total, each needing its own evidence
pattern:      panels
focal:        Panel 2: €1–2/kg
label:        Silicon wafering kerf (waste from wafer sawing), per source
visual:
  - panel: 1 | Scale
    - stat: 4× | block-cutting kerf | wafering kerf volume exceeds block-cutting kerf by a factor of 4
  - panel: 2 | Slurry kerf | focal
    - stat: €1–2/kg | target recycling cost | CABRISS analysis: low-quality silicon metal means slurry kerf recycling is uneconomic
  - panel: 3 | Diamond-wire kerf
    - stat: [DATA NEEDED: kerf volumes by year] | grows at slurry's expense | industry trends suggest diamond-wire kerf will grow; chart values not printed in source
side:         none
chart_data:   none [DATA NEEDED: printed kerf volumes by year for slurry and diamond-wire series at constant 54 GW; source shows the chart only, and values read from it would be ESTIMATED]
numbers:
  - 4× | factor | wafering kerf vs block-cutting kerf | printed
  - €1–2/kg | target cost | slurry kerf recycling | printed ("only some €1–2/kg")
  - 54 GW | constant production | kerf volume basis | printed in chart title
source:       CABRISS, Zenodo 815889, original p.9. Chart: CEA estimates based on ITRPV figures. Uneconomic claim: CABRISS analysis.
notes:        Diamond-wire kerf is finer in granularity (source). "Good news for silicon recycling" is the source's view, based on industry trends. Do not read the chart's values aloud; they are not printed.
```

### Slide 4
```
title:        84–96% of Europe's 2040 panel waste arrives after 2030
so_what:      The 2030 base is small (0.19–0.84 Mt), so the window to act is before most of the volume arrives.
relationship: Parts of a total (split at 2030)
pattern:      chart
focal:        After-2030 segment
label:        Cumulative end-of-life panel waste, Europe, Mt (million tonnes); two slope factors (α); 2017 projection
visual:
  - chart: α=5.4 | 0.84 Mt to 2030 + 4.56 Mt after 2030 = 5.4 Mt in 2040 | focal
  - chart: α=10 | 0.19 Mt to 2030 + 4.31 Mt after 2030 = 4.5 Mt in 2040
chart_data:   type=stacked; unit=Mt (cumulative, Europe); highlight=After 2030; x=α=5.4,α=10; To 2030=0.84,0.19; After 2030=4.56,4.31
side:
  - point: Small base: 2030 cumulative is only 0.19–0.84 Mt
  - point: Premature replacement: source says it brings panel waste forward
  - point: Slope factor α: not defined in source [DATA NEEDED: definition and basis for α=5.4 and α=10]
numbers:
  - 84% | share | 2040 volume after 2030, α=5.4 | (5.4 − 0.84) ÷ 5.4 = 84%
  - 96% | share | 2040 volume after 2030, α=10 | (4.5 − 0.19) ÷ 4.5 = 96%
  - 0.84 / 0.19 Mt | cumulative 2030, α=5.4 / α=10 | printed (840,000 and 190,000 t)
  - 5.4 / 4.5 Mt | cumulative 2040, α=5.4 / α=10 | printed (5,400,000 and 4,500,000 t)
source:       CABRISS, Zenodo 815889, original p.18, Europe row (2017 projection)
notes:        The source's 2020 values (28,300 t and 2,600 t) are projections for a year that has passed; they are in the appendix, not here. [DATA NEEDED: actual panel waste volumes 2020–2026 to check the projection]. [DATA NEEDED: base year for the cumulative totals]. The source's conclusions say collection data over the next few years should sharpen the timing estimate.
```

### Slide 5 (the ask)
```
title:        Europe should back glass and silicon reuse before most panel waste arrives after 2030
so_what:      Decide the direction now; amount, owner and return are still missing.
relationship: Ask (decision requested)
pattern:      text-rows
focal:        What row
label:        Decision requested from the board
visual:
  - row: What | Back glass and silicon reuse for end-of-life PV panels (direction from source conclusions)
  - row: How much | [DATA NEEDED: funding amount]
  - row: Return | [DATA NEEDED: value gained, e.g. € per tonne recovered, or tonnes recovered]
  - row: When | Before most volume arrives after 2030 (cumulative 2030: 0.19–0.84 Mt)
  - row: Who | [DATA NEEDED: owner or lead for the decision]
  - row: Main risk | Loss of PV production in Europe; the source says it would have a negative knock-on effect on kerf reuse
chart_data:   none
numbers:
  - 0.19–0.84 | Mt | cumulative 2030 | printed
  - 4.5–5.4 | Mt | cumulative 2040 | printed
source:       CABRISS, Zenodo 815889, original p.24 (conclusions). Ask fields are not in the source.
notes:        Likely board questions: How much will it cost? What return? Are the 2017 projections still valid? Who owns it? Be clear that the recommendation is inferred from the source's conclusions.
```

---

### Appendix A1
```
title:        Germany and Italy hold 73–77% of listed countries' 2040 panel waste
label:        Panel waste by country, tonnes; yearly 2016 and cumulative 2020, 2030, 2040; 2017 projection
pattern:      table
focal:        Germany 2040 row
header:       Country | 2016 early loss | 2016 EoL α=5.4 | 2016 EoL α=10 | 2020 α=5.4 | 2020 α=10 | 2030 α=5.4 | 2030 α=10 | 2040 α=5.4 | 2040 α=10
row:          Germany | 690 | 1,370 | 110 | 17,800 | 1,670 | 427,000 | 121,000 | 2,300,000 | 2,100,000
row:          Italy | 300 | 160 | 20 | 3,200 | 270 | 142,000 | 20,800 | 1,000,000 | 860,000
row:          UK | 1,420 | 10 | 0 | 310 | 1 | 40,000 | 2,700 | 490,000 | 250,000
row:          France | 510 | 60 | 10 | 1,040 | 110 | 47,000 | 7,100 | 410,000 | 280,000
row:          Spain | 30 | 190 | 1 | 3,000 | 60 | 73,500 | 19,300 | 340,000 | 360,000
row:          Europe | 3,500 | 2,000 | 192 | 28,300 | 2,600 | 840,000 | 190,000 | 5,400,000 | 4,500,000
numbers:
  - 73–77% | share | Germany + Italy, 2040, of five listed countries | (2.3 + 1.0) ÷ 4.54 = 73%; (2.1 + 0.86) ÷ 3.85 = 77%
  - Row sums check: listed countries sum to less than Europe in every column (e.g. 2040 α=5.4: 4.54 vs 5.4 Mt)
source:       CABRISS, Zenodo 815889, original p.18 (all values printed)
notes:        The Europe row includes countries not listed; [DATA NEEDED: list of the other countries]. The "early loss" and yearly EoL columns are not defined in the source. The 2020 column is a past-year projection (see slide 4).
```

---

### Presenter note
- **Opening line:** "Europe's end-of-life panel waste could reach 4.5–5.4 million tonnes by 2040, and most of it arrives after 2030. These are 2017 projections, and we need to check them."
- **Three key points:** volume (4.5–5.4 Mt by 2040); timing (84–96% after 2030); value (46% of polysilicon reaches modules; glass and silicon reuse has room to add value).
- **The ask:** back glass and silicon reuse before the post-2030 volume arrives. Amount, return, owner and timing are still `[DATA NEEDED]`.
- **Likely board questions:** How much and what return? Are the 2017 projections still valid? Who owns this? What is the main risk?

### Working notes
**Gate summary**
- **Gate A (story), 1 fix round:** topic titles on all 5 source slides (fix, rewritten). No so-what on source slides 1 and 5 (fix). Slide 3 chart values are not printed, so they cannot be used (blocking, resolved: chart replaced with panels and a DATA NEEDED). No ask in source (open issue).
- **Gate B (words and evidence):** a 2017 projection presented as current, with a 2020 value already past (blocking, resolved: labelled as 2017 projection, 2020 moved to appendix). Europe row checked: listed countries sum below Europe in every column, so it is consistent. All derived figures (46%, 84–96%, 73–77%, 4.5–5.4 Mt) are calculated in `numbers`.
- **Gate C (polish):** no template was supplied, so format rules are applied as a spec only, not checked on screen. Editor pass: the ask does not meet the Final checklist (open).

**Assumptions:** pre-read; 5 main slides + 1 appendix; board decision = recovery of glass and silicon; source dated 2017 treated as projection, not actuals.

**Open issues:** the ask is incomplete (amount, return, owner, timing, which the Final step requires); the 2017 projections need checking against actual 2020–2026 volumes.

**DATA NEEDED**
1. Ask: funding amount, return metric and value, owner, timing.
2. Definition and basis of slope factor α (5.4 and 10).
3. Base year for cumulative totals; definition of "early loss" and yearly EoL columns.
4. Actual panel waste volumes 2020–2026, or an updated projection.
5. Printed kerf volumes by year (source chart only).
6. Value per tonne of recovered glass and silicon (only the €1–2/kg slurry-kerf target cost is given).
7. Base for the recycling shares 22%, 55%, 8%, 45% on slide 2.
8. Countries included in the Europe row beyond the five listed.

**UNVERIFIED:** PV waste recycling is legally regulated only in the EU (source p.2). I haven't checked this against current regulation.

**Number ledger**
| Number | Unit | Metric | Period | Source / calc |
|---|---|---|---|---|
| 4.5–5.4 | Mt | cumulative Europe panel waste | 2040 | p.18 printed |
| 0.84 / 0.19 | Mt | cumulative Europe panel waste | 2030 | p.18 printed |
| 84% / 96% | share | 2040 volume after 2030 | 2030–2040 | (5.4−0.84)/5.4; (4.5−0.19)/4.5 |
| 46% | share | polysilicon to modules | — | 0.36 ÷ 0.78 |
| 73% / 77% | share | DE+IT of listed countries, 2040 | 2040 | 3.3 ÷ 4.54; 2.96 ÷ 3.85 |
| 4× | factor | wafering vs block-cutting kerf | — | printed |
| €1–2/kg | cost | slurry kerf recycling target | — | printed |

**Final checks:** the exec summary stands on its own (titles alone tell the argument). The ask is not complete (see DATA NEEDED).

### Lessons (for your next deck)
1. Write the action title before drafting content: all 5 source slides used topic titles.
2. Check that chart values are printed in the source before planning a chart; estimated values are blocking.
3. Check projection years against today's date at Gate B, and label the source year on the slide.
4. Every deck needs an ask with what, how much, return, when, who and risk; capture these in the brief, not after the build.

---

**Questions for you (to finish the ask):**
1. Who is the board, and who owns the decision?
2. What funding amount, if any, is in scope?
3. Which return measure does the board use?
4. Do you have actual 2020–2026 volumes or an updated projection?
## Part 1: The deck

Main deck: 5 slides (exec summary, volume, silicon kerf, gap, ask). Appendix: 4 slides for detail, caveats and source-only values.

### Slide 1 (exec summary)
```
title:        Pursue silicon kerf and glass recovery: projected panel waste grows 6–24× from 2030
so_what:      Plan recovery now. Waste volume rises under both slope factors, so the case does not depend on which one is right.
relationship: Reasons under one claim
pattern:      pillars
focal:        4.5–5.4 Mt (Volume pillar)
visual:
  - top: Decision: pursue recovery now. Costs and owner are on slide 5.
  - pillar: Volume | 4.5–5.4 Mt | cumulative European panel waste by 2040, projected | focal
  - pillar: Silicon | €1–2/kg | target cost for slurry kerf recycling, judged uneconomic
  - pillar: Gap | [DATA NEEDED: recycled share of PV manufacturing input] | manufacturers did not systematically use recycled materials (2017)
side:         none
chart_data:   none
numbers:      4.5–5.4 Mt | Mt (million t) | cumulative panel waste, Europe | 2040 | printed (slide 18): 4,500,000 t (α=10), 5,400,000 t (α=5.4)
              6–24× | ratio | growth 2030→2040 | calc: 5.4M÷0.84M = 6.4×; 4.5M÷0.19M = 23.7×
              €1–2/kg | €/kg | slurry kerf target cost | printed (slide 9)
source:       CABRISS, Zenodo 815889 (2017-06-08), orig. pp. 9, 18; calculations shown
notes:        Lead with the growth multiple. These are 2017 projections, and the slide must say so. The source gives no figures for glass value.
```

### Slide 2 (volume)
```
title:        Europe's cumulative panel waste is projected to reach 4.5–5.4 Mt by 2040
so_what:      Both slope factors show a steep rise, so the volume case holds whichever one proves right.
relationship: One number that matters, with a comparison
pattern:      big-number
focal:        4.5–5.4 Mt
visual:
  - number: 4.5–5.4 Mt | cumulative panel waste, Europe, 2040 | focal
  - compare: 0.19–0.84 Mt in 2030 (α=10 to α=5.4); growth 6–24×
  - line: Projection from 2017 study; α = slope factor [DATA NEEDED: definition and basis]
side:         none
chart_data:   none
numbers:      4.5–5.4 Mt | Mt | cumulative, Europe | 2040 | printed: 4,500,000 (α=10), 5,400,000 (α=5.4)
              0.19–0.84 Mt | Mt | cumulative, Europe | 2030 | printed: 190,000 (α=10), 840,000 (α=5.4)
              6–24× | ratio | 2030→2040 | calc: 5.4M÷0.84M = 6.4×; 4.5M÷0.19M = 23.7×, rounded
source:       CABRISS, Zenodo 815889 (2017-06-08), orig. p. 18, Europe row
notes:        The spread is wide (6× to 24×), so state the range rather than a point. The 2020 values are now in the past and sit in the appendix.
```

### Slide 3 (silicon kerf)
```
title:        Slurry kerf recycling looks uneconomic (€1–2/kg target cost); diamond-wire kerf is expected to be higher-value
so_what:      Focus recovery on diamond-wire kerf, not slurry kerf, unless recycling costs fall.
relationship: One number that matters
pattern:      big-number
focal:        €1–2/kg
visual:
  - number: €1–2/kg | target cost, slurry kerf recycling | focal
  - compare: [DATA NEEDED: recycling cost per kg for slurry and diamond-wire kerf]
  - line: CABRISS analysis: low-quality silicon metal limits what slurry kerf can earn
side:         none
chart_data:   none
numbers:      €1–2/kg | €/kg | slurry kerf target cost | printed: "some €1–2/kg" (slide 9)
              4× | ratio | wafering kerf vs block-cutting kerf | printed (slide 9); basis not shown
source:       CABRISS, Zenodo 815889 (2017-06-08), orig. p. 9; CEA estimates based on ITRPV figures
notes:        "Higher-value" is the source's forward-looking claim ("will be higher"). The source gives no economics for diamond-wire kerf. Kerf-volume chart is in the appendix.
```

### Slide 4 (gap)
```
title:        Manufacturers did not systematically use recycled PV materials in 2017; recovery needs buyers
so_what:      Recovered silicon and glass need buyers, or the volume will not become value.
relationship: A finding in the source's words
pattern:      evidence
focal:        "systematically using recycled materials" (key phrase)
visual:
  - quote: "Up to now, PV manufacturers are not *systematically using recycled materials*."
  - by: CABRISS, Zenodo 815889 (2017), orig. p. 2
  - [DATA NEEDED: current share of recycled material used by PV manufacturers]
side:         none
chart_data:   none
numbers:      none printed; [DATA NEEDED]
source:       CABRISS, Zenodo 815889 (2017-06-08), orig. p. 2
notes:        The source has no share figure. "Recovery needs buyers" is our inference, not the source's. Confirm whether the 2017 statement still holds before presenting it as current.
```

### Slide 5 (the ask)
```
title:        Decide now to pursue silicon kerf and glass recovery as projected waste rises to 2040
so_what:      The board approves scope, budget and owner. Each blank must be filled before the meeting.
relationship: The ask
pattern:      text-rows
focal:        What
visual:
  - row: What | Pursue silicon kerf (diamond-wire first) and glass recovery. [DATA NEEDED: pilot or full programme]
  - row: How much | [DATA NEEDED: budget, € and period]
  - row: Return | [DATA NEEDED: return or payback]
  - row: When | [DATA NEEDED: start date and first milestone]
  - row: Who | [DATA NEEDED: accountable owner]
  - row: Main risk | Slurry kerf recycling looks uneconomic at €1–2/kg target cost
side:         none
chart_data:   none
numbers:      €1–2/kg | €/kg | slurry kerf target cost | printed (slide 9)
source:       CABRISS, Zenodo 815889 (2017-06-08); owner, budget and return to be supplied
notes:        Second risk, unquantified: the source says loss of EU PV production would have a "negative knock-on effect" [DATA NEEDED: size]. Expect the question "why not wait?" (see presenter note).
```

### Appendix A1: silicon material flows (source p. 7)
```
title:        Only 46% of input polysilicon reaches modules; the rest exits as waste or recycling flows
so_what:      Where material is lost is the main lever. Each percentage needs a stated basis before anyone uses it.
relationship: Sequence
pattern:      flow
focal:        Modules step (46%)
visual:
  - step: Polysilicon | 0.78 × I t
  - step: Ingot | I t; 22% closed-loop block-cutting recycling (0.22 × I)
  - step: Wafers | 0.7 × I t; 55% of slurry converted back to wafers
  - step: Modules | ~0.36 × I t
  - takeaway: 0.36 ÷ 0.78 = 46% of polysilicon; 36% of the ingot
side:         none
chart_data:   none
numbers:      46% | printed (slide 7 bullet); 0.36÷0.78 = 46.2%, consistent
              36% | printed (slide 7 bullet)
              22%, 55%, 8%, 45% | basis not printed [DATA NEEDED: which flows are today's practice and which are CABRISS targets]
source:       CABRISS, Zenodo 815889 (2017-06-08), orig. p. 7
notes:        The source's "Recycling today" and "Recycling within CABRISS" labels are not clearly separated. Do not present 22% or 55% as current practice until confirmed. The diagram marks 0.36 as approximate ("~").
```

### Appendix A2: silicon kerf volumes (source p. 9 chart)
```
title:        At constant 54 GW, diamond-wire kerf is projected to rise as slurry kerf falls
so_what:      The shift supports the focus on diamond-wire kerf on slide 3.
relationship: Change over time
pattern:      chart
focal:        Diamond-wire series
visual:       [chart not drawn: values not printed]
chart_data:   none [DATA NEEDED: kerf values by year and type, in kt; source chart is an image only, and values read from it would be ESTIMATED]
numbers:      none printed
source:       CABRISS, Zenodo 815889 (2017-06-08), orig. p. 9; CEA estimates based on ITRPV figures
notes:        Points from 2018 onward are projections in a 2017 study. The direction is clear from the chart; the magnitudes are not printed, so none are used here.
```

### Appendix A3: Europe panel waste table (source p. 18)
```
title:        Europe's 2016 early loss (3,500 t) already exceeds end-of-life waste under both slope factors
so_what:      Early module replacement brings waste forward. It matters for timing as well as volume.
relationship: Exact values must stay
pattern:      table
focal:        Highlight row: 2016 early loss
visual:
  - header: Year | Basis | α = 5.4 | α = 10
  - row: 2016 | early loss, yearly | 3,500 (no α) | –      [highlight]
  - row: 2016 | end of life, yearly | 2,000 | 192
  - row: 2020 | cumulative (projected) | 28,300 | 2,600
  - row: 2030 | cumulative | 840,000 | 190,000
  - row: 2040 | cumulative | 5,400,000 | 4,500,000
side:         none
chart_data:   none
numbers:      all values printed in source (Europe row, tonnes)
              check: 3,500 > 2,000 and > 192 (exceeds under both)
source:       CABRISS, Zenodo 815889 (2017-06-08), orig. p. 18
notes:        Country rows sum to less than the Europe row in all nine columns (e.g. 2040, α=5.4: 4,540,000 of 5,400,000 t). Column headings read "Yearly" for 2016 and "Cumulative" for 2020–2040 as printed. Confirm this reading against the source model.
```

### Appendix A4: caveats
```
title:        The 2017 projections need updating before the board relies on them
so_what:      Six gaps are open. Close them before the board decision.
relationship: Caveats
pattern:      text-rows
focal:        Vintage
visual:
  - row: Vintage | 2017 study; 2020 is past. [DATA NEEDED: updated actuals or forecast]
  - row: Slope factor α | Not defined on source slides. [DATA NEEDED: definition and basis]
  - row: "Europe" scope | Countries in the Europe row are not listed. [DATA NEEDED]
  - row: Regulation | "Only the EU regulates PV waste recycling" is unverified for 2026. [UNVERIFIED]
  - row: Flow shares | Basis of 22%, 55%, 8%, 45% not printed. [DATA NEEDED]
  - row: Kerf values | Chart is an image only. [DATA NEEDED]
side:         none
chart_data:   none
numbers:      none new
source:       CABRISS, Zenodo 815889 (2017-06-08)
notes:        Appendix text runs past the live word budget by design; it is reference, not presented.
```

---

## Part 2: Presenter note

- **Opening line:** "Projected panel waste in Europe grows 6–24× between 2030 and 2040. We should start recovering silicon and glass now."
- **Three key points:**
  1. Volume: 4.5–5.4 Mt cumulative by 2040, under both slope factors (projected).
  2. Silicon: slurry kerf recycling looks uneconomic at €1–2/kg target cost; diamond-wire kerf is the focus.
  3. Gap: manufacturers did not systematically use recycled material; recovery needs buyers.
- **Ask:** Decide now to pursue silicon kerf and glass recovery. Budget, return, timing and owner are [DATA NEEDED].
- **Likely board questions:**
  1. *Why act now when better data arrives in a few years?* The source says new data will refine timing. Both slope factors show growth, so the direction holds.
  2. *Are 2017 projections still valid?* [DATA NEEDED: updated figures.]
  3. *What is α?* [DATA NEEDED: definition.]
  4. *What does glass recovery return?* [DATA NEEDED.]
  5. *What if EU PV production shrinks?* The source says the effect is negative but gives no size. [DATA NEEDED.]

---

## Part 3: Working notes

**Gate summary**
- **Gate A (story): failed, fixed.** Blocking: "reaches" stated a 2017 projection as fact, so it now reads "is projected to reach." Editor item 6 (the EU production knock-on has no evidence) is now a risk with a DATA NEEDED tag, not a title claim. Source conclusions are merged into the exec summary and ask, since they add no new decision.
- **Gate B (words + evidence): failed, fixed.** Blocking: (1) the 2017 vintage and 2020 values were shown as current, so 2020 moved to the appendix and is labelled as a projection; (2) the flow percentages' basis is unclear ("today" vs CABRISS target), so the flow slide moved to the appendix with DATA NEEDED; (3) kerf chart values are image-only, so no chart is drawn. Quant: all sums checked (see ledger).
- **Gate C (polish): passed.** Fixes: source line on every slide, number formats unified (Mt, €/kg, ×), ask ends on a decision.
- I ran all gates myself as builder and checker; there was no independent reviewer. The QUARTERMASTER references (`gallery/`, `chart-craft.md`) were not available here, so I worked from the card alone.

**Assumptions (no answers were given to the brief questions)**
- Board presentation, live (≤30 words per main slide); 5 main slides (within the 5–7 default).
- Decision: whether to pursue silicon kerf and glass recovery now.
- The ask's scope "diamond-wire first" is my recommendation, drawn from slide 3. Change it if the board wants another scope.
- Visual system: one accent for focal numbers and the so-what; grey elsewhere; source bottom-left; page number bottom-right.

**Open issues: [DATA NEEDED]**
1. Updated waste forecast or actuals (2017 vintage).
2. Definition and basis of slope factor α.
3. Countries in the "Europe" row.
4. Current share of recycled material in PV manufacturing.
5. Recycling cost per kg for slurry and diamond-wire kerf.
6. Numeric values behind the kerf chart (slide 9).
7. Basis of the flow percentages 22%, 55%, 8%, 45%, and which flows are today's practice.
8. Glass recovery value and economics.
9. Ask fields: scope, budget, return, timing, owner.
10. Size of the knock-on effect of lost EU PV production.

**UNVERIFIED:** "PV waste recycling is legally regulated only in the EU" (source slide 1). I did not use it in any title.

**Number ledger**

| Number | Metric / unit | Calculation | Source | Status |
|---|---|---|---|---|
| 4.5–5.4 Mt | Europe cumulative waste, 2040 | 4,500,000 (α=10); 5,400,000 (α=5.4) | p. 18 | printed |
| 0.19–0.84 Mt | Europe cumulative waste, 2030 | 190,000 (α=10); 840,000 (α=5.4) | p. 18 | printed |
| 6–24× | growth 2030→2040 | 5.4÷0.84 = 6.4×; 4.5÷0.19 = 23.7× | calc | calc |
| 3,500 t | Europe 2016 early loss | — | p. 18 | printed |
| 2,000 / 192 t | Europe 2016 end of life (α=5.4 / α=10) | — | p. 18 | printed |
| €1–2/kg | slurry kerf target cost | — | p. 9 | printed |
| 4× | wafering vs block-cutting kerf | — | p. 9 | printed; basis not shown |
| 46% / 36% | polysilicon to modules / ingot to modules | 0.36÷0.78 = 46.2% | p. 7 | printed; check passed |
| 22%, 55%, 8%, 45% | flow shares | — | p. 7 | basis not printed |

Checks: country rows sum to less than the Europe row in all 9 columns; cross-slide values match (slide 1, slide 2, A3 use the same 2030 and 2040 figures).

---

## Part 4: Lessons (paste into the next deck)

1. Label every forecast "projected" and check the source's date against today before writing a title.
2. Values that exist only in a chart image go to [DATA NEEDED], never read off by eye.
3. Before using a percentage, confirm its basis is printed, and whether it is current practice or a target.
4. Put a claim in a title only when a printed number or a source line backs it.
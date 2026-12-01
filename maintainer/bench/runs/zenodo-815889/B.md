# Board-ready deck B: PV waste and silicon kerf recycling (from Zenodo 815889)

Source material: the 5-slide CABRISS deck (Zenodo record 815889, 2017-06-08) and its slide images. Nothing else was used.

## Gate summary

| Gate | Round 1 (original deck) | Fix applied | Round 2 (rebuilt deck) | Status |
|---|---|---|---|---|
| A. Storyline critic | FAIL on items 1, 2, 6, 7 (no governing thought or decision; answer not up front; titles not action titles; unsupported claims on glass value and "good news" for silicon) | Ghost deck rewritten: exec summary added, SCR order, unsupported claims removed or marked DATA NEEDED | FAIL on item 8 only: board question 3 (how much, return, when, who) has no source material | OPEN ISSUE. One fix round used of two. Item 8 cannot be cured from the source; a further round would not change it. Listed for the user. |
| B. Number checker | FAIL: "factor of 4" stated without a derivation; slide 5 chart values are visual reads; 2020 column basis unclear; 2017 vintage; sources undated | Factor of 4 now derived from the diagram flows (about 3.9x, matches the source). Titles and callouts use only checked numbers. Dated sources added | FAIL on two items that the material cannot close: (a) internal sources undated (CEA/ITRPV edition, CABRISS analysis date, so the EUR 1-2/kg figure and the slide 5 chart are not fully sourced); (b) slide 5 chart values are visual reads, not a data table. Every number on the titles and callouts passes the ledger check | OPEN ISSUE. Max rounds reached. Listed for the user. |
| C. Formatter | FAIL on the original: diagram labels under 12 pt, multi-colour (purple table, blue, green, orange), source line missing on 4 of 5 slides, inconsistent title styles, 9-column table | Formatting spec applied to every slide below; body bullets capped at 5 and body text kept under 60 words | PASS on spec (checked by count: each slide 4 to 5 bullets, under 60 words) | PASS on spec. No template was supplied, so the rendered output was not checked against one. |

Overall: the deck is NOT board-ready until open items 1 and 2 are resolved. Item 1 is the 2017 vintage of every projection. Item 2 is the missing decision economics. Gate B and Gate A stay open for the reasons above.

## Assumptions (no user available; none were confirmed)

1. Audience: a board deciding where to direct PV recycling investment. The source gives no decision, so this is the assumed decision.
2. Format: a 6-slide pre-read, not presented live.
3. Data: only the figures in the 2017 deck and its slide images. No external data, no web checks, no invented values.
4. Reorder: the exec summary is new slide 1. Original slides run in the order 1, 4, 2, 3, 5 (context, volume, silicon flow, kerf, ask).
5. Template: none supplied, so the QUARTERMASTER defaults apply (one sans family, title 20-24 pt, body 12-16 pt, source 8-10 pt, one accent).
6. "2016" values are historical estimates. "2020" and later values are projections from the 2017 model. The 2020 column sits under the "Cumulative" header in the slide image, so it is treated as cumulative (open item 3).
7. Silicon flows (slide 2 diagram) are read as shares of the ingot and of the wafering input, because the labels then sum to 100% at each node (22% + 8% + 70% = 100%; 55% + 45% = 100%). This is an interpretation (open item 9).
8. Slide 5 chart values are read by eye from the figure, so they are approximate (open item 4).
9. Units: Mt = million tonnes, kt = thousand tonnes, t = tonnes, as used in the source.

## Open issues for the user

1. VINTAGE: all projections are from a June 2017 model. As of 2026-12-02, 2016 and 2020 are past and 2026 is the current year. The deck is board-ready only if labelled as the 2017 view, or if the projections are refreshed. [DATA NEEDED: updated European end-of-life panel volumes and slope factors].
2. DECISION ECONOMICS: no cost, capex, opex, recovered value, owner or timeline appears in the source. [DATA NEEDED: budget, return (value per year), start and milestone dates, accountable owner].
3. TABLE BASIS (largely closed): the slide image places 2020 under "Cumulative", and the 2020 values are consistent with the 2030 and 2040 cumulative totals. Residual: the row label "End of life" for 2020 is inconsistent. [DATA NEEDED: confirm in the underlying model that 2020 is cumulative].
4. CHART: the slide 5 values are visual reads, not a data table. [DATA NEEDED: underlying kerf data table, unit confirmation (kt) and source year].
5. FACTOR OF 4 (now supported): the diagram flows give wafering kerf 0.45 x 0.70 I = 0.315 I against block-cutting kerf 0.08 I, a ratio of 3.9x, consistent with the source's "factor of 4". The source's own basis is still DATA NEEDED.
6. GLASS: the source says glass value "can be improved" but gives no number. [DATA NEEDED: glass recovery volume and value]. Not claimed on any slide.
7. DIAMOND-WIRE VALUE: "higher quality, higher value" is not quantified. [DATA NEEDED: kerf value per kg]. Stated only as qualitative.
8. SLURRY TARGET COST: EUR 1-2/kg and its date. [DATA NEEDED: date and basis of the CABRISS analysis; current recovery cost to compare against].
9. WAFERING YIELD LABEL: the "55% conv. to wafers" label is read as the share of wafering input that becomes wafers. [DATA NEEDED: confirm the flow definition].
10. UNRECONCILED GAP: wafers implied at 0.385 I (0.70 x 55%) against modules at 0.36 I, so about 94% of wafers reach modules. The diagram does not label cell or module losses. [DATA NEEDED: cell and module yield]. Not claimed on any slide.
11. REGULATION: "PV waste recycling is legally regulated only in the EU" is a 2017 statement. [DATA NEEDED: current regulatory status and citation].
12. MANUFACTURERS: no share or volume of recycled material is given. [DATA NEEDED: share of PV manufacturers using recycled material, and year].
13. SOURCE REFERENCES: the slide 2 flow diagram and slide 4 volume table have no primary reference. [DATA NEEDED: model report and date].
14. SPAIN 2040 INVERSION: in the source table, Spain's 2040 cumulative value is higher at alpha = 10 (360,000) than at alpha = 5.4 (340,000). Every other row and the Europe total show the reverse. Not used on any slide. [DATA NEEDED: check against the model].

## Gate A detail: storyline

- Governing thought (21 words): "Focus recycling investment on end-of-life panels and diamond-wire silicon kerf, where volumes and value rise, not slurry kerf, which is uneconomic." The "uneconomic" wording is the source's own conclusion. The value rise rests on a qualitative claim (open item 7).
- SCR. Situation: PV makers do not systematically use recycled material, and only the EU regulates panel recycling. Complication: cumulative European panel waste reaches 0.19-0.84 Mt by 2030, and premature module replacement brings waste forward. Resolution: direct investment to end-of-life panels and diamond-wire kerf.
- Key points (one logic type: all reasons; MECE across volume, silicon yield, kerf economics): (a) volume is large and uncertain; (b) silicon kerf from wafering is nearly as large as module output; (c) diamond-wire kerf overtakes slurry kerf, and slurry kerf targets only EUR 1-2/kg.
- Three hardest board questions and where they are answered: (1) How big, and how sure? Slide 3, with the 4.4x range. (2) Why not slurry kerf? Slide 5, with the EUR 1-2/kg target (recovery cost is open item 8). (3) What do we pay and get back? Slide 6 states the ask; cost and return are DATA NEEDED (open item 2). Item 8 stays FAIL for this reason.
- Horizontal read: "Focus recycling on end-of-life panels and diamond-wire kerf; slurry kerf targets only EUR 1-2/kg" / "PV makers do not systematically use recycled materials, and only the EU regulates panel recycling" / "Cumulative PV waste in Europe reaches 0.19-0.84 Mt by 2030: plan recycling capacity now" / "Silicon kerf from wafering (0.32 I) is nearly as large as module output (0.36 I)" / "Projected: diamond-wire kerf overtakes slurry kerf by 2023, so target diamond-wire recovery" / "Approve focus on end-of-life panels and diamond-wire kerf; budget [DATA NEEDED]". The argument reads top to bottom.

## Gate B detail: number ledger and calculations

| # | Figure | Value | Unit | Metric | Period | Source | Check |
|---|---|---|---|---|---|---|---|
| N1 | Cumulative Europe panel waste, alpha 5.4 | 840,000 | t | cumulative EoL panel waste | 2030 | CABRISS deck, 2017-06-08 | Title range upper bound |
| N2 | Same, alpha 10 | 190,000 | t | same | 2030 | same | Title range lower bound |
| N3 | Range | 0.19-0.84 | Mt | same | 2030 | N1, N2 | 190,000 / 1,000,000 = 0.19; 840,000 / 1,000,000 = 0.84 |
| N4 | Spread | 4.4x | ratio | same | 2030 | N1 / N2 | 840,000 / 190,000 = 4.42 |
| N5 | Germany share of N1 | 51% | % | same | 2030 | 427,000 / 840,000 | 0.508 |
| N6 | Five countries share of N1 | 87% | % | same | 2030 | 729,500 / 840,000 | 0.868 (five-country sum 729,500, checked) |
| N7 | Europe EoL 2016, alpha 5.4 / alpha 10 | 2,000 / 192 | t | yearly EoL | 2016 | deck table | Five-country sums 1,790 / 141 (Europe is larger, as expected) |
| N8 | Europe 2020 cumulative, alpha 5.4 / alpha 10 | 28,300 / 2,600 | t | cumulative | 2020 | deck table | Five-country sums 25,350 / 2,111 |
| N9 | Europe 2040 cumulative, alpha 5.4 / alpha 10 | 5,400,000 / 4,500,000 | t | cumulative | 2040 | deck table | Five-country sums 4,540,000 / 3,850,000 |
| N10 | Europe early loss 2016 | 3,500 | t | yearly | 2016 | deck table | Five-country sum 2,950 |
| N11 | Polysilicon to modules | 46% | % of input polysilicon | flow | steady state | 0.36 / 0.78 = 0.462 | Matches slide 2 subtitle |
| N12 | Modules as share of ingot | 36% | % of ingot | flow | steady state | 0.36 / 1.00 | Matches slide 2 subtitle |
| N13 | Ingot balance | 0.78 + 0.22 = 1.00 | x I | flow | steady state | slide 2 | Closes |
| N14 | Ingot outflows | 22% + 8% + 70% = 100% | % of ingot | flow | steady state | slide 2 labels | Closes; 70% = 0.70 I to wafering |
| N15 | Wafering split | 55% + 45% = 100% | % of wafering input | flow | steady state | slide 2 labels | Closes; 55% wafers, 45% kerf |
| N16 | Wafering kerf | 0.45 x 0.70 = 0.315, shown as 0.32 I | x I | flow | steady state | N15, N14 | Rounded to 0.32 in title |
| N17 | Block-cutting kerf | 8% | % of ingot = 0.08 I | flow | steady state | slide 2 label "silicon kerf waste from ingot sawing" | 0.315 / 0.08 = 3.9x, matches source's "factor of 4" |
| N18 | Wafers from wafering | 0.55 x 0.70 = 0.385 | x I | flow | steady state | N15, N14 | Gap to modules (open item 10) |
| N19 | Modules | 0.36 | x I | flow | steady state | slide 2 | 0.36 / 0.385 = 94% implied yield (unreconciled) |
| N20 | Diamond-wire vs slurry kerf | 2023: ~66 vs ~46; 2026: ~75 vs ~35 | kt (approx.) | wafering kerf, at constant 54 GW | 2023, 2026 (projection) | chart, visual read | Diamond > slurry from 2023 onward (checked against the read values); approximate |
| N21 | Slurry kerf target cost | EUR 1-2 | EUR/kg | target cost | undated | CABRISS analysis | Date missing (open item 8) |
| N22 | Production basis | 54 | GW | constant production | chart basis | chart subtitle | Stated on slide 5 |
| N23 | Wafer-to-module flow | 0.36 / 0.70 = 51% | % | flow | steady state | 0.36 / 0.70 | Used only in ledger; not on slides |

Consistency across slides: "46%" and "0.19-0.84 Mt" appear identically in the exec summary and the body. The "2030" period is the same everywhere. "0.32 I" appears in the slide 4 title and in N16.

UNVERIFIABLE or not on slides: "considerable room" to improve glass value (no number); the 94% implied yield (N19, open item 10); the Spain 2040 inversion (open item 14).

## Slide specs (new deck, 6 slides)

### Slide 1 (new: executive summary)
title:   Focus recycling on end-of-life panels and diamond-wire kerf; slurry kerf targets only €1-2/kg
so_what: Direct recycling investment to where volume and value rise. Do not fund slurry kerf recovery on current targets.
layout:  2-4 boxes (Situation | Complication | Silicon | Decision)
body:    - Situation: PV makers do not systematically use recycled material; only the EU regulates panel recycling.
         - Complication: cumulative European panel waste reaches 0.19-0.84 Mt by 2030 (2017 projection).
         - Silicon: 46% of input polysilicon reaches modules, and wafering kerf (about 0.32 I) is nearly as large as module output (0.36 I).
         - Decision: [DATA NEEDED: budget, return, timing, owner; see slide 6]
chart:   none
callout: 0.19-0.84 Mt cumulative European panel waste by 2030 (2017 projection)
numbers: 0.19-0.84 | Mt | cumulative EoL panel waste | 2030 | N1, N2, N3
         46% | % of input polysilicon | flow | steady state | N11
         0.32 vs 0.36 | x I | wafering kerf vs modules | steady state | N16, N19
         €1-2 | EUR/kg | slurry kerf target cost | undated | N21
source:  CABRISS project deck, Zenodo record 815889 (8 June 2017). Projections are 2017 estimates. [DATA NEEDED: updated projections; see open item 1]
notes:   Lead with the decision. The three numbers are the case: the volume range, the silicon flow and the slurry economics. The decision economics are still DATA NEEDED.

### Slide 2 (original 1: context)
title:   PV makers do not systematically use recycled materials, and only the EU regulates panel recycling
so_what: Recycling capacity has to be built for a wave that starts in Europe, under rules that apply only there.
layout:  2-4 boxes (Growing wave | Regulated only in EU | Not yet using recycled material)
body:    - A growing wave of PV waste is expected globally, starting in Europe, where PV was first installed.
         - PV waste recycling is legally regulated only in the EU (2017 statement).
         - Solutions for recycling all valuable materials are needed.
         - PV manufacturers are not systematically using recycled materials. [DATA NEEDED: share or volume]
chart:   none
callout: none (no quantified figure in source; see open item 12)
numbers: none
source:  CABRISS project deck, Zenodo record 815889 (8 June 2017). [DATA NEEDED: primary source for regulation and global wave statements]
notes:   The EU rule is the only regulation we have evidence for, and it is a 2017 statement. Confirm it before saying it to the board.

### Slide 3 (original 4: volume)
title:   Cumulative PV waste in Europe reaches 0.19-0.84 Mt by 2030: plan recycling capacity now
so_what: The 2030 volume depends on the slope factor, so plan capacity for the upper case while collection data comes in.
layout:  table + callout
body:    - Premature module replacement brings extra panel waste forward, on top of end-of-life volumes.
         - Germany is 51% of the 2030 cumulative total at alpha 5.4 (427,000 of 840,000 t).
         - The five countries in the source total 87% of Europe's 2030 cumulative total at alpha 5.4.
         - Collection data over the next few years should narrow the slope factor.
chart:   none; table: Europe, tonnes
            | Period | alpha = 5.4 | alpha = 10 |
            | 2016 end-of-life (yearly) | 2,000 | 192 |
            | 2020 cumulative | 28,300 | 2,600 |
            | 2030 cumulative | 840,000 | 190,000 |
            | 2040 cumulative | 5,400,000 | 4,500,000 |
callout: 4.4x spread in 2030 volume between alpha 5.4 and alpha 10
numbers: 0.19-0.84 | Mt | cumulative EoL panel waste | 2030 | N1, N2, N3
         4.4x | ratio | 2030 spread | 2030 | N4
         51% | % of 2030 Europe cumulative (alpha 5.4) | 2030 | N5
         87% | % of Europe 2030 cumulative (alpha 5.4) | 2030 | N6
         2,000 / 192; 28,300 / 2,600; 5,400,000 / 4,500,000 | t | EoL / cumulative | 2016, 2020, 2040 | N7, N8, N9
source:  CABRISS model, Zenodo record 815889 (8 June 2017). [DATA NEEDED: model report version; confirm 2020 column basis]
notes:   The range is a model range, not a forecast interval. Say which slope factor is the planning case once the board decides.

### Slide 4 (original 2: silicon flow)
title:   Silicon kerf from wafering (0.32 I) is nearly as large as module output (0.36 I)
so_what: Recovering wafering kerf targets a stream almost as large as the output that reaches modules.
layout:  steps (4 boxes, left to right)
body:    - Ingot I splits 70% to wafering, 22% recycled, 8% block-cutting kerf (sums to 100%).
         - Wafering takes 0.70 I and splits 55% to wafers, 45% to kerf (0.32 I).
         - Kerf of 0.32 I against block-cutting kerf of 0.08 I is 3.9x, matching the source's "factor of 4".
         - Modules of 0.36 I are 46% of input polysilicon.
chart:   none (steps): Poly-Si 0.78 I → Ingot I (+0.22 recycled) → Wafering 0.70 I → Wafers 0.385 I + kerf 0.32 I; Modules 0.36 I
callout: 46% of input polysilicon reaches modules (36% of ingot)
numbers: 46% | % of input polysilicon | flow | steady state | N11
         36% | % of ingot | flow | steady state | N12
         0.78 + 0.22 = 1.00 | x I | ingot balance | steady state | N13
         0.32 I vs 0.08 I = 3.9x | x I | wafering kerf vs block-cutting kerf | steady state | N16, N17
         0.36 | x I | modules | steady state | N19
source:  CABRISS material-flow diagram, Zenodo record 815889 (8 June 2017). [DATA NEEDED: basis and year of flow values; confirm 55% definition (open item 9)]
notes:   The diagram implies about 94% of wafers reach modules (0.36 / 0.385), but cell and module losses are not labelled. Do not state this on the slide (open item 10). The original diagram is not reused, because its labels are below 12 pt.

### Slide 5 (original 3: kerf)
title:   Projected: diamond-wire kerf overtakes slurry kerf by 2023, so target diamond-wire recovery
so_what: Put recovery effort into diamond-wire kerf. Slurry kerf does not meet its target cost.
layout:  chart+callout
body:    - Wafering kerf is about 4x block-cutting kerf, per the source (the diagram gives 3.9x). [DATA NEEDED: source basis]
         - Slurry kerf recycling targets only €1-2/kg, given low-quality silicon metal (CABRISS analysis, [DATA NEEDED: date]).
         - Diamond-wire kerf is expected to be higher quality and value. [DATA NEEDED: value per kg]
         - Projection: diamond-wire ~75 kt vs slurry ~35 kt in 2026.
chart:   line; x = year (2015, 2016, 2018, 2020, 2023, 2026); dashed from 2018 onward (all projections, 2017 model); y = kt, starts at zero; highlight = diamond-wire (accent), slurry-based (grey); direct labels, no legend; subtitle: "Global wafering kerf at constant 54 GW production, kt (approximate, read from chart)"
callout: 2023 projection: diamond-wire ~66 kt vs slurry ~46 kt
numbers: ~66 vs ~46 | kt | wafering kerf | 2023 projection | N20
         ~75 vs ~35 | kt | wafering kerf | 2026 projection | N20
         54 | GW | constant production basis | 2017 model | N22
         €1-2 | EUR/kg | slurry kerf target cost | undated | N21
source:  CEA estimates based on ITRPV figures (edition and year: [DATA NEEDED]); CABRISS analysis (date: [DATA NEEDED]). Chart values are visual reads (open item 4).
notes:   The crossover happens between 2020 and 2023. The chart is a projection, so say so. The EUR 1-2/kg is a target, not a recovery cost.

### Slide 6 (original 5: conclusions, rewritten as the ask)
title:   Approve focus on end-of-life panels and diamond-wire kerf; budget [DATA NEEDED]
so_what: The board is asked to decide the focus now, with the budget to follow once the cost data is in.
layout:  table (2 columns: item | answer)
body:    - What: prioritise recycling of end-of-life panels and diamond-wire kerf. Do not fund slurry kerf recovery on current targets.
         - How much and return: [DATA NEEDED: capex, opex, recovered value per year]
         - When and who: [DATA NEEDED: start and milestone dates; accountable owner]
         - Main risk: timing. 2030 cumulative volume ranges 0.19-0.84 Mt (4.4x); collection data is due in the next few years.
         - Not claimed: glass value (no number in source).
chart:   none
callout: 4.4x spread in 2030 volume is the main timing risk
numbers: 0.19-0.84 | Mt | cumulative EoL panel waste | 2030 | N1, N2, N3
         4.4x | ratio | 2030 spread | 2030 | N4
source:  CABRISS deck, Zenodo record 815889 (8 June 2017). [DATA NEEDED: cost, return and timeline sources]
notes:   We have no cost or return figures, so the ask cannot yet state how much or what return. Say that openly.

## Presenter note

- Opening line: "PV panel waste in Europe is starting to build, and the 2017 projections put cumulative volume at 0.19-0.84 Mt by 2030. We need to choose where recycling effort goes."
- Three key points: (1) the volume is large and uncertain by a factor of 4.4; (2) only 46% of polysilicon reaches modules, and wafering kerf is nearly as large as module output; (3) diamond-wire kerf overtakes slurry kerf by 2023, and slurry kerf targets only EUR 1-2/kg.
- The ask: approve focus on end-of-life panels and diamond-wire kerf. Budget, return, timing and owner are [DATA NEEDED] and must be filled before the decision is taken.
- Likely board questions and the honest answers:
  1. Are these numbers current? No. They are a June 2017 model. Refresh needed (open item 1).
  2. What does it cost and return? Not in the source (open item 2).
  3. Why not slurry kerf? Its target cost is EUR 1-2/kg, but we do not have today's recovery cost to compare (open item 8).
  4. What about glass? The source says value can be improved but gives no number (open item 6).
  5. Is the EU rule still true? Confirm before the meeting (open item 11).

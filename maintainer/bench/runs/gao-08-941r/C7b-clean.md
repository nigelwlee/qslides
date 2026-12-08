I read the process card, the source text and all five slide images. The source's own arithmetic is wrong in one place: it says 22 of 54 cases took "over 41 percent," but 22 ÷ 54 = 40.7%. I've written it as "22 of 54" and flagged it below.

Assumptions, since the brief questions went unanswered: 6 main slides plus 1 appendix, presented live to a board. The source has no recommendations or decision, so the ask is marked as data needed.

```
Deck-wide: accent colour = the focal element of each slide; everything else grey.
Section tracker: none. Source line bottom-left on every slide.
```

### Slide 1
```
title:        DOD lacks assurance it identified all ADA violations; 22 of 54 cases took 30+ months
so_what:      DOD cannot yet show its ADA controls work. Three gaps need the board's attention: timeliness, training/oversight, and (not a gap) discipline.
relationship: Complication → resolution (summary of three findings)
pattern:      pillars
focal:        Timeliness pillar
visual:
  - top: DOD cannot yet show it identified all potential ADA violations
  - pillar: Timeliness | 22 of 54 cases took over 30 months; no service consistently met the FMR timeframe
  - pillar: Training and oversight | Documentation gaps; FMR investigator rules not effectively monitored
  - pillar: Discipline | Actions for confirmed violations consistent with the Act and FMR
side:         none
chart_data:   none
numbers:      54 | closed ADA cases | FY2006–07 | source
              22 | cases over 30 months | FY2006–07 | source (22 ÷ 54 = 40.7%; source's "over 41 percent" is incorrect, so not used)
              34 | confirmed ADA violations | FY2006–07 | source
source:       GAO-08-941R (July 2008), pp. 4, 15, 18
notes:        Summary of preliminary observations. The findings are preliminary and cover FY2006–07 only. [DATA NEEDED: status of each finding today; the report is dated July 2008]
```

### Slide 2
```
title:        Army investigations averaged 33 months, about twice the 15.8-month standard
so_what:      Investigations ran far past the FMR timeframe, and no service consistently met it.
relationship: Gap to a target
pattern:      chart
focal:        Army bar
visual:
  - bar: Army | 33 months | focal
  - bar: Air Force | 31 months
  - line: FMR standard | 15.8 months
side:
  - Standard: about 15 months 25 days (≈15.8 months, assuming 30-day months)
  - Navy: 17 months, formal and OSD phases only, so not plotted (not comparable)
  - 22 of 54 cases took over 30 months
label:        Average months to complete the ADA process, by military service
chart_data:   type=bar; unit=months; highlight=Army; line=FMR standard:15.8; Army=33; Air Force=31
numbers:      33 | months | Army average | period not stated in source | source
              31 | months | Air Force average | period not stated in source | source
              15.8 | months | FMR timeframe | 15 months 25 days ÷ 30 days/month (15 + 25/30 = 15.83, calc is an assumption) | source
              2.1× | ratio | Army vs standard | 33 ÷ 15.8 = 2.09 | calc
source:       GAO-08-941R (July 2008), p. 17
notes:        Navy's 17-month average covers only the formal and OSD phases, so it is left off the chart. [DATA NEEDED: the period covered by the service averages, and whether they use the same phases as the standard]
```

### Slide 3
```
title:        No military service could say why it did not consistently meet FMR deadlines
so_what:      With no documented cause, DOD cannot yet target a fix.
relationship: Reasons under one claim
pattern:      evidence
focal:        "specific circumstances and complexities"
visual:
  - quote: Military service officials were "unable to provide specific reasons," indicating that "each case has its own set of *specific circumstances and complexities*"
  - by: Military service officials, as reported to GAO
side:         none
chart_data:   none
numbers:      none
source:       GAO-08-941R (July 2008), p. 17
notes:        The source reports the officials' explanation without testing it. [DATA NEEDED: case-level causes, if the services hold them]
```

### Slide 4
```
title:        Navy and Air Force lacked training documentation; FMR oversight fell short
so_what:      Control gaps leave DOD short of reasonable assurance on ADA violations.
relationship: Reasons under one claim
pattern:      pillars
focal:        Training pillar
visual:
  - top: Control gaps leave DOD short of reasonable assurance
  - pillar: Training | No documented process to ensure key funds-control staff are trained
  - pillar: Oversight | FMR investigator rules (qualified, trained, independent) not effectively monitored
  - pillar: Transparency | Comptroller has taken steps to improve ADA investigation transparency
side:         none
chart_data:   none
numbers:      none
source:       GAO-08-941R (July 2008), pp. 6, 6 (observations 2–4)
notes:        Source: Navy and Air Force could not document processes for training key personnel. Army is not mentioned. [DATA NEEDED: Army training status]
```

### Slide 5
```
title:        Disciplinary actions for the 34 confirmed violations were consistent with the Act and FMR
so_what:      Discipline is not a concern in this review; timeliness and oversight are.
relationship: One number that matters
pattern:      big-number
focal:        34
visual:
  - number: 34 | confirmed ADA violations, FY2006–07
  - compare: Actions consistent with the Act and FMR
  - line: [DATA NEEDED: number of cases with actions, and types of action]
side:         none
chart_data:   none
numbers:      34 | cases | confirmed violations | FY2006–07 | source
              34 ÷ 54 = 63% | share of closed cases | calc
source:       GAO-08-941R (July 2008), p. 18
notes:        Management decides whether to take disciplinary action, and the source does not say what it decided. "Consistent" is the source's word; it does not say the actions were adequate.
```

### Slide 6
```
title:        Three open gaps stand between DOD and reasonable assurance on ADA violations
so_what:      The board's decision is [DATA NEEDED: decision requested]
relationship: Ask
pattern:      text-rows
focal:        The ask row
visual:
  - row: Timeliness | 22 of 54 cases over 30 months; no service consistently met the FMR timeframe
  - row: Training and oversight | Undocumented training processes; FMR oversight not effective
  - row: The ask | [DATA NEEDED: what, how much, return, when, who, main risk]
side:         none
chart_data:   none
numbers:      22 of 54 | cases | over 30 months | FY2006–07 | source
source:       GAO-08-941R (July 2008), pp. 4, 15, 17
notes:        The source gives findings but no recommendations or decision in this excerpt. Do not present this deck until the ask is filled in.
```

### Appendix A: Scope and method
```
title:        DOD confirmed ADA violations in 34 of 54 closed cases; 20 had none
so_what:      The 54 closed cases are the base for every figure in this deck.
relationship: Exact values must stay
pattern:      table
focal:        Confirmed violation row
visual:
  - header: Outcome | Cases | Share of 54
  - row (focal): ADA violation confirmed | 34 | 63%
  - row: No violation | 20 | 37%
  - row: Total | 54 | 100%
side:
  - Method: reviewed prior GAO and DOD IG audits, OMB and GAO guidance, the FMR, and interviews with DOD and service personnel
  - Scope: cases the military services closed in FY2006–07
chart_data:   none
numbers:      34 ÷ 54 = 62.96% → 63% | calc
              20 ÷ 54 = 37.04% → 37% | calc
              63% + 37% = 100% | check
source:       GAO-08-941R (July 2008), p. 8
notes:        The source lists the 54 closed cases as FY2006–07 and gives no further breakdown.
```

---

**Presenter note**
- Opening line: "DOD cannot yet show it identified all potential Antideficiency Act violations. Timeliness and training/oversight are the gaps."
- Key points: (1) investigations averaged 31–33 months against a ~15.8-month standard; (2) services could not explain the delays, and Navy and Air Force could not document training processes; (3) discipline for confirmed violations was consistent with the Act and FMR.
- The ask: [DATA NEEDED]
- Likely board questions: Is this still true in 2026? (The data is from FY2006–07.) Why is Navy left off the chart? (Its scope differs.) What is the cost of fixing this? (Not in source.)

---

**Working notes**

*Gate summary*
- Gate A (story): **1 blocking**: the source's "over 41 percent" is wrong (22 ÷ 54 = 40.7%). Fixed by using "22 of 54" throughout. Also **1 blocking chart risk** (Navy averaged over a different scope): kept off the chart. Missing ask flagged. Governing thought and pillars written.
- Gate B (words + evidence): all figures trace to printed pages. Checks: 34 + 20 = 54 ✓; 34 + 20 shares = 100% ✓; 33 ÷ 15.8 = 2.09 ("about twice") ✓. The 15.8 figure is a conversion from "15 months 25 days" that assumes 30-day months.
- Gate C (polish): consistent units (months), dates (FY2006–07), and source line on each slide.

*Assumptions*
- 6 main slides + 1 appendix; presented live to a board.
- Source's disciplinary "consistent" is treated as the source's word, not "adequate."
- The averages' period and scope match the 54-case FY2006–07 set; not confirmed.

*Open issues*
- The ask (what, how much, return, when, who, risk) is missing.
- Source is dated July 2008 and covers FY2006–07. Current status is unknown.

*[DATA NEEDED]*
1. Decision requested and recommended actions (slides 1, 6)
2. Current status of findings, December 2026 (slides 1, 6)
3. Period covered by the service averages and whether phases match the standard (slide 2)
4. Army training status (slide 4)
5. Number of cases with disciplinary actions and their types (slide 5)
6. Case-level causes of delay, if the services hold them (slide 3)

*UNVERIFIED*
- None checked externally. All figures come from the source excerpt. Nothing from memory.

*Number ledger*
| Number | Unit | Metric | Period | Source / calc |
|---|---|---|---|---|
| 54 | cases | Closed ADA cases | FY2006–07 | p. 8 |
| 34 / 20 | cases | Violation / no violation | FY2006–07 | p. 8; 34 + 20 = 54 |
| 22 | cases | Over 30 months | FY2006–07 | p. 15; 22 ÷ 54 = 40.7% (source says "over 41%," incorrect) |
| 33 / 31 | months | Army / Air Force average | not stated | p. 17 |
| 17 | months | Navy average (formal + OSD only) | not stated | p. 17; not plotted |
| 15.8 | months | FMR timeframe | — | p. 17; 15 + 25/30 (assumes 30-day months) |
| 2.1× | ratio | Army vs standard | — | 33 ÷ 15.8 |

---

**Lessons** (paste into the next deck)
1. Recompute every percentage in the source before writing the title (the source's "over 41%" was wrong).
2. Keep averages from different scopes off a shared chart; footnote them instead.
3. Confirm the deck has a decision or ask before Gate A; if the source lacks one, flag it at the brief.
4. Check the source's date against today before board use.
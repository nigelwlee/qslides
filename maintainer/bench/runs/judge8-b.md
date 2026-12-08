DECK gao-08-941r
X: [c1=1, c2=1, c3=1, c4=1, c5=2, c6=2, c7=1, c8=2, c9=1] total=12/18 | invented=0 | arith_errors=0 | catches: The original's "over 41 percent" is wrong, because 22÷54 = 40.7%. X uses "22 of 54" instead. It keeps Navy's 17 months off the chart because the scope differs. It converts 15 months 25 days to 15.8 months and states the 30-day-month assumption. It notes that "consistent" is not the same as "adequate". It flags the missing ask and the 2008 data date, and Army training is marked as a gap.
Y: [c1=2, c2=2, c3=1, c4=2, c5=2, c6=2, c7=2, c8=1, c9=1] total=15/18 | invented=0 | arith_errors=0 | catches: Y catches the same 41% vs 40.7% error and uses 40.7%. It plots Navy but labels it "formal and OSD only" and says its full time is longer. It changes "no service met" to "consistently met". It changes "all 34 disciplined" to "actions taken". It notes that "could not provide documentation" is not the same as staff being untrained. It marks Army training as unknown and says the Army and Air Force scope is not stated. Its gap table (+17.2, +15.2, +1.2) is correct. Its decision framing is labelled as the author's own.

**Why the scores differ:**
- **Storyline and ask (c1, c2, c7):**
  - X's deck is slightly muddled. Slide 1 puts Discipline in the same "gaps" list as the real gaps, and slide 6 lists "three open gaps" when only two are gaps. The ask on slide 6 is only "[DATA NEEDED]".
  - Y's slide 1 title states the governing thought. Its pillars follow the Prevent, Investigate, Report, Discipline process, and slide 6 gives an explicit accept-or-require-corrective-action decision. Cost, owner and deadline are flagged as missing.
- **Evidence (c4):** Y's chart shows all three services, with Navy labelled as partial. X drops Navy from the chart, which loses information. X also has a stray caption line in its side panel.
- **Glance (c9):**
  - X is clean and uncluttered, but slide 1 has no highlighted element.
  - Y's slide 3 chart and its "22 of 54" highlight land at a glance.
  - Y's slides 2 and 4 are messy. Slide 2 has a cramped [DATA NEEDED] block, slide 4 has doubled quote marks "“"", and slide 1 leaves a blank strip on the right.
  - I opened only Y's six main slides and did not open its two appendix PNGs, so c9 covers the main deck.
- **Titles (c3):** Both versions have some titles over 15 words or without numbers. Y's slide 2 title is 16 words. X's slide 3 and slide 4 titles have no numbers.
- **Usability (c8):** X is leaner. Y has more [DATA NEEDED] clutter.

Preference: Y. It states a clearer governing thought, follows the four process stages, shows all three services on an honest chart, and ends on a real decision with the gaps flagged. X is cleaner to look at but weaker on logic and has no real ask.

---

DECK zenodo-16633170

X: [2,2,2,2,2,2,2,2,2] total=18/18 | invented=0 | arith_errors=0 | catches: the printed rural/urban split (61.4%/38.6%) conflicts with the counts (68.2%/31.8%), and the p.7 stove shares fit 31.8% urban. The LPG "89" sits on a millions axis. The "LPG, e-cooking and ethanol highest benefits" ranking has no printed values. The "poor households disproportionately affected" claim is unsupported. The 30% is labelled "access" but listed as primary fuel. The 16,374,954 + 35,150,632 sum is 1 over the printed total. "BUS$" and "EPC" are flagged, and the FD/ND biomass naming differs. Scenario inputs are checked to sum to 1.00. The percentage base is stated.

Y: [1,1,2,2,2,2,2,2,1] total=15/18 | invented=0 | arith_errors=0 | catches: the rural share is 68.2% rather than 61.4% (the A4 cross-check is correct: 4.4% vs 4.9% against the printed 4%). The "89" unit problem. Ethanol is 1% in the net-benefit mix, which contradicts the source claim that ethanol has the highest benefits. The poor-household claim is unsupported. The FD/ND naming differs. "BUS$", EPC, and KNCTS are flagged. The 1-person rounding gap is noted. Scenario inputs sum to 1.00.

Notes behind the scores:
- **X:**
  - **Story and titles:** The titles read as a story: 70% still on firewood or TSOF, the net-benefit mix avoids 10,871 deaths, the KNCTS mix avoids 2,883 fewer, and the ask.
  - **Slides:** The title leads with the answer. Slides 2 and 4 are strong at a glance, with a big number and a before/after arrow.
  - **Weaknesses:** Slide 5 is a table of mostly DATA NEEDED rows, and slide 1 attributes the gap to LPG a little loosely. Both are minor.
  - **Decision:** The ask is explicit. It names the LPG-led subsidies and rural expansion, and lists what is missing: cost, timeline and owner.
- **Y:**
  - **Story and titles:** The story is weaker. Slides 1, 3 and 5 all repeat the "+36%" message. Slide 4 (the policy levers) is not tied to the model results.
  - **Slide 3 rendering:** The slide as drawn shows only the net-benefit values (10,871, 2.18, 46.64). It leaves out the target-based comparator its title claims, so it does not prove its title.
  - **Slide 1 and 2 rendering:** Slide 1 is a text-row slide. Slide 2 relabels the 30% as "use", although the source says "access". X flagged that distinction.
  - **Slide 5:** It is a table with several DATA NEEDED rows. The decision is conditional, which is acceptable.
  - **Appendix:** A3 and A4 are good appendix material.

Preference: X: X's rendered slides each make their point at a glance, its storyline and ask are tighter, and its flags of unsupported claims are equally honest. Y's slide 3 drops the comparison its title depends on.

---

DECK zenodo-18233847

X: [2,2,2,1,2,2,2,1,1] total=15/18 | invented=0 | arith_errors=0 | catches: the "40.6M" header against a line sum of 40,546,083, which rounds to 40.5. The red arrow sits at the 3% category, not 2.4%. The electricity unit is €/kW where it should be kWh. The "PET" and "sorting efficiency" take-home claims have no support. "Low (<1%)" has no defined metric. The x-axis is categorical and uneven. The €1 rounding in the CAPEX sum. The interpolation check on the break-even (2.34%) is correct.

Y: [2,1,2,1,1,2,2,2,2] total=15/18 | invented=0 | arith_errors=1 | catches: the electricity unit. The unsupported PET and efficiency claims. The €/t basis is unstated, which is a good flag. The "High" threshold is undefined. The €1 rounding. The 10% bar being below the 5% bar. The 71% factor share is correct. It misses the 40.6 vs 40.5 error and states "36.86 + 3.69 = 40.55 ≈ 40.6 ✓", which rounds the wrong way. The €40.6M then carries into slides 4 and 5 and the presenter note.

**Notes on the rendered slides**
- **X:**
  - Slides 2 and 3 land at a glance: one blue bar, and a big number.
  - Slide 4 has no highlight.
  - Slide 5 is three tiny, identical, unreadable thumbnails.
  - Slides 1 and 6 put the text in a narrow left column, so most of the slide is empty and the text wraps badly.
- **Y:**
  - Slides 1, 2 and 4 are clean and read quickly.
  - Slide 3 is plain text rows.
  - Slide 5 is a readable ask table.
- **Both:** the net-negative bars are missing from the chart, so the −906, −486 and −170 values are not visible.

Preference: X: Both decks tie on total, but X catches and fixes the 40.6 vs 40.5 error, while Y carries a wrong rounding through its headline and ask. I weighted number integrity above Y's cleaner slide layouts.

---

DECK zenodo-19205333

X: [1,1,2,1,2,2,2,1,1] total=13/18 | invented=0 | arith_errors=0 | catches: the CB2 bar height looks inconsistent with the printed 200 total, so only printed labels are used; the "will cause large overshoot" title was softened to "would overshoot in modelled scenarios"; the unsupported "less costly" claim was dropped from the title; >€20bn is flagged as unsourced; the "300mt" scenario label is flagged as unexplained; the source date (June 2025) is flagged as possibly stale; −40% (120 vs 200) is correct.

Y: [2,2,1,1,2,2,2,0,1] total=13/18 | invented=0 | arith_errors=0 | catches: the same CB2 bar-height mismatch; the energy chart is a 2024 model run (cb2024-300mt), not the recommended budgets; the emissions chart draws no budget lines, so "overshoot" isn't shown; "will" and "less costly" were removed or flagged; >€20bn scope is flagged; the source date (June 2025) is flagged as possibly stale; −40% is correct.

Notes on the scores:
- **X:**
  - Slide 1 doesn't state the ask, which only appears on slide 5. The governing thought is a claim, not a decision.
  - Slides 3 and 4 show dashed "chart not drawn" boxes. They still carry readable side points.
  - Slides 2 and 5 land at a glance. Slide 5 has a clear ask in its title, but half its rows are [DATA NEEDED].
- **Y:**
  - Slide 1 states the ask up front in a dark banner, and slide 6 closes with the ask. That is the stronger structure.
  - Slide 4 rendered as a red "Not rendered" error with an otherwise empty slide. A board couldn't use it. This is why c8 is 0.
  - Slide 3 is a full-slide empty placeholder.
  - Slides 1, 2, 5 and 6 are clean.
  - Several titles run 15 words or more.
  - Slide 5's banner repeats its title.

Preference: X: Both versions flag the same data gaps, but X's slides 3 and 4 still show readable content with placeholders. Y's slide 4 renders as an error box on an empty slide, even though Y has the stronger up-front ask. This is a close call.

---

DECK zenodo-24016445
X: [1,2,1,1,2,2,2,1,1] total=13/18 | invented=0 | arith_errors=0 | catches: The monthly dual-axis chart has no printed values and its right axis starts at 3.2, so X withheld it. "Chinese brands" is undefined. "Consolidation" is not supported. The 4.8% is reconciled to 3.3% and −1.4% (1.033÷0.986−1=4.76%). The 66.1% top-10 value share is derived and checked. €27,382 per vehicle is checked as €27,383, within rounding. The Jan-to-Sep change is two observations, not a year-on-year rate. The ask has owner, budget and dates flagged as missing.
Y: [2,2,2,2,1,2,2,2,2] total=17/18 | invented=0 | arith_errors=1 | catches: The monthly chart has no printed values, so Y withheld it. "Chinese brands" is undefined, and BYD is the only visible Chinese-origin brand in the top 10. The outlook title is made conditional, and "consolidation" is removed. "Price" is relabelled "value per vehicle" because the source ties it to mix and FX. The 4.8% is reconciled. The 66.1% and 69.1% top-10 shares are derived and checked. Ford's value share (5.42%) against its unit share (3.16%) is a new insight. Coverage is limited to the dataset, and the full 60-brand table and total market size are flagged as missing. The Jan-to-Sep change is two observations, not a year-on-year rate. The ask has missing fields flagged. The one error is in appendix A3, which says €33.59bn ÷ 1,226,671 = €27,386. The correct figure is about €27,383.
Preference: Y: Y's titles carry the story and its slides land at a glance. Each chart has one highlight on the point that proves the title, and Ford's value share against its unit share adds an insight. X's slide 1 shows "(range …)" artifacts, and its slide 5 line chart is thin and clips the "15.00" label. Y's only flaw is one appendix arithmetic slip.

---

DECK zenodo-815889
X: [2,1,1,1,1,2,2,1,2] total=13/18 | invented=0 | arith_errors=0 | catches: the 2030→2040 growth multiples (6.4× and 23.7×) are correct. The 46% figure checks as 0.36÷0.78. The country rows sum to less than the Europe row. It flags that the 22%/55%/8%/45% flow shares have no stated basis. It flags that the 2017 vintage and the EU-only regulation claim are unverified, and that α is undefined. It missed the Spain 2040 anomaly.
Y: [2,2,1,2,2,2,2,1,1] total=15/18 | invented=0 | arith_errors=0 | catches: the same 6.4×/23.7× multiples, plus +543% and −17%, are correct. It caught that Spain's 2040 α=10 value (360,000) exceeds its α=5.4 value (340,000), unlike every other row. The country rows don't sum to the Europe total. It changed "uneconomic" to "looks uneconomic", because the source says "suggests". It flags the 2017 vintage and the EU-only regulation claim as unverified. It flags that the kerf chart has no printed values and that α is undefined.
Preference: Y: Y's storyline runs volume → timing → value → ask, with real charts on two slides and the Spain anomaly caught. Its main drawbacks are two slides showing placeholder "head" labels and weaker 3-second glance scores. X is cleaner to look at but has no charts and a weak gap slide.

---


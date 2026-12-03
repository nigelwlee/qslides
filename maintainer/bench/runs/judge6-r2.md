```
DECK gao-08-941r
X: [2,2,2,2,2,2,1,2,2] total=17/18 | invented=0 | arith_errors=0 | catches: source's "over 41 percent" is wrong (22÷54=40.7%); Navy 17 months covers only two of three phases, so it is flagged and not ranked; 2008 data currency flagged; GAO tested consistency with the Act and FMR, not adequacy of discipline; no recommendation in source, so ask marked as proposed; FMR 15 months 25 days converted to about 15.8 (labelled as derived)
Y: [2,2,2,1,2,2,1,1,0] total=13/18 | invented=0 | arith_errors=0 | catches: source's "over 41 percent" is wrong (40.7%); Navy 17 months not comparable, so dropped from chart and explained in text; 2008 data currency flagged; consistency is not adequacy; rejected "most cases" overclaim (40.7% is not a majority); "about twice" FMR checked (2.1× and 2.0×); no recommendations in source flagged
Preference: X: X's rendered slides land at a glance (bar chart with an Army highlight and FMR target line, pillars, big number), while Y's rendered slides are mostly text rows. Y's planned chart and callouts did not appear on the slides I viewed. Both versions catch the same source errors and flag the missing ask, so the difference is the rendered slides.
```

I viewed X slides 1–5 and Y slides 1, 2, 4 and 7. I did not view Y slides 3, 5 and 6 or the appendix slides, so the Y glance score rests on that sample.

---

```
DECK zenodo-16633170
X: [2,2,2,1,2,2,1,1,0] total=13/18 | invented=0 | arith_errors=0 | catches: printed 61.4/38.6% rural/urban split conflicts with the population counts (68.2/31.8); LPG label "89" sits on a "Population (Millions)" axis, and 89M exceeds the 51.5M population; "LPG, e-cooking and ethanol have the highest benefits" contradicts the net-benefit mix (ethanol 1%, e-cooking 0%); "poor households disproportionately affected" has no supporting metric; net-benefit and investment totals are not printed; "access" vs "relying on" wording; typos and undefined acronyms
Y: [1,1,1,1,2,1,2,1,1] total=11/18 | invented=0 | arith_errors=0 | catches: printed 61.4/38.6% split conflicts with the population counts, with a useful cross-check against the custom-scenario shares; investment costs appear in the chart with no values; "poor households" claim is unquantified; deforestation and safety are not modelled; unit and acronym gaps; typos. Misses the contradiction between the "e-cooking and ethanol highest benefit" claim and the model's 1% ethanol. Explains the 89 on a millions axis as "consistent" instead of flagging it as a conflict.
Preference: X: X corrects the source's "LPG, e-cooking and ethanol are best" claim against the model's own chart, treats the 89 and "poor households" claims as unsupported, and flags the missing costs. Y's headline ask still rests on the contradicted claim, and its rendered slide 4 has overlapping text. Y's ask to commission costing is the better decision framing, but not enough to outweigh that. Both decks render mostly as text, and X more so.
```

---

```
DECK zenodo-18233847
X: [2,2,2,1,2,2,2,1,0] total=14/18 | invented=0 | arith_errors=0 | catches: header €40.6M vs table sum €40.546M (€40.5M); 247% / 3.47× reconciles; 2.4% not reproduced by interpolation (about 2.3%); €/kW unit should be €/kWh; "Low (<1%)" metric undefined; all three sensitivity panels print 2.4%; "24 NIR Sorter" unclear; PET and sorting-efficiency take-homes unsupported; OPEX total is a floor (3 of 6 items priced)
Y: [2,1,2,1,2,2,1,1,1] total=13/18 | invented=0 | arith_errors=0 | catches: header €40.6M vs €40.546M; 2.4% vs about 2.3% by interpolation; sign convention (legend "cost" vs axis "cost benefit"); categorical x-axis; €/kW unit; "<1%" metric undefined; sensitivity shows +25% only; PET and sorting-efficiency take-homes unsupported; marker drawn at 3% rather than 2.4%
Preference: X: X has a complete storyline that ends on an explicit decision slide, with the gaps flagged. Y's rendered slides land faster, with big numbers and one chart, but it has no ask slide. Its last rendered slide is the OPEX appendix table. X is all text, one slide shows raw markdown pipes, and it has no charts, so the margin is narrow.
```

---

```
DECK zenodo-19205333
X: [2,1,2,0,2,2,1,1,0] total=11/18 | invented=0 | arith_errors=0 | catches: CB2 bar height doesn't match the printed 200; correctly calculates 59%, −20% and −25%; 295/200/160/120 ÷5 gives the annual budgets; "will cause" overclaim softened to "Modelled"; €20bn has no period or basis; "less costly" has no figures; WEM/WAM undefined; footer date vs metadata date; press clippings excluded; third-party viewer source
Y: [2,2,2,1,1,1,2,1,1] total=13/18 | invented=0 | arith_errors=0 | catches: CB2 bar height doesn't match the printed 200 (about 45/yr vs 40/yr); correct −40% CB2→CB4; €20bn has no period or basis; "less costly" has no figures; WEM/WAM undefined; status since June 2025 unknown; no decision request in source; press clippings excluded; scenario name only in URL
Preference: Y: Y's rendered deck has a real bar chart, a pillar summary and a decision slide with its gaps flagged. X's rendered slides are all text, have no charts, and show no ask slide. X's numbers are sounder, and it is more careful about "modelled" versus "will cause".
```

Notes on the scores:
- **Cover and ask slide in X:** X's spec includes a cover and an ask slide, but the six rendered PNGs don't show them. Rendered slide 6 is the Climate Act appendix slide. I scored what was drawn.
- **Units in Y:** Y marks the chart unit as missing. The original chart axis shows greenhouse gas emissions in Mt CO2eq, which is legible, so that flag is overly cautious. X assumed Mt CO2e, which is right but marked "confirm".
- **Title claim in Y:** Y's titles on slides 1, 3 and 6 say "ambitious budgets cost less" with no cost figures behind them. Y flags the gap in the notes, but the title still overstates what the deck can prove.
- **Placeholders in Y:** Y's slides 3 and 4 render as dashed "chart not drawn" boxes.

---

```
DECK zenodo-24016445
X: [2,1,1,2,1,2,1,2,2] total=14/18 | invented=0 | arith_errors=0 | catches: the source's "plateau and possible consolidation" title overclaims; "Chinese brands" is undefined; the Jan→Sep change is two observations, not a year-on-year rate; "within dataset coverage" is undefined; the source's causal claim about mix and FX is unsupported; €27,382 per vehicle reconciles within rounding; top-10 shares (66.1% of value, 69.1% of units) and the +4.8% value per vehicle check out.
Y: [2,2,1,1,2,2,2,1,0] total=13/18 | invented=0 | arith_errors=0 | catches: the same overclaim and undefined-group issues as X; the dual-axis chart on p.6 has a truncated right axis; the unsupported FX/mix causal line; missing coverage, method and FX basis; Ford's €46,960 is 1.7× the market average; top-10 sums and the +4.8% reconcile. Derived figures (~136,300 average month, 1.7×) are correct.
Preference: X: X's rendered slides are the only ones with charts, a big number and highlights that land at a glance, while Y's main deck is nearly all text bullets with no charts. Y has the stronger storyline and a concrete ask, but those gains don't offset its weaker glance and usability.
```

I scored Y's slide 4 and 5 charts as absent because the rendered PNGs show only bullet text, even though the Y spec calls for charts. The rendered Y slide 7 also showed the coverage appendix, not the ask table. I judged Y's ask from the spec text. A few of Y's titles are slightly over 15 words (slide 1 has 17). X has the same problem on slides 1 and 5.

---

```
DECK zenodo-815889
X: [2,1,1,1,2,2,2,1,0] total=12/18 | invented=0 | arith_errors=0 | catches: 6–24× rise computed per slope factor (6.4×, 23.7×); five-country sums sit below the Europe row (4.54 vs 5.4 Mt, 0.86 Mt unexplained); early loss (3,500 t) exceeds 2016 end-of-life waste; 46%/36% flow check (0.36÷0.78; 22%+8%=30%); α, "early loss" and "I" undefined; kerf chart values not printed, so not charted; 2017 claims not assumed current; Germany 43–47% of 2040 total
Y: [2,2,2,1,1,1,2,2,1] total=14/18 | invented=0 | arith_errors=0 | catches: 6.4× / 23.7× growth range; 46% = 0.36÷0.78; kerf chart values are image estimates, so not charted; 2020 values are past forecasts; α and "early loss" undefined; 2017 claims unverified; value-case claims unquantified, so moved to appendix. One doubtful catch: it says 45÷8 contradicts the 4× kerf factor, but those shares are not clearly comparable.
Preference: Y: Y's rendered main slides are easier to read at a glance. It has a clear Situation/Complication/Ask spine, a big-number before/after slide and a pillar slide with one highlight. X's main slides are mostly text lists, though its checks are more thorough.
```

I viewed only slides 1–3 of each version and read the rest from the .md files. Slides 4 and later were not viewed as images. I also couldn't list the image folders, so I guessed the filenames `slide-1.png` and so on, which worked.
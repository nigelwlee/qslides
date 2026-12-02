# Real-world before / after

These are real decks from public sources. Each "after" was produced by **Claude Haiku**, the cheapest tier, following `QUARTERMASTER.md`. The title, bullets and callout are exactly as the model wrote them. The **chart is drawn from the model's own `chart_data:` line**. Every value was checked by hand against the original slide: data labels or tables, never estimates.

**Blind-judged result across 6 decks:** with the Quartermaster, Haiku scored **14.3/16**; without it, **8.8/16**. The Quartermaster version was preferred on 6 of 6 decks. These images come from the v2 run. The latest card (v3, seven checkers) scored 14.5/16 vs 8.7/16. Full method and caveats: [maintainer/bench/results.md](../../maintainer/bench/results.md).

| Before → after | What changed |
|---|---|
| ![](01-gao-timeliness.png) | **GAO briefing to Congress.** A dense bullet slide becomes a sorted bar chart with the 15.8-month FMR timeframe as a reference line. The title says "Army averaged 33 months, about twice the timeframe". The model also flags that "over 41 percent" is wrong (22/54 = 40.7%) and that the Navy figure covers only two phases. |
| ![](02-kenya-cooking.png) | **Kenya clean cooking.** A map, three charts and a legend become one variance chart: policy-target stove shares give up 26.5% of the deaths avoided, and emissions barely move. Each % is calculated from the slide's own figures, e.g. (7,988 − 10,871) ÷ 10,871. |
| ![](03-bioplastic-breakeven.png) | **Bioplastic sorting.** A combo chart with bars, a curve and a legend becomes one line with a zero line, so the break-even is visible. The title quantifies both sides: loses up to €906/t, nets €83–198/t. |
| ![](04-ireland-budgets.png) | **Ireland carbon budgets.** A chart crowded by news clippings becomes four labelled columns, titled "CB3 and CB4 cap emissions 20% and 40% below CB2". The model notes that the CB2 bars on the original (~45/yr × 5 ≈ 225) don't match the 200 label. |
| ![](05-mexico-market.png) | **Mexico automotive market.** A 10-row, 7-column table becomes a sorted bar chart of value share with Nissan highlighted. The title adds the derived total: the top ten hold 66.1% of value. |
| ![](06-pv-waste.png) | **PV recycling.** A table of 54 numbers becomes a slope of the two Europe totals, titled "rises 6–24× from 2030 to 2040, so plan capacity now". Check: 5.4 ÷ 0.84 = 6.4; 4.5 ÷ 0.19 = 23.7. |

Honest note: on one other PV slide, Haiku read approximate values off a chart image. It labelled them "±2 kt", but that breaks the rule, so that chart isn't shown here.

## Sources and licences
| # | Deck | Author / publisher | Licence |
|---|---|---|---|
| 01 | [GAO-08-941R](https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-08-941R/pdf/GAOREPORTS-GAO-08-941R.pdf) | U.S. Government Accountability Office | Public domain (US federal work) |
| 02 | [Cost vs Benefit: The Case of Kenya Clean Cooking](https://zenodo.org/records/16633170) | Rukia Khamis | CC BY 4.0 |
| 03 | [Cost-Benefit Analysis of Bioplastic Sorting](https://zenodo.org/records/18233847) | Wang Li; Steven De Meester | CC BY 4.0 |
| 04 | [Ireland's proposed Second Carbon Budget Programme](https://zenodo.org/records/19205333) | Hannah Daly | CC BY 4.0 |
| 05 | [Mexico: Automotive Market](https://zenodo.org/records/24016445) | Oleksii Kartashov | CC BY 4.0 |
| 06 | [Market analysis and business models for a circular economy in PV](https://zenodo.org/records/815889) | Robert Thomas; Marie-Charlotte Hoffman; David Pell | CC BY 4.0 |

The "before" images are unmodified renders of the original slides. The "after" panels are new works derived from the originals, under the same licences. The originals were chosen as realistic test material, not as criticism of their authors; most were written for a research audience, not a board.

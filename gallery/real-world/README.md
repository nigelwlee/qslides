# Real-world before / after

These are real decks from public sources. Each "after" was produced by **Claude Haiku**, the cheapest tier, following `QUARTERMASTER.md`. It is shown as a wireframe of the slide spec the model wrote: the chart is described rather than drawn, and no data is invented.

**Blind-judged result across 6 decks:** with the Quartermaster, Haiku scored **14.2/16**; without it, **9.2/16**. The Quartermaster version was preferred on 6 of 6 decks. Full method and caveats: [maintainer/bench/results.md](../../maintainer/bench/results.md).

| Before → after | What changed |
|---|---|
| ![](01-gao-timeliness.png) | **GAO briefing to Congress.** A dense bullet slide becomes an action title ("about twice the 15.8-month timeframe") with a sorted bar chart spec and a reference line. It also catches that "over 41 percent" is wrong (22/54 = 40.7%) and that the Navy figure isn't comparable. |
| ![](02-kenya-cooking.png) | **Kenya clean cooking.** A topic title plus a table and map becomes one message (70% still cook on firewood) with one callout. It flags that the stated rural share (61.4%) contradicts the population figures (68.2%). |
| ![](03-bioplastic-breakeven.png) | **Bioplastic sorting cost-benefit.** A busy combo chart becomes a quantified title (loses €170/t at 1%, gains €83/t at 3%) and a cleaner chart spec. It notes the 2.4% break-even can't be reproduced from the plotted points (it gets ≈2.3%). |
| ![](04-mexico-market.png) | **Mexico automotive market.** The original is already clean, so the change is smaller. A topic title ("key observations") becomes the quantified finding. The derived +4.8% per vehicle is checked (1.033 ÷ 0.986). It also flags that January vs September is two data points, not year-on-year growth, and asks for the 2025 comparison. |
| ![](05-pv-waste.png) | **PV recycling.** A text-and-table slide becomes "0.19–0.84 Mt by 2030: plan recycling capacity now", with derived shares checked (Germany 51%, five countries 87%). |

## Sources and licences
| # | Deck | Author / publisher | Licence |
|---|---|---|---|
| 01 | [GAO-08-941R](https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-08-941R/pdf/GAOREPORTS-GAO-08-941R.pdf) | U.S. Government Accountability Office | Public domain (US federal work) |
| 02 | [Cost vs Benefit: The Case of Kenya Clean Cooking](https://zenodo.org/records/16633170) | Rukia Khamis | CC BY 4.0 |
| 03 | [Cost-Benefit Analysis of Bioplastic Sorting](https://zenodo.org/records/18233847) | Wang Li; Steven De Meester | CC BY 4.0 |
| 04 | [Mexico: Automotive Market](https://zenodo.org/records/24016445) | Oleksii Kartashov | CC BY 4.0 |
| 05 | [Market analysis and business models for a circular economy in PV](https://zenodo.org/records/815889) | Robert Thomas; Marie-Charlotte Hoffman; David Pell | CC BY 4.0 |

The "before" images are unmodified renders of the original slides. The "after" panels are new works derived from the originals, under the same licences. The originals were chosen as realistic test material, not as criticism of their authors; most were written for a research audience, not a board.

# Chart craft: how to draw each chart well, and where each rule lives

`skills/chart-so-what` decides *which* chart proves the message. This file covers how to *draw* it well. The rules
come from public chart guides, summarised in our own words with the sources listed at the end. No text or images
are copied from them.

Where a rule lives: **build** = `skills/chart-so-what` (the builder follows it); **check** = `agents/chart-checker.md`
(a numbered row); **lint** = `render/lint_slides.py` (measured on the rendered slide); **renderer** = drawn that way
by `render/patterns.py` or `render/vegalite.py`, so a builder gets it for free.

## Across every chart
| Rule | Lives in | Source |
|---|---|---|
| The slide title states the finding. The chart's subtitle names the measure, unit and period ("Revenue by region, $M, FY2024"). Don't state the finding twice. | build, check 3 | [T1] [T2] |
| **Echo the title in the chart.** The item the title names is the item in the accent colour or bold, so the eye goes from title to proof. | build, check 12 | [T2] |
| **Grey first, then add colour back** only to what proves the title. Never grey out something as important as the coloured item. | build, check 2 | [C1] [C2] |
| **One accent hue.** A second level of emphasis is a lighter shade of the same accent, never a new hue. | build, check 13, lint L7 | [C1] [C3] |
| **Cut colour you don't need.** If position already separates the groups, drop the colour. Fold small groups into "Other". If colour can't carry the categories, use small multiples. | build, check 13 | [C3] |
| **Label in place** and drop the legend whenever labels fit beside the data. | build, check 18 | [T1] [C3] |
| **Compact numbers** (12.8k, $20M) where the eye lands, not an axis note saying "in millions". | build | [T1] |
| **Annotate the why.** One short note beside a turn, spike or outlier. Use two text levels only: labels and notes. | build | [T1] [L1] |
| **No rotated text.** If category names don't fit, use horizontal bars. Axis names sit horizontally above the axis. | build, check 18, lint L8, renderer | [T1] |

## By chart type
**Waterfall** [W1]
- Use one only when the path from start to end matters. If the total doesn't matter, use plain bars. *(check 1)*
- Three roles, drawn the same in every waterfall in the deck: totals dark, increases light grey, decreases dark grey. Red only with `decreases=bad`, when every fall is bad news (a neutral or good fall, such as a cost saving, never turns red). The step the title names takes the accent. *(renderer, check 14)*
- Order steps for the story (largest first, or gains then losses). Keep time-based steps in time order. *(check 14)*
- Add a subtotal bar where an intermediate result helps the reader keep their place: `Gross margin=sub`. *(renderer)*
- Label every step and drop gridlines. *(renderer)*

**Line** [L1]
- Label each line at its end in its own colour. Context lines are grey and thin. *(build)*
- Mark the forecast (hollow, dashed or shaded) so it can't be read as actuals. *(check 15, `forecast=`)*
- Add one comparison line (average, target or prior year) when it gives the trend meaning. *(build, `line=`)*
- Lines are for time. Compare categories with bars. *(check 1)*

**Stacked and 100% stacked bars** [S1]
- Put the segment the reader must compare on the baseline. In a 100% stack, put the two key segments at the two ends. *(build)*
- Keep gaps between bars narrower than the bars. Sort by natural order or by size. *(build)*
- Labels go inside the segment ends. Separate similar colours with thin white lines. *(build)*

**Dumbbell (gap between two values)** [D1]
- Sort rows by the size of the gap, or by the end value if the level matters more. *(build)*
- Name the two dots once, above the first row, with no legend. Print the difference at the end of each row. *(build)*
- Add a reference line for the target or the average. The axis need not start at zero, because position carries the value. *(build)*

**Small multiples** [M1] [M2]
- Use them when one chart would turn into spaghetti. They compare shapes, not exact values. *(check 11)*
- Use one template and one scale in every panel, with the other series faint behind each panel. If the scales differ, say so loudly. *(check 16)*
- Show only the panels that support the message, sorted by something you state. Put the rest in the appendix. *(build)*

**Scatter** [X1]
- The title states the relationship. Say what one dot is. Name the high and low end of each axis in plain words. *(build)*
- Use a trend line or quadrants, not both. Label the trend line with its message. *(build)*
- Label only the dots that carry the story. *(build, check 7)*

**Tables** [B1]
- Use a table for looking up values and a chart for seeing a pattern. *(check 1)*
- Cut columns that don't serve the question. Round, abbreviate and prefer long-and-narrow. Use zebra stripes only on long tables. *(build)*

**Big number / KPI** [K1]
- Never show a number alone. Add the target or the prior value, and the gap in absolute and percentage terms. *(check 17, `big-number` compare lines)*
- Show at most about five KPIs at once. The main value is the largest element. Colour and arrows go on the gap, not the headline. *(build)*

**Pie** [P1]
- Use a pie only for one total split into at most 3 parts. With two values, write the number in text instead. Never use several pies to compare totals. *(check 1)*
- Colour the slice that matters and keep the rest in shades of one hue. *(build)*

## Not adopted
- **"Keep the slide title to one line."** The pack keeps its ≤15-word action title, because it needs room for the "because".
- **"Up to about 5 pie slices."** The pack keeps 3; with more, a sorted bar compares better.

## Sources
Guides read for this file. The ideas are summarised in our own words; the links are for further reading.
- [T1] Datawrapper (Lisa Charlotte Muth), *Text in data visualizations*, 2022. https://www.datawrapper.de/blog/text-in-data-visualizations
- [T2] Storytelling with Data (Alex Velez), *Transforming slide titles*, 2020. https://www.storytellingwithdata.com/blog/2020/3/5/transforming-slide-titles
- [C1] Datawrapper (Lisa Charlotte Muth), *Emphasize with color*, 2023. https://www.datawrapper.de/blog/emphasize-with-color-in-data-visualizations
- [C2] Storytelling with Data (Amy Esselman), *Apply color thoughtfully*. https://www.storytellingwithdata.com/blog/apply-color-thoughtfully-in-your-graphs
- [C3] Datawrapper (Lisa Charlotte Muth), *10 ways to use fewer colors*, 2022. https://www.datawrapper.de/blog/10-ways-to-use-fewer-colors-in-your-data-visualizations
- [W1] Datawrapper (Lisa Charlotte Muth), *Waterfall charts guide*, 2026. https://www.datawrapper.de/blog/waterfall-charts-guide
- [L1] Datawrapper (Lisa Charlotte Muth), *Line charts*, 2018. https://www.datawrapper.de/blog/line-charts
- [S1] Storytelling with Data (Alex Velez), *Stacked bars*. https://www.storytellingwithdata.com/blog/stacked-bars
- [D1] Plotly, *Dumbbell chart guide*, 2026. https://plotly.com/blog/dumbbell-chart-guide/
- [M1] Datawrapper (Lisa Charlotte Muth), *Small multiple line charts*, 2024. https://www.datawrapper.de/blog/what-to-consider-when-creating-small-multiple-line-charts
- [M2] Pew Research Center, *How Pew Research Center uses small multiple charts*, 2018. https://www.pewresearch.org/decoded/2018/12/20/how-pew-research-center-uses-small-multiple-charts/
- [X1] data.europa.eu Data Visualisation Guide, *Explaining scatter plots*, 2023. https://data.europa.eu/apps/data-visualisation-guide/explaining-scatter-plots
- [B1] Datawrapper (Lisa Charlotte Muth), *Tables*, 2019. https://www.datawrapper.de/blog/tables
- [K1] Tabular Editor, *KPI card best practices*, 2026. https://tabulareditor.com/blog/kpi-card-best-practices-dashboard-design
- [P1] Datawrapper (Lisa Charlotte Muth), *Pie charts*, 2018. https://www.datawrapper.de/blog/pie-charts

# Chart Chooser (full reference)

Start from the **message**. Every quantitative message makes one of these comparisons (after Gene Zelazny's *Say It With Charts*).

| Comparison | The message says… | Best chart | Good alternative | Never |
|---|---|---|---|---|
| **Ranking** | X is the largest, smallest, or ranks above Y | Horizontal bar, sorted descending, with the key bar highlighted | Dot plot | Unsorted bars; pie |
| **Time series** | X grew, fell, peaked or recovered | Column chart (≤8 periods) | Line (many periods; ≤4 lines, with one highlighted) | 3D columns; dual axes; >4 coloured lines |
| **Parts of a whole** | X is N% of the total; the mix shifted | Simple sorted bar of shares, or a 100% stacked bar (to compare mixes) | Pie **only** with ≤3 slices and one clear winner | Pies with >3 slices; donuts; 3D pies; comparing two pies |
| **Bridge / drivers** | Y changed from A to B because of C, D, E | Waterfall, with the biggest driver highlighted | Sorted bar of the deltas | Stacked columns |
| **Variance vs plan** | We beat or missed plan by X | Horizontal bar of the variance (%, or $), with misses in red | Bullet chart | Two side-by-side pies; clustered bars + legend |
| **Distribution** | Values are concentrated, spread out or skewed | Histogram | Box plot; strip plot | Average alone |
| **Correlation** | X rises with Y; outliers exist | Scatter with outliers labelled | Paired bar (two sorted bars, back to back) | Dual-axis line chart |
| **Share change** | Share moved from A to B over time | Slope chart (2 points in time) with the mover highlighted | 100% stacked bars for 2 periods | Two pies |
| **Few big numbers** | 1–3 key facts | Big-number callouts with a short label each | A small table | A chart for 2 data points |

## Ten rules that apply to every chart
1. The chart title is the **message**. Units go in a subtitle ("$M, FY2024").
2. Highlight **one** thing, the thing the title talks about, in the accent colour. Everything else is grey.
3. Label the data directly. Remove the legend wherever possible.
4. Sort by value unless the categories have a natural order.
5. Bars start at zero. Lines may zoom in, but label the axis clearly.
6. No 3D, gradients, shadows, heavy gridlines or data markers on every point.
7. Use one number format and precision level per chart (and per deck).
8. Use ≤6 categories in bars where possible; group the long tail into "Other".
9. Red only for genuinely bad values. Never rely on red vs green alone.
10. Always include a source line with the date.

## Fix-it table (bad → good)
| You see | Do this |
|---|---|
| A pie with 6 slices | Sorted horizontal bar of the shares; highlight the slice the message is about |
| A 6-line "spaghetti" chart | Grey out all lines but one; label each line's end; highlight the one the title is about |
| A dense table of numbers | Find the one comparison that matters; chart only that; move the table to the appendix |
| Bars + line on two axes | Two small charts, stacked, sharing the x-axis |
| A legend with 4 colours | Direct labels on the bars or at the line ends; grey + one accent |
| Labels on every point + gridlines | Label the first, last and key point only; remove the gridlines; add one callout |

See `gallery/charts/` for rendered before/after pairs.

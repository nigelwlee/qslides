CHECK chart: FAIL
| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| C1 | chart | 2 | blocking | 2 highlight = title | "highlight=South" vs title "North has the worst on-time rate" | Highlight North: chart_data: type=bar; unit=% on time; highlight=North; South=96; West=93; East=90; North=81; ref=95 |
| C2 | chart | 3 | blocking | 6 honest axes | "y-axis starts at 75%" on a column chart | Start the axis at 0. chart_data: type=column; unit=% on time; highlight=2024; 2023=90; 2024=81. (Stronger option, polish: type=slope; x=2023,2024; North=90>81) |
| C3 | chart | 3 | fix | 5 chart_data is drawable | "x=2023,2024; North=90,81" puts two values on one label; column format is Label=value pairs | Use the same line as C2: 2023=90; 2024=81 (values already on the slide) |
| C4 | chart | 4 | fix | 1 message to chart | "chart: pie, 5 slices, legend" | Sorted horizontal bar, no legend. chart_data type conflicts with the spec: spec says pie, data says bar. Use type=bar; unit=$M; highlight=North; North=3.9; East=1.2; West=0.8; South=0.3; Other=0.2 (sums to the 6.4 in the title) |
| C5 | chart | 4 | fix | 2 highlight = title (missing) | no highlight in chart or chart_data | Add highlight=North (covered by the C4 chart_data line) |
| C6 | chart | 5 | fix | 5 chart_data is drawable | x has 6 periods (Jan to Jun) but North has 5 values (40,55,70,95,120) | Either drop Jun from x (x=Jan,Feb,Mar,Apr,May) or add the value: North June = [DATA NEEDED: North late deliveries, June]. Do not estimate it |
| C7 | chart | 5 | fix | 2 highlight = title (missing) | no highlight in chart_data | Add highlight=North to the line series, e.g. type=line; unit=late deliveries/week; highlight=North; x=Jan,Feb,Mar,Apr,May; North=40,55,70,95,120 |
| C8 | chart | 6 | fix | 8 missing chart | title compares North with three peers; "chart: none; chart_data: none" | Add type=bar: unit=% on time; highlight=North; South=96; West=93; East=90; North=81 (all from the body text) |
| C9 | chart | 7 | fix | 9 consistency | unit "share (0–1)", values 0.90 and 0.94; slides 2 and 3 use "% on time" with values such as 90 and 81 | Use the deck's metric unit: type=column; unit=% on time; highlight=After fix; Today=90; After fix=94 |
| C10 | chart | 7 | fix | 2 highlight = title (missing) | no highlight in chart_data; title is about "After fix" | Covered by the C9 fix line (highlight=After fix) |
| C11 | chart | 2, 6 | polish | 10 variety with purpose | slide 6 chart (C8) repeats the same four values and ranking as slide 2 | Merge the two slides, or keep the slide 6 chart as the only ranking and let slide 2 carry the target line. Not required for a PASS |

CHECK chart: PASS

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| C1 | chart | 2 | fix | 1 message→chart | "chart: bar; ... ref=15.8" against title "did not consistently meet the 15-month-25-day standard" | The title compares each service with a standard (vs target), which the checker maps to variance bars. Either keep the bar chart and say so, or switch to variance bars: type=bar; unit=months vs standard; highlight=Army and Air Force; Army=+17.2; Air Force=+15.2; zero line=standard (15.8). Gaps are derived from 33 - 15.8 and 31 - 15.8. |
| C2 | chart | 2 | fix | 3 proves title | title "did not consistently meet"; chart shows two period averages only | The chart can confirm "did not meet" on average. It cannot show "consistently". Drop "consistently" from the title, or add the per-case evidence that supports it. |
| C3 | chart | A2 | fix | 3 proves title | same chart as slide 2; title "Army 33 and Air Force 31 months on average" | Same as C1: the variance-bar option applies here too, so slide 2 and A2 stay in step (rule 9). |
| C4 | chart | 2, A2 | polish | 2 highlight = title | "highlight = Army and Air Force" with only those two bars plotted | Both bars are highlighted, so nothing is grey and the highlight does no work. Plot both bars in one colour and let the reference line carry the emphasis, or highlight the gap instead. |
| C5 | chart | 2, A2 | polish | 6 honest axes | "chart: bar; ... unit in subtitle" (no axis baseline stated) | No truncation is shown, but the spec does not say so. Add "y-axis min = 0" to chart_data. |

Checks passed
- chart_data is drawable on both charts: type=bar, unit=months, every label has a value, the reference value is given (15.8, which is 15 + 25/30 = 15.83, rounded).
- Slides 2 and A2 use identical charts, so they are consistent (rule 9).
- Navy's 17 months is left off the chart and the reason is given in the notes, so no unlike values are compared.
- No missing charts (rule 8). Slides 1, 3, 4, 5, A1, A3-A8 are text slides whose titles make no numeric comparison.
- Labels are direct, with values on the bars and no legend.

Severity note: no row is blocking. Nothing in the charts truncates or misdirects; the highlight is not wrong, and the chart does not contradict its title.

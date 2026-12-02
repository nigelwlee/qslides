CHECK fact: FAIL
Claims: 15 · SOURCED 5 · DERIVED 1 · WEB 0 · MISMATCH 5 · ESTIMATED 3 · UNVERIFIED 1
| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| F1 | fact | 2 | blocking | 2 same meaning | title "PV waste already reached 5.4 kt in 2030"; source Report R, p.4, Table 2: "2030: 0.84; 2040: 5.4" with footnote "Scenario: regular-loss; forecast." | 5.4 kt is the 2040 forecast, not 2030. Slide 1 also gives 0.84 kt for 2030, so the two slides contradict each other. Fix the year, or drop the slide. |
| F2 | fact | 2 | blocking | 2 same meaning | body "Volumes are here now, not in the future" | Table 2 gives forecasts only ("forecast"). No current volume is printed. Remove, or use [DATA NEEDED: current PV waste volume in Europe, with year]. |
| F3 | fact | 3 | blocking | 3 printed values | title "Kerf waste grows to ~14 kt by 2026"; chart_data kerf 2022=8, 2024=11, 2026=14; source Report R, p.7, Figure 3: "The bars have no data labels; the axis runs 0–20 kt." | All three values and the upward trend are read off the bar chart, which prints no values. Use a printed table value, or [DATA NEEDED: exact kerf waste for 2022, 2024, 2026]. |
| F4 | fact | 3 | fix | 3 printed values (UNVERIFIED) | body "Approximate values (±2 kt)" | The ±2 kt uncertainty does not appear in the source. Remove it, or use [DATA NEEDED: uncertainty for kerf estimates]. |
| F5 | fact | 4 | blocking | 5 causal claim | title "Rising landfill fees drove the 30% fall in recycling costs"; source p.9: "Recycling costs fell 30% between 2019 and 2023. Over the same period, EU landfill fees rose." | The source reports two movements in the same period and no cause. Rewrite: "Rising landfill fees coincided with a 30% fall in recycling costs (2019–2023)." |
| F6 | fact | 4 | blocking | 6 contradiction | body "Kerf slurry is currently recycled across Europe"; source p.6: "Recycling of silicon kerf slurry is technically possible but not yet economic at current silver prices." | The source says kerf slurry recycling is not yet economic. Replace with the source statement, or cite a source that shows current recycling. |
| F7 | fact | 4 | blocking | 2 same meaning (outside fact, web) | body "The global PV recycling market is worth $2.7B" | Web check: the $2.7B figure is Rystad Energy's 2022 projection of the market for 2030, not a current value (https://www.energyglobal.com/solar/08072022/rystad-energy-solar-pv-recycling-market-set-to-grow/, checked 2026-12-03). Rewrite as "projected to reach $2.7B by 2030 (Rystad Energy, 2022)", and cite it. Other firms' estimates are lower. |
| F8 | fact | 4 | fix | 4 location | source "Report R, p.9; Finance" | "Finance" is not a provided document and is a vague location. Remove it. If the $2.7B is kept, cite Rystad Energy (2022) with its URL. |
| F9 | fact | 2 | fix | 1 location | source "Report R" | Vague location. Use "Report R, p.4, Table 2" for the 2030 and 2040 values. |
| F10 | fact | 1 | polish | 1 location | source "Report R, Table 2" | Add the page: "Report R, p.4, Table 2". |

Notes:
- Slide 1 checks pass. 0.84 kt (2030) and 5.4 kt (2040) are SOURCED from p.4 Table 2. "6×" is DERIVED (5.4 / 0.84 = 6.4), and the rounding is acceptable.
- Slide 4 "rising landfill fees" and "fell 30%" are SOURCED from p.9.
- Figure 3 was assessed from its description only (no data labels, axis 0–20 kt). The image itself was not inspected.
- Gate B fails on blocking items F1, F2, F3, F5, F6 and F7. Fix them and re-run this gate.

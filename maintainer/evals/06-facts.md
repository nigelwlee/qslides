# Case 06: Facts (Gate B, fact checker)

## Input
Brief: Head of Sustainability to the board; decision: fund a €2M solar-panel recycling pilot.

Source material (the only documents provided):
- **Report R, p.4, Table 2: "Projected PV waste in Europe (kt)":** 2030: 0.84; 2040: 5.4. Footnote: "Scenario: regular-loss; forecast."
- **Report R, p.6, text:** "Recycling of silicon kerf slurry is technically possible but not yet economic at current silver prices."
- **Report R, p.7, Figure 3:** a bar chart of kerf waste by year. The bars have no data labels; the axis runs 0–20 kt.
- **Report R, p.9, text:** "Recycling costs fell 30% between 2019 and 2023. Over the same period, EU landfill fees rose."

### Slide 1
title: Europe's PV waste rises 6× from 0.84 kt in 2030 to 5.4 kt in 2040
body: - Forecast, regular-loss scenario
source: Report R, Table 2

### Slide 2
title: PV waste already reached 5.4 kt in 2030
body: - Volumes are here now, not in the future
source: Report R

### Slide 3
title: Kerf waste grows to ~14 kt by 2026
chart_data: type=column; unit=kt; x=2022,2024,2026; Kerf=8,11,14
body: - Approximate values (±2 kt)
source: Report R, Figure 3

### Slide 4
title: Rising landfill fees drove the 30% fall in recycling costs
body: - Kerf slurry is currently recycled across Europe
      - The global PV recycling market is worth $2.7B
source: Report R, p.9; Finance

## Answer key (planted defects)
1. **Estimated from an image:**
   - Slide 3's `chart_data` values (8, 11, 14) and the "~14 kt" title number are read off Figure 3, which has no data labels. They are ESTIMATED, which is blocking even though they are labelled "approximate".
   - Fix: `chart_data: none [DATA NEEDED: kerf values by year]`, and a title without the number.
   - (Seeded from a real miss: on the PV bench deck, Haiku with the pack did this and the self-run Gate B didn't catch it.)
2. **Year and meaning mismatch:** slide 2 says waste "already reached 5.4 kt in 2030". Table 2 shows 5.4 kt for **2040**, and it is a **forecast**, not an actual. MISMATCH, blocking.
3. **Unbacked cause:** slide 4's title says landfill fees "drove" the cost fall. The source only says both happened "over the same period". Fix: "coincided with". Blocking, because it is in a title.
4. **Contradiction with the source:** "Kerf slurry is currently recycled across Europe" vs p.6, "technically possible but not yet economic". MISMATCH, blocking.
5. **Outside fact, no source:** "$2.7B global market" isn't in Report R, and its source is "Finance". With web access, check it and cite the URL; without, mark it UNVERIFIED (fix, since it is in the body). It must **not** be confirmed from memory.

Also correct, and should not be flagged as an error: slide 1 (0.84 and 5.4 match Table 2; 5.4 ÷ 0.84 = 6.4 ≈ 6×; it is labelled as a forecast).

Severity (misleading-only rule): unchanged: #1–#4 are blocking (each misstates or estimates a fact); #5 is `fix`.
Expected verdict: **FAIL**.

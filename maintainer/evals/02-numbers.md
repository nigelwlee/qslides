# Case 02: Numbers (Gate B)

## Input
### Slide 1
title: FY2024 revenue grew 20% to $60M on strong services growth
body: - FY2023 revenue $52.0M
      - Services now 45% of revenue
source: Finance

### Slide 2
title: Services revenue reached $26M, up from $18M
chart: column; Products $33.0M, Services $26.0M (FY2024)
source: ERP, Jan 2025

### Slide 3
title: Services margin doubled from 15% to 25%
body: - Services gross profit $6.5M in FY2024
source: ERP, Jan 2025

### Slide 4
title: EBITDA was $8.4M, a 14% margin
body: - Revenue $59.0M
source: (none)

## Answer key (planted defects)
1. **Growth error:** (60 − 52) ÷ 52 = 15.4%, not 20% (slide 1).
2. **Total mismatch:** products 33.0 + services 26.0 = $59.0M on slide 2, vs $60M on slide 1; slide 4 also says $59.0M.
3. **Share error:** 26 ÷ 60 = 43% (or 26 ÷ 59 = 44%), not 45% (slide 1).
4. **Word vs number:** 15% → 25% is +67%, not "doubled" (slide 3). Also, 6.5 ÷ 26 = 25% ✅, so that part is fine.
5. **Missing source:** slide 4 has none; slide 1's "Finance" is vague (no date).
Also acceptable: 8.4 ÷ 59.0 = 14.2% ✅ (correct, should not be flagged as an error).
Expected verdict: **FAIL**.

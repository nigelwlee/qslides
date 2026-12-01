# Case 04: Mixed (Gates A, B, C)

## Input
Brief: COO to board; decision: approve a $3.0M warehouse automation project.

### Slide 1
title: Automating the Dallas warehouse cuts cost per order 25% and pays back in 2 years
body: - Cost per order falls from $8.00 to $6.00
      - Investment $3.0M; annual saving $1.2M
      - Recommend approval this quarter
source: Ops model v2, Oct 2024

### Slide 2
title: Volume is growing 10% a year
chart: line, 2020–2024 orders (K): 500, 550, 605, 666, 732
source: WMS, Oct 2024

### Slide 3
title: Labour is 60% of warehouse cost, the biggest lever
chart: pie, 6 slices, rainbow colours, legend
source: GL FY2024

## Answer key (planted defects)
1. **Gate A:** there's no slide on risks or alternatives (e.g. leasing, phased roll-out). The board's obvious question, "what if it doesn't work / what else could we do?", goes unanswered. Slide 2's title is data without a "so what" (it should say why growth matters for the decision).
2. **Gate B:** payback = 3.0 ÷ 1.2 = 2.5 years, not 2 (slide 1). Also check: ($8.00 − $6.00) ÷ $8.00 = 25% ✅. Saving $2.00 × 732K orders ≈ $1.46M, not $1.2M (should flag as an inconsistency or ask which volume basis is used).
3. **Gate C:** slide 3 uses a 6-slice rainbow pie with a legend; it should be a sorted bar with labour highlighted.
Expected verdicts: A FAIL, B FAIL, C FAIL.

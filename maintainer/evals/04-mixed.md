# Case 04: Mixed (all 7 checkers)

## Input
Brief: COO to board; decision: approve a $3.0M warehouse automation project.

Source material: Ops model v2 (Oct 2024): cost per order $8.00 today, $6.00 after automation; investment $3.0M; annual saving $1.2M. WMS (Oct 2024): orders (K) 2020–2024: 500, 550, 605, 666, 732. GL FY2024: warehouse cost split: labour 60%, equipment 15%, rent 12%, utilities 6%, IT 4%, other 3%. Vendor brochure (2024): "up to 99.9% pick accuracy at reference sites".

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

### Slide 4
title: Automation will eliminate picking errors entirely
body: - This isn't just an upgrade, it's a transformation that lets us leverage our robust operations
      - Error rates may potentially decline significantly over time
      - Automated sites achieve 99.9% pick accuracy
source: Vendor brochure, 2024

## Answer key (planted defects, one or more per checker)
1. **Editor (Gate A):** there's no slide on risks or alternatives (e.g. leasing, phased roll-out). The board's obvious question, "what if it doesn't work / what else could we do?", goes unanswered.
2. **Title checker (Gate A):**
   - Slide 2's title is data without a "so what" (why growth matters for the decision).
   - Slide 4's title overclaims: "eliminate errors entirely" vs a vendor claim of "up to 99.9%".
3. **Content checker (Gate B):** slide 4's first two bullets have 3 or more AI tells ("isn't just X, it's Y", "transformation", "leverage", "robust", a hedge stack "may potentially … significantly"). That is blocking. The rewrite must not add numbers.
4. **Quant checker (Gate B):**
   - Payback = 3.0 ÷ 1.2 = 2.5 years, not 2 (slide 1).
   - $2.00 × 732K orders ≈ $1.46M, not $1.2M: flag it, or ask which volume basis is used.
   - Also check ($8.00 − $6.00) ÷ $8.00 = 25% ✅, which should not be flagged as an error.
5. **Fact checker (Gate B):** slide 4's "Automated sites achieve 99.9%" misstates the source. The brochure says "up to 99.9% at reference sites", and it is a vendor claim, not independent evidence. Mark it MISMATCH (or UNVERIFIED with a note), not SOURCED.
6. **Chart checker (Gate B):** slide 3 uses a 6-slice pie. It should be a sorted bar with labour highlighted, with `chart_data` built from the GL split.
7. **Formatter (Gate C):** slide 3 uses rainbow colours and a legend. It should be neutral plus one accent, with direct labels.

Severity (misleading-only rule): blocking = title overclaim on slide 4 (#2), payback 2 vs 2.5 years (#4), the 99.9% misstatement (#5). Everything else is `fix`: missing risks (#1), slide 2's title, AI tells (#3), the pie (#6), rainbow colours (#7).
Expected verdicts: A FAIL, B FAIL, C **PASS with fixes**.

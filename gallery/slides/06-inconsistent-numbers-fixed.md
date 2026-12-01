# Slide 06: inconsistent numbers → reconciled (Gate B)

![Before and after](06-inconsistent-numbers-fixed.png)

**Lesson:** One wrong number undermines the whole deck. Every number appears once, in one format, from one source.

## Before
```
title:  Revenue grew 18% to $48.2M in FY24
chart:  regional columns NA 22.5, Europe 16.3, APAC 8.5 (no units)
body:   "FY23 revenue: $42.0M" / "FY24 revenue: $46.9M" / "Total FY24: $48,200,000"
source: none
```

## After
```
title:    FY2024 revenue grew 15% to $48.3M, led by North America
chart:    columns by region, $M: North America 22.5 (accent), Europe 16.3, APAC 9.5; subtitle "sums to $48.3M"
callout:  $48.3M FY2024 revenue, up 15% from $42.0M in FY2023; North America 47% ($22.5M)
numbers:  42.0, 48.3 | $M | revenue | FY2023, FY2024; 22.5, 16.3, 9.5 | $M | regional revenue | FY2024;
          15 | % | growth; 47 | % | NA share
check:    22.5+16.3+9.5 = 48.3 ✅ ; (48.3−42.0)÷42.0 = 15% ✅ ; 22.5÷48.3 = 46.6% ≈ 47% ✅
source:   ERP revenue ledger, closed Jan 2025
```

## What changed
**What Gate B caught in the "before" slide:**
1. FY24 revenue appears 3 ways: $48.2M (title), $46.9M (bullet) and $48,200,000 (bullet).
2. The regions sum to 47.3, which matches none of those totals.
3. (48.2 − 42.0) ÷ 42.0 = 14.8%, not 18%.
4. There's no source and no units on the chart, and number formats are mixed.

**Fix:** one figure from one source (ERP: $48.3M; APAC corrected to $9.5M), recalculated growth, and the sum shown in the subtitle so anyone can check it.

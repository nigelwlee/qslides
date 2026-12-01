# Slide 03: data dump → one chart, one message

![Before and after](03-data-dump-to-one-message.png)

**Lesson:** Find the insight in the table and chart only that. The table goes to the appendix.

## Before
```
title:  Regional Operations Data FY2024
body:   9-column table × 4 regions (orders, revenue, cost, cost/order, stores, FTE, NPS, on-time %)
        "Data shows variation across regions. See appendix for further analysis."
```

## After
```
title:    West's cost per order is $9.80, 36% above average, driven by store-to-door delivery
chart:    horizontal bar, sorted; cost per order by region; West (accent) 9.80, North 7.20, South 6.60,
          East 5.20, Average 7.20 (dark grey)
callout:  +36% vs average; 62% of West orders use store-to-door delivery (company: 24%)
numbers:  9.80, 7.20, 6.60, 5.20, 7.20 | $ per order | FY2024; 36 | % | West vs avg; 62, 24 | % | store-to-door share
check:    avg = (9.80+7.20+6.60+5.20)÷4 = 7.20 ✅ ; 9.80÷7.20 = 1.36 → +36% ✅
source:   Operations dashboard, FY2024; average = simple average of 4 regions
```

## What changed
1. 36 numbers become 5 plus one callout, chosen for the one insight in the table.
2. The title gives the finding and the cause, not 'data shows variation'.
3. The average is shown as a reference bar, so '36% above average' is visible.
4. The definition of 'average' is stated in the source line, so nobody gets caught out by weighted vs simple.

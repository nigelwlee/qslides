# Chart 03: table dump → waterfall

![Before and after](03-table-to-waterfall.png)

**Lesson:** A table shows everything; a chart proves one thing. Find the one comparison that matters.

## Before
```
title:  Cost Analysis FY23 vs FY24
body:   6-row table with 5 columns: values like 12,400,000.00 and 32.258%
        bullets: "Costs increased in all categories" / "Further analysis required"
```

## After
```
title:    Logistics drove 40% of the $10M cost increase, making it our biggest margin lever
chart:    waterfall from 0; steps = Logistics +4.0, Labour +2.5, Rent +1.5, Marketing +1.2, Other +0.8;
          end bar = Total increase +10.0 ($M); highlight = Logistics (accent)
callout:  40% of the cost increase came from logistics ($4.0M of $10.0M)
numbers:  4.0, 2.5, 1.5, 1.2, 0.8, 10.0 | $M | cost increase by driver | FY2023→FY2024; 40 | % | logistics share of increase
check:    4.0+2.5+1.5+1.2+0.8 = 10.0 ✅ ; 4.0 ÷ 10.0 = 40% ✅
source:   General ledger, FY2023–FY2024
```

## What changed
1. The data is the same, but now it answers one question: what drove the increase?
2. A waterfall shows how the drivers add up to the total. The biggest one is highlighted.
3. Numbers are rounded to one decimal in $M instead of 12,400,000.00, and percentages to whole numbers.
4. 'Further analysis required' is replaced by the implication: logistics is the lever.

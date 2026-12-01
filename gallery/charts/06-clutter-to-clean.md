# Chart 06: cluttered axis → clean line + callout

![Before and after](06-clutter-to-clean.png)

**Lesson:** Remove everything that doesn't help the reader see the point. Add context (a target) that does.

## Before
```
title:  ONLINE ORDERS - MONTHLY (2024)
chart:  purple line, markers and a data label on all 12 points (31,000 … 50,200), 13 gridlines
        every 5,000, tinted background; no target, no takeaway
```

## After
```
title:    Online orders grew 62% in 2024 to 50K a month, ahead of the 40K target
chart:    line; x = month; y = orders (thousands); labels = start 31K and end 50K only;
          dashed target line at 40K
callout:  +62% Jan → Dec 2024 (31K → 50K)
numbers:  31.0 | K orders | Jan 2024; 50.2 | K orders | Dec 2024; 40 | K | target; 62 | % | growth Jan→Dec
check:    (50.2 − 31.0) ÷ 31.0 = 0.619 ≈ 62% ✅
source:   E-commerce platform, Jan–Dec 2024
```

## What changed
1. 12 data labels and 13 gridlines are cut to 2 labels and no gridlines; the trend is the message, not each point.
2. A target line gives the number meaning ('ahead of target').
3. One callout carries the takeaway, so the reader doesn't have to calculate it.
4. Sentence-case title, not ALL CAPS, and a white background.

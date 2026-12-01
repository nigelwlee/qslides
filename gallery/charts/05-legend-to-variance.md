# Chart 05: clustered bars + legend → variance bars

![Before and after](05-legend-to-variance.png)

**Lesson:** If the message is a variance, chart the variance.

## Before
```
title:  Regional Sales vs. Plan ($M)
chart:  clustered columns (plan grey, actual blue) × 3 regions, gridlines, legend;
        the reader has to compare bar pairs and work out the gaps themselves
```

## After
```
title:    Two of three regions beat plan; APAC missed by 15% on delayed hiring
chart:    horizontal variance bars from a zero line; NA +5%, Europe +4%, APAC −15% (red, highlighted);
          labels include actual vs plan in $M
body:     APAC: 6 of 14 planned sales hires started late (Q2 instead of Q1)
numbers:  21.0 vs 20.0 | $M | NA actual vs plan | FY2024; 15.6 vs 15.0 | $M | Europe; 8.5 vs 10.0 | $M | APAC;
          +5, +4, −15 | % | variance vs plan
check:    (21.0−20.0)÷20.0 = +5% ✅ ; (15.6−15.0)÷15.0 = +4% ✅ ; (8.5−10.0)÷10.0 = −15% ✅
source:   Sales plan and CRM bookings, FY2024
```

## What changed
1. The message is the gap, so the chart shows the gap, already calculated, instead of making the reader subtract.
2. The legend is gone; the actual and plan values sit in the labels.
3. The miss is in red and the hits are neutral grey. Attention goes where the board needs to act.
4. A one-line reason for the miss comes before the board's obvious 'why?'.

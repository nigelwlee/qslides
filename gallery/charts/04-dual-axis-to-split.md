# Chart 04: dual axis → two simple charts

![Before and after](04-dual-axis-to-split.png)

**Lesson:** Never use two y-axes. Split into small multiples that share the x-axis.

## Before
```
title:  Revenue and Margin Performance
chart:  revenue columns on left axis (0–60) + margin line on right axis (6–12%);
        the line appears to "cross" the bars, which suggests a relationship that the axis scales create
```

## After
```
title:    Revenue grew 35% since FY20, but operating margin fell from 11% to 7%
chart:    two small column charts side by side, same x-axis (FY20–FY24), both start at 0;
          left = revenue $M (FY24 accent); right = operating margin % (FY24 red, as it is negative news)
numbers:  40.0, 43.5, 47.0, 50.5, 54.0 | $M | revenue | FY20–FY24; 11, 10, 9, 8, 7 | % | operating margin | FY20–FY24;
          35 | % | revenue growth | FY20→FY24
check:    (54.0 − 40.0) ÷ 40.0 = 0.35 = 35% ✅
source:   Annual reports, FY2020–FY2024
```

## What changed
1. Dual axes let the scales tell the story; where two lines cross is arbitrary. Two charts can't mislead that way.
2. The title states the tension ('grew… but… fell'): Duarte's contrast.
3. Red is used only for the bad-news bar, and the accent only for the good news.
4. Each value is labelled directly, so no axis or legend is needed.

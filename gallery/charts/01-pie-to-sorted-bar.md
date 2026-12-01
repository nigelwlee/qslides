# Chart 01: 3D pie → sorted bar with one highlight

![Before and after](01-pie-to-sorted-bar.png)

**Lesson:** Pick the chart from the message. A share message with many parts is a sorted bar, not a pie.

## Before
```
title:  Revenue by Channel
chart:  3D pie, 6 rainbow slices (Stores 41%, Online 24%, Wholesale 15%,
        Catalogue 9%, Marketplace 7%, Other 4%), legend on the right, gradient background
source: none
```

## After
```
title:    Online is now our second-largest channel at 24% of revenue, up from 9% in 2021
chart:    horizontal bar, sorted; x = share of FY2024 revenue, %; highlight = Online (accent);
          label = values at bar ends; note = "Online share in FY2021: 9%"
numbers:  41 | % | Stores share | FY2024; 24 | % | Online share | FY2024; 15, 9, 7, 4 | % | other channels | FY2024;
          9 | % | Online share | FY2021
source:   Finance revenue report, FY2024
```

## What changed
1. The title states the message (Online's rise) instead of naming the topic.
2. Pie → sorted bar: people compare lengths far more accurately than angles, and 6 slices is too many for a pie.
3. One accent bar, everything else grey, so the eye goes straight to the point. There's no legend; labels sit on the bars.
4. The 2021 figure in the title is shown on the slide, so every number in the title can be traced (Gate B).

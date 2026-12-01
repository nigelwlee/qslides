# Chart 02: spaghetti lines → one highlighted line

![Before and after](02-spaghetti-to-highlight.png)

**Lesson:** Grey out everything except the series that proves the title.

## Before
```
title:  Churn Trends by Segment 2024
chart:  6 lines in 6 bright colours, markers on every point, full gridlines, legend below
```

## After
```
title:    Small-business churn doubled to 4.0% after the March price change; other segments held flat
chart:    line; x = month 2024; y = monthly churn %; highlight = SMB (accent, thick);
          other 5 segments thin grey, labelled at line ends; marker = dashed line at price change (Mar);
          label = SMB start 2.0% and end 4.0%
numbers:  2.0 | % | SMB monthly churn | Jan 2024; 4.0 | % | SMB monthly churn | Dec 2024
source:   CRM churn report, Jan–Dec 2024
```

## What changed
1. Five context lines go grey, so the one line the title talks about stands out.
2. Labels sit at the ends of the lines instead of in a legend, so there's no back-and-forth eye movement.
3. An event marker (price change) shows the cause right where the line turns.
4. Only the two numbers in the title are labelled. Gridlines and markers are removed.

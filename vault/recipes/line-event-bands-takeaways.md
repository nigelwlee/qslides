# Trend line with event bands and side takeaways

**Job:** `trend-over-time` · **Recipe id:** `line-event-bands-takeaways`

**Use when** a series over many periods rises and falls through named events (a recession, a crisis, a policy change), and the message is the size of the latest drop or rise in that context.
**Signal words:** since its peak, downturn, recession, crisis, recovered, fell, compared with the last time.

## Anatomy
1. Action title naming the latest move and its size, set against an earlier event
2. Chart header: metric and unit
3. One line, values printed, labelled at its end
4. Shaded bands over the event periods, each named at the top
5. One callout on the focal point stating the move (for example the drop from the peak)
6. Side column: 2–3 short takeaways that explain the move (cause, what holds it in place, data cut-off)

## Why it works
- The bands give the reader the comparison (how bad was the last downturn) without a second chart
- One callout says the number the title leans on, at the point where it happens
- The side column carries the why, so the chart stays clean

## Rules
- 8–15 periods; for fewer, use columns (annotated-columns-difference)
- 1–3 event bands (`span=First>Last:Name`; a one-period event is `span=X>X:Name`); band names come from the source
- One callout only, on the focal point; a second callout collides with the band names. State other moves in the title or side
- Every % in the callout, title and side computes from printed values or is printed in the source
- Short x labels (years, 'Q1 24'): long labels overlap at 10+ points
- Side takeaways add causes or context; they never restate the callout

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Volume has fallen 37% since its 2022 peak, the steepest drop since the 2017 downturn
relationship: over time
recipe:   line-event-bands-takeaways
pattern:  chart
focal:    the 2022 to 2025 drop
visual:
  - label: Units sold per year | millions
chart_data: type=line; highlight=Units; x=2016,2017,2018,2019,2020,2021,2022,2023,2024,2025; Units=7.6,3.8,4.2,4.9,5.4,5.6,6.4,5.6,4.6,4.0; span=2017>2018:Downturn; span=2021>2021:Shock; callout.2025=-37% from the 2022 peak
side:
  - Down 13% in the last year | in line with higher prices and credit costs
  - Owners stay put | 60% hold contracts below 4%, which keeps supply low
  - Latest figure is 2025 | the next update is due in the spring
source:   placeholder
```

![redraw](line-event-bands-takeaways.png)

**Provenance:** owner-kept vault slides hunt-trend-over-time-r12-18, hunt-trend-over-time-r12-08, hunt-trend-vs-benchmark-r1-02; layout studied from them, spec and values are ours (placeholders).

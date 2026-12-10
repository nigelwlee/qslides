# Trend line over many periods

**Job:** `trend-over-time` · **Recipe id:** `trend-line-range`

**Use when** the message is a trend, a range or a break across many periods (more than about 8).
**Signal words:** every month, steady, trend, since, range, peaked, fell, rose.

## Anatomy
1. Action title stating the trend or range
2. Chart header: metric, period, unit
3. One line, labelled at its end
4. Optional annotation on the break or peak

## Why it works
- A line shows shape over time; columns would turn 12 periods into a wall

## Rules
- Use columns instead for 8 periods or fewer when one difference is the point (annotated-columns recipe)
- No dual axes; a second measure is a second chart

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Monthly sales held between 127K and 141K all year
relationship: over time
recipe:   trend-line-range
pattern:  chart
focal:    the line
visual:
  - label: Sales per month, thousands, 2025
chart_data: type=line; highlight=Units; x=Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep; Units=140.3,126.7,140.9,127.6,136.9,137.0,140.9,138.1,138.3
source:   placeholder
```

![redraw](trend-line-range.png)

**Provenance:** our own gallery example `gallery/visuals/06-trend-line`; spec, values and drawing are ours.

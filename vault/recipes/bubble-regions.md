# Bubbles in named regions

**Job:** `correlation` · **Recipe id:** `bubble-regions`

**Use when** items differ on two measures plus size, and they fall into a few named groups the message is about.
**Signal words:** clusters, groups, growth vs intent, acceleration, segments.

## Anatomy
1. Action title naming the groups and what sets them apart
2. Chart header with units and what bubble size means
3. Bubbles labelled directly; one focal
4. Soft rounded regions with their name in the corner

## Why it works
- Regions turn a cloud of points into two or three stories
- Size adds a third measure without a second chart

## Rules
- Up to about 10 bubbles
- Regions must not overlap; if they do, the groups aren't distinct
- Put region facts in the header or a takeaway, not on the plot

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Products in the growth cluster keep most of their new users; remote services grew fastest
relationship: position
recipe:   bubble-regions
pattern:  chart
visual:
  - label: User growth against intent to keep using | % of users; bubble size = current reach. Fast growth: 45-55% expect to keep using; steady use: 50-80%
chart_data: type=bubble; axes=Intent to keep using (%),User growth (%),Reach; highlight=Product G; region=Fast growth:Product A,Product B,Product C; region=Steady use:Product D,Product E,Product F,Product G; Product A=10,85,10; Product B=22,118,25; Product C=34,92,12; Product D=58,32,20; Product E=70,6,12; Product F=84,46,10; Product G=96,22,25
source:   placeholder
```

![redraw](bubble-regions.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-bubble-scatter-regions`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

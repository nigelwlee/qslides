# Total broken into grouped parts, horizontal

**Job:** `composition` · **Recipe id:** `horizontal-decomposition`

**Use when** a total is made of parts in a few families, and the reader should see each part's size and its family.
**Signal words:** spread across, made up of, split by, of which.

## Anatomy
1. Action title with the total and the biggest family
2. Chart header with units
3. Total bar on top, parts stepping down
4. Group brackets at left
5. Values at bar ends

## Why it works
- Each part hangs off where the last ended, so the total visibly adds up
- Groups show structure without a second chart

## Rules
- Parts add up to the total
- Up to about 10 parts
- Long part names fit because the bars are horizontal

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: 1.0M jobs sit across eight industries, two thirds of them in the core
relationship: parts
recipe:   horizontal-decomposition
pattern:  chart
visual:
  - label: Employees by industry | Thousands of employees, 2025
chart_data: type=waterfall; orient=h; start=Total:1,000; Industry A=-250; Industry B=-150; Industry C=-300; Industry D=-100; Industry E=-100; Industry F=-50; Industry G=-30; Industry H=-20; group=Core:Industry A>Industry D; group=Adjacent:Industry E>Industry H
source:   placeholder
```

![redraw](horizontal-decomposition.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-horizontal-decomposition`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

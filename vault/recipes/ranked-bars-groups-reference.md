# Ranked bars in groups, with a reference line

**Job:** `ranking` · **Recipe id:** `ranked-bars-groups-reference`

**Use when** a ranked list splits into groups above and below an average, and a second measure per row explains why it matters.
**Signal words:** over- and under-represented, above or below average, top vs bottom.

## Anatomy
1. Action title with the share the top rows hold
2. Chart header with units
3. Bars ranked, values at the ends, group brackets at left
4. Reference line labelled with its value
5. Second-measure column at right
6. Two takeaways in the side panel

## Why it works
- Groups and the reference line give the ranking a meaning
- The second column answers 'so what' row by row

## Rules
- 8-12 rows; more needs a table
- Group labels short (one word) so they fit beside the brackets
- The reference value comes from the source

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Group 1 is concentrated in lower-paid sectors; nearly half work in just three
relationship: ranking
recipe:   ranked-bars-groups-reference
pattern:  chart
visual:
  - label: Share of the workforce by sector | % of workers, 2025
chart_data: type=bar; unit=%; highlight=Sector A,Sector B,Sector C; Sector A=16; Sector B=15; Sector C=15; Sector D=14; Sector E=13; Sector F=10; Sector G=9; Sector H=8; Sector I=7; Sector J=6; ref=Average:12; group=Above:Sector A>Sector E; group=Below:Sector F>Sector J; col2=Paid above threshold:70%,80%,65%,35%,40%,95%,90%,95%,95%,90%
side:
  - Nearly 50% in three sectors | Sectors A, B and C
  - Higher-paid sectors are under-represented | 90%+ above threshold
source:   placeholder
```

![redraw](ranked-bars-groups-reference.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-ranked-bars-two-groups`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

# Mekko: share by group and item, with commentary

**Job:** `composition` · **Recipe id:** `mekko-share-by-group`

**Use when** the message is how a total splits two ways at once (by group and, within each, by item).
**Signal words:** make up, split, mix, share of total, by segment and product.

## Anatomy
1. Action title stating the concentration
2. Chart header with the unit
3. Column widths = each group's share of the total, printed above
4. Segments = each item's share within its group, labelled inside
5. The one item that carries the message in the accent colour, across every group
6. Side panel: up to 3 short points that read the chart

## Why it works
- Width and height both carry data, so one picture shows two splits
- Accenting one item across groups shows where it is concentrated

## Rules
- Each column must sum to 100%; the renderer refuses otherwise
- Accent a small or mid item: accenting the biggest block paints too much of the slide (lint L3)
- Narrow columns get their name on a lower row with a leader line

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Two groups make up two-thirds of a ~4,000 total
relationship: parts
recipe:   mekko-share-by-group
pattern:  chart
focal:    Item 3
visual:
  - label: Share of total by group and item, 2025, %
chart_data: type=mekko; highlight=Item 3; x=Group A:35,Group B:30,Group C:25,Group D:10; Item 1=25,70,30,40; Item 2=55,30,30,35; Item 3=20,0,40,25
side:
  - point: Two groups dominate | together about two-thirds of the total
  - point: Group C is the swing | three items of similar size
  - point: Group D is small | about a tenth today
source:   placeholder
```

![redraw](mekko-share-by-group.png)

**Provenance:** layout studied from `wmf-2024 p2` (private vault, owner-approved). Only the composition is reused; the spec, values and drawing are ours.

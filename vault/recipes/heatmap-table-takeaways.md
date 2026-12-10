# Heatmap table with takeaways

**Job:** `table-detail` · **Recipe id:** `heatmap-table-takeaways`

**Use when** exact values across two dimensions matter, and the pattern (who leads, where the gaps are) is the message.
**Signal words:** by country and sector, matrix, heat, share by group.

## Anatomy
1. Action title naming the pattern
2. Chart header: measure and units
3. Grid of values, shaded by level
4. Two or three takeaways at right, each tied to a row or column

## Why it works
- Shading shows the pattern; numbers keep it exact
- Takeaways tell the board which cells to look at

## Rules
- Up to about 8 x 8 cells
- One shading scale; darker means more
- Every cell from the source; a missing cell is n/a, never a guess

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Region A leads in every sector; the others cluster near the average
relationship: exact values
recipe:   heatmap-table-takeaways
pattern:  chart
visual:
  - label: Share of active adopters by region and sector | % of companies
chart_data: type=heatmap; x=Region A,Region B,Region C,Region D,Region E; Sector 1=84,41,57,39,65; Sector 2=86,73,48,50,40; Sector 3=86,61,45,34,67; Sector 4=83,49,51,43,38; Sector 5=83,49,43,60,35
side:
  - Region A leads everywhere | 83-86% in every sector
  - The rest are similar | 34-73%, no clear second
  - Sector 3 is the widest gap | 52 points from first to last
source:   placeholder
```

![redraw](heatmap-table-takeaways.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-heatmap-table`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

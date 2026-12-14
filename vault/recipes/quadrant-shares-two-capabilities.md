# 2x2 of shares: how a population splits on two capabilities

**Job:** `composition` · **Recipe id:** `quadrant-shares-two-capabilities`

**Use when** a population (companies, customers, sites) is sorted on two yes/no or low/high measures, and the message is what share sits in each of the four cells, usually that few reach the top-right.
**Signal words:** few have reached, only X% are mature on both, segmentation, two dimensions, leaders vs laggards, split of respondents.

## Anatomy
1. Action title naming the share in the cell that matters
2. Left: the vertical measure's name, one line on what it means, and an example
3. Centre-right: a 2x2 of filled cells (the accent cell a little smaller), the target cell in the accent, the rest in quiet greys
4. One big share in a disc in each cell, with the cell's name under it
5. Low/high end labels on both axes; under the grid, the horizontal measure's name and its one-line meaning

## Why it works
- Four shares in four cells read as one composition that sums to 100%
- The only coloured cell is the one the title names, so the eye lands there first
- Each axis is explained in words beside it, so the board needs no legend

## Rules
- Shares must sum to 100% (allow 1 point for rounding); print them as the source does
- Only the cell the title names is in the accent; the largest cell takes the darkest grey, the two mixed cells the lightest
- Axis text: a short name, one line of meaning, an optional example in brackets; no paragraph
- Cell names are the source's segment names, or plain descriptors ("High on both"); never invent labels the source does not use
- The shares do the work, not the cell sizes. To move the cut, change the left cells' w and the right cells' x and w together so x + w still ends at 100 (and the top row's h with the bottom row's y and h so y + h ends at 76), then recentre each disc and name on its cell (cx = x + w/2). The accent cell may only shrink: at its spec size it is about 6% of the slide, near the 8% accent ceiling

## Spec (placeholder values, not data)
```
### Slide 1
tracker:  Section name
title:    FORMAT EXAMPLE: Only 10% of the group is strong on both measures; most are low on both
relationship: composition
recipe:   quadrant-shares-two-capabilities
pattern:  canvas
focal:    High on both, 10%
scale:    dense
visual:
  - text: x=0 y=14 w=26 role=head color=accent-text | Measure Y
  - text: x=0 y=24 w=26 role=body | One line on what this measure means
  - text: x=0 y=40 w=26 role=small color=muted | (for example, one concrete practice that scores high)
  - box: x=34 y=0 w=36 h=32 fill=light stroke=none
  - box: x=70 y=0 w=30 h=32 fill=accent stroke=none
  - box: x=34 y=32 w=36 h=44 fill=grey stroke=none
  - box: x=70 y=32 w=30 h=44 fill=light stroke=none
  - circle: cx=52 cy=12 w=8 fill=paper role=key | 15%
  - circle: cx=85 cy=12 w=8 fill=paper role=key color=accent-text | 10% | focal
  - circle: cx=52 cy=49 w=8 fill=paper role=key | 60%
  - circle: cx=85 cy=49 w=8 fill=paper role=key | 15%
  - text: x=34 y=25 w=36 role=small bold align=center | High Y only
  - text: x=70 y=25 w=30 role=small bold align=center color=on-accent | High on both
  - text: x=34 y=63 w=36 role=small bold align=center | Low on both
  - text: x=70 y=63 w=30 role=small bold align=center | High X only
  - text: x=26 y=0 w=7 role=small align=right color=muted | High
  - text: x=26 y=70 w=7 role=small align=right color=muted | Low
  - text: x=34 y=77 w=10 role=small color=muted | Low
  - text: x=90 y=77 w=10 role=small align=right color=muted | High
  - text: x=34 y=84 w=66 role=head align=center color=accent-text | Measure X
  - text: x=34 y=93 w=66 role=body align=center | One line on what this measure means
source:   placeholder
```

![redraw](quadrant-shares-two-capabilities.png)

**Provenance:** owner-kept vault slide hunt-composition-r14-16; layout studied from it, spec and values are ours (placeholders).

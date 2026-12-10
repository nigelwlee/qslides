# Ranked columns, one accent

**Job:** `ranking` · **Recipe id:** `ranked-columns-one-accent`

**Use when** the message is where one item sits in a ranking ("ranks fourth", "among the largest", "behind only").
**Signal words:** ranks, ranked, largest, behind, ahead of, among the top.

## Anatomy
1. Action title naming the item and its rank
2. Chart header: metric, period and unit in one line
3. Vertical columns sorted largest first, values on top, no axis or gridlines
4. The one item in the accent colour; every other column grey

## Why it works
- Sorting answers "where does it rank?" before any label is read
- One accent column puts the eye on the subject, wherever it sits

## Rules
- Up to about 8 columns keep their names on one row; with 9–12 the names stagger, so prefer horizontal bars (`type=bar`) when names are long
- Use when the subject is not the leader; if it is, horizontal ranked bars (gallery 04) say it faster

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Segment D ranks fourth of ten, at 120 of the 1,200 total
relationship: ranking
recipe:   ranked-columns-one-accent
pattern:  chart
focal:    Segment D
visual:
  - label: Value by segment, 2025, $bn
chart_data: type=column; unit=$bn; highlight=Segment D; Segment A=270; Segment B=155; Segment C=150; Segment D=120; Segment E=118; Segment F=112; Segment G=110; Segment H=90; Segment I=80; Segment J=35
source:   placeholder
```

![redraw](ranked-columns-one-accent.png)

**Provenance:** layout studied from `gsa-semis-2025 p2` (private vault, owner-approved). Only the composition is reused; the spec, values and drawing are ours.

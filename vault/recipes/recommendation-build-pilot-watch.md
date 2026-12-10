# Recommendation: what to do now, next, and watch

**Job:** `recommendation` · **Recipe id:** `recommendation-build-pilot-watch`

**Use when** slide 1 (the opening, never later) answers 'what should we do?' with a sequenced set of moves, each with its proof.
**Signal words:** recommend, build, pilot, watch, first, next, prioritise.

## Anatomy
1. Action title stating the recommendation in one sentence
2. 3–4 rows: a stage label (Build now / Next / Pilot / Watch) and the move with its one proof figure
3. The first move in the accent

## Why it works
- The board sees the answer and its order before any evidence slide

## Rules
- Each row carries one printed figure as proof; a move with no printed figure is dropped from this slide, never shown as [DATA NEEDED]
- 3–4 rows; the detail lives on the evidence slides

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Build Item A first, Item B next, pilot Item C, and watch Item D
relationship: structure
recipe:   recommendation-build-pilot-watch
pattern:  text-rows
focal:    Build now row
visual:
  - row: Build now | Item A: 79% of customers report the problem | focal
  - row: Build next | Item B: 5% use it today, 32% expect to
  - row: Pilot | Item C: 28 units moved in one quarter
  - row: Watch | Item D: forecast to grow tenfold by 2027
source:   placeholder
```

![redraw](recommendation-build-pilot-watch.png)

**Provenance:** our own pattern from bench builds; spec, values and drawing are ours.

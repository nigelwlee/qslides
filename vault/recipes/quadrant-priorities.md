# Quadrant of priorities

**Job:** `correlation` · **Recipe id:** `quadrant-priorities`

**Use when** the message is which items to fix and which to build on, judged on two measures at once.
**Signal words:** priorities, strengths and weaknesses, importance vs performance, where to focus.

## Anatomy
1. Action title naming the items to act on
2. Chart header: what the two measures are, and their units
3. Square plot split at the midpoints, quadrant names in the corners
4. Items as labelled points; the ones the title names in the focal colour

## Why it works
- Two measures at once sort a long list into four actions
- Quadrant names do the reading for the board

## Rules
- 8-15 items; more becomes a cloud of labels
- Axis positions come from printed scores; if the source only ranks, use low/mid/high

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Cost and red tape are the top fixes; talent and location are assets to build on
relationship: position
recipe:   quadrant-priorities
pattern:  matrix
visual:
  - label: Criteria by importance and current position | Net score, % of respondents
  - axes: Importance to buyers | Current position vs peers
  - quadrant: Maintain | Assets to leverage | Lower priority | Improvement priorities
  - item: Criterion A | 2 | 9
  - item: Criterion B | 4 | 8
  - item: Criterion C | 7 | 9
  - item: Criterion D | 8 | 7
  - item: Criterion E | 6 | 6
  - item: Criterion F | 9 | 3 | focal
  - item: Criterion G | 7 | 2 | focal
  - item: Criterion H | 6 | 4
  - item: Criterion I | 3 | 3
source:   placeholder
```

![redraw](quadrant-priorities.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-quadrant-scatter`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

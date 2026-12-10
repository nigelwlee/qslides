# Before/after 100% columns, the new segment accented

**Job:** `before-after` · **Recipe id:** `before-after-stacked-new-segment`

**Use when** the message is how a mix changes between two states and what new share appears (freed time, new revenue).
**Signal words:** frees, unlocks, shifts from, current vs future, today vs target.

## Anatomy
1. Action title with the size of the new or freed share
2. Chart header: what is split, the two states, unit
3. Two 100% stacked columns (current, future) with share labels
4. The new segment in the accent colour, present only in the future column
5. Side panel: up to 3 points, one per segment that changed

## Why it works
- Same total, different mix: 100% columns make the shift the only thing that moves
- The accent segment is the answer to "what do we gain?"

## Rules
- Segments with 0 in one state are left out of that column, not drawn as a sliver
- Keep 3–5 segments; merge the rest only if the source groups them

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The new tool frees about a quarter of team time
relationship: change
recipe:   before-after-stacked-new-segment
pattern:  chart
focal:    Freed capacity
visual:
  - label: Team time by activity, current vs future, % of hours
chart_data: type=stacked100; unit=%; highlight=Freed capacity; x=Current,Future; Planned work=40,33; Unplanned work=40,23; Admin=20,20; Freed capacity=0,24
side:
  - point: Unplanned work falls most | 40% to 23% of hours
  - point: Planned work gets faster | 40% to 33%
  - point: Admin is unchanged | 20% in both
source:   placeholder
```

![redraw](before-after-stacked-new-segment.png)

**Provenance:** layout studied from `stanford-ai-2024 p22` (private vault, owner-approved). Only the composition is reused; the spec, values and drawing are ours.

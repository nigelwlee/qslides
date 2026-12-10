# Ranked bars: the leader and its lead

**Job:** `ranking` · **Recipe id:** `ranked-bars-leader`

**Use when** the message is a ranking, a leader, or how far ahead or behind one item is, especially with long names.
**Signal words:** leads, largest, biggest, top, ahead of, behind, ranks.

## Anatomy
1. Action title naming the leader (or subject) and its margin
2. Chart header: metric, period, unit
3. Horizontal bars sorted largest first, values at the bar ends
4. The title's item in the accent; every other bar grey

## Why it works
- Horizontal bars keep long names readable on one line
- Sorting answers 'who is biggest' before any label is read

## Rules
- Sort by value; never alphabetically
- Up to about 12 bars; with more, show the top ones and say so in the header

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Item A leads at 13.3%, 3.5 points ahead of Item B
relationship: ranking
recipe:   ranked-bars-leader
pattern:  chart
focal:    Item A
visual:
  - label: Share of value, top 6, 2025, %
chart_data: type=bar; unit=%; highlight=Item A; Item A=13.3; Item B=9.8; Item C=9.0; Item D=7.0; Item E=5.7; Item F=5.6
numbers:  3.5 pp = 13.3 − 9.8 (derived)
source:   placeholder
```

![redraw](ranked-bars-leader.png)

**Provenance:** our own gallery example `gallery/visuals/04-ranked-bars`; spec, values and drawing are ours.

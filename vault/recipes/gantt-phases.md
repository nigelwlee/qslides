# Gantt: phases on one time axis

**Job:** `roadmap` · **Recipe id:** `gantt-phases`

**Use when** the point is when things happen and how long they run: phases, programmes, periods.
**Signal words:** phases, programme, period, runs from, overlap, roadmap.

## Anatomy
1. Action title stating what the timing means
2. Chart header
3. One bar per phase on a shared time axis; the phase that matters in the accent

## Why it works
- Durations and overlaps are visible, which a milestone line cannot show

## Rules
- Start and end dates must be printed
- Up to about 8 phases

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Phases 3 and 4 cover 2031–40; phase 4 is provisional
relationship: sequence
recipe:   gantt-phases
pattern:  chart
focal:    Phase 3
visual:
  - label: Programme phases, five years each
chart_data: type=gantt; highlight=Phase 3; Phase 1=2021-01>2025-12; Phase 2=2026-01>2030-12; Phase 3=2031-01>2035-12; Phase 4=2036-01>2040-12
source:   placeholder
```

![redraw](gantt-phases.png)

**Provenance:** our own gallery example `gallery/visuals/14-gantt`; spec, values and drawing are ours.

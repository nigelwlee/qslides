# Waterfall from a start to an end

**Job:** `drivers-of-change` · **Recipe id:** `waterfall-start-to-end`

**Use when** a total is built up or broken down into steps, or a change is explained by its drivers.
**Signal words:** drivers, bridge, from, to, adds, removes, net, explained by.

## Anatomy
1. Action title naming the end value and the step that matters
2. Chart header: metric, period, unit
3. Start total, then each step (rises light, falls dark), then the end total
4. The named step in the accent

## Why it works
- Each step's size is visible, so the biggest driver is found without arithmetic
- Start and end anchor the story

## Rules
- Steps must add up from start to end; the renderer refuses a waterfall that does not
- Keep 3–7 steps; group small ones only if the source groups them

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Of 54 cases closed, 34 confirmed a violation after 20 were cleared
relationship: parts
recipe:   waterfall-start-to-end
pattern:  chart
focal:    Confirmed
visual:
  - label: Cases closed, 2025
chart_data: type=waterfall; highlight=Confirmed; start=Cases closed:54; Cleared=-20; end=Confirmed; total=-20
source:   placeholder
```

![redraw](waterfall-start-to-end.png)

**Provenance:** our own gallery example `gallery/visuals/03-waterfall`; spec, values and drawing are ours.

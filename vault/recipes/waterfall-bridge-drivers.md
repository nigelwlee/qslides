# Bridge from start to end through drivers

**Job:** `drivers-of-change` · **Recipe id:** `waterfall-bridge-drivers`

**Use when** a value moves from a start to an end, and the message is which drivers pushed it up or down.
**Signal words:** bridge, drivers, net change, offset, from X to Y.

## Anatomy
1. Action title with the net change and the biggest drivers
2. Chart header: measure, units, period
3. Start and end columns, ups and downs between, values on every step
4. Net change marked between start and end; axis broken when steps are small

## Why it works
- Ups and downs read in order, so offsets are visible
- The net marker answers 'so what changed' at a glance

## Rules
- Steps must add up from start to end
- Five to eight drivers; group small ones
- Break the axis rather than shrink the steps

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Gains from volume and new products offset productivity losses, leaving jobs up 25k
relationship: change
recipe:   waterfall-bridge-drivers
pattern:  chart
visual:
  - label: Change in jobs by driver, 2020-2030 | Thousands of jobs
chart_data: type=waterfall; highlight=2030; start=2020:1690; Volume=105; Tech=20; Mix=80; Productivity=-100; Old tech=-220; New tech=205; Offshore=-65; end=2030; total=25
source:   placeholder
```

![redraw](waterfall-bridge-drivers.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-waterfall-ups-downs`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

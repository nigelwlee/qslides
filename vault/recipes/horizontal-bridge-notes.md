# Horizontal bridge with a note per driver

**Job:** `drivers-of-change` · **Recipe id:** `horizontal-bridge-notes`

**Use when** a value moves from start to end through many named drivers, each needing a short reason.
**Signal words:** shifts between, by industry, gains and losses, offset.

## Anatomy
1. Action title with the net change and where it comes from
2. Chart header with units and period
3. Start bar, driver bars, end bar, horizontal
4. Change chips next to each driver
5. Note column aligned to rows
6. Group brackets at left

## Why it works
- Rows give every driver room for a name and a reason
- The net change sits at the end where the eye finishes

## Rules
- Drivers add up from start to end
- Notes under 8 words
- Red only for genuine losses

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Total jobs rise by 20k, but losses in the core are offset by new adjacent industries
relationship: change
recipe:   horizontal-bridge-notes
pattern:  chart
visual:
  - label: Change in jobs by industry, Year 1 to Year 2 | Thousands of jobs
chart_data: type=waterfall; orient=h; decreases=bad; start=Year 1:1,000; Industry A=-50; Industry B=-50; Industry C=+50; Industry D=-20; Industry E=+20; Industry F=+20; Industry G=+50; Industry H=+0; end=Year 2; total=+20; chip.Industry A=-10%; chip.Industry B=-20%; chip.Industry C=+10%; chip.Industry D=-5%; chip.Industry E=+5%; chip.Industry F=+20%; chip.Industry G=+50%; chip.Industry H=0%; note.Industry A=Less labour per unit; note.Industry B=Falling demand for old parts; note.Industry C=New plants for new parts; note.Industry D=Less maintenance needed; note.Industry E=Retooling existing plants; note.Industry F=More capacity added; note.Industry G=New network build-out; note.Industry H=No change in the period; group=Core:Industry A>Industry D; group=Adjacent:Industry E>Industry H
source:   placeholder
```

![redraw](horizontal-bridge-notes.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-horizontal-bridge-notes`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

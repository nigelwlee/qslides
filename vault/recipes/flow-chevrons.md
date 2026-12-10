# Flow in chevrons

**Job:** `process-steps` · **Recipe id:** `flow-chevrons`

**Use when** the content is steps, stages or a method in a fixed order.
**Signal words:** steps, stages, process, then, method, how it works, pipeline.

## Anatomy
1. Action title stating what the sequence means
2. 3–6 chevrons, each a short label with one line of support
3. The step that matters in the accent
4. Optional takeaway line under the flow

## Why it works
- Order is shown by shape, so no numbering is needed

## Rules
- 3–6 steps; more belongs in a table or the appendix
- Labels of 1–3 words; the detail goes in the support line

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The total rests on one estimate: units × a reference price
relationship: sequence
recipe:   flow-chevrons
pattern:  flow
focal:    Unit value
visual:
  - step: Units | counted monthly
  - step: Unit value | units × reference price | focal
  - step: Total | sum of unit values
  - step: Currency | at monthly rates
  - takeaway: Every total inherits the reference-price assumption
source:   placeholder
```

![redraw](flow-chevrons.png)

**Provenance:** our own gallery example `gallery/visuals/07-flow`; spec, values and drawing are ours.

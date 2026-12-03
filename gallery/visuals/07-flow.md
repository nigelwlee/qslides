# Flow: a sequence in chevrons

**Use when** the content is steps, stages or a method. **Relationship:** sequence.
**Rule:** 3–6 chevrons, a 1–3-word label in each, one short line under each, the step that matters in the accent.

## Before
```
### Slide 1
title: From vehicle units to estimated market value
body:
  - Sales volumes come from INEGI and AMDA published estimates
  - Model values are model units multiplied by a central reference price
  - Money Local is the sum of estimated model values in MXN
  - Money EUR converts monthly Money Local at the ECB monthly FX reference
  - Weighted ASP is the sum of Money EUR divided by the sum of units
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.4
```

## After
```
### Slide 1
title: Market value rests on one estimate: units × a reference price per model
relationship: sequence
pattern: flow
focal: Model value
visual:
  - step: Units | INEGI and AMDA counts
  - step: Model value | units × reference price | focal
  - step: MXN total | sum of model values
  - step: EUR | at ECB monthly rates
  - takeaway: Every € figure inherits the reference-price assumption
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.4 (CC BY 4.0)
```

**Build it anywhere.** PowerPoint: Insert › SmartArt › "Basic Chevron Process", or chevron shapes in a row. think-cell: a process flow. Canva: search "chevron" elements. Prompt: *"Four chevrons left to right: Units, Model value (blue), MXN total, EUR; one short line under each; a tinted takeaway bar at the bottom."*

**Why it works:** the title says which step matters and the colour finds it. The bullets gave all five steps equal weight.

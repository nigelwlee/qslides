# Stacked shares beside two small comparisons

**Job:** `composition-shift` · **Recipe id:** `stacked-share-plus-panels`

**Use when** a share split across groups leads to two simple comparisons that follow from it.
**Signal words:** by age, by group, more likely, share looking, then.

## Anatomy
1. Action title linking the split to the two comparisons
2. Panel 1: 100% stacked columns with a subtotal bracket
3. Arrow to panels 2 and 3: two bars each
4. Each panel with its own title and units

## Why it works
- One slide carries the finding and its consequences
- Same focal group highlighted across all panels

## Rules
- Panels share the focal colour for the same group
- At most three panels
- Subtotals must add up from the segments

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The youngest group is likeliest to look for a new job and least satisfied in the current one
relationship: change
recipe:   stacked-share-plus-panels
pattern:  panels
visual:
  - panel: 1 | Looking for a new job, by age | % of respondents | width=60%
  - chart: type=stacked100; x=18-24,25-34,35-44,45-54,55-64; Not looking=45,46,52,62,70; Passively looking=45,47,42,33,27; Actively looking=10,7,6,5,3; group=Looking:Passively looking>Actively looking
  - panel: 2 | Satisfied with current job | % of respondents | arrow
  - chart: type=column; unit=%; highlight=Age 18-24; Age 18-24=53; Age 25+=61
  - panel: 3 | Feel burned out | % agree
  - chart: type=column; unit=%; highlight=Age 18-24; Age 18-24=63; Age 25+=52
source:   placeholder
```

![redraw](stacked-share-plus-panels.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-stacked-share-plus-panels`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

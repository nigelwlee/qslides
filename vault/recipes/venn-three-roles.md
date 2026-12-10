# Three-circle Venn with callouts

**Job:** `framework` · **Recipe id:** `venn-three-roles`

**Use when** three capabilities or roles overlap, and the message is what sits at each overlap.
**Signal words:** roles, overlap, intersection, where X meets Y, capabilities.

## Anatomy
1. Action title naming what sits at the centre
2. Three circles, each named
3. Overlaps named; centre in the focal colour
4. Callouts left and right tied to regions by leader lines

## Why it works
- Overlaps show what no single circle covers
- Callouts keep the circles readable

## Rules
- Names of 1-3 words inside the circles
- Callouts of one line or two
- Use only when the overlaps are real, not as decoration

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: A head of analytics links three new roles that each cover part of the job
relationship: structure
recipe:   venn-three-roles
pattern:  venn
visual:
  - set: Developers | Build the software that runs on the data
  - set: Data specialists | Maintain the data architecture
  - set: Data owners | Own data content and quality
  - overlap: 1+2 | Data scientists | Turn data into business insight
  - overlap: 1+3 | Translators | Turn business needs into analytics requirements
  - overlap: 2+3 | Architects
  - center: Head of analytics | Sets the strategy and links all three | focal
source:   placeholder
```

![redraw](venn-three-roles.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-venn-roles`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

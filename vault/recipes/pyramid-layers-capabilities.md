# Pyramid of layers with capabilities beside each

**Job:** `framework` · **Recipe id:** `pyramid-layers-capabilities`

**Use when** an organisation, audience or system splits into stacked layers (top to base) and each layer needs its own short list of capabilities, actions or requirements.
**Signal words:** across all levels, layers, tiers, from executives to the frontline, each level needs, capability model.

## Anatomy
1. Action title naming the layer that matters most (the gap, the priority)
2. Two column headers with rules: the layers on the left, what each needs on the right
3. Pyramid tiers, top first, widening to the base; a bold label with a short role line in brackets
4. A chevron from each tier to its row of 2–3 bold-lead points, rows split by dotted rules
5. The tier the title leans on in the accent

## Why it works
- The widening shape says "fewer people at the top, more at the base" without a number
- Each row reads straight across, so layer and capability never need a key

## Rules
- 3–5 tiers; 2 is a before-after, 6+ belongs in a table
- 2–3 points per tier, each "Lead: a few words"; keep every row the same count
- Put the fuller wording in the source or notes; the slide carries the lead words only
- Add or remove a tier by adding or removing a `- tier:` line; the pattern resizes the pyramid

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Each layer needs its own capabilities, and the base layer has the biggest gap
title-style: band
relationship: framework
recipe:   pyramid-layers-capabilities
pattern:  pyramid
focal:    Layer four
visual:
  - header: Layers in the organisation | Capabilities each layer needs
  - tier: Layer one | Capability A: set direction | Capability B: fund and stop work | sub=(top role)
  - tier: Layer two | Capability C: turn goals into measures | Capability D: run the rhythm | sub=(second role)
  - tier: Layer three | Capability E: keep work auditable | Capability F: reuse methods | sub=(third role)
  - tier: Layer four | Capability G: use tools daily | Capability H: check outputs | sub=(base role) | focal
source:   placeholder
```

![redraw](pyramid-layers-capabilities.png)

**Provenance:** owner-kept vault slide hunt-framework-r16-15; layout studied from it, spec and values are ours (placeholders).

# Panels: 2–3 linked points, each with a picture

**Job:** `linked-points` · **Recipe id:** `panels-linked-points`

**Use when** the title rests on a short chain of points (why → where → how big), each needing its own evidence.
**Signal words:** first, because, where, how big, three things, chain.

## Anatomy
1. Action title stating the conclusion
2. 2–3 numbered panels left to right, a heading each
3. One mini-visual per panel (stat, tier, or rows)
4. One focal element across the slide

## Why it works
- Each point keeps its own proof; one big number would drop the others

## Rules
- 2–3 panels, one kind of mini-visual each; write the heading and the stat on separate lines
- ≤60 words of running text across the slide

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Fix Item A first: it averages 33 months against a 16-month standard
relationship: structure
recipe:   panels-linked-points
pattern:  panels
focal:    Item A 33 months
visual:
  - panel: 1 | Most cases confirm a breach
  - row: 63% | Breach confirmed | 34 of 54 cases
  - row: 37% | No breach found | 20 of 54 cases
  - panel: 2 | Item A is slowest
  - row: 33 mo | Item A | 2.1× the standard | focal
  - row: 31 mo | Item B | 1.9× the standard
  - panel: 3 | Many cases run long
  - row: 22 | Over 30 months | 41% of cases
  - row: 32 | 30 months or less | 59% of cases
  - how: Start with Item A: it is the largest and the slowest
source:   placeholder
```

![redraw](panels-linked-points.png)

**Provenance:** our own gallery example `gallery/visuals/15-panels`; spec, values and drawing are ours.

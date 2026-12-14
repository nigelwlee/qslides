# Driver tree with operator chips

**Job:** `drivers-of-change` · **Recipe id:** `driver-tree-operators`

**Use when** one headline metric is the arithmetic result of a few drivers (a return, a margin, a unit cost), and the message is which driver holds it back or lifts it.
**Signal words:** driven by, underlying factors, broken down into, decomposes into, made up of, return on, margin times turnover, value driver tree.

## Anatomy
1. Action title naming the root value and the driver that matters
2. Root box on the left (dark), first-level drivers next (mid grey), deeper levels pale
3. Every box carries a short label and its value, right-aligned
4. Elbow connectors from each parent; an operator chip (+ − × ÷) between siblings says how they combine
5. The driver the title names in the accent (`focal`)
6. A note line for the period and any definition a box label can't hold

## Why it works
- The reader sees how the number is built, not just what it is
- Operator chips make the arithmetic checkable at a glance
- One accent box points to where the lever is

## Rules
- One root; 2–4 levels; at most about 10 nodes on a slide (the pattern refuses more than 5 levels or 14 leaves)
- `op=` on the FIRST child sets the operator for the whole sibling group; on a later child it sets only the chip above that child
- Each parent must equal its children under the stated operator (here 10 − 2 + 10 = 18; 5 ÷ 50% = 10; 4% × 250% = 10). The renderer does not check this: work it out before you publish, or use `[DATA NEEDED: …]`
- Labels 1–3 words; move definitions ("100% minus cost ratios") to `footnote:`. A tree runs over the 30-word live budget, so keep every other word off the slide
- Mark one node `focal` and name it in `focal:`; it should be the driver the title names
- Add or remove a driver by adding or deleting a `node:` line with the right `parent=`; the layout re-spaces itself

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: A thin 5% margin holds the business to an 18% return, despite strong investment income
relationship: drivers
recipe:   driver-tree-operators
pattern:  tree
focal:    Operating margin
visual:
  - node: t | Total return | 18%
  - node: a | Operating return | 10% | parent=t | op=+
  - node: b | Group adjustments | -2% | parent=t
  - node: c | Investment return | 10% | parent=t
  - node: a1 | Operating margin | 5% | parent=a | op=/ | focal
  - node: a2 | Capital per revenue | 50% | parent=a
  - node: a11 | Cost ratio A | 70% | parent=a1 | op=+
  - node: a12 | Cost ratio B | 25% | parent=a1
  - node: c1 | Yield on assets | 4% | parent=c | op=x
  - node: c2 | Assets per capital | 250% | parent=c
footnote: Average 20XX-20YY; Operating margin = 100% minus cost ratios A and B
source:   placeholder
```

![redraw](driver-tree-operators.png)

**Provenance:** owner-kept vault slide hunt-drivers-of-change-r17-21; layout studied from it, spec and values are ours (placeholders).

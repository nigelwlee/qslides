# Staircase of maturity levels

**Job:** `framework` · **Recipe id:** `staircase-maturity-levels`

**Use when** a capability, function or organisation moves through 3–6 ordered levels, each doing more than the last, and the point is where it sits now or where it should go.
**Signal words:** maturity, evolution, from ... to ..., levels, stages of, next-gen, step up, journey.

## Anatomy
1. Action title naming the current or target level
2. Axis line at the top left naming what rises (value, contribution, autonomy)
3. Steps rising left to right, each a label and one short line, darkening as they rise
4. Elbow arrows stepping up from each level to the next
5. Optional group brackets under the steps naming the role each run of levels plays
6. The level the title names as focal

## Why it works
- Height and shade both say "more", so the order needs no numbers
- Group brackets turn five levels into two or three roles the board can remember

## Rules
- 3–6 steps, lowest first; one line of 3–6 words each
- Group spans must add up to the number of steps
- Focal on the level the title names (target or today), never on the top step by default
- Add or remove a level by adding or removing a `- step:` line and adjusting the `span=` values

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The function sits at level two today and should reach level four within three years
title-style: band
relationship: framework
recipe:   staircase-maturity-levels
pattern:  staircase
focal:    Level four
visual:
  - axis: Rising contribution to decisions
  - step: Level one | Records and reports what happened
  - step: Level two | Shares practice across units
  - step: Level three | Supports units and sets targets
  - step: Level four | Shapes plans and moves resources | focal
  - step: Level five | Drives value with the business
  - group: Role A | span=2
  - group: Role B | span=2
  - group: Role C | span=1
source:   placeholder
```

![redraw](staircase-maturity-levels.png)

**Provenance:** owner-kept vault slide hunt-framework-r16-16; layout studied from it, spec and values are ours (placeholders).

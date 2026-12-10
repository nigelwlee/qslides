# Build-up to a total with group brackets

**Job:** `composition` · **Recipe id:** `waterfall-build-up-brackets`

**Use when** parts build up to 100% (or a total), and they fall into named families whose subtotals matter.
**Signal words:** adds up to, share of attention, traffic, by channel.

## Anatomy
1. Action title with the leading family's share
2. Chart header with units
3. Steps building to a total column, values on each
4. Brackets over each family with its subtotal

## Why it works
- Steps show each part; brackets show the families
- The checked subtotals make the grouping exact

## Rules
- Bracket subtotals must equal their steps (the renderer drops a wrong one)
- Five families at most

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Over half of buyer attention is online, led by social content
relationship: parts
recipe:   waterfall-build-up-brackets
pattern:  chart
visual:
  - label: Discovery touchpoints by share of attention | % of attention
chart_data: type=waterfall; unit=%; highlight=Channel E; Channel A=+10; Channel B=+15; Channel C=+10; Channel D=+10; Channel E=+5; Channel F=+30; Channel G=+10; Channel H=+5; Channel I=+5; end=Total; group=Social: 25%:Channel A>Channel B; group=Other digital: 25%:Channel C>Channel E; group=Store: 30%:Channel F; group=Word of mouth: 15%:Channel G>Channel H; group=Traditional: 5%:Channel I
source:   placeholder
```

![redraw](waterfall-build-up-brackets.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-waterfall-brackets`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

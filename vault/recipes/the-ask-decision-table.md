# The ask: one decision, its terms

**Job:** `decision` · **Recipe id:** `the-ask-decision-table`

**Use when** the closing slide asks the board for a decision.
**Signal words:** approve, decide, ask, fund, budget, owner.

## Anatomy
1. Action title stating the decision asked for
2. Rows: What, How much, Return, When, Who, Main risk
3. The What row in the accent

## Why it works
- Every term of the decision is on one slide; gaps are visible instead of hidden

## Rules
- A term the source does not give is [DATA NEEDED: …]; never estimate cost, return or dates
- Ask for no more than the evidence supports (scope or pilot when the return is unknown)

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Approve scoping of Item A and one Item C pilot
relationship: choices
recipe:   the-ask-decision-table
pattern:  text-rows
focal:    What row
visual:
  - row: What | Scope Item A and one Item C pilot | focal
  - row: How much | [DATA NEEDED: budget]
  - row: Return | [DATA NEEDED: revenue or saving]
  - row: When | [DATA NEEDED: timeline]
  - row: Who | [DATA NEEDED: owner]
  - row: Main risk | Evidence is a third-party survey
source:   placeholder
```

![redraw](the-ask-decision-table.png)

**Provenance:** our own pattern from bench builds; spec, values and drawing are ours.

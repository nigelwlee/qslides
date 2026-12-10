# The ask: one decision, its terms

**Job:** `decision` · **Recipe id:** `the-ask-decision-table`

**Use when** the last main slide asks the board for a decision.
**Signal words:** approve, decide, ask, fund, budget, owner.

## Anatomy
1. Action title stating the decision asked for
2. Rows for the terms the source gives (What, When, Main risk, and How much, Return, Who where printed)
3. One last row, `Still needed`, listing the terms the source does not give
4. The What row in the accent

## Why it works
- Every term of the decision is on one slide; what is still missing is named once, not repeated row after row

## Rules
- Terms the source does not give go together in one `Still needed: …` row marked [DATA NEEDED]; never one row per gap, and never estimate cost, return or dates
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
  - row: When | Decide by Q2; the rule takes effect Oct 2026
  - row: Main risk | Evidence is a third-party survey, not our customers
  - row: Still needed | [DATA NEEDED: cost, return, owner]
source:   placeholder
```

![redraw](the-ask-decision-table.png)

**Provenance:** our own pattern from bench builds; spec, values and drawing are ours.

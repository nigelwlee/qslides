# Swimlane hand-offs: who does each step

**Job:** `process-steps` · **Recipe id:** `swimlane-handoff-grid`

**Use when** a process is shared between two actors (a tool and a team, a centre and the regions, us and a partner) and the point is who does what at each step and where work passes between them.
**Signal words:** hand-off, redesigned process, who does what, the team now, the agent, division of labour, operating model, end to end.

## Anatomy
1. Action title stating what the new split of work achieves
2. Phase bands across the top, each spanning its steps
3. One lane per actor, its name and role at the left
4. One box per step in each lane: a short step name and one line; arrows along the top lane, down arrows where work passes to the other lane
5. The step the title leans on in the accent
6. A full-width band under the lanes with the result, a number where the source has one

## Why it works
- Reading across shows the order; reading down shows the hand-off, so one picture answers "what happens" and "who does it"
- The result band ties the process to its payoff, so the slide is not just a diagram

## Rules
- 2–3 lanes and 3–5 step columns; more lanes belong in an appendix table
- Every lane has a box in every column (one line each, 3–6 words); the grid fills boxes left to right, so a missing box shifts the rest of the lane
- Down arrows only where work really passes between lanes (1–3 of them); right arrows along the lane that drives the flow
- To add a step: add a cell to each lane, raise the matching phase's `span=`, and renumber the arrows (`r1c4>r1c5`); to add a lane: add a `rowhead:` and its cells, then arrows into it are `r2cN>r3cN`
- Phase spans must add up to the number of step columns
- The band carries printed numbers from the source only

## Spec (placeholder values, not data)
```
### Slide 1
tracker:  Section name
tracker-align: right
title:    FORMAT EXAMPLE: Automation now does the routine work at each step; the team reviews and decides
title-style: band+rule
relationship: sequence
recipe:   swimlane-handoff-grid
pattern:  grid
focal:    Decide
visual:
  - header: Phase one | span=2
  - header: Phase two | span=2
  - rowhead: Lane A | automated
  - cell: Step 1 | Gathers and cleans the inputs
  - cell: Step 2 | Runs the standard analysis
  - cell: Step 3 | Drafts the output
  - cell: Step 4 | Flags risks as they appear
  - rowhead: Lane B | the team
  - cell: Review | Fixes the gaps
  - cell: Challenge | Tests assumptions
  - cell: Decide | Signs off the output | focal
  - cell: Act | Approves next actions
  - arrow: r1c1>r1c2
  - arrow: r1c2>r1c3
  - arrow: r1c3>r1c4
  - arrow: r1c1>r2c1
  - arrow: r1c3>r2c3
  - band: 100% of routine steps automated; 90% of team time moved to decisions
source:   placeholder
```

![redraw](swimlane-handoff-grid.png)

**Provenance:** owner-kept vault slide hunt-process-steps-r16-20; layout studied from it, spec and values are ours (placeholders).

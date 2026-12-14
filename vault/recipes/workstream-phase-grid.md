# Workstream × phase grid

**Job:** `roadmap` · **Recipe id:** `workstream-phase-grid`

**Use when** a roadmap runs several workstreams (value, tech, people…) through the same phases, and each workstream has a task in each phase.
**Signal words:** workstreams, phases, in parallel, by phase, tech and data, people and change, gate, checkpoint.

## Anatomy
1. Action title saying what the plan means (which phase carries the load, what opens the next one)
2. Phase header bands across the top; a phase with sub-steps spans several columns
3. One row per workstream with its header on the left
4. One short task per cell; sub-step names as the bold first line of the top row's cells only
5. A gate band under the grid: what must be true before the next phase starts

## Why it works
- Reading across shows one workstream's path; reading down shows everything that happens in one phase
- The spanning header makes the heavy phase visibly wider without extra words

## Rules
- 2–4 workstream rows and 3–6 columns; more belongs in a table in the appendix
- Cells of 2–6 words; one task per cell, no bullets
- Focal on the header of the phase the title is about (`| focal` on that header line)
- Use one `band:` for a single gate or checkpoint; if the source has several dated gates, use `timeline-milestones` for them instead
- Work passing between actors step by step is `swimlane-handoff-grid`; this grid is for parallel workstreams over time
- Columns: give each `header:` a `span=N`; the spans must add up to the cells in each row

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Phase 1 sets up all three workstreams before one gate opens Phase 2
relationship: structure
recipe:   workstream-phase-grid
pattern:  grid
focal:    Phase 1
visual:
  - header: Phase 1: Phase name | span=3 | focal
  - header: Phase 2: Phase name
  - header: Phase 3: Phase name
  - rowhead: Workstream A
  - cell: Step 1 | Task
  - cell: Step 2 | Task
  - cell: Step 3 | Task
  - cell: Task
  - cell: Task
  - rowhead: Workstream B
  - cell: Task
  - cell: Task
  - cell: Task
  - cell: Task
  - cell: Task
  - rowhead: Workstream C
  - cell: Task
  - cell: Task
  - cell: Task
  - cell: Task
  - cell: Task
  - band: Gate to Phase 2: the condition to meet
source:   placeholder
```

![redraw](workstream-phase-grid.png)

**Provenance:** owner-kept vault slide hunt-roadmap-r15-09; layout studied from it, spec and values are ours (placeholders).

# Phase chevrons over detail columns

**Job:** `roadmap` · **Recipe id:** `phase-chevrons-detail-panels`

**Use when** a recommended approach runs in 3–4 phases and each phase needs a question it answers plus 3–4 concrete actions.
**Signal words:** phased approach, prepare, design, implement, how we will do it, workplan, first we, then, finally.

## Anatomy
1. Action title stating the approach and where it ends
2. A row of chevrons naming the phases in order
3. Under each chevron a heading box (the question the phase answers, or its goal) joined by arrows
4. 3–4 bullets per phase, each with its key words in bold
5. The phase the title leans on in the accent

## Why it works
- The chevrons give the order at a glance; the bullets give enough detail to act on without a second slide
- Bold key words let a reader skim the column and still get each action

## Rules
- 3–4 phases, one `phase:` (span=1) and one `step:` each; 5+ phases belong in a gantt or timeline
- 2–4 bullets per phase, each under 8 words; mark the key words with `*...*`
- Heading boxes are 1–3 words (Why, Where and how, What; or the phase goal)
- One focal phase only: put `focal` on both its `phase:` and its `step:` line
- To add a phase: add one `phase:` and one `step:` line; to group two steps under one phase use `span=2` on that phase
- A milestone date can go in the heading box; never invent one

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Run the expansion in three phases, from intent to scaled roll-out
title-weight: light
relationship: sequence
recipe:   phase-chevrons-detail-panels
pattern:  process
focal:    Phase two
visual:
  - style: boxes
  - phase: PHASE ONE | span=1
  - phase: PHASE TWO | span=1 | focal
  - phase: PHASE THREE | span=1
  - step: Why | Set the *intent and ambition* | Check the *limits and freedoms* | Stand up a *dedicated team*
  - step: Where and how | Define the *offer* | Rank the *opportunity areas* | Make the *design choices* | Test *upside vs cost* | focal
  - step: What | Launch in *one chosen area* | *Track against KPIs* and refine | *Scale what works*
source:   placeholder
```

![redraw](phase-chevrons-detail-panels.png)

**Provenance:** owner-kept vault slide hunt-process-steps-r17-26; layout studied from it, spec and values are ours (placeholders).

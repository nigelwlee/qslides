# Cycle: a flywheel of repeating stages

**Job:** `process-steps` · **Recipe id:** `cycle-flywheel-stages`

**Use when** the source describes a loop that repeats (plan, measure, act, review) rather than a line with an end, with 2–3 actions under each stage.
**Signal words:** flywheel, cycle, loop, continuous, iterate, feedback, virtuous circle, repeat.

## Anatomy
1. Action title naming what the loop delivers and the stage that matters
2. A ring of 3–6 arrow segments, numbered clockwise from the top
3. A short centre label naming the loop
4. Each stage's name and 1–2 bullets sit beside its segment, joined by a leader
5. The stage the title leans on is focal (accent segment and accent heading)

## Why it works
- The ring shows there is no last step: the output of one stage feeds the next
- Bullets sit outside the ring, so the wheel stays clean and the text stays readable

## Rules
- 3–6 stages; 4 is the clearest. A process that ends belongs in flow-chevrons
- Stage names of one or two words; bullets of 2–5 words, at most 2 per stage
- To add or remove a stage, add or drop a `stage:` line; the pattern redraws the ring and places the text
- Keep the centre label to 1–3 words; it names the loop, not the claim

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: A four-stage loop lifts output, and measuring is the stage most teams skip
relationship: sequence
recipe:   cycle-flywheel-stages
pattern:  cycle
focal:    Measure
visual:
  - center: Loop name
  - stage: Define | Agree the core measures | Track them in data
  - stage: Measure | Benchmark against peers | Find the gaps | focal
  - stage: Act | Fund the best moves | Roll out by segment
  - stage: Review | Gather feedback | Adjust the plan
source:   placeholder
```

![redraw](cycle-flywheel-stages.png)

**Provenance:** owner-kept vault slide hunt-process-steps-r13-06; layout studied from it, spec and values are ours (placeholders).

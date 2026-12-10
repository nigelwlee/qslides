# Timeline of dated milestones

**Job:** `timeline` · **Recipe id:** `timeline-milestones`

**Use when** the message is about timing, a history, deadlines or a roadmap with dated points.
**Signal words:** by, deadline, milestone, since, roadmap, from, until, dated.

## Anatomy
1. Action title stating what the dates mean
2. 4–6 milestones on one line: date, label, one line of support
3. The milestone that matters in the accent

## Why it works
- Dates spaced on one line make order and gaps obvious

## Rules
- Only dates printed in the source; a passed date is marked as passed
- 4–6 milestones; durations and overlaps need the gantt recipe
- Add a `driver:` line saying what the dates mean for the audience (it draws as the Why strip under the line)

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The rule takes effect in Oct 2026, eight months after it was agreed
relationship: sequence
recipe:   timeline-milestones
pattern:  timeline
focal:    Oct 2026
visual:
  - milestone: 2024 | Act passed | sets the legal mandate for the rule
  - milestone: Late 2025 | Working group formed | 12 members from industry and the regulator
  - milestone: Feb 2026 | Rule agreed | after two rounds of public consultation
  - milestone: Oct 2026 | Rule in force | applies to all members from day one | focal
  - milestone: Jul 2027 | Extended | to non-member states as well
driver:   Members must comply from Oct 2026; systems built before then avoid a retrofit
source:   placeholder
```

![redraw](timeline-milestones.png)

**Provenance:** our own gallery example `gallery/visuals/09-timeline`; spec, values and drawing are ours.

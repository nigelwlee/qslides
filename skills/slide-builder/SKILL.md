---
name: slide-builder
description: Turn one action title into one board-ready slide, written as a standard slide spec (v2, visual-first). Use after the storyline is approved, to build each slide's evidence, visual pattern and chart.
---

# Slide Builder

**One slide = one message.** The title states the message and the body proves it. Anything that doesn't prove the title gets cut or moved to the appendix.

## Procedure (for each slide)
1. Copy the approved action title from the ghost deck. Don't change it here. If it's wrong, send it back to the storyline stage.
2. Write the **so-what** in one line: what the audience should think or do because of this slide.
3. Choose the **evidence**: the 1–3 strongest facts that prove the title. Prefer numbers over adjectives.
4. Choose the **visual** with `slide-visuals`: name the relationship, pick the pattern, mark the one focal element. Number comparisons go to `chart-so-what`. Start from the storyboard's visual idea; change it only with a reason.
5. Fill in the slide spec below. List **every number** that appears on the slide in `numbers`, with the calculation for any derived one (shares, growth, annotations).
6. Run the density check. If the slide fails it, move detail to `notes` or the appendix; don't shrink the type.

## Layout rules
- Read order: title (top) → visual (the proof) → optional side points or takeaway → source (bottom).
- At most **one** visual per slide. Two only when the comparison *is* the message.
- One focal element in the accent colour. Don't emphasise anything else.
- Main-deck slides have no bullet lists. Appendix slides may use `text-rows` or up to 5 bullets.
- Nothing on the slide just repeats the title. It adds proof.

## Density limits
| Item | Max |
|---|---|
| Words of running text (labels, numbers, title, source excluded) | 30 live · 80 pre-read |
| Bullets on a main-deck slide | 0 (appendix: 5) |
| Charts | 1 (2 if the comparison is the point) |
| Colours carrying meaning | 2 (neutral + 1 accent) |
| Distinct numbers shown | ~12 on a chart slide, ~6 on a text slide |

## The slide spec (shared format used by every stage)
```
### Slide <n>
title:    <action title: full sentence, ≤15 words, states the so-what>
so_what:  <one line: what the audience should conclude or do>
relationship: <one number | change | gap to target | ranking | over time | parts | sequence | structure | choices | position | evidence | exact values>
pattern:  <big-number | before-after | progress | chart | flow | timeline | pillars | options | matrix | evidence | table | text-rows>
focal:    <the one element in the accent colour>
visual:
  - label: <subtitle with units, optional>
  - <role>: <part> | <part> | … | focal
side:     <optional, charts only: "- point: head | one line", ≤3>
chart_data: <type=…; unit=…; highlight=…; annotations; label=value; …>   (or "none"; see chart-so-what)
numbers:  <every number on the slide: value | unit | metric | period>
source:   <where the data comes from, with the date>
notes:    <speaker note: the 1–2 sentences you would say out loud>
```

## Checklist
- [ ] Is there exactly one message, stated in the title?
- [ ] Does the visual alone prove the title, with the eye landing on `focal`?
- [ ] Is it within the density limits?
- [ ] Is every number listed in `numbers` and covered by the `source`?
- [ ] Would a board member get the point in 10 seconds (Duarte's glance test)?

Older v1 specs (`layout:` + `body:`) still render, as `text-rows`. Examples: `gallery/visuals/` (v2), `gallery/slides/` (v1).

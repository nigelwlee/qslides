---
name: slide-builder
description: Turn one action title into one board-ready slide, written as a standard slide spec. Use after the storyline is approved, to build each slide's evidence, layout and chart choice.
---

# Slide Builder

**One slide = one message.** The title states the message and the body proves it. Anything that doesn't prove the title gets cut or moved to the appendix.

## Procedure (for each slide)
1. Copy the approved action title from the ghost deck. Don't change it here. If it's wrong, send it back to the storyline stage.
2. Write the **so-what** in one line: what the audience should think or do because of this slide.
3. Choose the **evidence**: the 1–3 strongest facts that prove the title. Prefer numbers over adjectives.
4. Choose the **form**:
   - a quantitative claim gets a chart (use `chart-so-what`);
   - a list of reasons or options gets 2–4 labelled boxes or bullets;
   - a process gets numbered steps;
   - a comparison of options gets a small table with the winner highlighted.
5. Fill in the slide spec below. List **every number** that appears on the slide in `numbers`.
6. Run the density check. If the slide fails it, split it or cut content.

## Layout rules
- Read order: title (top) → evidence (middle, left to right or top to bottom) → takeaway or callout → source (bottom).
- At most **one** chart or visual per slide. Two only when the comparison *is* the message.
- Use a callout box or bold for the single most important number. Don't emphasise anything else.
- Bullets: no more than 5, no more than 2 lines each, parallel grammar, and no nested sub-sub-bullets.
- The body text never just repeats the title. It adds proof.

## Density limits
| Item | Max |
|---|---|
| Words in the body (excluding title and source) | 60 (text slide 80) |
| Bullets | 5 |
| Charts | 1 (2 if the comparison is the point) |
| Colours carrying meaning | 2 (neutral + 1 accent) |
| Distinct numbers shown | ~12 on a chart slide, ~6 on a text slide |

## The slide spec (shared format used by every stage)
```
### Slide <n>
title:    <action title: full sentence, ≤15 words, states the so-what>
so_what:  <one line: what the audience should conclude or do>
layout:   <chart | chart+callout | 2-4 boxes | steps | table | text>
body:
  - <evidence point 1>
  - <evidence point 2>
chart:    <type; x = …; y = …; highlight = …; label = …>   (or "none")
chart_data: <type=…; unit=…; label=value; …>   (or "none"; see chart-so-what)
callout:  <the one key number or takeaway, or "none">
numbers:  <every number on the slide: value | unit | metric | period>
source:   <where the data comes from, with the date>
notes:    <speaker note: the 1–2 sentences you would say out loud>
```

## Checklist
- [ ] Is there exactly one message, stated in the title?
- [ ] Does every element in the body prove the title?
- [ ] Is it within the density limits?
- [ ] Is every number listed in `numbers` and covered by the `source`?
- [ ] Would a board member get the point in 10 seconds (Duarte's glance test)?

Examples: `gallery/slides/` (01 text-wall, 03 data-dump).

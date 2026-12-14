---
name: slide-builder
description: Turn one action title into one board-ready slide, written as a standard slide spec (v2, visual-first). Use after the storyline is approved, to build each slide's evidence, visual pattern and chart.
---

# Slide Builder

**One slide = one message.** The title states the message and the body proves it. Anything that doesn't prove the title gets cut or moved to the appendix.

**Message first** (QUARTERMASTER.md step 2): message > structure > look > completeness. Build every slide as a pyramid:
- **Title:** the one insight.
- **Tier 1:** 2–4 short assertions (≤8 words) that prove it.
- **Tier 2:** the chart or numbers behind each.
- **Tier 3:** small detail, low on the slide.

The number that proves the title is the biggest thing below it. Interpretation and implications are welcome; numbers still come from the source.

## Procedure (for each slide)
1. Copy the approved `title`, `so_what` and `show` from the storyline. They are the story's, not yours: don't change them here. If the source can't support them, send the slide back ("→ back to storyline: <reason>").
2. Use the storyline's **evidence** for the slide. Prefer numbers over adjectives.
3. **Start from a vault recipe.** Find the relationship in the layout menu (QUARTERMASTER.md step 2), pick the recipe whose *use when* fits, read `vault/recipes/<id>.md` and copy its spec; replace every placeholder with the source's content and write `recipe: <id>`. Adapt rather than reject: a recipe is a look, so change its counts, columns, labels or quote and write `recipe: <id> (adapted): <what changed>`. `recipe: none (closest <id>): <why>` only when no recipe's visual device suits the relationship.
   Every main slide carries a real visual (chart, diagram, flow, chevrons, timeline, matrix, meaningful icons); one big number plus text rows on white is not one, and reads as drab and templated.
   Choose the **visual** with `slide-visuals`: the picture that makes `show` obvious in 3 seconds. Name the relationship, pick the pattern, mark the one focal element. Number comparisons go to `chart-so-what`. The storyline's chart idea is a hint: change it when another pattern shows `show` faster.
4. Fill in the slide spec below. List **every number** that appears on the slide in `numbers`, with the calculation for any derived one (shares, growth, annotations).
5. Run the density check. If the slide fails it, move detail to `notes` or the appendix; don't shrink the type.

## Last resort: `pattern: canvas`
Recipes and patterns come first: a recipe or pattern spec renders more reliably and keeps the deck consistent. A canvas slide is drawn from editable objects (box, text, line, arrow, chevron, plot, curve, dots, icon, chart, bracket) on a 0-100 grid; syntax in `render/canvas.py`, example in `render/format-examples.md`. Use it only when no recipe or pattern draws the picture, and say which recipe you checked (`recipe: none (closest <id>): <why>`).
- Copy a recipe's canvas skeleton and change its text and the x/w values; don't draw from scratch.
- Only values printed in the source; every object's text must fit its box.
- Check it in one command per round: `python3 render/check_slides.py deck.md out --source=source.md` (render + lint + story check + number trace) must end `ALL CLEAR`. Fix all its rows in one edit, then run it again.

## Layout rules
- Read order: title (the insight) → tier-1 assertions → the visual or numbers that prove them → tier-3 detail (smaller) → source (bottom).
- At most **one** visual per slide. Two only when the comparison *is* the message.
- One focal element in the accent colour. Don't emphasise anything else; panels and sections may use quiet tints so the slide doesn't look flat.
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
so_what:  <from the storyline: what the audience should conclude or do>
show:     <from the storyline: the one comparison the picture makes obvious>
relationship: <one number | change | gap to target | ranking | over time | parts | sequence | structure | choices | position | evidence | exact values>
recipe:   <vault recipe id, or none (closest <id>): <why>>
pattern:  <big-number | before-after | progress | chart | flow | timeline | pillars | panels | options | matrix | evidence | table | text-rows | canvas>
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
- [ ] Does the visual alone make `show` obvious, with the eye landing on `focal`?
- [ ] Is it within the density limits?
- [ ] Is every number listed in `numbers` and covered by the `source`?
- [ ] Would a board member get the point in 10 seconds (Duarte's glance test)?

Older v1 specs (`layout:` + `body:`) still render, as `text-rows`. Examples: `gallery/visuals/` (v2), `gallery/slides/` (v1).

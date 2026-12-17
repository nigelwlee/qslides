# 04_build: draw each slide as one picture

One job: Turn the approved storyline into slide specs, one picture per slide, built from the vault's recipes.

Paths are from the pack root; `deck-run/` is the run folder in the user's project.

## Inputs
- Working (this run): `deck-run/02_storyline/storyline.md` (passed at 03), `source.md`
- Hand-off (this run): `deck-run/03_story_check/handoff.md`: read it first
- Reference (every run): `_shared/rules.md`
- Reference (pick, don't read whole): `vault/INDEX.md` to choose a recipe, then `python3 render/vault.py show <id>`; `render/format-examples.md` for the one pattern you use
- Agents (if your tool runs subagents): `agents/slide-writer.md`, `agents/chart-builder.md`; skills `skills/slide-visuals/SKILL.md`, `skills/slide-builder/SKILL.md`, `skills/chart-so-what/SKILL.md`

Do NOT load: other steps' `CONTEXT.md` files, `QUARTERMASTER.md`, earlier runs; the checker files (`agents/*-checker.md`, `agents/editor.md`): checking is steps 05–06.

## Outputs
- `deck-run/04_build/deck.md`: all slide specs
- `deck-run/04_build/out/`: previews from the check command
- `deck-run/04_build/handoff.md`: the hand-off note for the next step (format in `_shared/rules.md`)

## Check
Run `python3 render/check_slides.py deck-run/04_build/deck.md deck-run/04_build/out --source=source.md --stage=deck-run/04_build` once per fix round; it writes `check.md` (`pass` when nothing is left to fix). Open the previews before moving on.

## Process
Fix rounds follow `_shared/rules.md` (all fixes in one edit, then one check run; at most 2 rounds).
If an input is missing or empty, stop and say which. Then:

<!-- card:04_build -->
### 2. Build: one slide = one message, shown as a picture
**Message first.** In priority order: message > structure > look > completeness. A slide that keeps every fact but dilutes its point has failed. A slide that sharpens the point and drops minor detail has not.
- **Title = one insight.** A full sentence that says what it means (a cause, comparison, consequence or implication). It carries one message: two messages glued with "and" or ";" is `fix`. A slide that only defines or describes things (measures, a process, a list) still gets an insight title that says why it matters to this audience.
- **Body = a pyramid,** read top to bottom (or left to right):
  1. Tier 1: 2–4 short support assertions (≤8 words each) that together prove the title.
  2. Tier 2: the chart, numbers or picture that prove each assertion.
  3. Tier 3: detail, smaller and lower, only where it backs an assertion: at most about 40 words and 3–4 short lines per block, at 12pt or more. It is never a bullet wall or a dense table.

  Content that backs none of them goes to `notes`.
- **Few items:** a main slide labels at most about 12 items (bars, rows, dots, tiles). Show the ones that prove the title and group the rest ("11 others, 0.7–2.0%"); the full list goes to the appendix. A finished slide has zero lint `fix` rows: cut items before you shrink type.
- **Highlight:** the one number or element that proves the title is the biggest, boldest thing below it, in the accent colour.
- **Interpretation is welcome:** synthesis and implications in the title and tier 1, and derived figures whose arithmetic is obvious. Every number still exists in the source or computes from it. Never leave a `[DATA NEEDED]` placeholder or a clipped, garbled phrase on a finished slide.

A slide is read in about 3 seconds. **Show the insight; don't write it.** The story already fixed each slide's `title`, `so_what` and `show`: copy them unchanged. **Your job is only the picture:** the one that makes `show` obvious at a glance. If the source can't support that picture (values not printed, the comparison doesn't hold), don't reword the title or so-what to fit: write `→ back to storyline: <reason>`, go back to step 1 for that slide, re-run Gate A on it, then build. For each slide:
1. **Relationship:** what does `show` compare? Name it (table below).
2. **Pattern:** pick the visual that makes that comparison obvious. The chart idea from the storyline is a hint: keep it if it is the best picture, change it if another pattern shows `show` faster, and say why in `notes`. Text-heavy content works too: rephrase it to the essentials, split labels from support, cluster it into 2–5 groups, then pick the pattern that fits the groups (steps → flow, reasons → pillars, choices → options).
3. **Focus:** one element, the one that proves the title, gets the accent colour. Everything else is quieter: greys, or tints of the accent for panels and sections, so the slide reads as designed, not flat. One focal means one emphasis, not one element: the slide still carries every point the storyline gives it, and keeps source screenshots or mock-ups that prove a point (`image=`). An image must be readable at the size it is drawn (about a quarter of the slide): use one only when the file already shows just the thing (a photo, product, map or one chart). A whole report page is never an image: redraw its chart from the printed values, or quote its key line with `evidence`.
4. **Budget:** **≤100 words** of running text per slide, all tiers and `panels` included (labels and numbers inside visuals, title and source don't count). Use the room for evidence, not prose: the `show` comparison (both sides), the `driver` and the facts that prove the title always go on the slide, never only in `notes` (checks S13, S13d). Notes hold the presenter's words, not the proof. The renderer draws `driver` as "Why:" and `so_what` as "So what:" under the picture; if a takeaway box on the slide already says the so-what, set `so_what_drawn: yes`. Bullets only in the appendix, or as a stated exception.
5. **Show, don't list:** at most one main slide whose only visual is words (`text-rows`, `evidence`, or `pillars` with no number or image); the ask may be the other. Pillars carry their proof as a number where the source has one (`pillar: Timeliness | 22 of 54 | took over 30 months`). A `top:` banner must add something the title doesn't (the base, scope or so-what); if it would repeat the title, leave it out.
6. **Fill the frame:** a finished slide uses its full height. Under each big number put its proof (a mini-chart, a from→to, or a one-line reason); a slide whose bottom fifth is empty, or under 55% filled, is lint `fix` (L5).
7. **Vary the deck** (`check_story` S11/S12, 5+ main slides): one look on at most 2 main slides and never twice in a row (big-number, pillars, panels and before-after are one look: number columns); the takeaway strip on at most 2 slides; each title its own point (the opener states the answer, each later slide proves one part). Every main slide has `tracker:` naming its section; the opener and the ask use `title-style: band`. The ask shows only what is known; the numbers still needed go in one row of the ask ("Needs from us: return rate, parcel spend") and in the working notes.

<!-- layout-menu:start -->
| Relationship | Pattern | Recipes, ★ owner-liked first (*use when*: `vault/INDEX.md`) | Avoid |
|---|---|---|---|
| One number that matters | `big-number` (number + grey comparison) | `big-number-arrow-to-grouped-bars` ★, `distribution-average-badge-stats` ★, `big-number-with-comparison`, `stat-beside-chart` | A chart of 2 points |
| Change between two points | `before-after` | `stacked-share-plus-panels` ★, `before-after-stacked-new-segment`, `before-after-two-states`, `before-now-rows-chevron`, `columns-multiplier-brackets`, `paired-bars-change-impact` | Two bullets |
| Gap to a target | `chart` bar + `line=Target:x`, or `progress` | `bars-vs-target-line` | Variance in words |
| Ranking | `chart` bar, sorted | `ranked-bars-bands-callouts` ★, `ranked-bars-groups-reference` ★, `ranked-bars-drill-into-leader`, `ranked-bars-leader`, `ranked-columns-one-accent`, `ranked-lists-side-by-side`, `sized-circles-group-grid` | Pie, unsorted bars |
| Change over time | `chart` column (≤8 periods) or line | `line-plus-bars` ★, `annotated-columns-difference`, `line-event-bands-takeaways`, `stacked-forecast-cagr-insight`, `trend-line-range` | Dual axes, 3D |
| Parts / drivers of a total | `chart` waterfall, or `mekko` for two dimensions | `build-up-to-total` ★, `horizontal-bridge-notes` ★, `horizontal-decomposition` ★, `stacked-plus-mekko` ★, `waterfall-bridge-drivers` ★, `waterfall-build-up-brackets` ★, `driver-tree-operators`, `lever-bars-two-segments-takeaways`, `mekko-share-by-group`, `quadrant-shares-two-capabilities`, `total-with-driver-panels`, `waterfall-start-to-end` | Pie with >3 slices |
| Sequence or method | `flow` (3–6 chevrons), `timeline`, or `chart` gantt | `accelerating-events-dot-timeline` ★, `alternating-phase-timeline-icons` ★, `gantt-three-tier-here-marker` ★, `level-chevrons-verdict-panel` ★, `phase-chevron-workstreams-gates` ★, `phase-workplan-outputs-rows` ★, `rising-ribbon-stage-columns` ★, `stage-rows-skipped-steps` ★, `stepped-line-stages-two-groups` ★, `swimlane-phases-image-cards` ★, `two-chains-branch-highlight-takeaways` ★, `value-chain-before-now-focus` ★, `value-chain-chevrons-harvey-rows` ★, `cascade-levels-outcomes`, `cycle-flywheel-stages`, `flow-chevrons`, `gantt-phases`, `phase-chevrons-detail-panels`, `phase-columns-enabler-band`, `swimlane-handoff-grid`, `timeline-milestones`, `workstream-phase-grid` | Numbered bullets |
| Reasons, actions or linked points under one claim | `pillars`, or `panels` (one mini-visual each) | `approach-impact-table` ★, `framework-grid` ★, `numbered-findings-list` ★, `numbered-themes-grid` ★, `venn-three-roles` ★, `design-choices-menu`, `driver-tree-to-levers`, `layer-definitions-beside-tree`, `panels-linked-points`, `pillars-claim-with-reasons`, `pyramid-layers-capabilities`, `recommendation-build-pilot-watch`, `staircase-maturity-levels`, `tier-rows-takeaway-quote` | A bullet list; one big number that drops the other points |
| Choices against criteria; the ask | `options` (Harvey balls 0–4 from stated scores) or `matrix`; `text-rows` for the ask | `grouped-bars-benchmark-line-callout` ★, `paired-bars-quartile-range-chips` ★, `options-what-it-takes-grid`, `the-ask-decision-table` | Prose pros and cons |
| Two measures at once | `chart` scatter | `bubble-regions` ★, `quadrant-priorities` ★, `scatter-two-measures`, `scatter-zones-parity-line` | Two separate rankings |
| A finding in the source's words | `evidence` (quote, key phrase marked) | `evidence-quotes-pair` ★, `evidence-quote` | Paraphrase in quotes |
| Exact values must stay | `table` (one row highlighted), appendix by default | `heatmap-table-takeaways` ★, `bar-table-two-groups-ratio`, `highlight-table-exact-values` | 10-column dumps |
| A dense framework or scorecard (many boxes or rows) | appendix by default; in the main deck only when the framework itself is the message | none | A crowded main slide |
<!-- layout-menu:end -->

**Recipe first, ★ first.** Before drawing, find the slide's relationship in this menu and read that row's *use when* lines in `vault/INDEX.md`. Pick a ★ recipe (studied from a slide the owner picked) whenever one fits; our own recipes are the fallback (`recipe: <id> (not ★ <★id>): <why>`, check S7h). Run `python3 render/vault.py show <id>` (two or more ids also give one picture to choose from), copy its spec, keep its devices (bands, brackets, callouts, side notes, panels; check S7i) and replace every placeholder with the source's own content. Write `recipe: <id>` in the spec. **A recipe is a look, not a content contract:** change its item count, add or drop a column, drop the quote, rename tiers, or merge two recipes' parts, and write `recipe: <id> (adapted): <what changed>`. Write `recipe: none (closest <id>): <why>` only when no recipe's *visual device* suits the relationship; a count, column, label or quote mismatch is never a reason (check S7f).

**A real visual on every main slide:** a chart, diagram, framework shape, flow, chevrons, timeline, matrix or icons that carry meaning. A big number plus rows of text on white is not a visual (check S7g); nor is the same layout on every slide. Use the vault's designed frames: tinted panels or section bands, a colour block behind the focal area, `title-style: band+rule` where it fits. Never keep a recipe's FORMAT EXAMPLE wording or placeholder values. Frame options (tracker, title style, `scale: dense`, footnote style) and every pattern's syntax: `render/format-examples.md`. `pattern: canvas` (editable boxes, lines, arrows, plots on a grid; syntax in `render/canvas.py`) is a last resort, only when no recipe or pattern can draw the picture; start from a recipe's canvas skeleton. Worked before/after examples of every pattern: `gallery/visuals/`.

**Chart rules:** highlight only the title's subject; label directly (a legend only when a vault slide being followed uses one, or 3+ colour-coded series can't be labelled at their ends); bars start at zero; no 3D, gradients or heavy gridlines; units in the subtitle (`label:`); source line on every slide. **Put the insight on the chart** as an annotation, not in a bullet: `line=Target:15.8` (target or mean), `diff=2020>2024:+38%` (difference arrow), `cagr=2018>2024:+12%`, `total=-20` (waterfall net change). Every annotation is a calculation: show it in `numbers`. Waterfalls draw totals dark, increases light grey, decreases dark grey (red with `decreases=bad`, only when every fall hurts) and the named step in the accent; add a subtotal with `Label=sub`. No rotated text. How to draw each type well: `references/chart-craft.md`.

**Slide spec** (output this for every slide):
```
### Slide <n>
title:        <action title, copied from the storyline>
so_what:      <copied from the storyline>
show:         <copied from the storyline: the comparison the picture makes obvious>
relationship: <from the table>
recipe:       <vault recipe id, or none (closest <id>): <why>>
pattern:      <big-number | before-after | progress | chart | flow | timeline | pillars | panels | options | matrix | evidence | table | text-rows | canvas>
focal:        <the one element in the accent colour>
visual:
  - <role>: <label> | <value or line> | … | focal
side:         <optional: up to 3 short points beside a chart, "- point: head | line">
chart_data:   <type=…; unit=…; highlight=…; annotations; label=value; …>  or none
numbers:      <every number on the slide: value | unit | metric | period | calculation if derived>
source:       <source, page or table, date>
notes:        <what you would say out loud: the detail that didn't fit>
```
Pattern roles: big-number `number`, `compare`, `line` · before-after `before`, `after`, `change` · progress `bar: label | actual | target | unit` · flow `step: label | line` + `takeaway` · timeline `milestone: date | label | note` · pillars `top` + `pillar: label | line | image=path` · panels `panel: n | heading` then one of `stat: value | caption | lo-hi`, `tier: label | note | focal` (ordinal widths), `row: count | label | detail | image=path`, optional `how: line` · options `criteria` + `option: name | scores… | verdict` + `scale` · matrix `axes`, `quadrant`, `item: name | x | y` · evidence `quote` (key phrase in *asterisks*), `by` · table `header`, `row` · text-rows `row: label | line`. Any slide may add `label:` (the subtitle).

**Chart data:** types `bar`, `column`, `line`, `waterfall`, `slope`, `mekko`, plus `scatter` (`axes=X,Y`; `A=x,y`), `bubble`, `stacked`, `stacked100`, `area`, `gantt` (`Task=2026-01>2026-06`), `heatmap`, `histogram`, `boxplot`, `pie`/`donut`. Anything else: a `vega:` block (a Vega-Lite spec with the values inline). Use only numbers printed in the source; if you can't read them, write `chart_data: none [DATA NEEDED: …]`. **Never draw a visual that implies data the source lacks** (icon counts, sized circles, Harvey balls or matrix positions without stated values).
```
chart_data: type=bar; unit=months; highlight=Army; line=Standard:15.8; Army=33; Air Force=31; Navy=17
chart_data: type=column; unit=€bn; highlight=Jul; diff=Feb>Jul:+12%; Jan=3.70; Feb=3.48; Jul=3.90
chart_data: type=waterfall; highlight=Confirmed; start=Cases closed:54; No violation=-20; end=Confirmed; total=-20
chart_data: type=line; unit=K; x=Jan,Feb,Mar; Online=31.0,32.5,33.8; Store=20,19,18
chart_data: type=slope; unit=%; x=2023,2024; Us=34>31; Entrants=2>8
```

<!-- /card:04_build -->

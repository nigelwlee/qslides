---
name: slide-visuals
description: Turn a slide's message into a visual that lands in about 3 seconds, including text-heavy content. Use when building or fixing any slide, choosing a pattern (big number, flow, pillars, options, matrix, timeline, annotated chart), or making a wordy slide visual. Works in any tool.
---

# Slide Visuals

A slide is glance media: the reader should get the point in about 3 seconds, before reading any body text. So **show the insight; don't write it.** The visual is the slide's content, not decoration added at the end.

## The visual logic (for every slide)
1. **Message.** The action title states it. If you can't write it, you're not ready to draw.
2. **Relationship.** Name what the message claims:
   - *Data:* one number, change between two points, gap to a target, ranking, change over time, parts of a whole, drivers of a change, distribution, correlation.
   - *Concept:* sequence, structure (one claim, several supports), choices against criteria, position on two axes, evidence in the source's words.
3. **Form.** Pick the pattern for that relationship (chooser below). The form follows the message, never the other way round.
4. **Focus.** Declutter (remove anything that adds no information), then give **one** element the accent colour, size or position: the one that proves the title. Ask "where do my eyes land first?" It must be that element.
   **One focal means one emphasis, not one element.** A slide still carries every point the storyline gives it. A single big number that drops the other points leaves the slide empty and the argument thin.

## Chooser
| Content looks like… | Relationship | Pattern |
|---|---|---|
| One figure carries the point | one number | `big-number` |
| Then vs now, old vs new | change, two points | `before-after` |
| Actual against a goal | gap to target | `chart` bar + `line=`, or `progress` |
| Who is biggest | ranking | `chart` bar, sorted |
| A trend or a peak | change over time | `chart` column or line, + `diff=` / `cagr=` |
| A total built up or broken down | parts / drivers | `chart` waterfall; `mekko` for two dimensions |
| Steps, stages, a method | sequence | `flow`; dated → `timeline` |
| A claim with 3–4 reasons or actions | structure | `pillars` |
| A claim built from 2–3 linked points, each needing its own picture (why → what → how) | structure + evidence | `panels` |
| Options scored on criteria | choices | `options` (Harvey balls) |
| Items placed on two scales | position | `matrix` |
| A qualitative finding | evidence | `evidence` (quote) |
| Many exact values, or a dense framework | detail | `table`, appendix by default |
| Nothing above fits | — | `text-rows` (label + one line), and say why |

## Text-heavy content: four moves
1. **Rephrase** to the essentials, and turn the question or topic into an action title.
2. **Split** each point into a short label (1–3 words) and its support (one line).
3. **Cluster** the points into 2–5 groups; drop or move what fits no group.
4. **Fit** the groups to a pattern: ordered → `flow`; parallel under one claim → `pillars`; competing → `options`; dated → `timeline`. If two patterns fit, pick the one whose shape matches the title's verb ("leads" → ranking, "rests on" → structure).

## Rules
- **Word budget:** tiers 1–2 ≤45 words of running text; `panels` ≤75 (≤25 per panel); labels and numbers in a visual, title and source don't count. Tier-3 detail may add about 40 words in small type, low on the slide, where it backs an assertion. Pre-read ≤80. The rest goes in `notes`. The budget trims sentences, never points or visuals.
- **Keep source visuals that prove a point** (mock-ups, screenshots, photos) as an `image:` row cropped to what matters, if readable at its drawn size; a shrunk report page is not (L9): redraw or quote it.
- **Show, don't list.** At most one words-only main slide (L11); pillars carry a number where the source has one. A `top:` banner adds the base or scope, never the title again (L10).
- **Fill the slide.** At least ~40% of the content area carries content (lint L5; cover exempt). Large empty areas mean a point or visual was dropped.
- **The insight sits on the chart:** a difference arrow, CAGR, target line or net change (`diff=`, `cagr=`, `line=`, `total=`), not a bullet beside it. Each one is a calculation shown in `numbers`.
- **Never imply data the source lacks:** no icon counts, sized shapes, Harvey balls or matrix positions without stated values. Use `low/mid/high` only when the source itself ranks.
- **One accent, one meaning** across the deck. Grey or quiet accent tints for context (a flat all-grey slide reads as unfinished); red only for a genuine negative.
- **No slide AI tells:** all-caps labels over titles that repeat the title (a section `tracker:` is fine), a coloured title word, decorative icons, one card grid on every slide, gradients or blobs.
- **Vary the form with the content:** one look on at most 2 main slides, never twice in a row (number columns = big-number, pillars, panels, before-after); `check_story` S11 flags it.

## Panels: 2–3 linked points on one slide
Use when the title rests on a short chain (why → what → how) and each link needs its own evidence. Each panel gets a numbered one-sentence heading and **one** mini-visual: `stat` (a key number; a % with its range draws a 0–100% bar and whisker), `tier` (an ordered stack; widths not to scale) or `row` (count, label, detail, optional `image=` thumbnail). One accent across all panels; an optional `how:` line runs underneath. Roles: `QUARTERMASTER.md`; example: `gallery/visuals/15-panels.md`.

## Spec fields
`relationship:`, `pattern:`, `focal:`, `visual:` (one `- role: part | part | focal` line per element), optional `side:` (≤3 short points beside a chart) and `label:` (the subtitle with units). The roles for each pattern are in `QUARTERMASTER.md` (Build) and shown in every example.

## Build it anywhere
The spec is the source of truth; any tool can draw it. Each `gallery/visuals/*.md` example gives build notes for PowerPoint, Google Slides, Canva and Copilot. `render/render_deck.py` draws the spec to PNG and HTML, and refuses an annotation that doesn't match its data.

Examples: `gallery/visuals/` (14 before/after pairs from public decks). Sources and credits: `references/sources.md`.

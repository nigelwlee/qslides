# Design taste: where each rule comes from and where it lives

The pack's look is a consulting page (action title, one message, sourced) with a modern finish. Two public
references were read and translated for static 16:9 slides. Web-only ideas (hover, motion, navigation,
responsive layout, sign-up forms, font loading) were dropped.

- **Hallmark** (github.com/nutlope/hallmark, MIT): an anti-"AI look" design skill and lint.
- **shadcn/ui theming** (ui.shadcn.com/docs/theming, MIT): a token model where every surface has a paired
  foreground colour.

Where a rule lives: **theme** = `render/theme.py` tokens; **build** = `skills/board-style`;
**lint** = `render/lint_slides.py` (measured on the rendered slide); **judgement** = `agents/formatter.md`.

| Source | Idea | Slide rule | Lives in |
|---|---|---|---|
| shadcn tokens | background / foreground, muted, border, destructive, one radius | `bg, ink, muted, grey, light, red, radius` | theme |
| shadcn pairs | every fill has a `-foreground` | `accent` + `on_accent`; text on a fill uses its pair | theme (enforced), lint L1 |
| Hallmark contrast gate | body 4.5:1, large text 3:1 | all text ≥4.5:1 against what is actually behind it; ≥24px (or ≥18.7px bold) may drop to 3:1 | theme, lint L1 |
| Hallmark brand truth | extract brand colours mechanically; never from memory; record the source | template theme > brand PDF > pasted hex > ask once; write `source_note`; a pale accent fills, never colours text | build, theme |
| Hallmark type scale | sizes step on a ratio | 10 / 12 / 14 / 18 / 22 / 44 (+96 for one big number); ≤5 sizes per slide besides title and source | build, lint L2 |
| Hallmark legibility | small text strains | nothing under 10px; source ≥9px; running text 12px+ | build, lint L2 |
| Hallmark accent budget | accent fills >8% of the screen read as loud | accent ≤8% of the slide (warn at 5%) | build, lint L3 |
| Hallmark layout gates | no overlaps, nothing squeezed or clipped | no overlapping text; nothing runs into the source line or off the slide | lint L4 |
| Hallmark spacing scale | spacing on a scale | gaps and padding from 4 / 8 / 12 / 16 / 24 / 40 | build |
| Hallmark tells | eyebrow labels, spaced caps, one coloured headline word, em-dash rhythm, `A · B · C` chains | sentence case; one colour per title; no labels over titles; en dash only in ranges | build, lint L6 |
| Hallmark token gate | no colour outside the tokens | every colour comes from the theme | lint L7 |
| Hallmark data viz | accent for the one key series, the rest a grey ramp; zero baseline; no pie for many parts | already in `chart-so-what`; a pale accent never colours a number | build, theme |
| (this pack) fill | slides came out empty when "one focal" was read as "one element" | ≥40% of the content area carries content (cover exempt) | lint L5, formatter 2c |

Skipped on purpose: Hallmark's "no pure white" and "no Arial" (a client template wins), and its web rules.

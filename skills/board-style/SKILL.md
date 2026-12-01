---
name: board-style
description: Default visual style for board-ready slides (fonts, sizes, colours, grid, components, number formats). Use when building, rendering or formatting slides. The user's own template or brand always overrides it.
---

# Board Style (default)

**Priority:** the user's template or brand guide comes first, then this guide. Whichever applies, apply it **consistently**. Consistency matters more than any single rule.

## Typography
- **One sans-serif family** for the whole deck: the template font, otherwise Arial (or Helvetica / Calibri / Inter).
- **Size hierarchy** (16:9 slides). Use these sizes and only these:
  | Element | Size | Weight |
  |---|---|---|
  | Action title | 20–24 pt | Bold |
  | Body text, chart labels | 12–16 pt (never under 12) | Regular |
  | Callout number | 28–40 pt | Bold |
  | Source, footnotes, page number | 8–10 pt | Regular |
- At most 2 weights (regular and bold). No italics for emphasis, no underlines, no ALL CAPS sentences.
- **Sentence case** for titles and labels. Left-align text, and don't justify it.

## Colour
- **Neutral base:** text in near-black (#1F2937), context data in greys (#9CA3AF / #D1D5DB), and a white background.
- **One accent colour** (template primary, or deep blue #1D4ED8) used **only** for the so-what: the highlighted bar, the key number, the selected option.
- **A semantic red** (#B91C1C) is used only for negative values or risks, and sparingly.
- Never use red and green as the only way to tell two things apart (colourblind safety). Add labels or use blue vs orange.
- A colour has the same meaning on every slide. If "accent = our company" on slide 3, it means the same on slide 9.
- No gradients, shadows, 3D, glow, or background images behind data.

## Layout and grid
- **Fixed positions on every slide:** the title at top-left in the same place, the source line at bottom-left, and the page number at bottom-right.
- **Margins:** at least 0.4 in (1 cm) on all sides, identical on every slide.
- Align everything to a simple grid (2 or 3 columns). Make edges line up, with equal gaps between boxes.
- Use whitespace deliberately; it beats borders. Use at most one boxed callout per slide.
- An optional tracker or section marker (small, top-right) helps in long decks. If you use it, use it consistently.

## Components
- **Charts:** follow `chart-so-what`. Use the same fonts, colours, axis style and label style across all charts.
- **Tables:** no vertical lines, light horizontal rules, numbers right-aligned, the key row or column highlighted with the accent.
- **Bullets:** one bullet style, consistent indentation, and no more than 2 levels.
- **Icons:** one style (line or filled) and only when they help scanning. No clip-art, stock photos or emoji.
- **Callouts:** the same shape, colour and position logic every time.

## Number and text formats (whole deck)
- Currency: `$4.2M`, `$310K`, `$1.1B`. Pick one precision level per magnitude and stick to it.
- Percentages: `12%`; percentage-point changes written `+3 pp`; one decimal only if it matters.
- Dates: one format (e.g. `Q3 FY2024`, `Mar 2025`). Use the same fiscal or calendar convention throughout.
- Terminology: the same name for the same thing everywhere. Define each abbreviation once, or avoid it.
- Source line: `Source: <system/report>, <date>; <note if estimated>`.

## Checklist
- [ ] Is there one font family and do the sizes follow the hierarchy (nothing under 12 pt except source and footnotes)?
- [ ] Is it neutral plus one accent, used only for the so-what, with consistent meaning?
- [ ] Are the title, source and page number in the same position on every slide, with equal margins?
- [ ] Are charts and tables styled identically across the deck?
- [ ] Are number, date and terminology formats consistent across the deck?
- [ ] Is there no decoration (3D, gradients, clip-art, shadows)?

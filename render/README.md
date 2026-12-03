# Renderer

Draws slide specs to images so you can **look at the slides**, test them and fill the gallery. The spec stays the source of truth: any tool (PowerPoint, Google Slides, Canva, Copilot) can build the same slide by hand from it. This renderer is just one consumer of the format.

```
python3 render/render_deck.py deck.md [out_dir]     # slide-<n>.png for each slide + deck.html
python3 render/render_deck.py deck.md out --html-only
python3 render/test_render.py                        # self-test, no Chrome needed
```

- **Needs:** Python 3.9+ (standard library only) and Chrome or Chromium for the PNGs. Set `CHROME=/path/to/chrome` if it isn't found.
- **Reads:** `### Slide <n>` blocks in spec v2 (`pattern:`, `visual:`, `chart_data:`; see `skills/slide-builder`). Older v1 specs (`layout:` + `body:`) render as text rows.
- **Patterns:** big-number, before-after, progress, chart (bar, column, line, waterfall, slope, mekko), flow, timeline, pillars, options, matrix, evidence, table, text-rows. Every one is shown in `format-examples.md`.
- **Honesty guard:** annotations (`diff=`, `cagr=`, `total=`) are recomputed from the data. A mismatch, a Mekko column that doesn't sum to 100%, or a missing field is **not drawn**: the slide shows a red "Not rendered" box with the reason, and the command prints it.
- **Style:** `skills/board-style` (one sans family, greys + one accent, title top-left, source bottom-left).

Files: `render_deck.py` (CLI), `spec.py` (parser, word count), `patterns.py` (one function per pattern), `slidekit.py` (shared SVG/HTML helpers and the headless-Chrome screenshot).

# Renderer

Draws slide specs to images so you can **look at the slides**, test them and fill the gallery. The spec stays the source of truth: any tool (PowerPoint, Google Slides, Canva, Copilot) can build the same slide by hand from it. This renderer is just one consumer of the format.

```
python3 render/render_deck.py deck.md [out_dir]     # slide-<n>.png for each slide + deck.html
python3 render/render_deck.py deck.md out --html-only
python3 render/render_deck.py deck.md out --pptx     # also out/deck.pptx: editable PowerPoint (needs python-pptx)
python3 render/check_slides.py deck.md out --source=source.md  # build loop: render previews + lint + story + trace, only rows left to fix
python3 render/trace.py [log.jsonl] -o trace/          # build trace: step-by-step timeline, decisions and flags from an agent log
python3 render/test_render.py                        # self-test, no Chrome needed
python3 render/test_trace.py                         # self-test for the number trace
python3 render/test_pptx.py                          # self-test for --pptx (skips without python-pptx)
```

- **Needs:** Python 3.9+ (standard library only) and Chrome or Chromium for the PNGs. Set `CHROME=/path/to/chrome` if it isn't found.
- **Reads:** `### Slide <n>` blocks (appendix slides as `### Slide A1` or `### Appendix A1`; any other heading, such as `## Presenter note`, ends the slide above it) in spec v2 (`pattern:`, `visual:`, `chart_data:`; see `skills/slide-builder`). Older v1 specs (`layout:` + `body:`) render as text rows.
- **Patterns:** big-number, before-after, progress, chart (bar, column, line, waterfall, slope, mekko; a Mekko with one series of plain values, `type=mekko; x=Nissan:197080,Ford:38796; Average price=22727,46960`, is a variable-width bar: width = x, height = value), flow, timeline, pillars, options, matrix, evidence, table, text-rows. Every one is shown in `format-examples.md`.
- **Honesty guard:** annotations (`diff=`, `cagr=`, `total=`) are recomputed from the data. A mismatch, a Mekko column that doesn't sum to 100%, or a missing field is **not drawn**: the slide shows a red "Not rendered" box with the reason, and the command prints it.
- **Inputs it forgives:** words after an image file name (`slide-4.png (upper right)`) are a note; a missing image draws a labelled "[image not available]" placeholder and prints `IMAGE MISSING`; `row | a | b` reads as `row: a | b`; a signed % (`-1.4%`) in a panel stat is a change, drawn without a 0–100% bar.
- **Style:** `skills/board-style` (one sans family, greys + one accent, title top-left, source bottom-left).

Files: `render_deck.py` (CLI), `spec.py` (parser, word count), `patterns.py` (one function per pattern), `slidekit.py` (shared SVG/HTML helpers and the headless-Chrome screenshot).

## Themes and lint
- **Theme:** put a `theme.json` next to the deck (or pass `--theme=file.json`). Keys: `bg, ink, muted, grey, light, accent, on_accent, red, soft, font, radius, source_note`. Contrast is enforced: text on the accent uses `on_accent` (or ink/white, whichever passes 4.5:1), and a pale accent never colours text. It fills shapes and underlines the key number instead.
- **Lint:** `python3 render/lint_slides.py deck.md` measures the rendered slides and prints checker rows (L1 contrast, L2 type, L3 accent budget, L4 collisions, L5 fill, L6 AI tells, L7 off-theme colours, L8 rotated text). Exit code 1 on any `fix`. Rule sources: `references/design-taste.md`, `references/chart-craft.md`.
- **Number trace:** `python3 render/trace_numbers.py source.md deck.md` lists figures not found in the source text (T1; shares, ratios, growth and sums shown in the deck count as traced) and shown sums that don't compute (T2). Leads for the number checker to confirm, never verdicts; values printed only on source chart images will flag.

## Any chart: Vega-Lite fallback
The consulting core (column, bar, waterfall, slope, line, mekko) and the concept patterns are hand-built, so their annotations are checked and styled exactly. **Every other chart goes through [Vega-Lite](https://vega.github.io/vega-lite/)**, an open JSON grammar of graphics: `scatter`, `bubble`, `stacked`, `stacked100`, `area`, `gantt`, `heatmap`, `histogram`, `boxplot`, `pie`/`donut`, and anything else via a `vega:` block.
- **How it works:**
  - Vega and Vega-Lite (BSD-3) are vendored in `vendor/`, so there is no pip install and it works offline.
  - `vegalite.py` translates the one-line `chart_data` into a Vega-Lite spec and applies the house theme: grey, one accent on `highlight=`, no gridlines, direct labels.
  - It then pre-renders the chart to **static SVG** in headless Chrome. Slides and `deck.html` contain no JavaScript.
- **The honesty guard still applies:**
  - `diff=` and `cagr=` on stacked totals, pie shares (must sum to 100), Gantt order and value counts are all checked.
  - A `vega:` block must carry its values inline; external `url` data is refused.
- **Known gap:** Sankey (not in Vega-Lite).

## PowerPoint output (`--pptx`)
`--pptx` writes `deck.pptx` next to the PNGs: one 13.33 × 7.5 in slide per spec, laid out exactly like the PNG, and editable.
- **How:** Chrome measures every text block, box, line and image on the rendered slide; `pptx_out.py` writes each as a PowerPoint shape at the same place, size, colour and weight. Text stays text, in the theme font.
- **Native charts:** bar, column (positive values) and waterfall (running total never below zero) become real PowerPoint charts, so the numbers sit in the chart's data sheet. The plot area and axis range are fixed, so our checked annotations (reference lines, brackets, CAGR arrows) stay on the bars as shapes. Value labels on bars are native when short.
- **Shapes only:** every other chart (Vega-Lite types, slope, line, Mekko, a waterfall that dips below zero, bars with negatives) is drawn as separate shapes: exact, editable, but with no data sheet.
- **Images:** a cropped image is saved already cropped, so every app shows the same crop.
- **Notes:** the spec's `notes:` become speaker notes.
- **Needs:** `pip install python-pptx` (it brings Pillow). The PNG/HTML output needs nothing new.
- **Check it:** open the file in PowerPoint, or convert it with LibreOffice (`soffice --headless --convert-to pdf deck.pptx`) and compare against the PNGs.


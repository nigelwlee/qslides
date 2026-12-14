# Renderer gaps, ranked by approved slides that need them

From the triage of 42 owner-approved vault slides (Dec 2026): 7 reproducible today, 33 partly, 2 out of reach.
A gap counts only where it carries meaning; cosmetic differences (dark theme, icons) don't count.

| # | Gap | Slides | What it is |
|---|---|---|---|
| 1 | anchored-callout | 10 | a short text box tied to a bar or point by a leader line (driver notes on a bridge, events on a line) |
| 2 | line-annotations | 6 | on `type=line`: reference line, actual/forecast divider with dashed forecast, CAGR or difference labels |
| 3 | small-multiples | 6 | 2–4 small charts on one slide sharing a scale, building to one conclusion |
| 4 | axis-break | 6 | a break mark on one very long bar or a far-off value, so the rest stay readable |
| 5 | stacked-100-rows | 4 | horizontal (100%) stacked bars, one row per category, segment labels inside |
| 6 | range-values | 4 | a value given as a range (a–b) drawn as a bar with a range cap and label |
| 7 | paired-charts | 4 | two charts sharing one category axis (two metrics per row) |
| 8 | phase-bands | 4 | shaded or bracketed spans over groups of columns or a time window, with a header |
| 9 | growth-multiple-arrows | 3 | ×N arrows linking one total to the next |
| 10 | chip-row | 3 | a row of small per-column values (share, ratio) under or over the columns |
| – | 2 each | | diverging-bars, side-kpi-panel, horizontal-waterfall, highlight-band |
| – | 1 each | | event-markers, legend-pill, matrix-2x2 bars, threshold-colouring, combo-bar-line, branching-flow, shaded-gap, gantt-phases |

**Built from the vault devices (Dec 12–13 2026):** line-annotations (reference line, shaded forecast span, checked
CAGR/diff, numbered `event=` markers), side-kpi-panel (`header:`, `style: tint|dark`, one-number heads drawn as KPIs),
a `takeaway:` strip under any chart, `type=dumbbell` (before/after per row), table marks (RAG/status dots, Harvey
glyphs, `(heat)` and `(bar)` columns). Also: labels on thin variance bars and below-zero waterfalls kept apart.

**Build order:** anchored-callout → line-annotations (built) → small-multiples → axis-break → range-values / stacked-100-rows.
Each lands behind a test in `render/test_render.py` and the corpus gate (221 decks, 0 refused).

**Fixed while building the first recipes** (existing charts):
- stacked: segment labels too wide for a narrow column are left off (they spilled out, white on white);
- stacked: label colour follows the fill (ink, or white on dark grey and the accent) to keep 4.5:1 contrast;
- stacked: a legend too wide for the chart wraps into columns instead of being cut off;
- stacked: the CAGR / difference label sits over the earlier column at the tallest total's height, reading "CAGR 2020–2030: +31%";
- mekko: a column name wider than its column drops to a lower row with a leader line instead of being clipped.

**Built for the owner-liked batch (Dec 2026):** horizontal waterfall with chips and notes, brackets over bar runs
(phase-bands), highlight bands with callouts, axis break on waterfalls, charts in panels (small multiples),
regions on scatter/bubble, Venn, framework grid, two-row numbered grid, several quotes.

**Still out of reach:**
- **illustration-callouts** (liked): a picture of a system with callout boxes on leader lines. Route: an owner-supplied
  image with `callout:` boxes positioned around it.
- **map-clusters** (liked): a map with cluster circles. Route: none planned; the quote half is `evidence-quotes-pair`.
- **icons** (several liked slides): icons beside rows or bars are dropped; the recipes work without them.

**From the slide hunt (rounds 1–7, 21 kept):** layouts in two or more kept slides.
- Built: **columns-multiplier-brackets** (`diff=A>B:2.0x`, also `~12x`), from two kept before-after and
  composition-shift slides.
- **back-to-back bars** (2 kept): two opposing series on one row around a centre axis (e.g. agree vs disagree,
  permitting vs under construction). Signed single-series bars already draw (`type=bar` with negatives), but that
  colours every negative red. Route: `type=bar; split=Left|Right` with two values per row, grey and accent.
- Built: **numbered event markers on a line** (`event=2021:label` on line charts).

**From the fidelity loop (Dec 2026, 135 kept slides redrawn):** 67 passed, 66 went to owner review, 2 blocked (data maps).
Accepted limits (owner marked fix; not recreated exactly): **icon-list** (a photo clipped to a full-height ellipse, a
title running over the list) and **illustration-callouts** (one irregular illustration footprint; the canvas can't
start above the title). Both wait for the add-visuals step. Open renderer asks from the loop: `title: none` or a canvas
above the title, a slide `background:`, an image caption option, a polygon image clip, `anchor=end` for rotated text,
a light canvas text weight, box shadow, a numeric heat fill.

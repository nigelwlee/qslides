# Vault devices: what the kept slides use, and what we can draw

Audit of all 135 kept slides in `vault/originals/` (Dec 2026), tagged from the images with a fixed vocabulary.
Coverage: **yes** our renderer draws it, **partial** (what is missing), **no**. Targets: used by 3+ kept slides and not yes.

## Layouts

| Term | Kept slides | We draw it | Missing | Example |
|---|---|---|---|---|
| `visual-plus-side` | 33 | yes |  | hunt-before-after-r16-14 |
| `single-visual` | 26 | yes |  | hunt-before-after-r12-07 |
| `flow-plus-detail` | 17 | partial | flow has one line per step; no detail blocks under each step | hunt-before-after-r15-08 |
| `grid-of-boxes` | 14 | partial | framework boxes do not grow with text; no spanning boxes | hunt-claim-with-reasons-r11-02 |
| `two-visuals` | 12 | partial | panels hold charts, but widths and headers are fixed | hunt-before-after-r11-11 |
| `diagram-centre` | 11 | no | no central diagram with callouts around it | hunt-framework-r12-28 |
| `table-only` | 8 | yes |  | hunt-before-after-r9-16 |
| `columns-of-text` | 8 | yes | pillars | hunt-claim-with-reasons-r11-07 |
| `visual-plus-table` | 3 | no | no chart beside a table | hunt-composition-r14-09 |
| `three-plus-visuals` | 3 | partial | panels cap at 3 | hunt-composition-r16-07 |

## Chart and diagram forms

| Term | Kept slides | We draw it | Missing | Example |
|---|---|---|---|---|
| `table` | 21 | yes |  | hunt-before-after-r16-14 |
| `process-chevrons` | 19 | partial | no phase header spanning steps; no detail under chevrons | hunt-before-after-r15-08 |
| `framework-grid` | 16 | partial | no spans; boxes overflow | hunt-claim-with-reasons-r11-02 |
| `stacked-column` | 10 | partial | thin segments lose labels; no series pills | hunt-composition-r14-09 |
| `column` | 10 | yes |  | hunt-composition-shift-r18-19 |
| `line` | 10 | yes |  | hunt-composition-shift-r18-19 |
| `scatter` | 8 | partial | regions only; no tinted zones, parity or trend lines | hunt-composition-r13-08 |
| `process-boxes-arrows` | 8 | no | no boxes joined by arrows | hunt-framework-r12-28 |
| `illustration` | 7 | no | image slot only in pillars | hunt-framework-r13-07 |
| `timeline` | 7 | partial | even spacing only, max 7 | hunt-process-steps-r12-05 |
| `bar-h` | 7 | yes |  | hunt-ranking-r11-01 |
| `waterfall` | 6 | yes |  | hunt-composition-r14-09 |
| `matrix-2x2` | 6 | partial | no zone shading or quadrant values | hunt-composition-r14-16 |
| `paired-bars` | 5 | partial | dumbbell or col2 stand in; no two bars per row | hunt-before-after-r11-11 |
| `bubble` | 5 | yes |  | hunt-correlation-r18-14 |
| `stacked-100` | 4 | yes |  | hunt-before-after-r16-29 |
| `kpi-cards` | 4 | partial | big-number / panel stats only | hunt-claim-with-reasons-r11-20 |
| `waterfall-h` | 4 | yes |  | hunt-composition-r15-11 |
| `heatmap` | 4 | yes |  | hunt-composition-shift-r17-04 |
| `staircase-maturity` | 4 | no |  | hunt-framework-r16-16 |
| `pyramid-or-layers` | 3 | no | panels tiers only | hunt-before-after-r15-08 |
| `driver-tree` | 3 | no |  | hunt-correlation-r17-09 |
| `venn` | 3 | partial | 3 sets only | hunt-framework-r15-19 |
| `gantt` | 2 | partial | year ticks collide over 3+ years | hunt-before-after-r16-14 |
| `grouped-columns` | 2 | yes |  | hunt-before-after-r5-03 |
| `area` | 2 | yes |  | hunt-composition-r13-08 |
| `cycle-flywheel` | 2 | no |  | hunt-framework-r16-13 |
| `dot-strip` | 2 | no |  | hunt-options-compared-r12-30 |
| `map` | 2 | no |  | hunt-other-r3-19 |
| `roadmap-swimlanes` | 2 | no |  | hunt-process-steps-r15-20 |
| `funnel` | 2 | no |  | hunt-process-steps-r16-17 |
| `grouped-bars-h` | 2 | partial |  | hunt-ranking-r1-16 |
| `mekko` | 2 | yes |  | hunt-scenario-outcome-r5-12 |
| `stacked-bar-h` | 1 | no | stacked has no horizontal option | hunt-composition-shift-r6-08 |
| `range-bar` | 1 | no |  | hunt-drivers-of-change-r5-01 |
| `quote` | 1 | yes | evidence | hunt-framework-r13-05 |
| `tree-hierarchy` | 1 | no |  | hunt-framework-r15-05 |
| `pie-donut` | 1 | yes |  | hunt-framework-r17-03 |
| `bullet-or-progress` | 1 | yes | progress | hunt-ranking-r11-01 |
| `diverging-bars` | 1 | partial | signed bars only | hunt-ranking-r4-13 |
| `curve-conceptual` | 1 | no |  | hunt-scenario-outcome-r19-14 |

## Devices

| Term | Kept slides | We draw it | Missing | Example |
|---|---|---|---|---|
| `source-line` | 92 | yes |  | hunt-before-after-r11-11 |
| `footnotes-sample-size` | 72 | partial | no footnote line separate from source | hunt-before-after-r11-11 |
| `colour-coded-series` | 52 | partial | house rule: one accent + grey | hunt-before-after-r11-11 |
| `section-header-bar` | 52 | partial | framework/pillars only, no coloured header bands | hunt-before-after-r15-08 |
| `direct-value-labels` | 48 | yes |  | hunt-before-after-r11-11 |
| `legend` | 44 | partial | avoided by rule; Vega only | hunt-before-after-r11-11 |
| `chart-header` | 44 | yes |  | hunt-before-after-r12-07 |
| `icons` | 41 | no | no icon slots | hunt-before-after-r16-14 |
| `tracker-label` | 36 | no | banned as an AI tell | hunt-claim-with-reasons-r11-02 |
| `side-panel-text` | 31 | yes |  | hunt-before-after-r15-08 |
| `callout-leader` | 30 | partial | bar band callouts only | hunt-composition-shift-r18-19 |
| `highlight-band` | 25 | partial | bar rows and line forecast only | hunt-before-after-r11-11 |
| `focal-accent` | 24 | yes |  | hunt-before-after-r5-03 |
| `phase-header` | 23 | no |  | hunt-before-after-r15-08 |
| `images-photos` | 17 | partial | image= in pillars/panels | hunt-claim-with-reasons-r11-07 |
| `reference-line` | 17 | yes |  | hunt-composition-r13-08 |
| `numbered-steps` | 14 | yes |  | hunt-framework-r15-28 |
| `total-labels` | 13 | yes |  | hunt-before-after-r16-14 |
| `cross-column-arrows` | 13 | partial | panels arrow only | hunt-before-after-r9-16 |
| `group-bracket` | 12 | yes | group= | hunt-before-after-r12-07 |
| `takeaway-strip` | 9 | yes |  | hunt-before-after-r9-16 |
| `heat-shading` | 9 | yes |  | hunt-composition-shift-r17-04 |
| `side-panel-kpis` | 8 | yes |  | hunt-before-after-r16-14 |
| `change-column` | 7 | partial | col2 prints plain numbers; dumbbell change only | hunt-before-after-r16-14 |
| `rings-or-donut-chips` | 7 | no |  | hunt-claim-with-reasons-r11-02 |
| `numbered-markers` | 7 | partial | lines only | hunt-drivers-of-change-r2-02 |
| `event-markers` | 7 | partial | lines only | hunt-forecast-with-history-r18-08 |
| `diff-bracket` | 6 | yes |  | hunt-before-after-r11-11 |
| `kpi-tiles` | 6 | partial |  | hunt-claim-with-reasons-r11-20 |
| `change-arrow-pct` | 5 | no |  | hunt-before-after-r16-29 |
| `axis-break` | 5 | yes | waterfall | hunt-composition-shift-r4-02 |
| `series-pill` | 4 | partial | waterfall-h chips only | hunt-composition-shift-r4-02 |
| `multiplier-bracket` | 3 | yes | diff=A>B:2x | hunt-before-after-r5-03 |
| `series-end-labels` | 3 | yes |  | hunt-composition-shift-r4-02 |
| `cagr-arrow` | 2 | yes | cagr= | hunt-composition-shift-r18-19 |
| `forecast-shading` | 2 | yes |  | hunt-composition-shift-r18-19 |
| `quote-attribution` | 2 | yes |  | hunt-framework-r13-05 |
| `checkmarks-ticks` | 2 | partial |  | hunt-framework-r13-27 |
| `harvey-balls` | 1 | yes |  | hunt-framework-r12-06 |
| `in-cell-bars` | 1 | yes |  | hunt-process-steps-r17-27 |

## Proposed new terms (not in the vocabulary)

| Term | Kept slides | We draw it | Missing | Example |
|---|---|---|---|---|
| `status-stamp` | 5 | no |  | hunt-before-after-r16-14 |
| `bold-keyword-emphasis` | 4 | no |  | hunt-roadmap-r15-15 |
| `horizon-arrow-backdrop` | 3 | no |  | hunt-process-steps-r15-10 |
| `range-labels` | 2 | no |  | hunt-composition-r15-11 |
| `row-variant-flow` | 2 | no |  | hunt-process-steps-r12-10 |
| `dual-axis` | 2 | no |  | hunt-trend-over-time-r7-05 |
| `disclaimer-box` | 1 | no |  | hunt-before-after-r12-07 |
| `quadrant-percent-badge` | 1 | no |  | hunt-composition-r14-16 |
| `operator-chips` | 1 | no |  | hunt-drivers-of-change-r17-21 |
| `isometric-layer-stack` | 1 | no |  | hunt-framework-r19-03 |
| `bar-to-box-leaders` | 1 | no |  | hunt-framework-r9-25 |
| `n-oval-row` | 1 | no |  | hunt-options-compared-r12-30 |
| `category-header-spans` | 1 | no |  | hunt-options-compared-r4-04 |
| `map-callout-stats` | 1 | no |  | hunt-other-r3-19 |
| `decision-tree-yes-no` | 1 | no |  | hunt-process-steps-r11-13 |
| `dashed-minor-route` | 1 | no |  | hunt-process-steps-r11-14 |
| `ascending-path-metaphor` | 1 | no |  | hunt-process-steps-r12-05 |
| `central-band-with-alternating-steps` | 1 | no |  | hunt-process-steps-r13-17 |
| `chevron-column-headers` | 1 | no |  | hunt-process-steps-r13-19 |
| `before-after-rows` | 1 | no |  | hunt-process-steps-r16-03 |
| `swimlane-two-actors` | 1 | no |  | hunt-process-steps-r16-20 |
| `tapering-ribbon-funnel` | 1 | no |  | hunt-process-steps-r17-27 |
| `cost-curve-variable-width` | 1 | no |  | hunt-ranking-r11-03 |
| `change-chips` | 1 | no |  | hunt-ranking-r11-22 |
| `circle-sized-table-cells` | 1 | no |  | hunt-ranking-r12-11 |
| `zone-shaded-share-text` | 1 | no |  | hunt-ranking-r17-10 |
| `takeaway-box-filled` | 1 | no |  | hunt-ranking-r4-13 |
| `milestone-triangles` | 1 | no |  | hunt-roadmap-r15-09 |
| `ramp-wedge` | 1 | no |  | hunt-roadmap-r15-15 |
| `row-label-rail` | 1 | no |  | hunt-roadmap-r16-09 |
| `we-are-here-marker` | 1 | no |  | hunt-roadmap-r9-30 |
| `cost-curve` | 1 | no |  | hunt-scenario-outcome-r5-12 |
| `hero-number-left` | 1 | no |  | hunt-single-number-r5-11 |
| `rank-colour-tiles` | 1 | no |  | hunt-table-detail-r12-22 |
| `rotated-group-label` | 1 | no |  | hunt-table-detail-r13-21 |
| `colour-ramp-progression` | 1 | no |  | hunt-timeline-r18-22 |
| `pp-circle-badge` | 1 | no |  | hunt-trend-over-time-r12-08 |
| `era-average-lines` | 1 | no |  | hunt-trend-over-time-r4-11 |
| `diverging-stacked-columns` | 1 | no |  | hunt-trend-over-time-r5-05 |
| `dark-theme` | 1 | no |  | hunt-trend-vs-benchmark-r1-02 |
| `nested-boxes` | 1 | no |  | liked-build-up-to-total |
| `side-title-panel` | 1 | no |  | liked-framework-grid |
| `row-notes-column` | 1 | no |  | liked-horizontal-bridge-notes |
| `numbered-corner-tab` | 1 | no |  | liked-waterfall-brackets |

## Template targets (3+ kept slides, not fully drawn), by count

- **footnotes-sample-size** (device, 72 slides, partial): no footnote line separate from source
- **section-header-bar** (device, 52 slides, partial): framework/pillars only, no coloured header bands
- **colour-coded-series** (device, 52 slides, partial): house rule: one accent + grey
- **legend** (device, 44 slides, partial): avoided by rule; Vega only
- **icons** (device, 41 slides, no): no icon slots
- **tracker-label** (device, 36 slides, no): banned as an AI tell
- **callout-leader** (device, 30 slides, partial): bar band callouts only
- **highlight-band** (device, 25 slides, partial): bar rows and line forecast only
- **phase-header** (device, 23 slides, no)
- **process-chevrons** (form, 19 slides, partial): no phase header spanning steps; no detail under chevrons
- **flow-plus-detail** (layout, 17 slides, partial): flow has one line per step; no detail blocks under each step
- **images-photos** (device, 17 slides, partial): image= in pillars/panels
- **framework-grid** (form, 16 slides, partial): no spans; boxes overflow
- **grid-of-boxes** (layout, 14 slides, partial): framework boxes do not grow with text; no spanning boxes
- **cross-column-arrows** (device, 13 slides, partial): panels arrow only
- **two-visuals** (layout, 12 slides, partial): panels hold charts, but widths and headers are fixed
- **diagram-centre** (layout, 11 slides, no): no central diagram with callouts around it
- **stacked-column** (form, 10 slides, partial): thin segments lose labels; no series pills
- **scatter** (form, 8 slides, partial): regions only; no tinted zones, parity or trend lines
- **process-boxes-arrows** (form, 8 slides, no): no boxes joined by arrows
- **timeline** (form, 7 slides, partial): even spacing only, max 7
- **illustration** (form, 7 slides, no): image slot only in pillars
- **rings-or-donut-chips** (device, 7 slides, no)
- **numbered-markers** (device, 7 slides, partial): lines only
- **event-markers** (device, 7 slides, partial): lines only
- **change-column** (device, 7 slides, partial): col2 prints plain numbers; dumbbell change only
- **matrix-2x2** (form, 6 slides, partial): no zone shading or quadrant values
- **kpi-tiles** (device, 6 slides, partial)
- **status-stamp** (new, 5 slides, no)
- **paired-bars** (form, 5 slides, partial): dumbbell or col2 stand in; no two bars per row
- **change-arrow-pct** (device, 5 slides, no)
- **bold-keyword-emphasis** (new, 4 slides, no)
- **staircase-maturity** (form, 4 slides, no)
- **kpi-cards** (form, 4 slides, partial): big-number / panel stats only
- **series-pill** (device, 4 slides, partial): waterfall-h chips only
- **horizon-arrow-backdrop** (new, 3 slides, no)
- **visual-plus-table** (layout, 3 slides, no): no chart beside a table
- **three-plus-visuals** (layout, 3 slides, partial): panels cap at 3
- **venn** (form, 3 slides, partial): 3 sets only
- **pyramid-or-layers** (form, 3 slides, no): panels tiers only
- **driver-tree** (form, 3 slides, no)

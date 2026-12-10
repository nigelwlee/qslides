# Chart slide anatomy

Every chart slide, from a vault recipe or from a builder, has the same zones in the same places. The renderer
draws them and `render/lint_slides.py` checks them, so a deck follows this without anyone re-reading it.

## Zones, top to bottom
1. **Action title.** One or two lines: the so-what, in a full sentence, with the number that proves it.
2. **Chart header** (`label: Chart title | units`). A bold chart title naming what is measured, over a muted
   line with units and period ("Thousands of jobs, 2020-2030"). Two charts on one slide each carry their own.
3. **Chart.** Fills the content width (or the space left of the takeaway panel). One focal element.
4. **Highlights.** Brackets, bands, reference lines and callouts sit on the chart, tied to what they explain.
5. **Takeaway panel** (`side:`), right, 2-3 points: a bold lead-in, then one muted line. Or a bottom
   `driver:` strip when the slide has one reason.
6. **Notes, then source**, bottom left, small. Page number bottom right.

## Type hierarchy (four sizes)
| Role | Size | Weight / colour |
|---|---|---|
| Action title | 22px | bold, ink |
| Chart title / panel heads | 16px | bold, ink |
| Units, labels, values, takeaways | 14-16px | regular; units and context muted |
| Notes, source, page | 10px | muted |

## Rules
- **Direct labels, not legends.** Values sit at bar ends or inside segments. Series names sit at line ends or beside the last
  segment. A legend appears only past 4 series (lint L14).
- **No dead space.** The chart and the takeaway fill the content area (lint L5). There's no floating chart in a corner.
- **One grid.** Chart, panel and source share the left edge, and panels share a top line.
- **Neutral base.** Vault redraws use `vault/theme-neutral.json`: greys, near-black ink, a dark-grey focal and
  a muted red for genuine negatives only. A client's `theme.json` swaps in its brand without touching the spec.
- **Honest axes.** Bars start at zero. A waterfall with a large base and small steps breaks its axis with marks,
  and the values stay as printed.
- **Horizontal text.** Long category names go on horizontal bars, never rotated (lint L8).

## Checked by
| Check | What it catches |
|---|---|
| L13 | A chart slide with no chart header (fix) or no units line (polish) |
| L14 | A legend of 4 or fewer entries |
| L4 | Text colliding with anything, including callouts running into the chart |
| L5 | Dead space |
| L2 | More than five type sizes |
| L3 | More than one accent footprint |
| L8 | Rotated text |

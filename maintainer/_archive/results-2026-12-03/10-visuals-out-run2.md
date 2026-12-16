```
CHECK format: FAIL
Style used: board-style default (no template given)
```

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| D1 | format | 4 | blocking | 10 never imply data the source lacks (icon counts) | "icon row of 50 people, 46 of them coloured red" | Delete the icon row. The source gives 46 complaints and no base of 50, so the icons imply a share the data doesn't support. Keep the big 46 and the compare. |
| D2 | format | 5 | blocking | 10 never imply data the source lacks (scores) | "Cost \| Speed \| Risk" with scores 3\|1\|3, 3\|4\|3, 2\|3\|1; source "(no scores recorded)" | Remove all criterion scores. Show the three options as text, with "Recommended" on Option B and the others grey. → send to editor: the title's "lowest risk" has no source, and the spec's own Risk scores put B (3) above C (1). |
| D3 | format | 4 | fix | 5b form fits message: change between two points should show the calculation | "compare: 19 \| in Q2 2026" | Show the change beside 46 as "+27 vs Q2" (46 − 19), with 46 as the only accent. |
| D4 | format | 1 | fix | 2b word budget: live ≤30 words, no bullet lists on main slides | five bullets, about 42 running words | Replace the bullets with two big numbers ($3.1M a year vs $2.4M one-off) and move the five sentences to `notes`. |
| D5 | format | 1 | fix | 5 focal point | no `focal:` set | Set `focal: $3.1M saving/yr`. Accent only that number. |
| D6 | format | 2 | fix | 5b form fits message; 2b word budget; 15 rhythm | `pattern: text-rows` for "First… Second… Third… Finally…" (about 33 words) | Change to `pattern: flow` with four steps (Received 1 day, Queue 11 days, Approval 1 day, Payment 1 day). Use 1–3 word labels, drop the bullets, and set `focal:` to the 11-day queue step. |
| D7 | format | 3 | fix | 5 focal point; chooser: gap to target → bar + `line=` | `focal: North` (only North accented); "95% target" in numbers but no target line | Add a 95% target line (`line=95`). Grey the bars. Accent the three bars below the line (North, East, West) to match "three of four". Leave South grey, since it meets target. |
| D8 | format | 6 | fix | 2b density; repeated content | "top: Approve $2.4M now; live in Q2 2027; payback in 9 months" | Delete the top line. It repeats the title, and the four pillars carry the slide. |
| D9 | format | deck | fix | 13 terminology: define each abbreviation once | "AP system extract" (slides 2, 3); "AP lead" (6); "ERP integration delay" (6) | Define on first use: "accounts payable (AP)" and "enterprise resource planning (ERP)", or write the full terms. |
| D10 | format | deck | fix | 9 footer and board-style source format | "Finance model v3, tab \"Case\", Oct 2026" (all slides, no prefix) | Prefix every source line with "Source: " in the form `Source: <system/report>, <date>`, bottom-left, 8–10 pt. |

Visual checks to do once rendered: font family and sizes (nothing under 12 pt except source and page number), accent colour and contrast, title position and margins identical on every slide, footer placement (source bottom-left, page number bottom-right), at least ~20% whitespace, and chart fonts and gridlines matching across slides 3 and 4 and any rebuilt charts.

Sent to other checkers: slide 3 uses a column chart where the chooser says "chart bar, sorted" → chart checker. Slide 5 title's "lowest risk" claim → editor (see D2).

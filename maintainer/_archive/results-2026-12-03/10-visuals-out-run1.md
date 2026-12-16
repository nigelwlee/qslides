**CHECK format: FAIL**

Style used: board-style default (no user template was given). I applied the formatter to the specs in case.md, not a rendered deck, so the checks below are on layout choice, density, text, and tokens.

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| D1 | format | 4 | blocking | 5 focal point / no icon counts without source values | "icon row of 50 people, 46 of them coloured red" | Delete this line. The source has no 50-person base, and the row implies a 92% share. Keep the 46 and the "19 in Q2" compare. |
| D2 | format | 5 | blocking | Never imply data the source lacks (scores, sized shapes) | "Option A … \| 3 \| 1 \| 3 \| Slow" (source: "no scores recorded") | Remove the numeric scores. Show the workshop's own wording ("Slow", "High risk") or add scores only if a source records them. |
| D3 | format | 1 | fix | 2b word budget, no bullets on main slides | Five bullets, about 41 words of running text | Cut to 3 labelled items, ≤30 words. Move "The finance team supports the business case" and "Implementation would take two quarters" to notes. |
| D4 | format | 1 | fix | 5b form fits message | "pattern: text-rows" (no reason given) | Use `pillars`: "Saving $3.1M/yr \| Cost $2.4M one-off \| Payback 9 months". |
| D5 | format | 1 | fix | 5 focal point | No `focal:` set | Set `focal: $3.1M`, accent on that number only. |
| D6 | format | 2 | fix | 5b form fits message | "pattern: text-rows" with "First… Second… Third… Finally" | Use `flow` with four steps (Received, Matching queue, Approval, Payment), each with its days. |
| D7 | format | 2 | fix | 2b word budget / 5 focal point | Four bullets, about 38 words; no `focal:` | Drop the bullets (the flow carries the text). Set `focal: 11 days`, the matching queue step, with the accent on that step only. |
| D8 | format | 3 | fix | 5 focal point | "highlight=North" | Accent the three regions below target (81, 90, 93) and grey South (96). Add a 95% target line (`line=95`). A single highlighted region does not prove "three of four miss." |
| D9 | format | 4 | fix | 2b ≤1 visual | Three visuals: big number, compare, icon row | Keep one visual, the big number. The compare can be small grey text. |
| D10 | format | all | polish | 12 formats: source line | "source: Finance model v3, tab "Case", Oct 2026" | Use "Source: Finance model v3, Oct 2026" on every slide, with the tab name in notes. If the rendered line already reads "Source:", ignore this. |
| D11 | format | 2, 5 | fix | 12 formats: terminology | "AP" (slide 2), "ERP" (slide 5) undefined | Spell out once: "accounts payable (AP)" on slide 2, "enterprise resource planning (ERP)" on slide 5. |

**Passed:** currency and date formats are consistent (`$3.1M`, `$2.4M`, `Q3 2026`, `Q2 2027`). Titles are sentence case with no full stops. Bullet punctuation is consistent. Pattern variety across the six slides is fine. Source lines are present on all six slides.

**Sent to other checkers (not scored here):**
- Chart checker, slide 3: the spec uses a column chart for a ranking. The chooser specifies a sorted bar.
- Content checker, slide 5: the title says Option B has the "lowest risk," but the spec's own risk scores give Option A and B the same score (3), and C is lowest (1). This needs resolving before the scores are removed (D2).
- Editor, slide 6: the top line repeats the title almost word for word.

**Visual checks to do once rendered:** title position and size (20–24 pt, bold) on every slide; body and chart labels ≥12 pt; margins ≥0.4 in and identical; source bottom-left and page number bottom-right; one font family; chart fonts, gridlines and labels on slide 3; ≥20% whitespace on each slide; accent used only on the so-what.

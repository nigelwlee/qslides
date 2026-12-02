CHECK format: PASS
Style used: board-style default (no user template supplied)

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| F1 | format | 1 | fix | 2 density (≤60 body words) | 5 bullets, about 80 words, e.g. "DOD and the services did not effectively oversee investigators' qualifications, training and independence (slide 3)." | Cut body to ≤60 words: delete bullets 3–5 (they repeat slides 2–4). |
| F2 | format | 1 | fix | 5 focal point | Only boxed element is a sentence with a placeholder; no number leads the slide | Make "22 of 54" the callout number (28–40 pt bold, accent); move the boxed sentence to notes. |
| F3 | format | 2 | fix | 5 focal point | Boxed callout "22 of 54 (40.7%…) closed cases took over 30 months" competes with the bars and does not prove the title | Remove the boxed callout on slide 2 (the 22 of 54 point stays on A2); accent on the Army and Air Force bars only. |
| F4 | format | 2 | fix | 8 chart styling | Chart spec gives no fonts, colours, gridlines or label sizes | Add to chart spec: bars #9CA3AF, Army and Air Force bars #1D4ED8; gridlines off (or #D1D5DB); value and axis labels 12 pt regular; reference line #1F2937 dashed. |
| F5 | format | 2 | fix | 12 formats (same quantity, same format) | Body: "15 months 25 days"; chart reference line: "15.8 months" | Label the reference line "Standard: 15 months 25 days" and do not print "15.8" on the chart (keep 15.8 in chart_data). |
| F6 | format | 1–5, A1–A8 | fix | 9 footer; source line format `Source: <system/report>, <date>` | Every source line starts "GAO-08-941R (July 2008)…" with no "Source:" label; slides 2 and A2 carry two extra sentences | Prefix every source line with "Source: ". Move "Service averages and case count printed in the source; no values read from the chart. 15.8 is derived" to notes, so the source line is one line. |
| F7 | format | 5 | fix | 2 density (≤60 body words) | Five numbered steps, about 105 words, each with a [DATA NEEDED] tag | Cut to ≤60 words: merge steps 1 and 2; keep step 3 and step 4 (team proposal) in one line each; move step 5 (risk) to notes. |
| F8 | format | A2 | fix | 2 density (≤60 body words) | Five bullets, about 85 words, plus chart | Cut to ≤60 words: move bullet 1 (standard is already on the chart) and bullet 5 (reasons for delay) to notes. |
| F9 | format | A2 | fix | 5 focal point | Boxed callout repeats bullet 3 and sits beside the accent bars | Grey the callout box (no accent); accent stays on the bars only. |
| F10 | format | A5 | fix | 2 density (≤60 body words) | Three bullets, about 65 words | Trim to ≤60 words; move "Team reading: …" bullet to notes. |
| F11 | format | A8 | fix | 2 density (≤60 body words) | Five bullets, about 80 words | Cut to ≤60 words: move bullets 4 and 5 to notes; keep the placeholders in notes. |
| F12 | format | 2 | fix | 14 terminology (define abbreviations once) | "formal and OSD phases" with no definition | Write "Office of the Secretary of Defense (OSD)" at first use (slide 2, bullet 4). |
| F13 | format | A1 | fix | 14 terminology (define abbreviations once) | "OMB" undefined | Write "Office of Management and Budget (OMB)" at first use. |
| F14 | format | A3, A6 | polish | 14 terminology | "GAO" and "DOD IG" undefined on first use | Define on first use, or drop the parenthetical. |

Visual checks to do once rendered:
- One sans-serif family (Arial default) on every slide; sizes limited to 20–24 pt titles, 12–16 pt body and chart labels, 28–40 pt callout numbers, 8–10 pt source and page number; at most bold and regular.
- Titles: at most 2 lines at 20–24 pt on every slide, same position and size (A5 is the longest title and must still fit in 2 lines).
- Page number bottom-right on every slide, including A1–A8; source line bottom-left.
- Margins at least 0.4 in on all sides and identical on every slide; nothing touching the edges.
- At least ~20% empty space on text slides; the title, the main visual and the supporting text are in that order of size.
- Accent (#1D4ED8) used only on the so-what; red (#B91C1C) absent unless a negative is shown.
- Chart: bar labels and axis labels legible at 12 pt; no gridline clutter; no shadows, gradients or 3D.
- Callout boxes: one per slide maximum, same shape and position on every slide that has one.

→ send to fact-checker (not a format issue, listed here so it is not lost): slide 2 callout, A2 bullet 3 and callout, and A7 bullet 2 show "22 of 54 (40.7%)" next to GAO's "over 41 percent" and say the figures do not reconcile. Resolve before this callout goes on a slide.
→ send to editor: slide 2 callout and A2 callout both state "the figures do not reconcile" on the slide face; that caveat belongs in notes unless the count is fixed.

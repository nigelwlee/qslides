# Gate B round 2: quant check of slides-v3.md

Re-check scope: slides 2, 3, 5, A2, A5, A6, A7, A8, plus cross-slide consistency. Verified against input.md and slide-1.png to slide-5.png (images match the transcribed source text).

CHECK quant: PASS

No blocking rows. Two non-blocking rows (fix) below.

## Ledger (numbers on re-check slides and their cross-slide echoes)

| # | Slide | Where | Value | Unit | Metric | Period | Scope | Source | Stated/Derived |
|---|-------|-------|-------|------|--------|--------|-------|--------|----------------|
| 1 | 2 | title | 15-month-25-day | time | FMR standard | n/a | all services | p.17 | stated |
| 2 | 2 | chart/numbers | 33 | months | Army average | FY2006–07 | Army | p.17 | stated |
| 3 | 2 | chart/numbers | 31 | months | Air Force average | FY2006–07 | Air Force | p.17 | stated |
| 4 | 2 | chart/numbers | 15.8 | months | standard reference line | n/a | n/a | p.17 | derived |
| 5 | 2 | callout/numbers | 22 | cases | closed cases over 30 months | FY2006–07 | 54 closed | p.17 | stated |
| 6 | 2 | callout/numbers | 54 | cases | closed cases | FY2006–07 | military services | p.10 | stated |
| 7 | 2 | callout/numbers | 40.7% | % | share over 30 months | FY2006–07 | 54 closed | p.17 | derived |
| 8 | 2 | callout | "over 41 percent" | % | share over 30 months (GAO wording) | FY2006–07 | 54 closed | p.17 | stated (conflicts with 7) |
| 9 | 2 | numbers/body | 17 | months | Navy average, not charted | FY2006–07 | Navy, formal+OSD only | p.17 | stated |
| 10 | 3 | numbers | FY2006–07 | period | n/a | FY2006–07 | n/a | p.6 | stated |
| 11 | 4 | body/numbers | 2 | services | Navy and Air Force, training documentation | FY2006–07 | 2 services | p.6 | stated |
| 12 | 5 | numbers | FY2024 | date | start of current data | FY2024 onward | n/a | team proposal (no date given) | stated (source lacks date) |
| 13 | 5 | numbers | 30 | months | case threshold | FY2006–07 | cases | p.17 | stated |
| 14 | A2 | numbers | 15 months 25 days | time | FMR standard | n/a | n/a | p.17 | stated |
| 15 | A2 | numbers | 15.8 | months | chart reference line | n/a | n/a | p.17 | derived |
| 16 | A2 | numbers | 22 of 54 | cases | over 30 months | FY2006–07 | 54 closed | p.17 | stated |
| 17 | A2 | numbers | 40.7% | % | 22÷54 | FY2006–07 | 54 closed | p.17 | derived |
| 18 | A2 | numbers | 33, 31, 17 | months | Army, Air Force, Navy averages | FY2006–07 | per service | p.17 | stated |
| 19 | A5 | title/numbers | 34 | cases | confirmed violation cases | FY2006–07 | 54 closed | p.6 | stated |
| 20 | A6 | numbers | January 17, 2007 | date | DOD IG testimony | n/a | n/a | p.5 | stated |
| 21 | A6 | numbers | October 1, 2007 | date | S. Rep. 110-77 | n/a | n/a | p.5 (fn 1) | stated |
| 22 | A6 | numbers | Pub. L. 110-181 | law no. | FY2008 NDAA | n/a | n/a | p.5 (fn 2) | stated |
| 23 | A7 | numbers | 40.7% | % | 22÷54 | FY2006–07 | 54 closed | p.17 | derived |
| 24 | A7 | numbers | over 41 percent | % | GAO wording | FY2006–07 | 54 closed | p.17 | stated (conflicts with 23) |
| 25 | A8 | numbers | none | n/a | n/a | n/a | n/a | n/a | n/a |

Cross-slide echoes checked: 54, 34, 20 (slides 1, 3, A1, A5); 22 of 54 (slides 1, 2, A2, A7); 33, 31, 17 (slides 2, A2); 15 months 25 days and 15.8 (slides 2, A2); FY2006–07 (all period fields).

## Calculations

- Standard: 15 months 25 days = 15 + 25 ÷ 30 = 15.833 months = 15.8 months ✅ (30 days a month, as stated on slides 2 and A2).
- Share over 30 months: 22 ÷ 54 = 0.4074 = 40.7% ✅ (slides 2, A2, A7 all show 40.7%).
- Source conflict: "over 41 percent" of 54 = more than 22.14 cases, so 22 cases cannot be "over 41 percent" (22 ÷ 54 = 40.7%, and 23 ÷ 54 = 42.6%). The source's two figures do not reconcile; the deck is right to flag it.
- Case split: 34 + 20 = 54 ✅ (slide 3 and A1 source p.10; A5 uses 34).
- Army 33 and Air Force 31 both exceed 15.8: 33 − 15.8 = 17.2 months above; 31 − 15.8 = 15.2 months above. Words "ran past the standard" match ✅.
- Navy 17 is not charted and is labelled "formal and OSD phases only" on slides 2 and A2; consistent ✅.
- Date checks: S. Rep. 110-77 (October 1, 2007), testimony (January 17, 2007), Pub. L. 110-181 (FY2008 NDAA) match the images of p.5 ✅.
- Title and body numbers: slide 2 title (15-month-25-day, Army and Air Force) supported by chart_data; A5 title (34) supported by body and numbers; A6 title (S. Rep. 110-77) supported by body ✅.
- Words vs numbers: no "most", "majority", "doubled" or "significant" claims on re-check slides ✅.
- Images p.5, p.6, p.10, p.17, p.20 (slide-1.png to slide-5.png) match the transcribed source numbers and wording ✅.

## Issues

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| Q1 | quant | 5 | fix | source field missing date | numbers: "FY2024 \| start of current data, team proposal, not from GAO-08-941R" | Add the date of the team proposal to the source field (for example "team proposal, [date]"), or confirm the FY2024 start date with the user. |
| Q2 | quant | 2, A2, A7 | fix (user decision) | conflicting values | "22 of 54 (40.7%; GAO wrote 'over 41 percent')" vs source p.17 "22 (or over 41 percent)" | 40.7% is the arithmetically correct figure from 22 ÷ 54. The deck already shows both and flags the conflict on A2 and A7. Ask the user which figure to quote on slide 2, and whether the board should see "over 41 percent" at all. Do not change the figure without that answer. |

## Not blocking, outside Gate B scope
- Slide 2 body says Navy's average is "off the chart"; it is excluded from the chart, not plotted off-scale. This is wording, so it is left to the storyline checker.
- Slide 3 title "nobody effectively checked" generalises the source's "neither the Comptroller nor the services had effectively overseen". This is a claim-wording issue, not a number issue.

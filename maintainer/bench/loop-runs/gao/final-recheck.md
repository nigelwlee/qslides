# Final re-check after Gate C edits: slides 1, 2, 3, A5 (slides-final.md)

Scope: slides 1, 2, 3 and A5 only. Checked against input.md and its page images (slide-1.png = p.5, slide-2.png = p.6, slide-3.png = p.10, slide-4.png = p.17, slide-5.png = p.20). Binding ruling applied: 40.7% (22 of 54) with GAO's "over 41 percent" quoted is an accepted correction, not a finding.

CHECK title: PASS

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| T1 | title | A5 | fix | 1 formula, 3 insight | "Board Q&A: why now, what if we do nothing, cost, risks and alternatives" | "Current ADA status is unknown, so the board's first question has no answer yet" (14 words; uses the slide's "Current status is unknown" and the notes' "board's first question") |
| T2 | title | 2 | polish | 8 consistent voice | "Army (33 months) and Air Force (31) averaged above the 15-month-25-day standard" | "FY2006–07: Army (33 months) and Air Force (31 months) averaged above the 15-month-25-day standard" (14 words) |

Title checks run on slides 1, 2, 3, A5. Slide 1 (15 words, ≤15) and slide 3 (14 words) pass all eight checks; slide 1's semicolon joins a finding with its ask, which is related, so not a rule 4 breach. Slide 2 passes the evidence ceiling: 33 and 31 are on the chart, and both exceed the 15.8 reference line.

---

CHECK quant: PASS

Ledger (slides 1, 2, 3, A5):

| # | Slide | Where | Value | Unit | Metric | Period | Scope | Source | Stated/Derived |
|---|-------|-------|-------|------|--------|--------|-------|--------|----------------|
| 1 | 1 | title, body, numbers | FY2006–07 | period | review period | FY06–07 | DOD ADA cases | GAO p.6 | stated |
| 2 | 2 | chart, body | 33 | months | Army average | FY06–07 | Army | GAO p.17 | stated |
| 3 | 2 | chart, body | 31 | months | Air Force average | FY06–07 | Air Force | GAO p.17 | stated |
| 4 | 2 | chart ref, numbers | 15.8 | months | standard reference | n/a | FMR standard | GAO p.17 (15 mo 25 d) | derived |
| 5 | 2 | callout, numbers | 22 of 54 | cases | closed cases over 30 months | FY06–07 | 54 closed cases | GAO p.17 | stated |
| 6 | 2 | callout, numbers | 40.7% | % | closed cases over 30 months | FY06–07 | 54 closed cases | GAO p.17 | derived |
| 7 | 2 | callout, numbers | over 41 percent | % | closed cases over 30 months | FY06–07 | GAO wording | GAO p.17 | stated (accepted correction) |
| 8 | 2 | numbers | 17 | months | Navy average, not charted | FY06–07 | formal and OSD only | GAO p.17 | stated |
| 9 | A5 | none | none | n/a | n/a | n/a | n/a | n/a | n/a |

Calculations:
- 22 ÷ 54 = 0.4074 = 40.7% ✅ (matches the deck's 40.7%)
- 15 months + 25 days ÷ 30 = 15 + 0.833 = 15.83 → 15.8 months ✅ (matches chart_data ref=15.8 and the derived note)
- 33 > 15.8 ✅; 31 > 15.8 ✅ (title "averaged above the standard" holds)
- "over 41 percent" vs 40.7%: does not reconcile, accepted under the binding ruling; the deck quotes both and A4 flags it. Consistent across slides 2 and A4.
- Slide 1 and slide 3 contain no arithmetic. Period FY2006–07 is consistent across slides 1, 2, 3 and A5.
- Cross-slide: 33, 31, 22/54 and 15.8 match between title, chart_data, callout and numbers on slide 2.

No blocking or fix findings.

---

CHECK fact: PASS

Claims: 23 · SOURCED 20 · DERIVED 3 · WEB 0 · MISMATCH 0 · ESTIMATED 0 · UNVERIFIED 0

Scope note: the deck's team proposals (slide 1 callout, A5 "team inference" and "alternative") are labelled or are recommendations, so they are excluded from the claim count. The "absence in excerpt" claims (no investigator count, no current status, no GAO final recommendations) were checked against the excerpt and are counted as SOURCED.

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| F1 | fact | 2 | polish | 2 same meaning | chart subtitle "Average months to complete the ADA process" | Source p.17 says "average timeframes ... to complete the ADA investigative process"; use "ADA investigative process" |
| F2 | fact | 1 | polish | 2 same meaning | "Senate Armed Services subcommittee raised concern" | Source p.5 names the Senate Committee on Armed Services, Subcommittee on Readiness and Management Support, and says "the committee expressed concerns"; name the committee (and subcommittee) as in the source |

Verified in particular: 33 and 31 are printed on p.17; 15 months 25 days is printed on p.17 (chart reference 15.8 is derived, with the 30-day-month conversion stated in numbers); 22 of 54 and "longer than 30 months" are printed on p.17; "did not effectively oversee" and "qualified, trained, and independent" are on p.6; the FMR qualification and independence criteria are on p.10; the Comptroller transparency steps are on p.6; the Navy 17-month figure is formal and OSD phases only, printed on p.17. No value was read from a chart image.

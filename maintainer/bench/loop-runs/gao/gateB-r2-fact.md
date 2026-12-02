CHECK fact: FAIL
Claims: 53 · SOURCED 46 · DERIVED 6 · WEB 0 · MISMATCH 1 · ESTIMATED 0 · UNVERIFIED 0

Scope: slides 2, 3, 4, 5, A2, A5, A6, A7, A8 (the "Re-check" line in slides-v3.md; slide 4 was checked as the source of slide 3's and 5's references). Source: input.md text, cross-checked against slide-1.png (p.5), slide-2.png (p.6), slide-4.png (p.17) and slide-5.png (p.20). All printed values (33, 31, 17, 22 of 54, "over 41 percent", 15 months 25 days, 30 months, 34 cases, Jan 17 2007, S. Rep. 110-77, Pub. L. 110-181) match the images.

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| F1 | fact | 5 | blocking | 2 same meaning (MISMATCH) | Slide 5 source line: "Source p.6 reports oversight failures only." Source p.6 (input.md, Slide 2) lists control risks, training gaps (Navy and Air Force), oversight failures, transparency steps and discipline. | Replace with an accurate description, e.g. "Source p.6 reports control risks, training, oversight and transparency findings." |
| F2 | fact | A5 | fix | 2 same meaning | Title and body: "discipline was consistent with the Act and FMR". Source p.20 (slide-5.png): "the nature of the disciplinary actions taken were consistent with the Act and the DOD FMR". | Say "the nature of the actions taken was consistent with the Act and FMR"; the source does not say the discipline itself was consistent. |
| F3 | fact | 3 | polish | 2 same meaning | Title: "nobody effectively checked that ADA investigators were qualified and independent". Source p.6: "Neither the DOD Comptroller nor the military services had effectively overseen and monitored compliance". | Optional: "neither DOD nor the services effectively oversaw whether investigators were qualified and independent". The direction is right; "nobody" is a stronger reading than the source. |

Traced and PASS (no action): 
- Slide 2: Army 33 and Air Force 31 printed (p.17); standard "approximately 15 months and 25 days" (p.17); 15.8 reference line is DERIVED (25/30 months = 0.83; 15 + 0.83 = 15.8, labelled derived on the slide); 22 of 54 over 30 months (p.17); 40.7% DERIVED (22/54 = 40.74%); "over 41 percent" quoted as GAO wording (accepted correction per orchestrator ruling); Navy 17 months "formal and OSD phases only" (p.17); "no specific reasons" (p.17); FY2006–07 scope (p.10).
- Slide 3: FMR qualification, training and independence rules (pp.6, 10); Comptroller and services did not effectively oversee compliance (p.6); no investigator count in the source (absence confirmed; marked DATA NEEDED).
- Slide 4: knowledgeable staff critical and training efforts underway (p.6); Navy and Air Force could not document training processes (p.6); no training completion data (absence confirmed).
- Slide 5: 30-month threshold (p.17); remediation not assigned in p.6 (absence confirmed); GAO final recommendations not in the excerpt (absence confirmed). The "FY2024 onward" start date is labelled as a team proposal, not a source fact.
- A2: as slide 2; the Navy 17 is excluded from the comparison with the source's own note ("formal and OSD phases only"); the standard covers preliminary review, formal investigation and OSD review (p.17).
- A5: 34 confirmed cases, consistent discipline (p.6 and p.20); Act and FMR list discipline types and management decides (p.20); "consistency, not adequacy" is a team reading and is labelled as one.
- A6: testimony on January 17, 2007 (p.5); Senate Armed Services subcommittee (p.5; the deck omits "Readiness and Management Support", which is not an error); S. Rep. No. 110-77 dated October 1, 2007 (p.5, fn 1); directed the GAO review (p.5); accompanied the FY2008 NDAA (p.5); Pub. L. No. 110-181 (p.5, fn 2).
- A7: preliminary observations, July 2008 (source header); p.17 "over 41 percent" quoted; 40.7% DERIVED; Navy timeframe not comparable (p.17); no case-level data in the excerpt.
- A8: Senate concerns on volume, pace and transparency (p.5); current status unknown (absence confirmed); "if nothing changes" is labelled team inference and rests on p.6's statement that DOD lacks reasonable assurance; cost, review date and GAO final recommendations are DATA NEEDED.

Causal claims: none in the re-checked titles or bodies. No "drove" or "led to" wording. 
Web checks: none needed; no outside facts appear in the re-checked slides. 
Outside-fact count: WEB 0.

Gate result: FAIL on F1 (one blocking MISMATCH). F2 and F3 are non-blocking. Fixing F1 is a one-line wording change in the slide 5 source field and does not affect any title or number.

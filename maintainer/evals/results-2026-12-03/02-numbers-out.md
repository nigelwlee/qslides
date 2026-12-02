CHECK quant: FAIL

Ledger:
| # | Slide | Where | Value | Unit | Metric | Period | Scope | Source | Stated/Derived |
|---|-------|-------|-------|------|--------|--------|-------|--------|----------------|
| 1 | 1 | title | 20 | % | FY24 revenue growth | FY24 vs FY23 | total co. | Finance (no date) | stated |
| 2 | 1 | title | 60 | $M | FY24 revenue | FY2024 | total co. | Finance (no date) | stated |
| 3 | 1 | body | 52.0 | $M | FY23 revenue | FY2023 | total co. | Finance (no date) | stated |
| 4 | 1 | body | 45 | % | services share of revenue | FY2024 | total co. | Finance (no date) | stated |
| 5 | 2 | title | 26 | $M | services revenue | FY2024 | services | ERP, Jan 2025 | stated |
| 6 | 2 | title | 18 | $M | services revenue | FY2023 (period not stated on slide) | services | ERP, Jan 2025 | stated |
| 7 | 2 | chart | 33.0 | $M | products revenue | FY2024 | products | ERP, Jan 2025 | stated |
| 8 | 2 | chart | 26.0 | $M | services revenue | FY2024 | services | ERP, Jan 2025 | stated |
| 9 | 2 | chart (sum) | 59.0 | $M | FY24 total revenue | FY2024 | total co. | ERP, Jan 2025 (from chart parts) | derived |
| 10 | 3 | title | 15 | % | services margin | FY2023 (implied) | services | ERP, Jan 2025 | stated |
| 11 | 3 | title | 25 | % | services margin | FY2024 | services | ERP, Jan 2025 | stated |
| 12 | 3 | title | doubled | (word) | services margin change | FY23 to FY24 | services | n/a | stated |
| 13 | 3 | body | 6.5 | $M | services gross profit | FY2024 | services | ERP, Jan 2025 | stated |
| 14 | 4 | title | 8.4 | $M | EBITDA | FY2024 | total co. | (none) | stated |
| 15 | 4 | title | 14 | % | EBITDA margin | FY2024 | total co. | (none) | stated |
| 16 | 4 | body | 59.0 | $M | FY24 revenue | FY2024 | total co. | (none) | stated |
| 17 | 5 | chart | 26.0 | $M | services revenue (labelled forecast) | FY2024 | services | Sales plan v3, Jan 2025 | stated |
| 18 | 5 | chart | 29.5 | $M | services revenue (forecast) | FY2025 | services | Sales plan v3, Jan 2025 | stated |
| 19 | 5 | chart | 32.0 | $M | services revenue (forecast) | FY2026 | services | Sales plan v3, Jan 2025 | stated |
| 20 | 5 | chart | 34.1 | $M | services revenue (forecast) | FY2027 | services | Sales plan v3, Jan 2025 | stated |

Note: "FY2024", "FY2025" and similar year labels in titles are periods, not numbers, and are not ledgered as values.

Calculations:
- S1 growth, stated 20% vs $60M: (60.0 − 52.0) ÷ 52.0 = 0.154 = 15.4% ✗ (stated 20%)
- S1 growth if FY24 = $59.0M (slide 4 and slide 2 sum): (59.0 − 52.0) ÷ 52.0 = 0.135 = 13.5% ✗ (stated 20%)
- S1 services share, stated 45%: 26.0 ÷ (33.0 + 26.0) = 26.0 ÷ 59.0 = 0.441 = 44% ✗ (stated 45%)
- S2 chart sum: 33.0 + 26.0 = 59.0 ✓ internally, but ✗ vs S1 title $60M
- S2 services change, $18M to $26M (no % stated): (26.0 − 18.0) ÷ 18.0 = 0.444 = 44% (info only; no claim to check)
- S3 services margin FY24: 6.5 ÷ 26.0 = 0.25 = 25% ✅ (ties to S2 services revenue)
- S3 "doubled" from 15% to 25%: 25 ÷ 15 = 1.67× ✗ (doubled = 2×, would need 30%); change = 25 − 15 = +10 pp ✗ (word vs number)
- S4 EBITDA margin: 8.4 ÷ 59.0 = 0.142 = 14% ✅ (internally consistent; with $60M: 8.4 ÷ 60.0 = 14.0% ✅)
- S4 revenue $59.0M vs S1 title $60M: ✗ cross-slide mismatch
- S5 forecast growth: 29.5 ÷ 26.0 − 1 = 13.5%; 32.0 ÷ 29.5 − 1 = 8.5%; 34.1 ÷ 32.0 − 1 = 6.6%. All positive, series rises every year to FY2027 ✗ (title says demand "peaks in FY2025")
- S5 FY2024 value 26.0 matches S2 services 26.0 ✅ (but labelled "forecast" while S2 calls it actual ERP)
- Precision: S1 "$60M" (no decimal) next to "$52.0M" (one decimal) and S4 "$59.0M": inconsistent precision ✗ (fix)
- Source fields: S1 "Finance" has no date ✗ (fix). S4 "(none)" ✗ (blocking). S2, S3, S5 have system or report plus date ✅.
- UNVERIFIABLE: none. The FY2023 services $18M and FY2023 services margin 15% are stated with source ERP, Jan 2025 at slide level, so they are sourced but not cross-checked against any other FY2023 figure in the deck.

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| Q1 | quant | 1 | blocking | arithmetic | "grew 20% to $60M" (slide 1); (60.0 − 52.0) ÷ 52.0 = 15.4% | Correct the growth figure to match the FY24 revenue used (15% at $60M, 13.5% at $59.0M). Confirm which FY24 revenue is right first (see Q2). |
| Q2 | quant | 1 vs 2 vs 4 | blocking | cross-slide | "$60M" (slide 1) vs "$59.0M" (slide 4); slide 2 chart sums to 59.0 | Likely use $59.0M (ERP, Jan 2025) on slides 1 and 4. Ask the user to confirm the FY24 total, since $60M may be a rounded figure from another source. |
| Q3 | quant | 1 vs 2 | blocking | arithmetic / cross-slide | "Services now 45% of revenue" (slide 1) vs 26.0 ÷ 59.0 = 44% (slide 2) | Change to 44% (43% if $60M is confirmed). |
| Q4 | quant | 3 | blocking | words vs numbers | "Services margin doubled from 15% to 25%" vs 25 ÷ 15 = 1.67× (+10 pp) | Reword: "Services margin rose 10 pts, from 15% to 25%". |
| Q5 | quant | 4 | blocking | missing source | "EBITDA was $8.4M, a 14% margin"; source: (none) | Add a source field (system or report plus date) for EBITDA and for revenue $59.0M. |
| Q6 | quant | 5 | blocking | words vs numbers / contradiction | "Services demand peaks in FY2025" vs forecast 26.0, 29.5, 32.0, 34.1 (rising every year) | Reword the title to match the data (e.g. "Services forecast rises to $34.1M by FY2027"). The capacity recommendation is outside the quant check and needs its own support. |
| Q7 | quant | 1 | fix | missing date in source | source: "Finance" | Add a date to the source field (e.g. "Finance, [date]"). |
| Q8 | quant | 5 | fix | consistency of label | "FY2024 26.0" labelled forecast (slide 5) vs "FY2024 services $26.0M" actual, ERP (slide 2) | Label the FY2024 point as actual on slide 5, or drop it from the forecast series. |
| Q9 | quant | 1 | polish | precision | "$60M" next to "$52.0M" | Use one decimal place for all FY revenue figures once Q2 is resolved. |
| Q10 | quant | 2 | polish | period not stated | "up from $18M" (no period in title; chart covers FY2024 only) | Add "FY2023" to the title. |

Approved estimates: none. Open questions for the user: (1) which FY2024 total revenue is correct, $59.0M or $60M (Q2); (2) whether the 15% FY2023 services margin is sourced beyond the ERP slide-level source (Q4).

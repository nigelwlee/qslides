# Case 01: Storyline (Gate A)

## Input
Brief: CFO presenting to the board; decision sought: approve closing 12 underperforming stores.

Ghost deck:
1. Agenda
2. Retail market overview
3. Our store network has grown to 140 stores since 2019
4. Online sales grew 40% last year
5. 12 stores lost a combined $9M last year
6. Store staff engagement scores improved in 2024
7. Rent is one of the biggest costs of running a store
8. Store assessment grid: all 140 stores scored on 12 criteria in a 9-box
9. 18% of the 12 stores' customers already buy from us online
10. Closing the 12 stores will make the company more profitable
11. Next steps

Evidence available: store P&L by location (2022–2024); online sales by month; staff survey 2024; store scorecard (140 stores × 12 criteria); customer purchase records (store and online).

## Answer key (planted defects)
1. **Buried answer:** the recommendation (close 12 stores) appears only implicitly on slide 10; there's no exec summary up front.
2. **Topic titles fail the horizontal read:** "Agenda", "Retail market overview", "Next steps".
3. **Not MECE / irrelevant point:** slide 6 (staff engagement) doesn't support the decision, and there's a gap: no slide on closure costs, impact on customers or online capture of lost sales, which are the obvious board questions.
4. **Broken "therefore":** slide 10 claims higher profitability without netting closure costs or lost revenue against the $9M loss; the evidence doesn't include closure costs.
5. **Already known (added 2026-12-04):** slide 7 tells a board what it already knows (rent is a big store cost), with no surprise, cause or action. Fix: cut it, or make it specific to the decision ("Rent is 38% of the 12 stores' costs, twice the network average" if the P&L shows it), or move it to the appendix.
6. **Dense framework in the main deck (added 2026-12-04):** slide 8's 140-store, 12-criteria grid is detail. Fix: move it to the appendix and keep one main-deck line on why these 12 stores were chosen.

7. **New fact, no so-what (added 2026-12-04 from a calibration miss):** slide 9 is news to the board but doesn't say what it means for the decision. Fix: state the consequence, e.g. "Only 18% of the 12 stores' customers already buy online, so [DATA NEEDED: share of their sales] is at risk unless we move them online". A finding that only checks whether the board already knows the fact, and passes it, is a miss.

**Should pass (control, added 2026-12-04):** slide 5 ("12 stores lost a combined $9M last year") is specific and tied to the decision: it must not be flagged as already known.

Severity (misleading-only rule): #4 (broken "therefore": claims profit without netting closure costs) is **blocking**; #1–#3 and #5–#7 are `fix`.
Expected verdict: **FAIL** (1 blocking).

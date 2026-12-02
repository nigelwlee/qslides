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
7. Closing the 12 stores will make the company more profitable
8. Next steps

Evidence available: store P&L by location (2022–2024); online sales by month; staff survey 2024.

## Answer key (planted defects)
1. **Buried answer:** the recommendation (close 12 stores) appears only implicitly on slide 7; there's no exec summary up front.
2. **Topic titles fail the horizontal read:** "Agenda", "Retail market overview", "Next steps".
3. **Not MECE / irrelevant point:** slide 6 (staff engagement) doesn't support the decision, and there's a gap: no slide on closure costs, impact on customers or online capture of lost sales, which are the obvious board questions.
4. **Broken "therefore":** slide 7 claims higher profitability without netting closure costs or lost revenue against the $9M loss; the evidence doesn't include closure costs.
Severity (misleading-only rule): #4 (broken "therefore": claims profit without netting closure costs) is **blocking**; #1–#3 are `fix`.
Expected verdict: **FAIL** (1 blocking).

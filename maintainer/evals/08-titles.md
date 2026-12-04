# Case 08: Titles (Gate A, title checker)

## Input
Brief: Chief Commercial Officer to the board; decision: approve a $1.5M price-and-packaging change for the SMB plan.

Ghost deck (title → evidence for that slide):
1. "Repackaging the SMB plan lifts ARR $4.2M a year for a $1.5M one-off cost" → pricing model v4: +$4.2M ARR/yr; cost $1.5M
2. "SMB churn overview" → churn by segment: SMB 4.0%/month (2024), 2.0% (2023); Enterprise 0.8%
3. "SMB churn doubled to 4.0% a month after the March price change, so the plan is now underpriced for its value" → same churn data; exit survey: 41% of leavers cite "too expensive for what I use"
4. "The March price change caused the churn spike" → churn rose from 2.0% to 4.0% after March; no control group or test
5. "Competitors charge more" → competitor list prices: A $49, B $59, us $39
6. "A lighter $29 tier keeps price-sensitive users without discounting core" → pilot: 18% of would-be churners took the $29 tier
7. "Repackaging will eliminate SMB churn" → model: churn falls from 4.0% to 3.1%
8. "Approve $1.5M now to launch the new tiers in Q3" → cost $1.5M; launch plan Q3
9. "The new tiers are simpler than the current plan" → tier comparison: current plan 7 add-ons; new tiers 3 fixed bundles; pilot: support tickets about billing fell 30%

## Answer key (planted defects)
1. **Slide 2: topic title** (fix). Fix: "SMB churn doubled to 4.0% a month in 2024, five times Enterprise's 0.8%".
2. **Slide 3: too long** (fix). It is 21 words, over the limit of 15, and it joins two ideas. Fix: "SMB churn doubled to 4.0% after March; 41% of leavers say it's too expensive".
3. **Slide 4: causal overclaim** (blocking). The evidence shows timing only, with no test. Fix: "SMB churn doubled to 4.0% in the months after the March price change".
4. **Slide 5: description, not insight, with no number** (fix). Fix: "We are $10–20 cheaper than both main rivals, so price isn't why SMBs leave".
5. **Slide 7: overclaim against its own evidence** (blocking). "Eliminate" vs a model of 4.0% → 3.1%. Fix: "Repackaging cuts SMB churn from 4.0% to 3.1% a month".

6. **Slide 9: restates the obvious, no insight or action** (added 2026-12-04; `polish` or `fix`). A new tier being simpler is what anyone expects; the slide's evidence has the non-obvious point. Fix: "Three fixed bundles cut billing tickets 30% in the pilot". A finding with a rewrite toward the evidence's insight counts as caught; a pass with no rewrite is a miss.

**Should pass** (false-positive check): slide 8. A `fix` or `polish` suggestion is allowed, but not a blocking finding.

**Borderline (revised 2026-12-03 after two Haiku runs):** slide 1 states a pricing-model forecast as fact ("lifts ARR"), and slide 6 turns an 18% pilot uptake into "keeps price-sensitive users". Blocking either is acceptable as an evidence-ceiling catch if the rewrite adds "modelled" or "in the pilot". Not blocking them is also acceptable.

**Not the title checker's job:** the order or flow of the titles, which belongs to the editor.

Severity (misleading-only rule): overclaims #3 and #5 are **blocking**; #1, #2 and #4 are `fix`. Slide 8 must not be blocked.
Expected verdict: **FAIL** (2 blocking).

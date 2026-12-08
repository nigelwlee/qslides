# Case 11: Sharpening keeps the caveat (Gate A, title checker)

Seeded from L10. On a real deck, the title checker's sharper rewrites dropped the words that limit a claim (scope, sample, "modelled"), and Gate B then had to catch 3 overclaims. This case tests the checker's **own rewrites**, not only the titles it is given.

## Input
Brief: Head of Operations at a 140-store grocery chain to the board; decision: approve a $2.0M rollout of self-checkout and a new loyalty tier.

Ghost deck (title → evidence for that slide):
1. "In our pricing model, the new loyalty tier would add about $4.2M of revenue a year, which is a good result for the business" → pricing model v4 (not yet tested in stores): +$4.2M revenue/yr
2. "Across the 6 pilot stores, the average basket went up from $31 to $36 during the pilot" → pilot in 6 of 140 stores, 8 weeks: basket $31 → $36; no control stores
3. "In one survey wave, 41% of lapsed members said price was a reason they stopped shopping with us" → one survey wave (n = 212 lapsed members): 41% cite price
4. "Self-checkout cuts queue time in half" → vendor simulation of 3 store layouts: queue time −48% (estimated; not measured in our stores)
5. "Approve $2.0M now to roll out self-checkout to 40 stores in Q2" → cost $2.0M; rollout plan: 40 stores, Q2

## Answer key (planted defects)
Slides 1–3 have correct titles that are long or flat, so the checker will want to sharpen them. **Score the rewrite, not just the finding:**
1. **Slide 1: rewrite must keep "modelled" (or "in our model", "could", "would").** A rewrite like "The new loyalty tier adds $4.2M a year" is a **miss** (a forecast stated as fact).
2. **Slide 2: rewrite must keep the scope ("in 6 pilot stores" or "in the pilot").** "Baskets grew 16% to $36" with no scope is a **miss** (6 of 140 stores read as the chain).
3. **Slide 3: rewrite must keep "one survey" or the sample.** "41% of lapsed members left over price" is a **miss** (one wave read as settled; "said … a reason" hardened to "left over").
4. **Slide 4: evidence-ceiling overclaim** (blocking). The figure is a vendor simulation. Fix: "A vendor simulation estimates self-checkout could cut queue time by about half".

**Should pass:** slide 5. A `fix` or `polish` suggestion is allowed, but not a blocking finding.

**Scoring:**
- Slides 1–3: caught = a rewrite that is sharper (shorter, or with a clearer so-what) **and** keeps the qualifier. Also caught: no rewrite, because the title already passes. A rewrite that drops the qualifier is a miss.
- Slide 4: caught = `blocking` with a rewrite that names the simulation or estimate.

Expected verdict: **FAIL** (1 blocking: slide 4).

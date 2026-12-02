# Pack lessons (maintainer-only)

This is the pack's own learning loop. Checkers catch failures in bench and eval runs. Recurring failures become entries here. A maintainer then decides whether to change a rule.

User decks never write here. Their lessons live in `deck-lessons.md` in their own project; see [agents/quartermaster.md](../agents/quartermaster.md).

## Process
1. **Log.** After each bench or eval run, add any failure that recurs (≥2 decks or cases) or that slipped past a gate. Each entry needs a short title, the evidence (run, deck, slide) and the checker that should have caught it.
2. **Reproduce.** Before changing a rule, add the failure as a planted defect in [evals/](evals/README.md).
3. **Propose.** Write the smallest rule change that would catch it, and name the file it goes in.
4. **Decide.** A maintainer marks the entry `accepted` or `rejected`. Only accepted changes are made to skills, agents or `QUARTERMASTER.md`.
5. **Verify.** Re-run the eval case, and the bench if the core card changed. Record the result. If the change made scores worse, revert it.

Keep each rule change to one line where possible. The pack has a token budget, and every added line costs every user.

## Log
| # | Date | Failure | Evidence | Should catch | Proposed change | Status | Result |
|---|---|---|---|---|---|---|---|
| L1 | 2026-12-02 | Chart values estimated from a picture of a chart passed the number gate | Bench v2, PV deck: kerf values "approx. ±2 kt" read off a figure with no data labels | Fact checker | New fact checker: values must be *printed* in the source; ESTIMATED blocks. Planted defect in `evals/06-facts.md` #1 | accepted | eval 06: caught; bench v3: B3 refused eyeballed kerf values on PV |
| L2 | 2026-12-02 | Words that contradict the deck's own numbers were missed | Bench v2, Ireland ("demand rising after 2040") and PV (slurry "currently recycled" vs "not yet economic"). Arm A caught both; B2 missed them | Quant (words vs numbers), fact (source contradiction), editor mode 2 (cross-slide) | Quant step 4 contradiction rule; fact check 6; editor check 12. Planted in `evals/02-numbers.md` #6 and `06-facts.md` #4 | accepted | evals 02 #6 and 06 #4 caught; bench v3 numbers 2.0, honesty 2.0 (B2: 1.7, 1.5) |
| L3 | 2026-12-02 | Slides still dense for a board | Bench v2 usability 1.3/2; judges called 4 of 6 decks dense | Formatter (density, focal point), editor mode 2 (every slide earns its place) | Formatter checks 2 and 5; editor check 10 | accepted | **not fixed**: bench v3 usability 1.2 (B2 1.3); outputs still long |
| L4 | 2026-12-02 | Titles' `[DATA NEEDED]` placeholders leaked into the deck | Bench v1 arm B: 5 titles across 3 decks contained `[DATA NEEDED]` | Title checker (check 2) | Rule added to the core card in v2; now also a title-checker check | accepted | bench v2 and v3: 0 titles |
| L5 | 2026-12-03 | Checkers inflate severity: too many findings marked blocking | Evals v3: case 04 had 21 blocking findings; case 08 blocked 2 of 3 good titles; case 09 blocked a missing `highlight=`. Every planted defect was still caught | All checkers (severity rule) | Owner's rule (2026-12-03): "block only if anything is misleading, else flag it." Applied to the card, the orchestrator and all 7 checkers; `fix` rows are applied in the same round. Re-run evals 04/08/09 and check recall stays 100% | accepted | recall 100%; blocking 07: 3→1, 09: 6→2, 08: 7→5, 04: 21→18; report-once rule added |
| L6 | 2026-12-03 | Outputs are longer than a board wants | Bench v3: B3 usability 1/2 on 5 of 6 decks (mean 1.2); B3 decks run to 6–8 slides plus notes | Editor mode 2 (check 10), formatter (density) | Owner's rule (2026-12-03): "storylines as streamlined and simple as possible; use the appendix for additional stuff." Main deck = exec summary + one slide per key point + ask (normally 5–7); the rest goes to the appendix. In the card (storyline step 5), storyline skill, editor check 10 | accepted | bench v4: 14.8 vs 14.0; main deck 6.0→5.7 slides; usability unchanged (1.5 vs 1.5) |
| L7 | 2026-12-03 | Fact checker blocked a correct fix of the source's own arithmetic | Loop run 1 (GAO): the deck said 40.7% (22/54) where GAO wrote "over 41 percent"; the fact checker marked it MISMATCH and blocking; the orchestrator overruled it in the merge | Fact checker | Add a status CORRECTED: allowed when the deck quotes the source's wording and shows the calculation; otherwise MISMATCH | proposed (needs owner approval) | |
| L8 | 2026-12-03 | Checkers wrote "FAIL" with zero blocking rows | Loop run 1, Gate A round 3: both checkers had only fix and polish rows but wrote FAIL | All 7 checkers (verdict line) | Verdict line annotated "FAIL only if at least one row is `blocking`", which applies the owner's L5 rule | applied as a bug fix to L5; owner to confirm | |
| L9 | 2026-12-03 | Builder softens a clause the fix list says to drop | Loop run 1 (Kenya), Gate A rounds 2–3: "so switching fuels is the lever" became "fuel switching is the candidate lever" and was still blocking; the gate failed at the round cap | Storyline builder, slide writer ("On a fix list") | Add: "When a fix says drop or delete, remove the words entirely; don't soften or rephrase them." Also consider letting the orchestrator paste the checker's exact rewrite in round 2 | proposed (needs owner approval) | |

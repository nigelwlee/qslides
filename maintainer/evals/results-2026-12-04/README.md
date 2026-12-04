# Results 2026-12-04: taste rules (commit 5ec0d00)

Model: Haiku, fresh subagent per case, given the checker's agent file plus the case's Input section only.

## Planted defects
| Case | New defects caught | Old defects caught | Controls | Notes |
|---|---|---|---|---|
| 01-storyline (editor) | 2/2 (already-known slide; dense grid → appendix) | 4/4 | slide 5 not flagged ✅ | Over-severity: the rent claim was also marked `blocking` (6 evidence), although the store P&L would hold rent. Defect 7 was added after this run (see calibration), so it has not been run yet. |
| 08-titles | 1/1 (restated-obvious title → rewrite using the evidence's insight) | 5/5 | slide 8 passes ✅ | Caught under rule 1 (not quantified) rather than rule 5 (hook); the rewrite carries the insight, so it counts. Borderline slides 1 and 6 were blocked (allowed). |
| 09-charts | 2/2 (title number not drawn; savings drawn red) | 6/6 | slide 10 passes ✅ | Unit inconsistency rated `polish` (key: `fix`). It also caught an unmarked forecast on slide 7 (fair), plus a slide 8/9 cost conflict that was a case-design error, since fixed (slide 8 now ends at 5.4). |

## Taste calibration (private set: 12 rated modern slides, blind)
- Editor 8a flagged **2 of 4** slides the owner dropped as "basic" (target: 3), **0 of 4** keeps (target: ≤1), and 1 weak-title maybe.
- **The miss:** the two unflagged "basic" slides state a fact the audience may not know (a budget ranking, a cloud share) but give no cause, comparison or consequence. The rule asks "already known?", but the owner's "basic" means "no so-what", whether or not the fact is new.
- Title checker: rewrote **4 of 4** weak-title maybes and the weak-titled keep. It passed the strong keeps.
- Follow-up: planted defect 7 added to 01-storyline. The rule wording change is waiting on the owner.

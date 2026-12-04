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

## Re-run after the 8a wording change ("Already known, or no so-what?")
- **01-storyline:** the new-fact-no-so-what slide (defect 7) was caught in substance: it was merged with the online slide and rewritten with its consequence ("Only 18% … so revenue retained [DATA NEEDED]"). It was caught under checks 3 and 5, not 8a. The rent slide and the 140-store grid were still caught. Two more `blocking` rows went to unsupported old claims ("since 2019", "improved" with no baseline). Those are fair evidence gaps, but harsher than the key.
- **Calibration 8a:** still **2 of 4** "basic" drops flagged, but a different two than before (the budget ranking is now caught, and the eightfold-investment slide is now missed). 1 keep was flagged (the 2017 peak slide, for leaving the decline only in the visual). 3 weak-title maybes were flagged.
- **Reading:** Haiku's 8a calls swing between runs, and from text alone it can't see why the owner found a slide "basic". The owner judged the pictures: single-series bars with nothing to compare. Next step: calibrate on rendered images with a stronger model before tightening the rule further.

## Real deck (private case-study deck, kept outside the repo)
Under the new rules, the editor, title and chart checkers ran on an already-gated 10-slide deck:
- **8a found 4 slides that only restated what the panel knew.** One moved to the appendix, one became the pitch, and one was split so each product mock-up gets a slide.
- **The title checker sharpened 8 of 10 titles.**
- **The chart checker flagged one title comparison that wasn't drawn.**
- **Gate B round 1 caught 3 blocking overclaims that the new titles introduced** (a scope slip, false precision, and a unit mix). Round 2 passed, and lint passes.
- **Lesson:** sharper titles raise overclaim risk, so Gate B must always re-run after a title rewrite (the shared rule already requires it).

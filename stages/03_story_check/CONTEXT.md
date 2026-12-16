# 03_story_check: check the story before drawing

One job: A fresh reviewer checks the storyline: the answer first, the insight test, titles that tell the story.

Paths are from the pack root; `deck-run/` is the run folder in the user's project.

## Inputs
- Working (this run): `deck-run/02_storyline/storyline.md`, `source.md`
- Hand-off (this run): `deck-run/02_storyline/handoff.md`: read it first
- Reference (every run): `_shared/rules.md`
- One reviewer: start **one** fresh subagent for this step (if your tool can), give it only this step's inputs, and have it apply these checker files in turn, in this order: `agents/editor.md` (mode 1), `agents/title-checker.md`

Do NOT load: other steps' `CONTEXT.md` files, `QUARTERMASTER.md`, earlier runs; your own build notes, the vault, the render tools.

## Outputs
- fixes applied in `deck-run/02_storyline/storyline.md`
- `deck-run/03_story_check/findings.md`: the merged fix list
- `deck-run/03_story_check/handoff.md`: the hand-off note for the next step (format in `_shared/rules.md`)

## Check
Write `deck-run/03_story_check/check.md`: `pass` when no `blocking` finding is left, else `fail: <why>`. A fail stops the run (max 2 fix rounds, then hand the open issues to the user).

## Process
If an input is missing or empty, stop and say which. Then:

<!-- card:03_story_check -->
### GATE A: STORY (editor hat, then title hat)
**Editor hat:** check each item:
1. There is one governing thought, and it states a decision.
2. The answer is up front.
3. The key points are MECE.
4. They use one logic type.
5. Each point really follows from its evidence: no leaps, and no correlation presented as cause.
6. Every claim has evidence we actually have.
7. The titles pass the horizontal read.
8. The 3 hardest board questions are each answered somewhere.
9. **Insight test.** Every main slide but the ask has a comparison, a reason and a consequence for this audience (not an action, not the title reworded), each from the source; no slide only tells them what they already know. Thin slides are merged or moved to the appendix.
10. **Show.** Each `show` is one comparison, proves the title, and uses only values printed in the source. A `show` the source can't draw means the title or the slide changes now, before building.

**Title hat:** check every title on its own: it follows the formula, has ≤15 words and states an insight, not a topic. Title, `so_what` and `show` agree. It carries **one message** (two glued with "and" or ";" is `fix`). It claims **nothing its evidence doesn't show** (no "will", "proves" or causal "because" without proof), but an implication or so-what drawn from the evidence is welcome. A topic label ("Overview of…", "We track X and Y") is `fix`; flat but correct titles get a sharper rewrite (`polish`) with a tension, contrast or consequence.

**Blocking:** editor item 5, 6 or 10, or a title that overclaims. Everything else here is `fix`: apply it before building.

<!-- /card:03_story_check -->

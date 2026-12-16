# 02_storyline: decide what the deck says

One job: Write the governing thought, the key points and the ghost deck: one title, so-what, show and driver per main slide.

Paths are from the pack root; `deck-run/` is the run folder in the user's project.

## Inputs
- Working (this run): `deck-run/01_brief/brief.md`, `source.md`
- Hand-off (this run): `deck-run/01_brief/handoff.md`: read it first
- Reference (every run): `_shared/rules.md`
- Agent (if your tool runs subagents): `agents/storyline-builder.md`; skills `skills/storyline/SKILL.md`, `skills/action-titles/SKILL.md`

Do NOT load: other steps' `CONTEXT.md` files, `QUARTERMASTER.md`, earlier runs; the vault, the gallery, the render tools: layouts come at step 04.

## Outputs
- `deck-run/02_storyline/storyline.md`: governing thought, SCR, key points, ghost deck, appendix list
- `deck-run/02_storyline/handoff.md`: the hand-off note for the next step (format in `_shared/rules.md`)

## Check
Write `deck-run/02_storyline/check.md`: `pass` once every main slide has a title, so-what, show and driver from the source, else `fail: <which slide lacks what>`. Step 03 then reviews it; nothing is drawn until 03 passes.

## Process
If an input is missing or empty, stop and say which. Then:

<!-- card:02_storyline -->
### 1. Storyline: decide what the deck *says* before what it *shows*
1. **Governing thought:** one sentence (≤25 words) answering the audience's main question with a decision or belief. Keep asking "so what?" about the facts until you reach an implication for the audience.
2. **SCR:** Situation (agreed context) → Complication (what changed, quantified) → Resolution (the governing thought).
3. **3–5 key points** that prove it. They must be MECE (no overlaps, no gaps) and use one logic type: all reasons, all steps or all options.
4. **Ghost deck: the story owns each slide's meaning.** For every main slide write five lines. They are part of the story, so the build never changes them:
   - `title`: the action title.
   - `so_what`: the consequence for this audience, in their terms (cost, risk, gain, timing), not the title reworded and not an action restated (actions belong to the ask).
   - `show`: the one comparison the picture must make obvious in 3 seconds, with the numbers, e.g. "Army 33 and Air Force 31 months vs the 15.8 standard: about 2×". It must be possible from values **printed** in the source.
   - `driver`: why it is true or happening, with a printed fact (a cause, a mechanism, a benchmark).
   - `evidence`: the facts behind it, each with its place in the source.

   **Insight test:** a main slide needs a comparison (`show`), a reason (`driver`) and a consequence (`so_what`), each backed by the source. A reason that restates the claim ("both costs land on parcels") is no reason. **No leftovers slide:** never plan a slide of several unrelated topics with one figure each ("other bets", "also watch"). The first slide carries one line for them ("Keep AI checkout, social and pay-later as small tests") and the detail goes to the appendix. Missing two makes it thin: merge it into a stronger slide or move it to the appendix, and list the data that would bring it back in the working notes. A shorter deck says so in one line; never pad. **First and last slides have their own checklist.** The first slide gives the answer and, for each priority, the fact behind it and what it pays back (e.g. "fixes pay back within the year"), on the slide, not in notes. The last slide (the ask) says who does what, by when, at what cost, and what could go wrong; it never repeats the first slide's list.

   Add a **chart idea** (pattern + focal, e.g. "waterfall; focal = logistics step") as a hint only: the build may pick a better picture. The exec summary goes first and the recommendation on slide 1 or 2, never only at the end. Set the deck's visual system once: what the accent colour means, and one recurring element (e.g. a section tracker).
5. **Streamlined:** the main deck is only the exec summary, one slide per key point and the ask (the length the user chose; 5–7 if they didn't say). Detail, method, backup data and caveats go in an **appendix**.

### Action-title formula (every slide)
**Subject + what is true (quantified) + why it matters.** Full sentence, ≤15 words, one idea, sentence case. Never put `[DATA NEEDED]` in a title: write the title from what you know and flag the gap in the body.
> ✗ "Customer churn analysis" → ✓ "Small-business churn doubled to 4.0% after the March price change"
> ✗ "Next steps" → ✓ "Approve $1.2M now to roll out guided onboarding in Q2 and protect ~$6M of ARR"

**Horizontal-read test:** read only the titles, top to bottom. They must tell the whole argument.

**Sound human** (check S15): read each title aloud. It should sound like a sharp person talking to the board, not a template: a plain verb, a concrete noun, the number. No "Label: claim" titles, no "fact, so do X" titles (state the finding; the action goes on the last slide), "X, so Y" on at most two titles, no buzzwords (levers, unlock, AI-ready, gain ground, big bets), no "not X but Y", no em dashes or exclamation marks. The first and last slides get the same test on every line.

<!-- /card:02_storyline -->

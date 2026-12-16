# 06_polish: make it look finished

One job: Check the rendered slides for layout and consistency, then read the whole deck once as the board will.

Paths are from the pack root; `deck-run/` is the run folder in the user's project.

## Inputs
- Working (this run): `deck-run/04_build/deck.md`, `deck-run/04_build/out/*.png`
- Hand-off (this run): `deck-run/05_evidence_check/handoff.md`: read it first
- Reference (every run): `_shared/rules.md`, `skills/board-style/SKILL.md`
- One reviewer: start **one** fresh subagent for this step (if your tool can), give it only this step's inputs, and have it apply these checker files in turn, in this order: `agents/formatter.md`, `agents/editor.md` (mode 2)

Do NOT load: other steps' `CONTEXT.md` files, `QUARTERMASTER.md`, earlier runs; the source research (the facts were checked at 05), the vault.

## Outputs
- fixes applied in `deck-run/04_build/deck.md`
- `deck-run/06_polish/findings.md`
- `deck-run/06_polish/handoff.md`: the hand-off note for the next step (format in `_shared/rules.md`)

## Check
Run `python3 render/check_slides.py deck-run/04_build/deck.md deck-run/04_build/out --stage=deck-run/06_polish`; `check.md` is `pass` when nothing is left to fix and the editor finds no story drift.

## Process
If an input is missing or empty, stop and say which. Then:

<!-- card:06_polish -->
### GATE C: POLISH (format hat, then editor hat on the full deck)
**Format hat** (the user's template overrides these defaults):
- **Font:** one sans family. Title 20–24pt bold; body 12–16pt (never <12); source 8–10pt; ≤2 weights; sentence case; left-aligned.
- **Colour:** neutral greys + **one accent** used only for the so-what (when following a vault slide that codes series by colour, use shades of the accent: `palette=ramp`); red only for negatives; never red vs green alone.
- **Layout:** the title and the source line (bottom-left) sit in the same position on every slide, with equal margins and aligned elements. **The slide foot shows the source only** (check S14): no footnote line, running footer or page number. A caveat that changes how a number reads goes beside that number or in the source line ("† search summary"); the rest goes in notes or the appendix.
- **Deck-wide:** the same number formats ($4.2M, 12%, +3 pp), dates and terms everywhere. No clip-art, shadows, gradients or 3D.

- **Glance test** (see **Message first** in step 2): is the title one insight, and does the body read as a pyramid from support to detail? Cover the title. Can you say the insight in 3 seconds from the visual alone? Where do your eyes land first? It must be `focal`. Is the pattern right for the relationship (a pie for a ranking, or a flow for options, is `fix`)? Is it within the word budget, with no bullet walls on main slides?
- **Slide AI tells** (`fix`): small all-caps labels above titles that only repeat the title (a `tracker:` naming the deck section is fine), a coloured word inside the title, icon rows that add no meaning, the same card grid on every slide, decorative gradients or blobs.

**Render and look** (when you can run Python): one command per round, `python3 render/check_slides.py deck.md out --source=source.md`. It renders preview PNGs and runs lint, the story check and the number trace together, printing only what still needs fixing and `ALL CLEAR` or `TO FIX: n`. Fix every row in the spec with one edit per round (the Edit tool, not shell `sed`), run it again, then open each PNG once and check the glance test on the picture, not the spec. A slide built from a recipe shows its recipe beside it: keep the recipe's look, change only the content. Final files: `python3 render/render_deck.py deck.md out --pptx`.

**Editor hat, full deck:** read the built deck start to finish. Are every `title`, `so_what` and `show` still the storyline's (a reworded one is story drift)? Does each main slide **stand on its own** (title + visual make sense without the previous slide or a presenter)? Are patterns varied where the content varies (no 3 identical patterns in a row)? Does it still prove the governing thought? Is the main deck as short as it can be (every slide that doesn't change the decision goes to the appendix)? Does each slide answer the question the last one raised? Does any slide contradict another? Does it end on a decision?

**Blocking:** an accent or format that misleads, story drift, or a contradiction. Density, fonts, missing source lines, inconsistency, length and a weak ending are `fix`.

<!-- /card:06_polish -->

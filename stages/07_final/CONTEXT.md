# 07_final: hand over the deck

One job: Hand over the clean deck, a presenter note, the working notes and the lessons.

Paths are from the pack root; `deck-run/` is the run folder in the user's project.

## Inputs
- Working (this run): `deck-run/04_build/deck.md`, every `deck-run/*/check.md` and `findings.md`
- Hand-off (this run): `deck-run/06_polish/handoff.md`: read it first
- Reference: `skills/exec-communication/SKILL.md`

Do NOT load: other steps' `CONTEXT.md` files, `QUARTERMASTER.md`, earlier runs; the vault, the gallery, the checker files.

## Outputs
- `deck-run/07_final/deck.md` (+ `deck.pptx` from `python3 render/render_deck.py deck-run/07_final/deck.md deck-run/07_final/out --pptx`)
- `deck-run/07_final/notes.md`: presenter note, working notes, lessons
- `deck-run/07_final/handoff.md`: the hand-off note for the next step (format in `_shared/rules.md`)

## Check
Every earlier `check.md` says `pass` (or its open issues are listed in `notes.md`). The user reads the deck.

## Output layout
The deck comes first and stays clean; the process notes go after it. Never put `[DATA NEEDED]` in a title: keep the title true to what is known and flag the gap in the body.
```
# <Deck title>
## Slides
<all slide specs in order>
## Presenter note
<one paragraph: the opening line, the 3 key points, the ask, likely board questions>
---
## Working notes (author only)
Gate summary: A ✅ (round n) · B ✅ (round n) · C ✅ (round n)
Assumptions: <list>
Open issues / [DATA NEEDED] / UNVERIFIED: <list>
Polish not applied: <list>
Number ledger: <table>
## Lessons (save to deck-lessons.md, or paste in next time)
- <one-line rule>
```

## Process
If an input is missing or empty, stop and say which. Then:

<!-- card:07_final -->
### 3. Final
- The exec summary works on its own (the board could decide from it).
- The ask states **what, how much, return, when, who and the main risk**.

Output, in this order. **Part 1 is what the board sees, so keep it clean:**
1. **The deck:** all slide specs, with no gate notes inside them. (With the renderer: `python3 render/render_deck.py deck.md out --pptx` also gives an editable PowerPoint file with native charts.)
2. A presenter note: the opening line, the 3 key points, the ask and the likely board questions.
3. **Working notes** (for the author, after the deck): a one-line gate summary, your assumptions, the open issues, `[DATA NEEDED]` and UNVERIFIED list, and the number ledger.
4. **Lessons:** up to 5 one-line rules for next time, from any rule that failed on 2+ slides or needed 2 fix rounds (e.g. "Check title hooks against evidence before Gate A"). Tell the user to paste them in with the next deck.

<!-- /card:07_final -->

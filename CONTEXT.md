# The process on one screen

Seven steps. Each has its own folder in `stages/` with a `CONTEXT.md` saying what to read, what to do, what to save and how it is checked. A run saves each step's result in `deck-run/NN_*/` in the user's project.

| Step | Job | Saves | Checked by |
|---|---|---|---|
| [`01_brief`](stages/01_brief/CONTEXT.md) | Ask what the deck must decide (≤4 questions) | `brief.md` | the user's answers, or stated assumptions |
| [`02_storyline`](stages/02_storyline/CONTEXT.md) | Decide what the deck says: one insight per slide | `storyline.md` | step 03 |
| [`03_story_check`](stages/03_story_check/CONTEXT.md) | Editor and title checks on the storyline | `findings.md` | no blocking finding left |
| [`04_build`](stages/04_build/CONTEXT.md) | Draw each slide as one picture, from the vault | `deck.md`, previews | `render/check_slides.py` |
| [`05_evidence_check`](stages/05_evidence_check/CONTEXT.md) | Insight, wording, numbers, facts, charts | `findings.md` | script + reviewers |
| [`06_polish`](stages/06_polish/CONTEXT.md) | Layout, consistency, one last read | `findings.md` | script + editor |
| [`07_final`](stages/07_final/CONTEXT.md) | Hand over deck, presenter note, lessons | `deck.md`, `notes.md` | every `check.md` passes |

The step text keeps the older names: step 0 = `01_brief`, step 1 = `02_storyline`, Gate A = `03_story_check`, step 2 = `04_build`, Gate B = `05_evidence_check`, Gate C = `06_polish`, step 3 = `07_final`.

Each step leaves `deck-run/NN_*/handoff.md` (decided / open / files, about 120 words); the next step reads it first and nothing from earlier steps beyond the files its `CONTEXT.md` names.

Rules every step follows: [`_shared/rules.md`](_shared/rules.md). Nothing is drawn before step 03 passes; nothing is handed over before 05 and 06 pass.

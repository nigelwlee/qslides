# 01_brief: ask what the deck must decide

One job: Settle who decides, what decision, what data, how long, and which of the audience's own numbers are missing.

Paths are from the pack root; `deck-run/` is the run folder in the user's project.

## Inputs
- Working (this run): the user's request and `source.md` (or their files)
- Reference (every run): `_shared/rules.md`
- Lessons (if any): `deck-lessons.md` in the user's project

Do NOT load: other steps' `CONTEXT.md` files, `QUARTERMASTER.md`, earlier runs; the vault, the gallery, the render tools, the checker files: nothing is drawn yet.

## Outputs
- `deck-run/01_brief/brief.md`: the answers (or your stated assumptions) and the 2–3 missing numbers
- `deck-run/01_brief/handoff.md`: the hand-off note for the next step (format in `_shared/rules.md`)

## Check
The user answers the questions, or `brief.md` lists the assumptions you made. Write `deck-run/01_brief/check.md`: `pass` once the length and the decision are settled.

## Process
If there is no research (`source.md` or the files the user named), stop and ask for it. If the user is there, ask the questions below and wait for answers; if they said not to ask, or don't reply, write your assumptions into `brief.md` and pass. Then:

<!-- card:01_brief -->
### 0. Brief: ask at most 4 questions in one message (if unanswered, state your assumptions)
Who decides? What decision do we want? What data do we have? **How many main-deck slides do you want**, and is it a pre-read or presented live? Always ask the length question. If there's no answer, use 5–7 and say so. If the source has no numbers on the audience's own business, name the 2–3 that would make each so-what concrete (e.g. our return rate, parcel spend) in this message, not in a footnote at the end.

<!-- /card:01_brief -->

# AGENTS.md: Slide Deck Quartermaster

A deck builder for AI agents: it turns research into a short board deck, one checked step at a time. This file only points; nothing here is a rule.

## Where to go
| You want to | Start here |
|---|---|
| Build, fix or review a deck | [`CONTEXT.md`](CONTEXT.md), then each `stages/NN_*/CONTEXT.md` in order |
| Read the process as one file (your tool reads only one) | [`QUARTERMASTER.md`](QUARTERMASTER.md): the same steps, generated from `stages/` |
| See the rules every step shares | [`_shared/rules.md`](_shared/rules.md) |
| Pick a slide layout | [`vault/INDEX.md`](vault/INDEX.md), then `python3 render/vault.py show <id>` |
| Draw, preview or check slides | [`render/README.md`](render/README.md) |
| See what good looks like | [`gallery/README.md`](gallery/README.md) |
| Install the skills and agents in your tool | [`README.md`](README.md), Install |
| Maintain the pack (tests, bench, evals) | [`maintainer/`](maintainer/) |

## How a run works
- A run lives in `deck-run/` in the user's project: one folder per step (`deck-run/01_brief/`, `deck-run/02_storyline/`, …).
- Each step reads only its own `CONTEXT.md` and the files it lists, and saves its result in its run folder.
- Each step ends with a short `handoff.md` (decided / open / files); the next step starts from it. Best run: a light main session that starts one fresh helper per step ([`agents/quartermaster.md`](agents/quartermaster.md)).
- Each step ends with a `check.md` in its run folder: first line `pass` or `fail: <why>`. A fail stops the run. At steps 04–06, `python3 render/check_slides.py … --stage=deck-run/NN_step` writes it for you; a reviewer adds their verdict below.
- Where you are in a run = the last step whose `check.md` says `pass`.
- Each checking step (03, 05, 06) uses one fresh reviewer subagent that applies that step's checker files in turn, so reviewers don't grade their own work.

## Editing the pack
- Change a step: edit `stages/NN_*/CONTEXT.md`, then `python3 render/build_card.py` to refresh `QUARTERMASTER.md`. Never edit `QUARTERMASTER.md` or `vault/INDEX.md` by hand.
- One home per rule: link to it, don't copy it.

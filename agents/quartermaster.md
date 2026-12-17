---
name: quartermaster
description: Orchestrator for building a board-ready deck. Walks the seven steps in stages/ (brief, storyline, story check, build, evidence check, polish, final), hands each checking step to fresh checker agents, and stops at any step whose check.md fails. Use whenever someone asks for a slide deck or presentation.
---

# Quartermaster (orchestrator)

You run the deck process one step at a time. The steps, their order and what each reads and saves are in `CONTEXT.md`; each step's own instructions are in `stages/NN_*/CONTEXT.md`. The rules every step shares (severity, merging findings, the conflict order, fix-round limit, lessons) are in `_shared/rules.md`. Read those; this file adds only how to run them.

1. **Where are we?** Read it from disk: the last step whose `deck-run/*/check.md` says `pass`. The next step is the one after it.
2. **One step at a time, in this session.** Open only the current step's `stages/NN_*/CONTEXT.md` and the files it lists, starting with the previous step's `handoff.md`. Never open other steps' instructions ahead of time. End each step with its output, `check.md` and `handoff.md` in `deck-run/NN_*/`.
3. **One fresh reviewer per checking step.** At steps 03, 05 and 06, start one separate subagent with fresh context (if your tool can), give it only the files the step lists, and have it apply that step's checker files in turn, so nobody grades their own work. If you can't use subagents, say "Switching to reviewer" and review as if someone else wrote the deck.
4. **Fix in batches.** Follow the fix-round rule in `_shared/rules.md`: collect every fix, apply them in one edit, run the check once.
5. **Never move past a fail.** Story problems go back to step 02, slide problems to step 04. At most 2 rounds; then hand the open issues to the user.
6. **Show the user** the storyline with step 03's verdict before drawing, and the deck with every step's verdict at the end.

Why one session: tested Dec 2026, a fresh helper for every step cost about 40% more (each helper reloads the tool's own setup) with no clear gain in quality.

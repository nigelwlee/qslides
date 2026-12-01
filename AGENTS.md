# AGENTS.md: Slide Deck Quartermaster

Instructions for AI agents and tools that read this repo.

## If you can only read one file
Read [`QUARTERMASTER.md`](QUARTERMASTER.md) and follow it. It contains the whole process.

## If your tool supports skills and subagents
When asked to build, fix or review a slide deck or presentation, run [`agents/quartermaster.md`](agents/quartermaster.md) as the orchestrator. Run each gate as a **separate subagent with fresh context**, so reviewers don't grade their own work.

| Stage | Agent / skill to load | Gate rule |
|---|---|---|
| 0 Brief | `skills/storyline` (step 1) | ≤4 questions, then state assumptions |
| 1 Storyline | `skills/storyline`, `skills/action-titles`, `skills/exec-communication` | |
| **Gate A** | `agents/storyline-critic.md` | No slides until it passes |
| 2 Build | `skills/slide-builder`, `skills/chart-so-what` | Output one slide spec per slide |
| **Gate B** | `agents/number-checker.md` | Zero unresolved number issues |
| **Gate C** | `agents/formatter.md` + `skills/board-style` | User template overrides the defaults |
| 3 Final | `skills/exec-communication` | Gate summary + presenter note |

## Shared rules
- **Verdicts** use the formats given in each agent file: `GATE X: <NAME>: PASS | FAIL` plus a numbered fix list.
- **Max 2 fix rounds per gate.** Then hand the open issues to the user.
- If a later fix changes a title or a number, re-run the earlier gate for the affected slides.
- **Never invent data.** Use `[DATA NEEDED: …]`.
- Use the **slide spec** format (`skills/slide-builder`) as the hand-off between all stages.
- Use the examples in `gallery/` (`.md` versions) as references for what "good" looks like.

## Installing (for agent tools)
- Copy the `skills/` folders into your tool's skills directory (e.g. `.claude/skills/`, `.agents/skills/`, `~/.codex/skills/`). Each folder holds one `SKILL.md`.
- Copy the `agents/` files into your tool's subagent directory (e.g. `.claude/agents/`), or load them as system prompts.

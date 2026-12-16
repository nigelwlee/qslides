# AGENTS.md: Slide Deck Quartermaster

Instructions for AI agents and tools that read this repo.

## If you can only read one file
Read [`QUARTERMASTER.md`](QUARTERMASTER.md) and follow it. It contains the whole process.

## If your tool supports skills and subagents
When asked to build, fix or review a slide deck or presentation, run [`agents/quartermaster.md`](agents/quartermaster.md) as the orchestrator. Run each gate as a **separate subagent with fresh context**, so reviewers don't grade their own work.

| Stage | Agent / skill to load | Gate rule |
|---|---|---|
| 0–1 Brief + storyline | `agents/storyline-builder.md` (uses `skills/storyline`, `skills/action-titles`) | ≤4 questions (always ask the main-deck length), then assumptions; main deck at the chosen length (default 5–7) + appendix; the storyline owns each slide's title, so-what and `show`, and builders only draw the picture (or send it back) |
| **Gate A: Story** | `agents/editor.md` (mode 1) + `agents/title-checker.md` | No slides until it passes |
| 2 Build | `agents/slide-writer.md` + `agents/chart-builder.md` (uses `skills/slide-visuals`, `skills/slide-builder`, `skills/chart-so-what`) | One visual slide spec per slide, message first: insight title → 2–4 support assertions → proof → small detail (pattern + focal element, ≤100 words, the proof on the slide, not in notes; varied looks, full frame); chart values printed in the source only |
| **Gate B: Words + evidence** | `agents/content-checker.md` **first**, then `agents/number-checker.md` (runs `render/trace_numbers.py` first), `agents/fact-checker.md`, `agents/chart-checker.md` in parallel | Zero blocking findings |
| **Gate C: Polish** | `agents/formatter.md` + `skills/board-style`, then `agents/editor.md` (mode 2) | User template overrides the defaults |
| 3 Final | `skills/exec-communication` | Gate summary + presenter note + lessons |

## Shared rules
- **Each checker** returns `CHECK <name>: PASS | FAIL` plus rows of `| id | checker | slide | severity | rule | quote | fix |`. Severity is `blocking` (only if it could mislead the board), `fix` (any other rule breach; applied in the same round) or `polish`; only `blocking` fails a gate.
- **Each gate** rolls its checkers up into `GATE X: <NAME>: PASS | FAIL` and one merged fix list. On a conflict, the higher checker wins: fact > quant > editor > title > chart > content > format.
- **Max 2 fix rounds per gate** (not per checker). Then hand the open issues to the user.
- If a later fix changes a title, number or claim, re-run the title, quant and fact checkers on the affected slides.
- **Lessons:** at the end, write up to 10 one-line rules from repeated failures to `deck-lessons.md` in the user's project (never in this pack). Builders read it before starting.
- **Never invent data.** Use `[DATA NEEDED: …]`.
- Use the **slide spec** format (`skills/slide-builder`) as the hand-off between all stages.
- Use the examples in `gallery/` (`.md` versions) as references for what "good" looks like; `gallery/visuals/` has one before/after per visual pattern.
- **Check in one command:** while building, run `python3 render/check_slides.py deck.md out --source=source.md` once per fix round: it renders preview PNGs and runs lint, the story check and the number trace together, and prints only what is left to fix. Each extra tool call re-reads the whole context, so batch fixes into one edit per round.
- **Render to look:** `python3 render/render_deck.py deck.md` draws specs to PNG + HTML (stdlib + headless Chrome). Gate C should check rendered slides when it can, starting with `python3 render/lint_slides.py deck.md` (contrast, sizes, accent budget, collisions, fill, AI tells). A `theme.json` next to the deck applies the client's brand (`render/theme.py`). Gate B's number checker can start with `python3 render/trace_numbers.py source.md deck.md` (figures not found in the source text; shown sums that don't compute): leads to confirm, never verdicts.

## Installing (for agent tools)
- Copy the `skills/` folders into your tool's skills directory (e.g. `.claude/skills/`, `.agents/skills/`, `~/.codex/skills/`). Each folder holds one `SKILL.md`.
- Copy the `agents/` files into your tool's subagent directory (e.g. `.claude/agents/`), or load them as system prompts.

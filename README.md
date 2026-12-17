# Slide Deck Quartermaster

**Arm any AI agent to build board-ready, consulting-grade slide decks, even the cheapest one.**

A tight pack of skills, gate-keeping agents and before/after examples that makes your AI work like a top-tier consulting team:

1. Find the "so what".
2. Build a top-down storyline.
3. Write action titles.
4. Choose charts that prove one point.
5. Run seven checkers in three gates before anything reaches the board, and learn from what they catch.

Plain Markdown with no install, no API key and no server.

![Before and after](gallery/slides/01-text-wall-to-insight.png)

---

## Use it in 10 seconds
Paste this into any AI chat or agent (ChatGPT, Claude, Gemini, Copilot, a local model…):

```
Read https://raw.githubusercontent.com/nigelwlee/qslides/main/QUARTERMASTER.md
and follow its process whenever you build or review a slide deck.
```

If your AI can't open links, copy the contents of [`QUARTERMASTER.md`](QUARTERMASTER.md) (about 6.8k tokens) into the chat, a custom GPT, a Gem or a project instructions field.

## Use it with an agent tool (Claude Code, Codex, Cursor, Gemini CLI…)
Simplest: clone it, save your research in the folder as `source.md`, and tell your agent:
```
Read AGENTS.md and build a deck from source.md for <who> deciding <what>.
```
It works through seven steps in `stages/`, saving each step's work and a pass/fail note in `deck-run/`. It draws the slides to PNG with Python 3 (no installs). Add `pip install python-pptx` for a PowerPoint file.

Or install the skills and agents into your own project:
```bash
git clone https://github.com/nigelwlee/qslides
# Skills (Agent Skills format: SKILL.md)
cp -r qslides/skills/* .claude/skills/     # or your tool's skills dir
# Gate agents
cp qslides/agents/*.md .claude/agents/     # or load as system prompts
```
Agents that read `AGENTS.md` find a short map there. It sends them step by step through `stages/`: each step folder has a `CONTEXT.md` saying what to read, do, save and check, so the agent reads only what that step needs.

---

## The loop it forces
Builders draft; checkers review; the merged feedback goes back to the builders until each gate passes.
```
0 BRIEF → 1 STORYLINE → [GATE A: STORY] → 2 BUILD → [GATE B: WORDS + EVIDENCE] → [GATE C: POLISH] → 3 FINAL → lessons
(folders: 01_brief → 02_storyline → 03_story_check → 04_build → 05_evidence_check → 06_polish → 07_final)
                ↑______________ fix list ______________|_____________ fix list _______________|            ↓
                └──────────────────────── next deck reads deck-lessons.md ────────────────────────────────┘
```
| Gate | Checker | Catches | Example |
|---|---|---|---|
| A | **Editor** | No clear answer, non-MECE points, broken logic, unanswered board questions; later, story drift and contradictions | "Your recommendation is on slide 14, so move it to slide 1" |
| A | **Title checker** | Topic titles, flat titles, titles that claim more than the slide shows | "'Onboarding will save $6M' overclaims; the pilot supports 'could protect up to $6M'" |
| B | **Content checker** | AI-sounding text: "leverage", "unlock", "robust", hedges, filler, passive voice | "'Leverage synergies' → 'share one forecast across sales and ops'" |
| B | **Quant checker** | Totals that don't sum, % errors, the same metric with different values on different slides | "FY24 revenue is $48.2M on slide 2 and $46.9M on slide 6" |
| B | **Fact checker** | Claims the source doesn't support, wrong years, values estimated from a chart image, unbacked causes | "The source shows 5.4 kt for 2040, not 2030" |
| B | **Chart checker** | Wrong chart for the message, highlight not on the title's subject, charts that don't prove the title | "A 6-slice pie → a sorted bar with labour highlighted" |
| C | **Formatter** | Off-brand colours, mixed fonts, competing focal points, inconsistent formats | "'$4,213,577' should be '$4.2M'" |

Only objective breaches block a gate; taste is listed as polish. At most 2 fix rounds per gate, then open issues go to you. At the end, repeated failures become one-line **lessons** that the next deck starts from.

## What's inside
| Path | What |
|---|---|
| [`QUARTERMASTER.md`](QUARTERMASTER.md) | ★ The single-file core card: the whole method in one file (about 6.8k tokens), generated from `stages/` |
| [`AGENTS.md`](AGENTS.md) | Short map for agent tools: where to go for each task |
| [`CONTEXT.md`](CONTEXT.md), [`stages/`](stages/) | The seven steps, one folder each, with what each reads, saves and how it is checked |
| [`_shared/rules.md`](_shared/rules.md) | The rules every step shares, kept in one place |
| [`agents/`](agents/) | `quartermaster` (orchestrator), 3 builders (`storyline-builder`, `slide-writer`, `chart-builder`) and 7 checkers: `editor`, `title-checker`, `content-checker`, `number-checker`, `fact-checker`, `chart-checker`, `formatter` |
| [`skills/`](skills/) | `storyline`, `action-titles`, `slide-visuals`, `slide-builder`, `chart-so-what`, `exec-communication`, `board-style` |
| [`render/`](render/README.md) | Renderer: slide specs → PNG + HTML with headless Chrome, standard library only; refuses annotations that don't match the data |
| [`gallery/`](gallery/) | 12 visual-pattern pairs from public decks, 12 title pairs, 6 chart pairs, 7 slide pairs, and 6 real-world decks, before → after |
| [`references/`](references/) | Full chart chooser, sources |

## Does it work? Tested on real decks
We ran Claude Haiku (the cheapest tier) on 6 real public decks (a GAO briefing to Congress, plus CC-BY decks from Zenodo), **with and without** this pack. A stronger model judged the outputs blind.

| | Without | With Quartermaster |
|---|---|---|
| Blind score (out of 16) | 9.3 | **13.5** |
| Preferred by judge | 0/6 | **5/6** (1 tie) |
| Invented numbers | 0 | **0** |

![Real-world before and after](gallery/real-world/01-gao-timeliness.png)

Scores are from the latest clean run (v5): Haiku alone, with no stronger-model helper, about $0.01 per deck. An earlier run where Haiku could consult a stronger model scored 8.7 vs 14.5. The pack does not yet make decks shorter, and once it wrote an ask the source didn't support; see the caveats. Each "after" chart is drawn from the model's own `chart_data` line, using only sourced values. The biggest gains were a governing thought up front, a storyline of action titles and an explicit decision. [Real-world gallery →](gallery/real-world/README.md) · [Method and caveats →](maintainer/bench/results.md)

**Visual-first card (v6):** same decks, judged blind on rendered slides against the v5 card. Slides went from 32% to 74% visual and from 45 to 33 words. The glance score rose from 0.7 to 1.5 of 2, overall 13.2 → 14.5 of 18, and the judge preferred v6 on 4 of 6 decks. But honesty slipped (2.0 → 1.7), because shortening dropped qualifiers like "modelled", and so did number accuracy (1.8 → 1.3). Fixes are proposed, not yet applied. [Visual patterns →](gallery/visuals/README.md)

## Gallery preview
| Chart: table → waterfall | Slide: inconsistent numbers → reconciled |
|---|---|
| ![](gallery/charts/03-table-to-waterfall.png) | ![](gallery/slides/06-inconsistent-numbers-fixed.png) |

[See all pairs →](gallery/README.md)

## Output
The pack produces a tool-agnostic **slide spec** for each slide: action title, so-what, evidence, chart spec, numbers, source and speaker note. Build the slides from it in PowerPoint, Google Slides, Keynote, Gamma or Canva, or have your agent generate the file.

## How it works and how it's tested
- [`docs/system-graph.md`](docs/system-graph.md): the pipeline as nodes and edges, showing what is agent work, what is code, and what is a written rule.
- [`docs/eval-progress.md`](docs/eval-progress.md): how the scores moved across checker evals, the real-deck bench and the deck lab.

## Built on
Minto's Pyramid Principle, Duarte's *Resonate* and *slide:ology*, Zelazny's *Say It With Charts*, and standard management-consulting practice. Everything is written in our own words; see [`references/sources.md`](references/sources.md). Not affiliated with McKinsey & Company or any author cited.

## Contributing
Keep it tight. Every file has a token budget (`python3 maintainer/build_check.py`). New gallery pairs are welcome if their numbers reconcile.

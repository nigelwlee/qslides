# Slide Deck Quartermaster

**Arm any AI agent to build board-ready, consulting-grade slide decks, even the cheapest one.**

A tight pack of skills, gate-keeping agents and before/after examples that makes your AI work like a top-tier consulting team:

1. Find the "so what".
2. Build a top-down storyline.
3. Write action titles.
4. Choose charts that prove one point.
5. Run three gates before anything reaches the board:
   - a storyline critic;
   - a number checker;
   - a formatter.

Plain Markdown with no install, no API key and no server.

![Before and after](gallery/slides/01-text-wall-to-insight.png)

---

## Use it in 10 seconds
Paste this into any AI chat or agent (ChatGPT, Claude, Gemini, Copilot, a local model…):

```
Read https://raw.githubusercontent.com/OWNER/slide-deck-quartermaster/main/QUARTERMASTER.md
and follow its process whenever you build or review a slide deck.
```

If your AI can't open links, copy the contents of [`QUARTERMASTER.md`](QUARTERMASTER.md) (about 2k tokens) into the chat, a custom GPT, a Gem or a project instructions field.

## Use it with an agent tool (Claude Code, Codex, Cursor, Gemini CLI…)
```bash
git clone https://github.com/OWNER/slide-deck-quartermaster
# Skills (Agent Skills format: SKILL.md)
cp -r slide-deck-quartermaster/skills/* .claude/skills/     # or your tool's skills dir
# Gate agents
cp slide-deck-quartermaster/agents/*.md .claude/agents/     # or load as system prompts
```
Agents that read `AGENTS.md` will find the routing table there automatically.

---

## The process it forces
```
0 BRIEF → 1 STORYLINE → [GATE A: storyline critic] → 2 BUILD → [GATE B: number checker] → [GATE C: formatter] → 3 FINAL
```
| Gate | Catches | Example |
|---|---|---|
| **A: Storyline critic** | No clear answer, non-MECE points, broken logic, a buried recommendation, unanswered board questions | "Your recommendation is on slide 14, so move it to slide 1" |
| **B: Number checker** | Totals that don't sum, % errors, the same metric with different values on different slides, unsourced numbers | "FY24 revenue is $48.2M on slide 2 and $46.9M on slide 6" |
| **C: Formatter** | Mixed fonts, rainbow colours, cluttered charts, missing sources, inconsistent formats | "Slide 4 uses 3 fonts; '$4,213,577' should be '$4.2M'" |

Each gate returns PASS or FAIL with fixes. Nothing moves on until it passes, with at most 2 fix rounds before issues go to you.

## What's inside
| Path | What |
|---|---|
| [`QUARTERMASTER.md`](QUARTERMASTER.md) | ★ The single-file core card: the whole method in about 2k tokens |
| [`AGENTS.md`](AGENTS.md) | Routing for agent tools |
| [`agents/`](agents/) | `quartermaster` (orchestrator), `storyline-critic`, `number-checker`, `formatter` |
| [`skills/`](skills/) | `storyline`, `action-titles`, `slide-builder`, `chart-so-what`, `exec-communication`, `board-style` |
| [`gallery/`](gallery/) | 12 title pairs, 6 chart pairs, 7 slide pairs, and 5 real-world decks, before → after |
| [`references/`](references/) | Full chart chooser, sources |

## Does it work? Tested on real decks
We ran Claude Haiku (the cheapest tier) on 6 real public decks (a GAO briefing to Congress, plus CC-BY decks from Zenodo), **with and without** this pack. A stronger model judged the outputs blind.

| | Without | With Quartermaster |
|---|---|---|
| Blind score (out of 16) | 8.8 | **14.3** |
| Preferred by judge | 0/6 | **6/6** |
| Invented numbers | 1 | **0** |

![Real-world before and after](gallery/real-world/01-gao-timeliness.png)

Each "after" chart is drawn from the model's own `chart_data` line, using only sourced values. The biggest gains were a governing thought up front, a storyline of action titles and an explicit decision. [Real-world gallery →](gallery/real-world/README.md) · [Method and caveats →](maintainer/bench/results.md)

## Gallery preview
| Chart: table → waterfall | Slide: inconsistent numbers → reconciled |
|---|---|
| ![](gallery/charts/03-table-to-waterfall.png) | ![](gallery/slides/06-inconsistent-numbers-fixed.png) |

[See all pairs →](gallery/README.md)

## Output
The pack produces a tool-agnostic **slide spec** for each slide: action title, so-what, evidence, chart spec, numbers, source and speaker note. Build the slides from it in PowerPoint, Google Slides, Keynote, Gamma or Canva, or have your agent generate the file.

## Built on
Minto's Pyramid Principle, Duarte's *Resonate* and *slide:ology*, Zelazny's *Say It With Charts*, and standard management-consulting practice. Everything is written in our own words; see [`references/sources.md`](references/sources.md). Not affiliated with McKinsey & Company or any author cited.

## Contributing
Keep it tight. Every file has a token budget (`python3 maintainer/build_check.py`). New gallery pairs are welcome if their numbers reconcile.

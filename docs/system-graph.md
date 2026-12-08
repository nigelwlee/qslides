# System graph: what the agents do and what the code enforces

The pack is a builder–checker loop. Most of it is **agent work**: an LLM reads a markdown agent file or skill and follows it. A small part is **code**: Python scripts that give the same answer every run. Between the two are **written rules**: hard rules that the orchestrator agent must apply (gate verdicts, loop limits, conflict order). No code enforces these rules; their force comes from the prompt.

```mermaid
flowchart TD
  IN([Brief + source material]):::data --> QM

  subgraph ORCH[Orchestrator]
    QM[quartermaster.md<br/>runs stages, merges findings]:::agent
  end

  LES[(deck-lessons.md<br/>in the user's project)]:::data -. read before stages 0–2 .-> SB
  LES -. read .-> SW

  QM --> SB[Storyline builder<br/>skills: storyline, action-titles]:::agent
  SB -->|ghost deck + appendix list| GA

  subgraph GA[Gate A: Story]
    ED1[Editor, mode 1]:::agent
    TC[Title checker]:::agent
  end
  GA --> MA{{Merge + verdict}}:::rule
  MA -->|blocking rows: fix, re-run gate| SB
  MA -->|PASS| SW

  SW[Slide writer<br/>skills: slide-visuals, slide-builder]:::agent --> CB[Chart builder<br/>skill: chart-so-what]:::agent
  SW -->|deck.md slide specs| RD
  CB -->|chart_data lines| RD

  subgraph CODE[Render + lint]
    RD[render_deck.py<br/>patterns, slidekit, vegalite, theme]:::code
    LINT[lint_slides.py<br/>L1 contrast … L8 rotated text]:::code
  end
  RD -->|PNG + HTML| GB

  subgraph GB[Gate B: Words + evidence]
    CC[Content checker<br/>runs first]:::agent
    NC[Number checker]:::agent
    FC[Fact checker]:::agent
    CH[Chart checker]:::agent
    CC --> NC & FC & CH
  end
  GB --> MB{{Merge + verdict}}:::rule
  MB -->|blocking rows| SW
  MB -->|PASS| GC

  subgraph GC[Gate C: Polish]
    FM[Formatter<br/>skill: board-style]:::agent
    ED2[Editor, mode 2]:::agent
  end
  RD --> LINT -->|lint rows| FM
  FM --> ED2
  GC --> MC{{Merge + verdict}}:::rule
  MC -->|blocking rows| SW
  MC -->|PASS| FIN

  FIN[Final<br/>skill: exec-communication<br/>deck + presenter note + gate summary]:::agent --> OUT([Board-ready deck]):::data
  FIN -->|≤10 one-line lessons| LES

  RULES[[Written rules the orchestrator applies:<br/>only blocking fails a gate · max 2 fix rounds per gate, then hand to user ·<br/>conflicts: fact > quant > editor > title > chart > content > format ·<br/>changed title/number/claim → re-run title, quant, fact ·<br/>≤4 brief questions, always main-deck length · never invent data → DATA NEEDED]]:::rule
  RULES -.-> MA & MB & MC

  classDef agent fill:#d8eef0,stroke:#0d7680,color:#0b2b2e
  classDef code fill:#1a1817,stroke:#1a1817,color:#ffffff
  classDef rule fill:#fde7c8,stroke:#b8630b,color:#3a2205
  classDef data fill:#ffffff,stroke:#8f817c,color:#1a1817
```

## Key
| Kind | What it is | Same answer every run? |
|---|---|---|
| **Agent** (teal) | An LLM following a markdown agent file in `agents/` or a skill in `skills/`. | No. It varies from run to run; the evals measure that. |
| **Code** (black) | Python in `render/`. Draws specs to slides and measures the result. | Yes. |
| **Written rule** (amber) | Hard rules in `agents/quartermaster.md` and `AGENTS.md`. The orchestrator agent applies them. | Only as reliably as the orchestrator follows them. No script checks them. |
| **Data** (white) | Inputs, outputs and the lessons file. | n/a |

## Nodes
| Node | File | Kind | Reads | Writes |
|---|---|---|---|---|
| Orchestrator | `agents/quartermaster.md` | agent | everything | gate roll-ups, merged fix lists |
| Storyline builder | `agents/storyline-builder.md` | agent | brief, source, lessons; `skills/storyline`, `skills/action-titles` | governing thought, ghost deck |
| Editor (mode 1, mode 2) | `agents/editor.md` | agent | ghost deck / rendered deck | checker rows |
| Title checker | `agents/title-checker.md` | agent | ghost deck | checker rows + rewrites |
| Slide writer | `agents/slide-writer.md` | agent | approved ghost deck; `skills/slide-visuals`, `skills/slide-builder` | `deck.md` slide specs |
| Chart builder | `agents/chart-builder.md` | agent | chart slides; `skills/chart-so-what` | `chart_data:` lines (values printed in the source only) |
| Content checker | `agents/content-checker.md` | agent | deck | checker rows (runs first in Gate B) |
| Number checker | `agents/number-checker.md` | agent | deck + source | rows + number ledger |
| Fact checker | `agents/fact-checker.md` | agent | deck + source | rows (claim → place in source) |
| Chart checker | `agents/chart-checker.md` | agent | deck, renders | rows |
| Formatter | `agents/formatter.md` | agent | renders, lint rows; `skills/board-style` | rows |
| Final | orchestrator + `skills/exec-communication` | agent | all gates | deck, presenter note, lessons |
| Renderer | `render/render_deck.py` (+ `patterns.py`, `slidekit.py`, `vegalite.py`, `theme.py`, `spec.py`) | code | `deck.md`, optional `theme.json` | PNG + HTML per slide |
| Lint | `render/lint_slides.py` | code | `deck.md` (renders in headless Chrome) | rows L1–L8; exit 1 on any `fix` |
| Render tests | `render/test_render.py` | code (maintainer) | format examples | PASS/FAIL |

## Edges, in words
1. Brief → storyline builder → **Gate A** (editor + title checker) → merge. Blocking rows go back to the builder, up to 2 rounds.
2. Gate A pass → slide writer (+ chart builder) → `deck.md` → **renderer** → PNGs.
3. PNGs + specs → **Gate B**. The content checker runs first; then the number, fact and chart checkers run in parallel. Merge, then fix in up to 2 rounds.
4. **Lint** (code) → formatter → editor mode 2 = **Gate C**. Merge, then fix in up to 2 rounds.
5. Final → deck out. Lessons go to `deck-lessons.md`, which the builders read on the next deck.

## Where the hard edges are
- **Coded, deterministic:** the drawing (layout, centring, waterfall labels, source line, auto-fit) and the measurements: contrast, type sizes, accent budget, collisions, fill, AI tells, theme tokens, rotated text.
- **Agent judgement:** everything about meaning. That covers the story, titles, so-what, whether a number traces to the source, whether a claim overreaches, and which chart fits.
- **Written rules with no code behind them:** gate verdicts, the 2-round limit, conflict order, re-checks after a change, and "never invent data". A maintainer who wants these enforced mechanically would add a small orchestration script that parses the `CHECK` / `GATE` lines. That script doesn't exist yet.

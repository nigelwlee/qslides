# System graph: what each gate produces, what it checks, and who checks it

The pack is a builder–checker loop. Most of it is **agent work**: an LLM reads a markdown agent file or skill and follows it. A small part is **code**: Python that gives the same answer every run. Between them are **written rules**: hard rules the orchestrator agent applies (gate verdicts, loop limits, conflict order). Their force comes from the prompt, not from code.

**Where it lives now (Dec 2026):** each stage below is a folder in `stages/` with its own `CONTEXT.md` (what to read, do, save and check): 01 brief, 02 storyline, 03 story check (Gate A), 04 build, 05 evidence check (Gate B), 06 polish (Gate C), 07 final. Shared rules are in `_shared/rules.md`; `QUARTERMASTER.md` is generated from these by `render/build_card.py`. A run saves each step's output and a `check.md` (pass or fail) in `deck-run/NN_*/`.

## The flow

```mermaid
flowchart TD
  IN([Brief + source]):::data
  LES[(deck-lessons.md)]:::data
  SB[Storyline builder]:::agent
  A1[Editor, mode 1]:::agent
  A2[Title checker]:::agent
  GA{{Gate A verdict}}:::rule
  SW[Slide writer + chart builder]:::agent
  RD[render_deck.py]:::code
  B1[Content checker]:::agent
  TR[trace_numbers.py]:::code
  B2[Number checker]:::agent
  B3[Fact checker]:::agent
  B4[Chart checker]:::agent
  GB{{Gate B verdict}}:::rule
  LI[lint_slides.py]:::code
  C1[Formatter]:::agent
  C2[Editor, mode 2]:::agent
  GC{{Gate C verdict}}:::rule
  FIN[Final: deck + presenter note + lessons]:::agent
  OUT([Board-ready deck]):::data

  IN --> SB
  LES -. read .-> SB
  SB -->|ghost deck| A1
  SB -->|ghost deck| A2
  A1 --> GA
  A2 --> GA
  GA -->|blocking| SB
  GA -->|pass| SW
  SW -->|deck.md| RD
  RD -->|slide PNGs| B1
  B1 --> TR
  TR -->|leads| B2
  B1 --> B3
  B1 --> B4
  B2 --> GB
  B3 --> GB
  B4 --> GB
  GB -->|blocking| SW
  GB -->|pass| LI
  LI -->|lint rows| C1
  C1 --> C2
  C2 --> GC
  GC -->|blocking| SW
  GC -->|pass| FIN
  FIN --> OUT
  FIN -->|lessons| LES

  classDef agent fill:#d8eef0,stroke:#0d7680,color:#0b2b2e
  classDef code fill:#1a1817,stroke:#1a1817,color:#ffffff
  classDef rule fill:#fde7c8,stroke:#b8630b,color:#3a2205
  classDef data fill:#ffffff,stroke:#8f817c,color:#1a1817
```

Teal = agent. Black = code. Amber = written rule applied by the orchestrator. White = files.

## Stage by stage

| Stage | Input | Output | Checked by | What is checked | Pass rule |
|---|---|---|---|---|---|
| **0–1 Brief + storyline** | brief, source, `deck-lessons.md` | **ghost deck**: governing thought, one title + evidence + visual brief per main slide, appendix list | (built, not checked) | ≤4 questions, always the main-deck length (rule) | n/a |
| **Gate A: Story** | ghost deck | rows of findings, then a revised ghost deck | **Editor, mode 1** (agent) | one governing thought; answer in the first 2 slides; MECE; one logic type; each point follows from its evidence; evidence exists; titles read as one argument; the board's 3 hardest questions answered | zero blocking rows; ≤2 fix rounds, then hand to the user (rule) |
| | | | **Title checker** (agent) | full-sentence conclusion; ≤15 words; insight, not topic; one idea; a hook; **claims no more than the slide shows**; specific words; consistent voice; action-led on ask slides | |
| **2 Build** | approved ghost deck | **`deck.md`**: one slide spec per slide (pattern, focal element, ≤30 live words, `chart_data` from printed source values) → **PNG + HTML** | `render_deck.py` (code) draws it | layout, centring, waterfall roles, auto-fit, theme contrast | n/a |
| **Gate B: Words + evidence** | `deck.md` + PNGs + source | rows, number ledger, revised `deck.md` | **Content checker** (agent, first) | no AI tells; plain words; active voice; specific; ≤20-word sentences; says it once; notes sound spoken | zero blocking rows; ≤2 rounds (rule) |
| | | | **`trace_numbers.py`** (code) | every figure is in the source text, or a share, ratio, growth or shown sum of source figures (T1); every sum shown on a slide computes (T2). Leads only | |
| | | | **Number checker** (agent) | confirms the trace leads; sums, shares to 100%, growth, CAGR, waterfalls; rounding; %-vs-pp; same number everywhere; words match numbers | |
| | | | **Fact checker** (agent) | each claim traced to a **place** in the source; same unit, year, scope and definition; chart values printed, not read off images; names and dates; causal claims; contradictions | |
| | | | **Chart checker** (agent) | chart type fits the comparison; highlight = title; chart proves the title; honest axes; direct labels; concept visuals from stated values | |
| **Gate C: Polish** | rendered slides + `deck.md` | rows, polished deck | **`lint_slides.py`** (code) | L1 contrast, L2 type sizes, L3 accent ≤8%, L4 collisions, L5 fill, L6 AI tells, L7 off-theme colours, L8 rotated text | zero blocking rows; ≤2 rounds (rule) |
| | | | **Formatter** (agent) | 3-second glance; focal point; hierarchy; grid; colour; footer; brand consistency | |
| | | | **Editor, mode 2** (agent) | still the same story; streamlined main deck; flow; no contradictions; arc; ends on a decision | |
| **3 Final** | all gate results | **deck**, presenter note, gate summary, **≤10 lessons** written to `deck-lessons.md` | orchestrator (agent) | the lessons rule: a rule that failed on 2+ slides, or a gate needing 2 rounds | n/a |

**Written rules across every gate:**
- Only `blocking` (could mislead the board) fails a gate.
- Conflicts resolve by the conflict order in [`_shared/rules.md`](../_shared/rules.md).
- A fix that changes a title, number or claim means re-running the title, quant and fact checkers on that slide.
- Never invent data; use `[DATA NEEDED]`.

## Why number and fact checking aren't (only) code
Code does the mechanical half, and now runs first: `render/trace_numbers.py` finds each figure in the deck, checks that it is in the source text or a share, ratio, growth or shown sum of source figures, and rechecks every sum written on a slide.

The other half is about **meaning**, and that needs a reader:
- **Base:** "94% fixed-length" means 94% of the postings that stated a contract, not 94% of all postings. The number is in the source; the claim is wrong.
- **Like with like:** comparing 2024 with 2021 across two different analyses. Both numbers trace; the comparison doesn't hold.
- **Certainty and scope:** "self-checkout cuts queue time in half" from a vendor simulation, or a pilot read as the whole chain.
- **Where the number lives:** values printed only on a chart *image* aren't in the source text, so code flags them even when they're right (lesson 13 in the lab).
- **Cause:** "X drove Y" when the source shows only that both moved.

In lab rounds 5–7, every honesty failure the judges found was of this kind. The figures were usually correct; what they were made to say was not. So the design is: **code flags, the agent decides.**

## Where the hard edges are now
- **Code (deterministic):** drawing (`render_deck.py`), measuring the drawing (`lint_slides.py`), number tracing and shown arithmetic (`trace_numbers.py`).
- **Agent judgement:** story, titles, so-what, evidence vs claim, chart choice, taste.
- **Written rules with no code yet:** gate verdicts, the 2-round limit, conflict order, re-checks after a change. A small script could parse the `CHECK` / `GATE` lines to enforce these; it hasn't been written.

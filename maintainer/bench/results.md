# Bench results: real-world decks, Haiku, with vs without the Quartermaster

> Latest: **v8 (2026-12-08): v7 plus three look rules. vs v7 15.3 vs 13.8 /18, preferred 9 of 12 (builds 15.3 and 15.2).** Glance 0.92 → 1.5, usability 1.17 → 1.67, honesty held. v7 vs no pack: 14.2 vs 9.0 /16. See v8 below. Earlier sections are kept for history.
>
> **Setup caveat (applies to every run, v1–v3, all arms):** the Haiku runs were Claude Code subagents, and the harness gave each one an `advisor` tool backed by a stronger model, which every run called 2–3 times. All arms had the same access, so the A-vs-B comparison is fair. But the absolute results are "Haiku plus a few reviews by a stronger model", not Haiku alone. A clean Haiku-only re-run (e.g. via the API) is still to do.

**Run:** 2026-12-02 · 6 real decks · 5 slides each · model: Claude Haiku (cheapest tier) · judge: Claude Sonnet, blind.

| Deck (licence) | Without (A) | With Quartermaster (B) | Judge preferred |
|---|---|---|---|
| GAO-08-941R: DOD Antideficiency Act briefing (public domain) | 9 | **14** | B |
| Kenya clean cooking cost-benefit (CC-BY-4.0) | 9 | **15** | B |
| Bioplastic sorting cost-benefit (CC-BY-4.0) | 10 | **15** | B |
| Ireland carbon budget, parliamentary briefing (CC-BY-4.0) | 9 | **13** | B |
| Mexico automotive market (CC-BY-4.0) | 9 | **14** | B |
| PV circular-economy market analysis (CC-BY-4.0) | 9 | **14** | B |
| **Mean (out of 16)** | **9.2** | **14.2** | **B 6/6** |

| | A | B |
|---|---|---|
| Invented numbers | 1 (Mexico: assigned min/max values to specific months it couldn't read) | **0** |
| Arithmetic errors | 0 | 0 |

## Where the lift comes from
Criterion scores (0–2), averaged over the 6 decks:

| Criterion | A | B |
|---|---|---|
| So-what / governing thought | 0.5 | **2.0** |
| Storyline logic | 1.0 | **2.0** |
| Action titles | 1.0 | **1.8** |
| Evidence and charts | 1.0 | **1.7** |
| Number integrity | 2.0 | 2.0 |
| Honesty (no invented data) | 1.7 | 1.7 |
| Decision / ask | 1.0 | **2.0** |
| Board usability | 1.0 | 1.0 |

- **Haiku already checks numbers well.** Both arms found real errors in the originals: 22/54 is 40.7%, not "over 41%"; a €40.6M headline where the parts sum to €40.5M; rural/urban shares that contradict the population figures.
- **The pack adds what a consultant adds:**
  - a governing thought up front;
  - a storyline of action titles;
  - an explicit decision slide, with any missing data flagged rather than made up.

  Without it, Haiku re-titles and annotates the original slides.
- **The storyline gate catches things the baseline misses.** For example, the Kenya deck's conclusion ("ethanol and e-cooking have the highest benefits") is contradicted by its own recommended pathway, which allocates 1% and 0% to them. Only B flagged this.
- **Weakness (fixed after this run):** board usability scored 1/2 for both arms. B mixed gate verdicts and number ledgers into the deck and put `[DATA NEEDED]` inside titles. The core card now outputs a clean deck first, puts working notes after it, and bans placeholders in titles. Re-benchmarked in v2 (below).

## v2 (2026-12-02, later run): clean-deck output + `chart_data`
Changes to the core card since v1: the deck comes first and working notes after; no `[DATA NEEDED]` in titles; a new `chart_data:` line so charts can be drawn from the model's own sourced values. Arm B was re-run on Haiku (`B2.md`) and blind-judged against the **same** arm A outputs with a fresh shuffle (`judge2/`; two Sonnet judges, 3 decks each). Every judge label was checked against the files' first lines.

| Deck | A | B (v1) | **B2 (v2)** | Judge preferred |
|---|---|---|---|---|
| GAO-08-941R | 9 | 14 | **15** | B2 |
| Kenya clean cooking | 8 | 15 | **15** | B2 |
| Bioplastic sorting | 10 | 15 | **15** | B2 |
| Ireland carbon budget | 9 | 13 | **13** | B2 |
| Mexico automotive | 8 | 14 | **14** | B2 |
| PV circular economy | 9 | 14 | **14** | B2 |
| **Mean (out of 16)** | **8.8** | 14.2 | **14.3** | **B2 6/6** |

A's scores come from the v2 judges and vary by ±1 from v1 (same files, different judge run): a rough measure of judge noise.

| Criterion (0–2, mean of 6) | A | B (v1) | **B2** |
|---|---|---|---|
| So-what / governing thought | 0.3 | 2.0 | **2.0** |
| Storyline logic | 1.0 | 2.0 | **2.0** |
| Action titles | 1.0 | 1.8 | **2.0** |
| Evidence and charts | 1.0 | 1.7 | 1.7 |
| Number integrity | 1.8 | 2.0 | 1.7 |
| Honesty | 1.7 | 1.7 | 1.7 |
| Decision / ask | 1.0 | 2.0 | **2.0** |
| Board usability | 1.0 | 1.0 | **1.3** |

Invented numbers: A 1 (Mexico month attribution, found again), B2 **0**. Arithmetic errors: A 1 (trivial rounding), B2 0.

**What v2 changed**
- **Usability improved, but only partly** (1.0 → 1.3). It reached 2/2 on Ireland and PV; on the other four the judges still found the decks dense.
- **Titles reached 2.0.** With placeholders banned from titles, every title was a quantified conclusion.
- **Charts are now drawable.** Haiku wrote 10 usable `chart_data` lines across the 6 decks: bar, column, line, waterfall and slope. 9 used only sourced values (data labels or tables, checked by hand). **One broke the rule:** on PV, Haiku read approximate kerf values off a chart image. It labelled them "approximate, ±2 kt", but the rule says not to estimate from images, and the self-run Gate B didn't catch it. That chart isn't shown in the gallery.
- **Number integrity dipped on two decks** (Ireland, PV). There, arm A caught contradictions that B2 missed: demand rising after 2040, and slurry recycling described as both current and uneconomic. Run-to-run variance in which errors a cheap model notices is real; v1's B had caught the Kenya contradiction that A missed.

## v3 (2026-12-03): seven checker hats
The core card now folds 7 checkers (editor, title, content, quant, fact, chart, format) into its 3 gates, with blocking/fix/polish severity and lessons. Same 6 decks, same prompt, Haiku. **This time one blind Sonnet judge scored A, B2 and B3 side by side** (labels X/Y/Z shuffled; mapping verified by each file's first title), so B2 and B3 are compared by the same judge in the same pass. Judge files: `runs/judge3-batch1.md`, `runs/judge3-batch2.md`.

| Deck | A | B2 (v2 card) | **B3 (v3 card)** | Ranked first |
|---|---|---|---|---|
| GAO | 9 | **15** | 14 | B2 |
| Kenya | 9 | 15 | **15** | B2 (tie on score) |
| Bioplastic | 9 | 15 | **15** | B3 (tie on score) |
| Ireland | 9 | 11 | **14** | B3 |
| Mexico | 7 | 13 | **15** | B3 |
| PV | 9 | 13 | **14** | B3 |
| **Mean** | **8.7** | **13.7** | **14.5** | B3 4/6 |

| Criterion (mean /2) | A | B2 | B3 |
|---|---|---|---|
| So-what | 0.0 | 2.0 | 1.8 |
| Storyline | 1.0 | 1.8 | 1.8 |
| Titles | 1.0 | 1.8 | 2.0 |
| Evidence and charts | 1.0 | 1.5 | 1.7 |
| **Numbers** | 1.8 | 1.7 | **2.0** |
| **Honesty** | 1.8 | 1.5 | **2.0** |
| Ask | 1.0 | 2.0 | 2.0 |
| Usability | 1.0 | 1.3 | 1.2 |

Invented numbers: A 1 (a month attribution on Mexico), B2 0, B3 0. Arithmetic errors: A 1, B2 0, B3 0.

What changed:
- **The fact hat fixed the v2 failure.** On PV, B3 refused to read kerf values off the chart image (B2 had used eyeballed values), caught that the 2020 column is cumulative, and marked 2017 claims UNVERIFIED.
- **Number integrity and honesty both reached 2.0**, recovering the v2 dip. On Ireland, B3 corrected the unsupported "energy demand falls" claim, which B2 repeated; B2 also asserted "less costly" in its title.
- **Usability did not improve** (1.3 → 1.2). B3 scored 1/2 on five of six decks. Against B2 it fell on Bioplastic and PV and rose on Mexico. The extra checks make output more correct, not shorter.
- **B2's scores are lower here than in the v2 judging** (13.7 vs 14.3, mostly Ireland 13 → 11). That's judge variance, which is why B2 and B3 were scored together this time.
- **Read the +0.8 cautiously.** Each deck had one run, and B2 alone moved 0.6 between two judgings. The supportable claim is that v3 is **no worse than v2**, and that the PV image-read failure did not recur in this run.
- Decision: **adopt the v3 card** (B3 ≥ B2 on the mean and on 5 of 6 decks).
- **What this run did *not* test:** the 7 checkers running as separate subagents, the merge across them, and lessons carried into a second deck. Each B3 run was one model following the single-file card. Some B3 outputs report fix rounds: PV used 2 rounds at Gate B; Kenya, Ireland and PV each used 1 round at Gate A. All 6 emitted a Lessons block.

Checker evals (Haiku, one run each, `maintainer/evals/`): every planted defect was caught (02: 6/6, 04: 7/7, 06: 5/5, 07: 5/5, 08: 5/5, 09: 6/6). The weakness is **severity inflation**: Haiku marks too much as blocking (case 04: 21 blocking findings; case 08 blocked 2 of the 3 titles that should pass; case 09 blocked a missing `highlight=`). On a real loop that would burn fix rounds. Logged as L5 in [../LESSONS.md](../LESSONS.md).

## v4 (2026-12-03): misleading-only blocking + streamlined main deck
Two owner-approved rules (L5, L6): block only if the board could be misled; the main deck is the exec summary, one slide per key point and the ask (normally 5–7), and the rest goes to an appendix. Same 6 decks, same prompt, Haiku (same subagent setup and advisor caveat as above). Blind B3 vs B4, same rubric, one Sonnet judge per batch; labels verified by first titles. Judge files: `runs/judge4-batch1.md`, `runs/judge4-batch2.md`.

| Deck | B3 | **B4** | Main-deck slides B3 → B4 | Preferred |
|---|---|---|---|---|
| GAO | 15 | 15 | 6 → 5 | tie |
| Kenya | 12 | **15** | 6 → 6 | B4 |
| Bioplastic | **15** | 14 | 6 → 6 | B3 (B4 title sum omits €3.7M contingency) |
| Ireland | **15** | 14 | 6 → 6 | B3 (but B3 has 1 invented trend claim) |
| Mexico | 13 | **16** | 5 → 6 (+2 appendix) | B4 |
| PV | 14 | **15** | 7 → 5 (+1 appendix) | B4 |
| **Mean** | **14.0** | **14.8** | 6.0 → 5.7 | B4 3, B3 2, tie 1 |

- **Usability was 1.5 for both** in this head-to-head. The main decks got only slightly shorter (6.0 → 5.7 slides), and appendices appeared on 4 of 6 decks. The length rule moved detail out but didn't change usability scores yet.
- Invented numbers: B3 1, B4 0. Arithmetic errors: B3 0, B4 1 (a title sum missing the contingency line).
- Decision: **keep v4** (B4 ≥ B3 on the mean, no rule regressions). With one run per deck and ±1–3 judge swings per deck, treat this as "no worse", not a proven gain.
- Evals re-run after the rule change (r2, `maintainer/evals/results-2026-12-03/r2/`): recall stayed 100% (04: 7/7, 07: 5/5, 08: 5/5, 09: 6/6). Blocking findings fell: 07 3 → 1, 09 6 → 2 (exactly the key), 08 7 → 5 (2 borderline titles, key revised), 04 21 → 18 (one stale card line, since fixed, plus repeats across gates, now a report-once rule).

## Caveats
- **Sample size:** n = 6 decks, with one run per arm per version. This is directional, not statistically conclusive.
- **Judge and models:** the judge is from the same model family (Claude). There are no non-Claude models yet.
- **Imperfect blinding:** outputs were shuffled into X/Y and the word "Quartermaster" was removed, but B's structure (gates, ledgers) is recognisable. Judges were told not to reward length or process notes.
- **Judge label swap:** on the Ireland deck, the judge swapped the X and Y labels in its write-up. Scores were assigned by matching its descriptions to the file contents.
- **Prompt:** the baseline prompt ("Improve this deck so it's board-ready") doesn't ask for an exec summary or a decision. Supplying that structure is the pack's purpose, so the comparison measures the pack's value, not prompt-engineering skill.

## Reproduce
See [README.md](README.md). Raw inputs, outputs and blinded judge files are in `runs/<deck>/`.

## Loop run 1: the real multi-agent loop, end to end (2026-12-03)

**Setup.**
- Each builder and checker ran as its own Haiku subagent with fresh context. Each was told to read only its agent file and not to use the advisor tool.
- The orchestrator (Opus) merged findings, ruled on conflicts and ran fix rounds, following `agents/quartermaster.md`.
- Deck 1 was GAO-08-941R, started with no lessons. Deck 2 was Kenya clean cooking, started from the `deck-lessons.md` that deck 1 wrote.
- Files are in `loop-runs/`. These decks were not blind-judged; this run tests the process, not deck quality.

**Blocking findings per round (rounds 1 → 2 → 3; a fix round runs between rounds):**

| Gate | GAO (no lessons) | Kenya (with GAO's lessons) |
|---|---|---|
| A: story | 6 → 1 → **0, PASS** | 3 → 3 → **2, FAIL**: stopped at the 2-round cap and handed to the user |
| B: words + evidence | content 0; evidence 3 → 1 → **0, PASS** | not reached |
| C: polish | **0, PASS** (11 fix rows applied once) | not reached |
| Final re-check (titles changed in C) | 0 blocking | n/a |

**What the loop caught that a single pass would have missed (GAO):**
- Four titles stated FY2006–07 findings in the present tense.
- A "so gaps lie in process" non-sequitur.
- Speaker notes that reversed which phase the Navy's 17-month figure leaves out.
- A source line misdescribing page 6 of the source.

**What the lessons did (n = 1 pair, different decks, so this is suggestive only):**
- **Worked:** the stale-data class went from 4 blocking titles to 0; every Kenya title was dated.
- **Did not work:** the lesson "every 'so' must be proven on the slide" failed. The Kenya builder added a new "so switching fuels is the lever" while fixing round 1. When told to drop it, it softened the phrase to "candidate lever" instead, and the clause was still blocking in round 3.
- **Partly worked:** the "is it still true / what does it cost" question was still flagged, but as `fix` rather than blocking.

**Process bugs found:**
1. Checkers wrote `FAIL` with zero blocking rows. Fixed: the verdict line in all 7 checkers now says "FAIL only if at least one row is `blocking`" (L8).
2. The fact checker blocked a correct fix of the source's own arithmetic (40.7% vs "over 41 percent"). The orchestrator overruled it; a CORRECTED status is proposed (L7).
3. The builder softens instead of deleting when a fix says "drop". A rule is proposed (L9).
4. Checkers conflicted (title-checker rewrite kept a clause the editor flagged). The precedence rule resolved it as designed.

**Cost:**
- About 40 Haiku subagent calls in total: GAO 25, Kenya 9 before it stopped.
- GAO used 2 fix rounds at Gate A, 2 at Gate B and 1 at Gate C.

## v5: clean cheapest-model run, no advisor (2026-12-03)

**Why.** Every earlier Haiku run (arms A, B–B4, evals and the loop agents) had access to an `advisor` tool backed by a stronger model. This run removes it, so "works on the cheapest model" can be claimed honestly.

**Setup.**
- Model: `claude -p --model haiku` (claude-haiku-5-5), with `CLAUDE_CODE_DISABLE_ADVISOR_TOOL=1`, `--tools Read`, and no MCP servers.
- Runs started in an empty folder outside the repo, holding only each deck's `input.md` and images (plus a copy of `QUARTERMASTER.md` for the card arm).
- Prompts are the same as `run.py` (arm A: the task only; card arm: "Read QUARTERMASTER.md and follow its process…").
- Every transcript was checked: zero advisor calls; arm A read only `input.md` and images; the card arm also read only `QUARTERMASTER.md`.
- Cost: about $0.01 per run.
- Script: `clean-run.sh`.

**Judging.**
- Blind Sonnet judges, same rubric.
- Labels shuffled (mapping in `runs/judge5-mapping.json`) and verified by first titles.

**Results:**

| Measure | A (no card) | Current card |
|---|---|---|
| Mean score | **9.3 / 16** | **13.5 / 16** |
| Per deck (GAO, Kenya, PLA, Ireland, Mexico, PV) | 8, 8, 9, 10, 11, 10 | 14, 15, 15, 13, 13, 11 |
| Preferred | 0 | 5 (1 tie, PV) |
| Invented numbers | 0 | 0 |
| Arithmetic errors | 1 | 0 |

**Criteria totals** (6 decks × 2 = 12 max):

| Criterion | A | Card |
|---|---|---|
| So-what | 5 | 12 |
| Logic | 6 | 11 |
| Titles | 6 | 12 |
| Evidence | 7 | 9 |
| Numbers | 10 | 11 |
| Honesty | 12 | 9 |
| Ask | 4 | 11 |
| Usability | 6 | 6 |

**Reading.**
- The card's gain holds without the advisor: +4.2, against +5.8 in v3 with the advisor (8.7 vs 14.5, different judge run). The judge-run difference means the two gaps aren't directly comparable.
- The gains come from structure: so-what, titles, ask and logic.
- Two weak spots remain:
  - **Usability did not improve** (6 = 6). The card's decks run longer, with notes.
  - **Honesty fell** (12 → 9). The card arm sometimes writes a decision the source doesn't make, or keeps a weak claim, where arm A only annotates the original.
- PV tied, because the card arm's ask rested on unsound "waste rises after 2030" logic and missed a Spain data error that A caught.

**Method bug found (and fixed).**
- The first attempt ran inside the repo. Claude Code loaded `AGENTS.md` automatically, and arm A then read `QUARTERMASTER.md` in all 6 runs (so it was card vs card: 14.3 vs 14.8). Those results were discarded.
- **Rule: run bench arms from a folder outside the repo, and check each transcript's file reads.**


## v6: visual-first builder, judged on rendered slides (2026-12-03)
**Question:** does the visual-first card (spec v2: relationship → pattern → focal, a 30-word live budget, chart annotations) make slides land faster, without losing what v5 got right?

**Method:** the same 6 decks and the same clean method as v5:
- **Builder runs:** Haiku, run from a folder outside the repo, advisor disabled, Read tool only. Transcripts confirm each run read only `QUARTERMASTER.md`, `input.md` and the 5 slide images (about $0.02 per deck).
- **Rendering:** both arms' specs were drawn by `render/render_deck.py`. For v5, that is the v5 card's outputs, unchanged.
- **Judging:** a blind Sonnet judge saw the original deck, both specs and both sets of rendered PNGs, in random X/Y order. It scored them with [judge-rubric-v6.md](judge-rubric-v6.md): the v5 rubric plus **criterion 9, "3-second glance"**, scored on the rendered slides (max 18).
- **Files:** outputs in `runs/<deck>/C6-clean.md`; judge outputs in `runs/judge6-r1.md`, `-r2.md` and `-r3.md`; the X/Y mapping in `runs/judge6-mapping.json`.

**Three judge runs. Only run 3 is a fair comparison.** All three runs judged the same specs.
- **Run 1** exposed renderer bugs that made v6 slides look broken:
  - long sentences set at proof size;
  - a literal "none" box;
  - short labels not matching the data;
  - a "no data" chart drawn as an error.
- **Run 2** fixed those, but v5 specs (v1 format: `layout`/`body`, no `pattern:`) were still drawn as text, even where they carried `chart_data`. **That handicapped v5.**
- **Run 3** draws v1 specs that have chart values as charts, with their callout beside them. It also fixes three `chart_data` key collisions (`Total=` and `ref=` in v1 charts, `metric=`) and a rounding bug that showed a 15.8 target line as "16". In run 3, 14 v5 slides render as charts.

| Deck | Run 1 v5 / v6 | Run 2 v5 / v6 | **Run 3 v5** | **Run 3 v6** | Run 3 preferred |
|---|---|---|---|---|---|
| GAO ADA briefing | 11 / 14 | 13 / 17 | 14 | **17** | v6 |
| Kenya clean cooking | 12 / 11 | 13 / 11 | 13 | 13 | v5 |
| Bioplastic sorting | 14 / 14 | 14 / 13 | **15** | 12 | v5 |
| Ireland carbon budgets | 13 / 9 | 11 / 13 | 12 | **14** | v6 |
| Mexico auto market | 14 / 12 | 13 / 14 | 14 | **16** | v6 |
| PV circular economy | 10 / 14 | 12 / 14 | 11 | **15** | v6 |
| **Mean (/18)** | 12.3 / 12.3 | 12.7 / 13.7 | **13.2** | **14.5** | **v6 4/6** |

Run 3 criterion means (/2):

| | So-what | Logic | Titles | Evidence | Numbers | Honesty | Ask | Usability | **Glance** |
|---|---|---|---|---|---|---|---|---|---|
| v5 | 2.0 | 1.7 | 1.5 | 1.0 | **1.8** | **2.0** | 1.5 | 1.0 | 0.7 |
| v6 | 2.0 | 1.7 | 1.7 | 1.3 | **1.3** | **1.7** | 1.7 | 1.7 | **1.5** |

Spec-level measures (main-deck slides, no judge involved):

| | v5 | v6 |
|---|---|---|
| Main-deck slides | 37 | 31 |
| Words of running text per slide (mean / median) | 45 / 47 | **33 / 33** |
| Slides within the 30-word live budget | 6 / 37 | 12 / 31 |
| Slides with a visual (chart or non-text pattern) | 12 / 37 (32%) | **23 / 31 (74%)** |
| Slides with a drawable chart | 12 | 6 |
| Invented numbers (judge) | 0 | 0 |

**What improved:**
- Slides became more visual (32% → 74%) and shorter (45 → 33 words).
- They were faster to read: glance rose 0.7 → 1.5 and usability 1.0 → 1.7.
- Decks got shorter (37 → 31 main slides).

The judges' reasons name the target line, big numbers and one-accent pillars.

**What got worse. These must be fixed before calling v6 a win; the owner decides whether to keep it:**
1. **Honesty fell 2.0 → 1.7.** It dropped on Kenya in all three runs. On Kenya, v6 kept the source's "e-cooking and ethanol are best" claim in a title, though the model's own mix contradicts it, and put the unquantified "poor households" claim in another title. It also dropped on Ireland in runs 2 and 3 ("modelled" vs "will"). The pattern is that compressing a slide to short labels drops the qualifier. Logged as **L10** (proposed).
2. **Numbers fell 1.8 → 1.3.** There was one arithmetic slip in Mexico's ledger (€27,389 should be €27,383) and one off-by-one in Bioplastic's. Bioplastic's headline also quoted €36.9M before contingency, while the ask uses €40.5M.
3. **Fewer real charts (12 → 6).** Some number comparisons became pillars or big numbers. Pillars are over-used as the exec-summary default (11 of 31 slides). Logged as **L11** (proposed).
4. **Still over budget.** 19 of 31 v6 main slides exceed 30 words, with pillars and text rows the worst. The renderer now warns, and shrinks to fit like PowerPoint's autofit.

**Caveats:**
- One judge model. Scores for the *same* v5 specs moved by up to ±2 between runs, so per-deck differences of 1–2 points are noise.
- Blinding is imperfect: v6 specs carry `pattern:` lines.
- Our renderer still lacks some forms (scatter, Gantt), and v1 specs drawn by it may look worse than a human would build them in PowerPoint.


## v7: today's pack, 2 builds per deck (2026-12-08)
**Question:** what does the current pack (v6 plus design rules and themes, chart-craft and taste rules, the editor's "already known" check, the new renderer and the number trace) score on the same 6 decks?

**Method:** the same clean method as v5 and v6.
- **Builds:** Haiku, run from a folder outside the repo holding a copy of today's pack (`git archive`, without `maintainer/`), advisor off, Read tool only, **2 builds per deck**. Each build read only `QUARTERMASTER.md`, `input.md` and the 5 slide images. About $0.02 a build.
- **Comparisons**, each judged blind by Sonnet with X/Y shuffled ([mapping](runs/judge7-mapping.json)):
  1. v7 build 1 vs **no pack** (`A-clean.md`, the v5 no-pack outputs), text only, v5 rubric (/16). Comparable to v5's 13.5 vs 9.3.
  2. v7 build 1 and build 2, each vs **v6** (`C6-clean.md`), both rendered by **today's** `render/render_deck.py`, v6 rubric (/18).
- **Files:** `runs/<deck>/C7-clean.md` (build 1) and `C7b-clean.md` (build 2); judge outputs `runs/judge7-np.md`, `judge7-v6a.md`, `judge7-v6b.md`. Judging cost about $6.
- **What the builders could use:** with the Read tool only, builders follow the written process. They cannot run the renderer, lint or number trace; we rendered their specs afterwards for judging.
- **Rerun:** in the first attempt, `input.md` listed images by repo path (`maintainer/bench/runs/...`), so 5 of 12 builds could not open them and built from text alone. Those 5 were rebuilt with deck-relative paths and all judging was redone. The first-attempt files are not used. **Bench folders must rewrite image paths to be relative to the build folder.**

### Results
| Deck | v7 vs no pack (/16) | v7 build 1 vs v6 (/18) | v7 build 2 vs v6 (/18) |
|---|---|---|---|
| GAO ADA briefing | 13 vs 11 | 10 vs **16** | 12 vs **17** |
| Kenya clean cooking | 14 vs 8 | 14 vs 14 | **16** vs 11 |
| Bioplastic sorting | 16 vs 7 | 11 vs **14** | 15 vs 16 |
| Ireland carbon budgets | 14 vs 8 | **15** vs 8 | **15** vs 12 |
| Mexico auto market | 14 vs 11 | 15 vs 15 | **17** vs 14 |
| PV circular economy | 14 vs 9 | 12 vs **15** | **14** vs 12 |
| **Mean** | **14.2 vs 9.0** | 12.8 vs 13.7 | 14.8 vs 13.7 |
| Preferred | v7 6 of 6 | v6 4 of 6 | v7 4 of 6 |

Criterion means vs v6 (/2, average of both v7 builds; v6 averaged over both judge runs):

| | So-what | Logic | Titles | Evidence | Numbers | Honesty | Ask | Usability | Glance |
|---|---|---|---|---|---|---|---|---|---|
| v7 | 1.9 | 1.7 | **1.75** | 1.1 | 1.75 | 1.75 | 1.7 | 1.25 | 1.0 |
| v6 | 1.75 | 1.75 | 1.17 | 1.33 | 1.67 | 1.67 | 1.6 | 1.6 | 1.17 |

### What it means
- **Against no pack, the pack's lead held and grew:** +5.2 of 16 (v5: +4.2), preferred on every deck. Different judge runs, so read this as "at least as good as v5", not as a precise gain.
- **Against v6, it is a tie.** The two v7 builds differ by 2.0 points on average, more than the gap to v6. Titles improved (1.17 → 1.75). Evidence, usability and glance did not.
- **The losses are mostly render failures.** 6 of 74 rendered v7 slides hit an error path in the renderer, against 0 for v6, and judges cite them in most v7 losses:
  - an image path that does not exist next to the deck (2), or carries a description (`slide-4.png (upper right)`, `source p.9 chart`) (2);
  - a negative value in a share-only pattern (`-1.4%`) (1);
  - a panel with two kinds of mini-visual (1).

  Haiku also wrote text rows as `Label: text` rather than `row: Label | text`, which renders as a narrow column. The newer patterns (source images, panels) give Haiku more ways to write a spec the renderer refuses.
- **v6's own score moved** from 14.5 (run 3, December 3 renderer) to 13.7 here (today's renderer, new judge runs): judge noise and renderer changes, so compare only within a run.

### Re-judge after fixing the bench and the renderer (same builds, same day)
A side-by-side of the GAO deck showed that part of the first result was ours, not the pack's:
- **Bench mistake.** The judge folders lacked the decks' source images, so two correct image references (GAO, PV) drew as "image not found". `render_for_judge.py` now puts them where the specs expect.
- **Renderer bug.** The parser only knew `### Slide n` headings. Builds that wrote `### Appendix A1` lost their appendix, and the appendix fields overwrote the last main slide, usually the ask. Any later heading (`## Presenter note`) could also spill into the last slide. Rendered slides went from 74 to 99 for v7, and from 66 to 82 for v6.
- **Renderer fallbacks** (approved as next step 1 below): words after an image file name are a note; a missing image draws a labelled placeholder; `row | a | b` reads as `row: a | b`; a signed % in a panel stat is a change, not a share.

Both arms were re-rendered with the fixed renderer and re-judged blind with the same X/Y mapping ([v6a](runs/judge7r-v6a.md), [v6b](runs/judge7r-v6b.md)). About $3.

| Deck | v7 build 1 vs v6 (/18) | v7 build 2 vs v6 (/18) |
|---|---|---|
| GAO ADA briefing | 14 vs **16** | 13 vs **18** |
| Kenya clean cooking | **15** vs 13 | **16** vs 13 |
| Bioplastic sorting | 13 vs **15** | 15 vs **16** |
| Ireland carbon budgets | **14** vs 9 | **15** vs 11 |
| Mexico auto market | **16** vs 14 | **15** vs 12 |
| PV circular economy | 14 vs **16** | **17** vs 14 |
| **Mean** | **14.3** vs 13.8 | **15.2** vs 14.0 |
| Preferred | 3 of 6 each | v7 4 of 6 |

| | So-what | Logic | Titles | Evidence | Numbers | Honesty | Ask | Usability | Glance |
|---|---|---|---|---|---|---|---|---|---|
| v7 | **2.0** | **1.92** | **1.83** | 1.25 | **1.92** | 1.83 | **1.75** | 1.17 | 1.08 |
| v6 | 1.67 | 1.67 | 1.33 | 1.5 | 1.58 | 1.75 | 1.5 | 1.58 | 1.33 |

- **v7 now leads v6 in both builds** (+0.5 and +1.2; 14.8 vs 13.9 overall, preferred 7 of 12). Still a small gap for one judge per pair, but the direction held in both builds.
- **v7 is better at the argument** (so-what, logic, titles, numbers, ask) and **worse at the look** (evidence and charts, usability, glance). Judges cite tiny thumbnails of source pages, text-heavy slides and banners that repeat the title.
- **GAO is still a v7 loss** (14 vs 16, 13 vs 18), now for content: the opening title states a decision GAO never made.
- **Still not drawn:** 2 v7 slides with two kinds of mini-visual in one panel (a real spec error) and 1 image placeholder (`source p.9 chart`, no file named). v6: 0.

### Next (after the re-judge)
1. Teach the builder that a source-page thumbnail is unreadable at slide size: crop to the chart, or redraw it from printed values.
2. Glance and usability: fewer text-only slides; banners must not repeat the title.

### Next (as first written)
1. Make the renderer degrade instead of refusing: strip a description after an image path; show a captioned placeholder when the image is missing; accept `Label: text` rows; draw a negative share as a plain stat.
2. Re-render the same v7 builds and re-judge them against v6 (about $3). That isolates the renderer fix from build noise.


## v8: look rules (2026-12-08)
**Change (one thing):** three rules from the v7 re-judge, where judges marked v7 down on evidence, usability and glance:
- an image must be readable at its drawn size (a whole report page is not: redraw its chart or quote it);
- at most one words-only main slide; pillars carry a number as proof;
- a `top:` banner adds base or scope, never repeats the title.

Also in lint (L9 thumbnail, L10 banner repeats title, L11 words-only slides), which Read-only bench builders cannot run, so the gain below comes from the written rules alone.

**Method:** 2 new clean Haiku builds per deck (`C8-clean.md`, `C8b-clean.md`), each judged blind against the matching v7 build (`C7`, `C7b`), both rendered with source images by today's renderer, rubric v6 (/18). [mapping](runs/judge8-mapping.json), [build 1](runs/judge8-a.md), [build 2](runs/judge8-b.md). Builds about $0.23, judging about $3.

**Decision rule, set before scoring:** keep if v8 ≥ v7 overall and evidence, usability or glance rise without honesty falling.

| Deck | v8 build 1 vs v7 | v8 build 2 vs v7 |
|---|---|---|
| GAO ADA briefing | **17** vs 13 | **15** vs 12 |
| Kenya clean cooking | **15** vs 13 | **18** vs 15 |
| Bioplastic sorting | **18** vs 14 | 15 vs **15** (v7 preferred) |
| Ireland carbon budgets | 10 vs **15** | **13** vs 13 (v8 preferred) |
| Mexico auto market | **15** vs 14 | **17** vs 13 |
| PV circular economy | **17** vs 13 | 13 vs **15** |
| **Mean** | **15.3** vs 13.7 | **15.2** vs 13.8 |
| Preferred | v8 5 of 6 | v8 4 of 6 |

| | So-what | Logic | Titles | Evidence | Numbers | Honesty | Ask | Usability | Glance |
|---|---|---|---|---|---|---|---|---|---|
| v8 | 1.83 | 1.58 | **1.75** | **1.5** | 1.75 | 1.92 | 1.75 | **1.67** | **1.5** |
| v7 | 1.75 | 1.58 | 1.5 | 1.33 | **1.92** | 1.92 | 1.67 | 1.17 | 0.92 |

**Decision: keep.** +1.5 overall, preferred 9 of 12; the three targeted criteria rose (glance +0.58, usability +0.5, evidence +0.17) and honesty held.
- **Watch:** numbers fell 1.92 → 1.75 (rounding carried into a headline; a sum slip). One PV build dropped its charts to look clean, and the judge preferred v7's charts.
- **GAO** now goes to v8 in both builds (17–13, 15–12).

## v9: the story owns each slide's meaning (2026-12-08)
Change: the storyline writes each slide's `title`, `so_what` and `show` (the one comparison the picture must make obvious). Builders copy them and only draw the picture; the chart idea is a hint; "→ back to storyline" when the source can't support it. Rule set before scoring: keep if the v9 mean ≥ v8 mean **and** v9 is preferred in ≥6 of 12. Same v8 builds as above, re-judged blind against new v9 builds with today's renderer.

| Deck | v9 build 1 vs v8 | v9 build 2 vs v8 |
|---|---|---|
| GAO ADA briefing | **16** vs 13 | 14 vs **15** |
| Kenya clean cooking | **14** vs 13 | 15 vs **16** |
| Bioplastic sorting | **17** vs 16 | 14 vs 13 (v8 preferred) |
| Ireland carbon budgets | 13 vs **14** | **13** vs 11 |
| Mexico auto market | **17** vs 13 | 15 vs **17** |
| PV circular economy | **17** vs 15 | 12 vs **18** |
| **Mean** | **15.7** vs 14.0 | 13.8 vs **15.0** |
| Preferred | v9 5 of 6 | v9 1 of 6 |

| | So-what | Logic | Titles | Evidence | Numbers | Honesty | Ask | Usability | Glance |
|---|---|---|---|---|---|---|---|---|---|
| v9 | **2.0** | 1.58 | **1.92** | 1.08 | 1.75 | 1.67 | **1.83** | **1.67** | 1.25 |
| v8 | 1.83 | 1.58 | 1.58 | **1.5** | **1.83** | **1.92** | 1.67 | 1.25 | **1.33** |

**Decision: keep, by the narrowest margin** (14.75 vs 14.5; preferred 6 of 12). So-what, titles, ask and usability rose; evidence (−0.42) and honesty (−0.25) fell.
- **Watch:** v9 lost evidence on 5 of 12 decks for mixed reasons (one PV chart plotted summed values that contradict its title; unhighlighted charts; a point proved only by quotation). Two v9 slides failed to render (spec slips).
- **Noise:** the same v8 builds scored 15.3 against v7 and 14.5 here, and v9 won build 1 by 1.7 but lost build 2 by 1.2. Two builds per deck can't separate a change this small; run 3 before the next keep.

## Regression cases, baseline (2026-12-09)
Five slide issues became cases in `cases/`: the owner's Kenya slide 3 review, plus four of v9's evidence losses from the bench judge. They were run on the existing v9 builds (2 per deck), with the renderer fixed. The rule, set before scoring: a case passes when every check passes in at least 2 of 3 builds (2 of 2 here).

| Case | Kind | v9, old renderer | v9, renderer fixed |
|---|---|---|---|
| gao-s3 (highlight matched no bar; one build never rendered) | renderer | 0/2 | **2/2, locked** |
| bioplastic-s3 (negative values not drawn) | renderer | 0/2 | **2/2, locked** |
| solar-s2 (chart summed values) | renderer + build | 0/2 | 1/2: build 1 chose big numbers with an unprinted figure |
| solar-s5 (claim proved only by a quote) | story | 1/2 | 1/2 |
| kenya-s3 (two big numbers hide the gap and its cause) | story + chart | 0/2 | 0/2 |

The "old renderer" column comes from the bench judge's notes, not a rerun. Three of v9's five evidence losses were renderer bugs, not the story. The open cases need pack rules (owner approval): a gap between two values is a chart with the gap marked, plus what the metric means and what drives it; and a quote never proves a claim alone.

## v10: dropped at the case test (2026-12-09)
**Change tried:**
- two values whose gap is the point become a column or bar chart with the gap marked, never two big numbers (the chooser's old row, "one number that matters → avoid a chart of 2 points", pushed builders to big numbers);
- every gain, gap or change says what the metric means and what drives it;
- a quote never proves a main-slide claim alone.

**Rule** (set before any build or score): Kenya s3 and solar s5 must pass (≥2 of 3 builds), and the locked cases must hold. Only then run the full bench (v10 vs v9, 6 decks × 3 builds).

| Case | v9 | v10 |
|---|---|---|
| solar-s5 (quote-only) | 1/2 | **3/3** |
| solar-s2 | 1/2 | 2/3 |
| gao-s3 (locked) | 2/2 | 2/3 |
| bioplastic-s3 (locked) | 2/2 | 2/3 |
| kenya-s3 | 0/2 | **0/3** |

**Verdict: DROP.** Kenya is a required target, so the pack text was reverted and the full bench was not run.

**Notes:**
- **Renderer bugs:** the first scoring hit two renderer bugs from this session's fixes: a line chart's x-point highlight was refused, and a bracket named "KNCTS" for the bar "KNCTS-based mix". Both are fixed. The scores above are a re-score of the same builds, with no new builds.
- **Kenya:** v10 moved the picture. 2 of 3 builds drew a column chart with a bracket, against none before. But they bracketed the deaths gap (+36%), not the USD gap. No build put the driver (LPG 89 vs 50) on the slide; one left it in the speaker notes.
- **Next try:**
  - the driver must be on the slide itself, checked at Gate C;
  - keep v10's chart and quote rules;
  - reword the Kenya case before scoring, so that either gap (USD or deaths) counts as "marked".

The v10 text is kept as a patch in the maintainer's scratch folder.

## v11: dropped at the case test (2026-12-09)
**Change tried:** v10's rules, plus "the driver goes on the slide itself, never only in the notes", checked at Gate C.

**Kenya case reworded before scoring:** either gap counts (USD or deaths), and the driver must be on the slide itself. The rule was otherwise the same as v10's.

| Case | v9 | v10 | v11 |
|---|---|---|---|
| solar-s5 | 1/2 | 3/3 | 3/3 |
| gao-s3 (locked) | 2/2 | 2/3 | 2/3 |
| bioplastic-s3 (locked) | 2/2 | 2/3 | 1/3 |
| solar-s2 | 1/2 | 2/3 | 1/3 |
| kenya-s3 | 0/2 | 0/3 | **0/3** |

**Verdict: DROP.** The pack text was reverted.

**Kenya:** all 3 builds drew bars, against 0/2 in v9. But builds 1 and 2 left the gap unmarked, and build 3 left the driver off the slide.

**Lesson:** prose rules move Haiku partway, and each build still skips one piece. The next attempt should be a code check that sends the slide back (Gate B), not more text.

**Renderer changes:**
- Two v11 charts were lost because the renderer refused a free-text highlight ("2040 (slope 5.4)"). The renderer now draws the chart without the highlight and prints a warning.
- The judge harness now reads only the judge's first JSON object.

## v12 and v13: a code check at Gate B, dropped at the case test (2026-12-09)
**Change tried:**
- v11's rules, with the driver as a spec field (`driver:`, drawn under the picture as "Why: …");
- a code check, `render/check_story.py`, flags five problems: S1 a gap drawn as big numbers, S2 a gap chart with no `diff=`, S3 no driver, S4 a quote as the only proof, S5 a highlight or bracket the renderer would drop.

**Bench Gate B:** after the one-shot Haiku build, one Haiku fix call gets only the flagged slides, and they are spliced back in. The rules were written before each run.

**Renderer fixes found on the way** (kept, with tests; 110-slide snapshot unchanged):
- **Bar brackets:** a horizontal bar chart silently dropped `diff=`. This alone caused 2 of v11's 3 Kenya failures. A bar chart with `diff=` now draws as columns.
- **Either diff reading:** `diff=A>B:+36%` is now accepted in either reading ("from A to B" or "A is 36% above B"), whichever makes the stated sum check. Builders wrote both.

| Case | v9 | v11 | v12 builds, before fix round | v12 (fix round) | v13 (S2 fixed) |
|---|---|---|---|---|---|
| kenya-s3 | 0/2 | 0/3 | **2/3** | 2/3 | **2/3** |
| solar-s5 | 1/2 | 3/3 | 3/3 | 3/3 | 3/3 |
| gao-s3 (locked) | 2/2 | 2/3 | 3/3 | **0/3** | 3/3 |
| bioplastic-s3 (locked) | 2/2 | 1/3 | 1/3 | 1/3 | **1/3** |
| solar-s2 | 1/2 | 1/3 | 1/3 | 1/3 | 0/3 |

**Verdict: DROP both.** The pack text was reverted and kept as a patch. `check_story.py` stays, but the pack doesn't call it.

**Why:**
- **v12:** S2 flagged bars drawn against a reference line. The fix round then bracketed the line's name, and every GAO chart failed to render. S2 now skips charts with `line=`.
- **v13:** bioplastic failed once on a chart the fix round broke (one round isn't enough to repair it), and once on a label fix of mine that put a positive value under the zero line. That label fix was reverted.

**Kenya first passed in this round**, 2 of 3, through the driver field plus the bar fix. In every case it passes, the drivers use printed values (LPG 89% vs 50%, ethanol 1% vs 30%).

**Lesson:** each of the last three rounds was sunk by the renderer or by the check, not by the pack text. Fix the renderer's silent failures before testing more pack rules.

## Why the renderer kept breaking, and the fix (2026-12-09)
**Measured, not guessed.** Every slide from 155 past builder decks (1,189 slides, benches 7–12) went through the renderer with `maintainer/bench/corpus.py`:
- **33 slides were refused** (an error box instead of a picture), about 1 deck in 5.
- **69 bar charts had lost their gap bracket**, with no warning, before today's bar fix.

| Cause | Refused | Example |
|---|---|---|
| Unknown keys parsed as data | 9 | `label=…`, `marker=Break-even:2.4`, `TIC=sub:36.86` |
| Pattern lines that don't fit the pattern (error box) | 8 | panels with one panel, evidence with no quote |
| A bracket to a reference line, not a bar | 5 | `diff=Standard>Army:+17.2` |
| One wrong bracket or total refused the whole chart | 4 | `diff=Labour>Maintenance:+0.42` (the data gives 0.41) |
| Shape mismatches and crashes | 7 | `stacked100` of one bar with no `x=`; a comma inside `x=(…)` crashed a line chart |

**Root causes:**
1. **The input format was strict and loose in the wrong places.** It was loose where it mattered: unknown keys became data. It was strict where it should forgive: one bad bracket killed the chart.
2. **Each chart type had its own annotation code**, so support was patchy and failures were silent: the `diff=` drops on bars, crashes on lines.
3. **Builders never see the renderer.** The first feedback came from a judge looking at a picture, one bug at a time.
4. **The renderer was tested on the wrong inputs.** The 110-slide snapshot holds specs written to suit it. Three of this session's bugs were mine, from changing strictness without running real builder output.

**Fixes (all with tests):**
- The parser ignores keys that hold no number, with a warning.
- One name matcher serves every highlight, bracket and reference.
- A bracket can point at a reference line; it draws a gap marker beside the bar.
- A bracket or total that doesn't check is dropped, never drawn. This applies to Vega charts too.
- A waterfall subtotal can state its value (`sub:36.86`, checked), and a stated end total is accepted.
- A list's commas inside brackets don't split it.
- A one-bar stacked chart needs no `x=`.
- A text pattern that doesn't fit is drawn as text rows.
- Line-chart value labels are placed by checking candidates. The checks, worst first:
  1. never on the wrong side of zero;
  2. never cut off;
  3. never on another label;
  4. never nearer another point than their own;
  5. never touching the line.
  A crowded chart gets a second row.
- The story check (S5) reports every drop.

**Result on the same corpus: 33 refused → 0.** Every drop is named in a warning. In the 110-slide snapshot, 2 slides changed, both better: an error box became text rows, and line labels no longer collide.

## v14: v12's pack text on the fixed renderer, fresh builds (2026-12-09)
**Setup:** rule written first; 18 new Haiku builds, then the one-round Gate B fix; nothing tuned after seeing them.

| Case | v12 text on earlier builds (v13) | v14 (fresh builds) |
|---|---|---|
| gao-s3 (locked) | 3/3 | **3/3** |
| bioplastic-s3 (locked) | 1/3 | **2/3** |
| kenya-s3 | 2/3 | **1/3** |
| solar-s5 | 3/3 | **1/3** |
| solar-s2 | 0/3 | 1/3 |

**Verdict: DROP**, since Kenya and solar-s5 are required. The pack text stays at v9.

**The renderer is no longer the failure.** Both locked cases held. On the fresh builds the corpus check refused 1 slide of 126, a new slip: `6.4×` as a value. That's now fixed, and the number reader takes any unit after one number. Corpus: 0 refused out of 1,315 slides; the snapshot is unchanged.

**The case test itself is too noisy to decide pack changes.** The same pack text on two independent sets of 3 builds gave:
- Kenya: 2/3, then 1/3 (3 of 6 pooled);
- solar-s5: 3/3, then 1/3 (4 of 6 pooled).

With 3 builds, "passes ≥2 of 3" can't tell a 50% slide from a 70% one. The failures that remain are story choices:
- Kenya: a build bracketed the emissions gap instead of the health gap; another gave no deaths figures.
- solar-s5: the [DATA NEEDED] risk sat in notes, not on the slide.

**Next:** decide pack changes on more builds, at least 6 per case deck, with a pass-rate threshold set beforehand. Or make the cases cheaper to run (rebuild only the case's slide), not more rules.

## v15: the larger case test, v14 text vs v9 text, 6 builds each (2026-12-09)
**Setup:** rule written first. 4 case decks × 6 builds per arm (24 new builds), scored with the same renderer and judge. The decision is on pooled passes over 5 cases (out of 30). `cases.py` now prints a 95% range for every pass rate and passes a case at two thirds of builds.

| Case | v9 (6 builds) | v14 (6 builds) |
|---|---|---|
| kenya-s3 | **0/6** (0–39%) | 2/6 (10–70%) |
| solar-s5 | 4/6 | 4/6 |
| solar-s2 | 2/6 | 3/6 |
| gao-s3 (locked) | 4/6 | 5/6 |
| bioplastic-s3 (locked) | 5/6 | **3/6** |
| **Pooled** | **15/30** | **17/30** |

**Verdict: DROP.** v14 leads by +2, not the +5 the rule needs, and bioplastic falls to 3/6. The pack text stays at v9.

**What the data says:**
- **v9 never passes Kenya.** Its builds draw panels, big numbers or tables. v14 sometimes charts the gap, but 2 of 6 builds still fell back to panels, and one bracketed the emissions gap.
- **Elsewhere v14 and v9 look the same within the noise.** The extra pack text isn't buying much beyond Kenya.
- **2 of v14's 3 bioplastic failures were a renderer gap:** column charts didn't label their zero line, while line charts did. Fixed, so both types label zero. Even counting both as passes, v14 would lead by +4, still short of +5.

**Corpus:** 0 refused of 1,502 slides. The snapshot is unchanged.

**What this means for pack changes:**
- **Prose has stopped helping:** four rounds of written rules (v10–v14) move one case and leave the rest within noise.
- **Kenya's real failure is the choice of picture.** The builder picks panels or big numbers for a two-value gap. That's a choice a code check can catch. It already does (S1), but only on the specs the fix round sees. Panels holding two compared figures aren't flagged yet.

## Regression matrix: every version re-scored together (2026-12-09)
Each version's saved builds re-scored on one day with one renderer and judge (`regress.py`), so only the pack text differs. The baseline is v9, the last kept version.

| Case | v9 | v10 | v11 | v12 | v13 | v14 |
|---|---|---|---|---|---|---|
| bioplastic-s3 (locked) | 5/6 | 3/3 | 2/3 | 2/3 | 2/3 | 5/6 |
| gao-s3 (locked) | 6/6 | 2/3 | 2/3 | 3/3 | 3/3 | 5/6 |
| kenya-s3 | 0/6 | 0/3 | 2/3 | 2/3 | 2/3 | 2/6 |
| solar-s2 | 2/6 | 2/3 | 2/3 | 1/3 | 0/3 | 3/6 |
| solar-s5 | 4/6 | 3/3 | 3/3 | 3/3 | 3/3 | 4/6 |
| **Pooled** | 17/30 | 10/15 | 11/15 | 11/15 | 10/15 | 19/30 |

**0 regressions.** No version slipped back on a fixed issue, and none beat v9 by more than the noise.

**Scoring is stable:** re-scoring the identical v15 builds changed 2 GAO verdicts on v9. On v14, bioplastic rose from 3/6 to 5/6 because column charts now label zero.

**Renderer:** appendix tables written as top-level `header:`/`row:` lines, outside `visual:`, used to draw as blank slides. That hit 139 slides across past builds, all appendix. They now draw, and tables of 12+ rows shrink their type to fit. Corpus: 0 refused. Snapshot: 8 of 110 changed, all appendix tables now drawn, each checked by eye.

## What makes the difference (2026-12-10)
Question: is it proven layouts (the vault of recipe slides) that make decks better, and should we collect more of them?

**Answer: no.** The vault keeps decks consistent and stops invented content, but it does not lift judge scores. What lifts them, in order:
1. **The story process** (governing thought, action titles, an honest ask): the first and largest lift (so-what 0.5 → 2.0, logic 1.0 → 2.0, ask 1.0 → 2.0).
2. **Every slide drawing cleanly** (the renderer and code checks with a fix round): the judges' most frequent complaint in every recent run.
3. **The right chart for the claim.**
4. **Variety.**

Written rules stopped paying after v9 (v10–v15 all tied it).

**The test.** The same recipe-first pack text (vault v2) was run three ways against today's pack (Sonnet builds, one Haiku fix round, blind Sonnet judges, rubric v7, both orders, 12 judgements each):

| Run | Builds | Renderer | Mean pref (vault +) | Vault charts /16 | Today's charts /16 |
|---|---|---|---|---|---|
| vault v2 | fresh | b4474da | −0.33 | 11.8 | 11.9 |
| re-render | **v2's builds, unchanged** | 23e90d2 | **+0.25** | 11.6 | 11.9 |
| vault v3 | fresh | 23e90d2 | 0.00 | 9.6 | 10.8 |

- **Only the drawing changed between rows 1 and 2.** The slide specs were identical, yet the preference moved +0.58. The renderer fixes behind it (whole timeline labels, real tables for the ask, gaps never drawn as headline figures) were all prompted by the judges' complaints about vault slides.
- **Recipe use was 100% in every run,** and it bought nothing on its own. Story scores were level across arms (v3 vault vs today: governing thought 3.0 vs 3.2, scepticism 3.4 vs 2.8, ask 2.75 vs 3.0, all out of 4).
- **v3 is neutral under the rule.** Preference was 0.00, below the +0.25 bar, and vault charts were lower (9.6 vs 10.8). The vault arm had 0 label collisions (today's arm had 11, all on one deck) and 0 leaks. Not adopted; this goes to the owner.
- **Where builders found no recipe** (from `vault.py gaps`, v2 + v3): "parallel evidence under one claim" 8 times, "ranked bars with two parts" 3 times. These are the recipes worth adding; nothing else showed a repeated gap.
- **New code checks from this round:**
  - S9: a placeholder in a headline figure, or 3+ placeholder cells;
  - S10: a text-rows line the pattern can't draw;
  - S8: also flags a chart slide with no values. That defect hit 29 of 406 main-slide charts in past builds and shipped one empty "Chart not drawn" box per arm in v3.

**Where to spend time:**
- **~60% renderer polish,** driven by real builder output: render bench specs, fix what breaks, add each failure as a test.
- **~25% code checks** with a fix round.
- **~15% vault, only where gaps repeat** (3+ times in the gap log). Do not collect reference slides in bulk.

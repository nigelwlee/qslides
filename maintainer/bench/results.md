# Bench results: real-world decks, Haiku, with vs without the Quartermaster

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

## Caveats
- **Sample size:** n = 6 decks, with one run per arm per version. This is directional, not statistically conclusive.
- **Judge and models:** the judge is from the same model family (Claude). There are no non-Claude models yet.
- **Imperfect blinding:** outputs were shuffled into X/Y and the word "Quartermaster" was removed, but B's structure (gates, ledgers) is recognisable. Judges were told not to reward length or process notes.
- **Judge label swap:** on the Ireland deck, the judge swapped the X and Y labels in its write-up. Scores were assigned by matching its descriptions to the file contents.
- **Prompt:** the baseline prompt ("Improve this deck so it's board-ready") doesn't ask for an exec summary or a decision. Supplying that structure is the pack's purpose, so the comparison measures the pack's value, not prompt-engineering skill.

## Reproduce
See [README.md](README.md). Raw inputs, outputs and blinded judge files are in `runs/<deck>/`.

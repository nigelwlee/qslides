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
- **Weakness (fixed after this run):** board usability scored 1/2 for both arms. B mixed gate verdicts and number ledgers into the deck and put `[DATA NEEDED]` inside titles. The core card now outputs a clean deck first, puts working notes after it, and bans placeholders in titles. This change hasn't been re-benchmarked yet.

## Caveats
- **Sample size:** n = 6 decks, with one run per arm. This is directional, not statistically conclusive.
- **Judge and models:** the judge is from the same model family (Claude). There are no non-Claude models yet.
- **Imperfect blinding:** outputs were shuffled into X/Y and the word "Quartermaster" was removed, but B's structure (gates, ledgers) is recognisable. Judges were told not to reward length or process notes.
- **Judge label swap:** on the Ireland deck, the judge swapped the X and Y labels in its write-up. Scores were assigned by matching its descriptions to the file contents.
- **Prompt:** the baseline prompt ("Improve this deck so it's board-ready") doesn't ask for an exec summary or a decision. Supplying that structure is the pack's purpose, so the comparison measures the pack's value, not prompt-engineering skill.

## Reproduce
See [README.md](README.md). Raw inputs, outputs and blinded judge files are in `runs/<deck>/`.

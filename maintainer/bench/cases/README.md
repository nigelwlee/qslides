# Regression cases

One file per slide issue someone logged (from the command center's Issues tab, or by hand). Each case names a deck, how to find the slide in any new build (`locate:`), and 3–5 pass/fail assertions: `machine:` ones run in code on the spec, `judge:` ones go to a Sonnet judge that sees the rendered slide and the source.

Run them with `maintainer/bench/cases.py` (see its docstring). The rule, set before any scoring:
- **L1:** build only the decks the cases use, **6 builds per arm** (new version and current version), and score both with the same renderer and judge. A case passes in two thirds of builds (4 of 6). `cases.py` prints the 95% range for each pass rate: 2 of 3 means 21–94%, and 4 of 6 still means 30–90%. So a pack change is decided on the **pooled** passes over all cases (5 cases × 6 = 30 per arm). It must beat the current version by at least 5, about 17 points, and each locked case must hold at 4 of 6. Three builds per case looked fine and wasn't: the same pack text scored Kenya 2/3 and then 1/3 (see `../results.md`, v14).
- **Regression matrix:** after any version is scored, re-score every version's saved builds together with `../regress.py` (same renderer, same judge), so only the pack text differs. A regression is a locked case under its pass mark, or any case below the last kept version with the two 95% ranges apart; it blocks the version. A drop whose ranges overlap is shown as inside the noise, never counted. Renderer changes also pass the corpus gate (0 refused) and a snapshot diff checked by eye.
- **Locked:** a case that has passed once stays in the suite. If a later version fails it, that version is blocked until the fix is reworked or reverted.
- **L2:** only after L1 passes, run the full bench (6 decks × 3 builds, rubric v6). Keep the version only if its mean is no lower than the current version's minus 0.3, and no criterion falls by more than 0.25.

Assertions must be answerable from numbers printed in the source. If the source can't support one, it becomes "[DATA NEEDED]", never an invented expectation.

Sources: GAO-08-941R (US federal work, public domain). Zenodo 16633170 (Khamis, CC-BY 4.0), 18233847 (Li & De Meester, CC-BY 4.0) and 815889 (CABRISS, CC-BY 4.0). See `../manifest.json`.

# Regression cases

One file per slide issue someone logged (from the command center's Issues tab, or by hand). Each case names a deck, how to find the slide in any new build (`locate:`), and 3–5 pass/fail assertions: `machine:` ones run in code on the spec, `judge:` ones go to a Sonnet judge that sees the rendered slide and the source.

Run them with `maintainer/bench/cases.py` (see its docstring). The rule, set before any scoring:
- **L1:** a case passes when every assertion passes in at least 2 of 3 builds.
- **Locked:** a case that has passed once stays in the suite. If a later version fails it, that version is blocked until the fix is reworked or reverted.
- **L2:** only after L1 passes, run the full bench (6 decks × 3 builds, rubric v6). Keep the version only if its mean is no lower than the current version's minus 0.3, and no criterion falls by more than 0.25.

Assertions must be answerable from numbers printed in the source. If the source can't support one, it becomes "[DATA NEEDED]", never an invented expectation.

Sources: GAO-08-941R (US federal work, public domain). Zenodo 16633170 (Khamis, CC-BY 4.0), 18233847 (Li & De Meester, CC-BY 4.0) and 815889 (CABRISS, CC-BY 4.0). See `../manifest.json`.

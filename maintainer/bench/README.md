# Real-world bench (maintainer-only)

Tests whether the pack improves a **cheap model** on **real** bad decks, not just on synthetic cases. Latest results: [results.md](results.md).

## Sources (licence-clean, so before/afters can be published)
- **US federal works** are public domain (17 U.S.C. §105). GAO briefing slides are available on govinfo.gov.
- **Zenodo records** with `type=presentation` and a CC-BY licence. Skip NC/ND. Search with:
  `https://zenodo.org/api/records?q=<topic>&type=presentation&access_status=open`

`manifest.json` lists each deck: its URL, licence, attribution and the 5 pages used. PDFs go in `decks/`, which is gitignored. Download them by hand from each manifest `url`.

## Steps
1. **Extract:** `python3 maintainer/bench/run.py extract` writes the per-slide text, a PNG of each slide and `runs/<id>/input.md`. Needs poppler (`pdftotext`, `pdftoppm`).
2. **Run both arms** on the cheap model. `run.py prompts <id>` prints the prompts:
   - **A:** the deck plus "Improve this deck so it is board-ready…"
   - **B:** the same, plus "Read QUARTERMASTER.md and follow its process."

   Save the outputs as `runs/<id>/A.md` and `B.md`. (We used Claude Code subagents with `model: haiku`. Any chat app works too.)
3. **Blind:** copy A and B into `runs/<id>/judge/X.md` and `Y.md` in random order, and remove the word "QUARTERMASTER". Keep the mapping out of the judge's sight.
4. **Render for the judge** (rubric v6 and later): `python3 maintainer/bench/render_for_judge.py <id> runs/<id>/judge/X.md runs/<id>/judge/X` (and Y). It puts the deck's source images where the specs expect them (`<id>/slide-N.png`). Without them a correct image reference renders as a placeholder, and the build is marked down for a harness mistake.
4b. **Judge:** a stronger model scores X and Y with [judge-rubric.md](judge-rubric.md), using only `input.md`, the slide images and X/Y.
5. **Render:** `python3 maintainer/bench/render_spec.py <id> B2 <spec-slide> <orig-slide> <out.png>` draws the original slide next to the spec. If the spec has a `chart_data:` line, the chart is drawn from exactly those values (a waterfall's stated total is checked against its steps). Otherwise it's a labelled placeholder. Check every chart value against the source before publishing.

## Renderer robustness (run before any renderer change ships)
`python3 maintainer/bench/corpus.py <folder of builder decks>` runs every slide that past bench builds wrote through
the renderer (no screenshots) and counts slides **refused** (an error box instead of a picture) and slides with part
of the spec **dropped** (with the reason). Keep the build outputs of each bench run in one folder and point it there.
Hand-made tests only cover specs written to suit the renderer; this covers what cheap models actually write.

The renderer's rules, learnt the hard way (see results.md, "Why the renderer kept breaking"):
- **Only data is data.** A `chart_data` key whose value holds no number (`label=`, `marker=`, `note=`) is ignored with a warning, never drawn as a bar.
- **One name matcher** (`patterns.resolve`) for every highlight, bracket and reference: exact, any case, without a `(note)`, the text after `Group: `, a unique start, a unique last word.
- **Drop the mark, keep the chart.** A bracket, total or highlight that doesn't check is dropped with a warning; the wrong number is never drawn. Only data that can't hold (shares that don't sum, unreadable values) refuses a chart.
- **No error boxes for text.** A non-chart pattern whose lines don't fit its shape is drawn as text rows.
- **Every drop is visible**: printed by the renderer, and flagged by `render/check_story.py` (S5) so a fix round can repair it.

## Regression cases
Every slide issue someone logs becomes a case in [`cases/`](cases/README.md): how to find the slide in a new build, plus 3–7 pass/fail checks. `python3 maintainer/bench/cases.py` runs them on existing builds, or makes fresh Haiku builds first. Run them before the full bench: a version that fails a case it once passed is blocked.

## Next
- Add GPT-mini, Gemini Flash and a local 8B model to arm B.
- Repeat each arm 3× to measure variance.

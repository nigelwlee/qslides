# Slide vault: proven layouts as recipes

A short menu of layouts that work, one recipe per proven composition. A builder picks the recipe for
the slide's job and fills its slots, instead of composing a slide from scratch.

**A recipe is not a copy.** Each one is studied from a slide the owner approved in the private vault,
then rebuilt here with our own spec, placeholder values and redraw. Source decks, page images and their
wording are never committed; provenance gives the private vault id and page only.

## How a slide becomes a recipe
1. `maintainer/vault/ingest.py` splits a deck PDF into pages and drops covers, contents, text walls and repeats.
2. `maintainer/vault/screen.py` scores each page (proof, focus, labels, clean, reuse) and tags its job.
   Candidates are pages with proof ≥ 3 and reuse ≥ 3, at most 6 per deck.
3. The owner approves or rejects candidates in the command center's Vault tab.
4. Approved pages are triaged against the renderer: reproducible today, partly (a named gap), or out of reach.
5. Reproducible ones become recipes here; gaps are ranked in [`GAPS.md`](GAPS.md) and built into the renderer.

## Adding a slide you like
1. **Keep:** `python3 render/vault.py keep <image> <id>` copies it to `vault/originals/` (git-ignored, never
   committed) with a tag file. Images dropped in `vault/inbox/` (also git-ignored) wait there until kept.
2. **Tag:** fill the tag file: job (fixed list in `maintainer/vault/screen-prompt.md`), use when, signal
   words, anatomy, devices, the five screen scores, and triage (reproducible, partly with a named gap, or out of reach).
3. **Check for a match:** `python3 render/vault.py suggest "<relationship>"`. If an existing recipe already does
   this job, improve it rather than adding a near-copy.
4. **Redraw:** a recipe in the format below, with placeholder values, rendered and passing lint. Its provenance
   reads "owner-liked slide, private vault `<id>`": never the source's name or wording. Gaps go in `GAPS.md`.
5. **List:** `python3 render/vault.py index`; liked recipes carry a ★. `python3 render/vault.py originals`
   shows every kept slide and the recipe it became.

## Recipe format
Each `recipes/<id>.md` has: **job** (from the fixed list in `maintainer/vault/screen-prompt.md`), **use when**
and **signal words**, **anatomy** (zones in reading order), **why it works**, **rules** (limits the renderer
enforces), a **spec** with `FORMAT EXAMPLE` placeholder values, its redraw PNG, and provenance.

Every recipe spec renders with no warnings and passes `render/lint_slides.py`.

## Recipes
The full menu, by relationship, is generated in [`INDEX.md`](INDEX.md) (`python3 render/vault.py index`), which
also writes the layout menu into QUARTERMASTER.md once the pack carries its markers. Recipes come from two
sources: slides the owner approved in the private vault (studied, then redrawn), and our own
`gallery/visuals/` examples. Two more (`recommendation-build-pilot-watch`, `the-ask-decision-table`) are
our own patterns from bench builds.

**Recipe first.** Each slide names its recipe (`recipe: <id>`), or `recipe: none (closest <id>): <why>`.
Story check S7 (`render/check_story.py`) flags a missing choice, an unknown id, a slide off its recipe's
pattern or chart type, a skipped match, and recipe placeholder text leaking into a deck.
`python3 render/vault.py gaps deck.md ...` tallies the `none` lines: the next recipes to build.

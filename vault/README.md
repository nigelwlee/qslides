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

## The slide hunt (building the reference bank)

The goal is about 500 reference slides across 11 slide families: trend, ranking, parts and bridges, one number,
process and flow, timeline and roadmap, tracker and status, framework, table, risks, other diagrams (`FAMILIES` in
`render/vault.py`; counts in `vault/COVERAGE.md`). Rounds of about 30 go to the owner's phone, and the owner keeps or
skips each one.

1. **Find:** `python3 maintainer/vault/hunt.py plan <round>` lists the search terms for the round.
   - From round 4, a new group of terms joins every two rounds: consulting templates, board decks, strategy decks, government briefings, IPO roadshows, then industry associations.
   - Terms drawn from kept slides join too, and terms that never land are retired.
   - Each PDF found is added with `hunt.py add <url> --query=... --cat=...`.
2. **Fetch and screen:**
   - `hunt.py fetch` downloads each PDF (40 MB cap, git-ignored `vault/inbox/hunt/`) and splits it into pages.
   - `hunt.py screen` runs a free pre-filter, then AI-scores the likely pages, with the owner's taste profile added to the prompt.
     The pre-filter sends up to 10 number-heavy exhibit pages and up to 6 diagram pages (structure words: phase, roadmap,
     status, pillar, value chain...) per deck, so diagrams are not crowded out by charts.
3. **Pick:** `hunt.py pick <round>` chooses 30: at least 3 from each family behind target, at most a fifth of the round
   from any one family, at most 3 per deck. It drops near-duplicates of kept or already-shown slides (same image,
   title, or job and main device). A check by eye then drops busy or off-taste picks before the round goes out.
4. **Owner picks:** the command center's Hunt tab shows one slide at a time, with Keep / Skip and reason chips. Choices are saved to the page's store.
5. **Learn:** `hunt.py learn <round> decisions.json`:
   - copies kept slides into `vault/originals/` as `hunt-*`, with their tags;
   - updates keep rates per search term and source;
   - moves the screen bar;
   - rewrites `taste.md`;
   - refreshes the coverage map.
6. **Recipes:** only when a layout appears in two or more kept slides with no recipe. Those redraws are batched and shown side by side.

Downloaded PDFs are untrusted. Only poppler and PIL read them, and nothing inside them is run. Originals and PDFs are never committed.

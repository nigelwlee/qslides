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

## Recipe format
Each `recipes/<id>.md` has: **job** (from the fixed list in `maintainer/vault/screen-prompt.md`), **use when**
and **signal words**, **anatomy** (zones in reading order), **why it works**, **rules** (limits the renderer
enforces), a **spec** with `FORMAT EXAMPLE` placeholder values, its redraw PNG, and provenance.

Every recipe spec renders with no warnings and passes `render/lint_slides.py`.

## Recipes
| Job | Recipe | Use when |
|---|---|---|
| ranking | [ranked-columns-one-accent](recipes/ranked-columns-one-accent.md) | where one item sits in a ranking |
| composition | [mekko-share-by-group](recipes/mekko-share-by-group.md) | a total split two ways at once |
| forecast-with-history | [stacked-forecast-cagr-insight](recipes/stacked-forecast-cagr-insight.md) | growth over time and what drives it |
| before-after | [before-after-stacked-new-segment](recipes/before-after-stacked-new-segment.md) | a mix shift with a new or freed share |

`gallery/visuals/` (15 before/after examples) remains the seed set for the jobs not yet covered here.

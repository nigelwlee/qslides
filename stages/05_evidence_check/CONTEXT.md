# 05_evidence_check: check words, numbers and facts

One job: Fresh reviewers check what each slide shows: insight, wording, every number, every fact, every chart.

Paths are from the pack root; `deck-run/` is the run folder in the user's project.

## Inputs
- Working (this run): `deck-run/04_build/deck.md`, `deck-run/04_build/out/*.png`, `source.md`
- Hand-off (this run): `deck-run/04_build/handoff.md`: read it first
- Reference (every run): `_shared/rules.md`
- One reviewer: start **one** fresh subagent for this step (if your tool can), give it only this step's inputs, and have it apply these checker files in turn, in this order: `agents/content-checker.md`, `agents/number-checker.md`, `agents/fact-checker.md`, `agents/chart-checker.md`

Do NOT load: other steps' `CONTEXT.md` files, `QUARTERMASTER.md`, earlier runs; the storyline drafts and your build notes: judge only the deck and the source.

## Outputs
- fixes applied in `deck-run/04_build/deck.md`
- `deck-run/05_evidence_check/findings.md`: the merged fix list and the number ledger
- `deck-run/05_evidence_check/handoff.md`: the hand-off note for the next step (format in `_shared/rules.md`)

## Check
Run `python3 render/check_slides.py deck-run/04_build/deck.md deck-run/04_build/out --source=source.md --stage=deck-run/05_evidence_check`, then add the reviewers' verdict: `check.md` is `pass` only when no `blocking` finding is left.

## Process
Fix rounds follow `_shared/rules.md` (all fixes in one edit, then one check run; at most 2 rounds).
If an input is missing or empty, stop and say which. Then:

<!-- card:05_evidence_check -->
### GATE B: WORDS + EVIDENCE (content hat first, then quant, fact and chart)
**Insight hat (fresh eyes; first).** If your tool can start a subagent, run this hat as one with fresh context, given only `source.md`, `deck.md` and the rendered slide PNGs; otherwise judge from the PNGs, not the spec. For each main slide but the ask, from what is **visible on the slide**: a comparison with numbers? a reason with a fact (not the claim restated)? a consequence for this audience (not an action)? List up to 3 source facts that would make it stronger, and any that sit only in `notes`. A slide weak on two is `fix`: put the evidence on the slide, merge it, or move it to the appendix. A grab-bag of unrelated topics goes to the appendix.

**Content hat** (titles, so-whats and reasons first, then the first and last slides line by line, then body, callouts and notes; never change a number or meaning): rewrite anything that sounds machine-written into how a person would say it (check S15). Cut AI tells, such as delve, leverage, unlock, robust, seamless, "not X but Y", reflexive triplets, hedge stacks, "it's important to note", and vague words like "significant" where a number belongs. Use plain words, active voice with a named actor, and sentences of ≤20 words. These are `fix`; only wording that changes what the evidence says is blocking.

**Quant hat** (mechanical; never skip):
1. Build a **ledger**: every number on every slide, including titles, `visual` lines, `chart_data` and its annotations (`diff`, `cagr`, `total`, `line`), with its unit, metric, period and source.
2. Check that **parts sum to totals**, shares sum to ~100%, growth % = (end − start) ÷ start, waterfall steps add up, and rounding is consistent.
3. **Across slides,** the same metric must have the same value, unit, period and definition everywhere, especially the exec summary vs the body.
4. Words must match numbers ("doubled" ≈ 2×; "peaks in 2040" while the data keeps rising fails), and magnitudes must be sane ($K vs $M).
5. **Show every calculation** (use a code or calculator tool if you have one). Never write ✅ without the calculation next to it. If you can't verify a number, mark it UNVERIFIABLE.

**Fact hat:** trace every number and claim to a **place** in the source (doc + page or table; "Finance" fails). Check that the source says the same thing: unit, year, scope, forecast vs actual. Values must be **printed** in the source; a value read off a chart image is ESTIMATED and blocks, even if labelled "approx.". "X drove Y" needs evidence of cause. Check outside facts on the web if you can; otherwise mark them UNVERIFIED and flag them. Never confirm from memory.

**Chart hat:** the type fits the message (chooser above), the highlight is the title's subject, the chart alone makes the slide's `show` obvious (cover the title: can you still see the comparison?), and `chart_data` is complete and drawable. The same metric looks the same on every slide. A slide that compares numbers in bullets gets a chart. A visual whose sizes, counts, balls or positions don't match stated values is blocking.

**Code checks** (when you can run Python; findings are leads to confirm, fixed in the same round): `python3 render/check_slides.py deck.md out --source=source.md` runs both `trace_numbers.py` (figures not in the source, sums that don't compute) and `check_story.py` (rules builders skip: gaps not marked, chart marks lost, recipe not followed, placeholders leaked).

**Blocking:** any arithmetic error, cross-slide mismatch, unsupported title number, untraceable, mismatched or estimated value, unbacked causal title, wording that changes what the evidence says, a truncated axis or the wrong highlight. Chart type, AI tells and `chart_data` syntax are `fix`.

<!-- /card:05_evidence_check -->

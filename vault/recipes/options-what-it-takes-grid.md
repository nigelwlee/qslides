# Options grid: what it would take, and how likely

**Job:** `options-compared` · **Recipe id:** `options-what-it-takes-grid`

**Use when** several options (sources, routes, funders, partners) are each judged on what would have to happen and how likely that is, often grouped into two families.
**Signal words:** what would it take, likelihood, feasibility, would need to, how likely, public vs private, sources of funding.

## Anatomy
1. Action title giving the verdict across the options
2. Family header bands over the option columns (span=2 each)
3. Row 1, "What it would take": option name, then the condition in one line
4. Row 2, "Likelihood": the source's rating word, then the reason in one line
5. The one option the title leans on in the accent

## Why it works
- Reading down a column gives one option's full case; reading across a row compares them
- Rating words sit in one row, so the verdict can be scanned in a glance

## Rules
- Three to five option columns; families optional (drop the `header:` lines and add `columns: N` if there are none)
- To add an option: add one `cell:` to each row and widen a family's `span=`; spans must add up to the number of option columns
- Rating words come from the source (Low, Moderate, High); if the source gives scores 0-4, use the `options` pattern (Harvey balls) instead
- Lines under 6 words: a 4-option grid already runs about 40 words, over the 30-word budget, so cut an option or a row before adding words

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: No source is likely to close the gap alone; Option D is the only moderate bet
relationship: choices
recipe:   options-what-it-takes-grid
pattern:  grid
focal:    Option D likelihood
visual:
  - header: Group 1 | span=2
  - header: Group 2 | span=2
  - rowhead: What it would take
  - cell: Option A | Double its current budget
  - cell: Option B | Meet a long-missed commitment
  - cell: Option C | Redirect most giving here
  - cell: Option D | Ten large donors give more
  - rowhead: Likelihood
  - cell: Low | Budgets falling, few replies
  - cell: Low | Mostly loans, not grants
  - cell: Very low | Home needs compete for funds
  - cell: Moderate | Many already give big sums | focal
source:   placeholder
```

![redraw](options-what-it-takes-grid.png)

**Provenance:** owner-kept vault slide hunt-claim-with-reasons-r11-02; layout studied from it, spec and values are ours (placeholders).

# Approach and impact table

**Job:** `claim-with-reasons` · **Recipe id:** `approach-impact-table`

**Use when** a set of changes each needs a short description and the result it produced.
**Signal words:** approach, what we did, impact, result, delivered.

## Anatomy
1. Action title with the headline impact
2. Chart header: what the table shows
3. Rows: area, what changed, impact
4. Impact column right, short and numeric

## Why it works
- Each row reads as cause then effect
- Impact lined up in one column is easy to scan

## Rules
- Three to five rows
- Every impact number from the source; none is [DATA NEEDED] on a main slide

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Three changes to the data stack lifted yield 3-5% and cut fault-finding from a day to minutes
relationship: structure
recipe:   approach-impact-table
pattern:  table
visual:
  - label: How the approach works and what it delivered | Impact vs the prior year
  - header: Area | What changed | Impact
  - row: Data infrastructure | All tool data stored in one place and analysed automatically | Yield +3-5%
  - row: Advanced analytics | Correlation across tool and test data sets the rules for automated checks | Root cause found 99% faster
  - row: Process control | Finer run-to-run adjustment within each unit | Variation down 20%
source:   placeholder
```

![redraw](approach-impact-table.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-approach-impact-table`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

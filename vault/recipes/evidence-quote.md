# Evidence in the source's own words

**Job:** `evidence-quote` · **Recipe id:** `evidence-quote`

**Use when** a finding is qualitative and the exact wording matters.
**Signal words:** finds, says, concludes, according to, in their words.

## Anatomy
1. Action title stating the finding
2. The quotation, with the key phrase marked
3. The attribution
4. A `line:` with the figure that backs the quote, where the source has one

## Why it works
- The reader sees the evidence itself, not a paraphrase

## Rules
- Quote exactly; never paraphrase inside quotation marks
- Not the only proof on a main slide when a number exists (story check S4)

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The study finds the poorest households bear most of the harm
relationship: evidence
recipe:   evidence-quote
pattern:  evidence
focal:    the key phrase
visual:
  - quote: Poor households are *disproportionately affected* due to limited access.
  - by: Placeholder study, 2025
  - line: Placeholder figure that backs the quote: 3 in 5 of the poorest homes lack access, vs 1 in 5 overall
source:   placeholder
```

![redraw](evidence-quote.png)

**Provenance:** our own gallery example `gallery/visuals/10-evidence`; spec, values and drawing are ours.

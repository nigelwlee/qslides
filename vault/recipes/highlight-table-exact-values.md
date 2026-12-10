# Highlight table for exact values

**Job:** `table-detail` · **Recipe id:** `highlight-table-exact-values`

**Use when** the reader needs exact values (a pre-read or the appendix), with one row that matters.
**Signal words:** full table, all values, detail, breakdown by.

## Anatomy
1. Action title stating what the table shows
2. Header row with units
3. Up to about 12 rows, sorted
4. One highlighted row: the one the title names

## Why it works
- Exact values stay exact; the highlight still tells the reader where to look

## Rules
- Appendix by default; in the main deck only when the exact values are the message
- Every cell from the source; a missing cell is [DATA NEEDED], never a guess

## Spec (placeholder values, not data)
```
### Slide A1
title:    FORMAT EXAMPLE: Five groups hold 53.6% of the market's value
relationship: exact values
recipe:   highlight-table-exact-values
pattern:  table
focal:    Group E row
visual:
  - header: Group | Value, €m | Share | Cumulative
  - row: Group A | 4,554 | 13.6% | 13.6%
  - row: Group B | 3,984 | 11.9% | 25.4%
  - row: Group C | 3,523 | 10.5% | 35.9%
  - row: Group D | 3,172 | 9.4% | 45.4%
  - row: Group E | 2,760 | 8.2% | 53.6% | focal
source:   placeholder
```

![redraw](highlight-table-exact-values.png)

**Provenance:** our own gallery example `gallery/visuals/05-highlight-table`; spec, values and drawing are ours.

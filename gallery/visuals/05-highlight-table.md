# Highlight table: when the numbers must stay

**Use when** the reader needs exact values (often in a pre-read or the appendix). **Relationship:** ranking or parts of a whole, with exact values.
**Rule:** few rows, no vertical lines, right-aligned numbers, one highlighted row that proves the title.

## Before
```
### Slide 1
title: Market concentration by automotive group
body:
  - Ten groups listed with units, money EUR m, value share and cumulative value share
  - Nissan Motor 13.56%, General Motors 11.86%, Volkswagen Group 10.49%, Toyota Group 9.44%, Hyundai Motor Group 8.22% …
  - The five leading groups account for 53.57% of estimated market value
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.9
```

## After
```
### Slide 1
title: Five groups hold 53.6% of Mexico's car market value
relationship: parts of a whole
pattern: table
focal: Hyundai Motor Group row
visual:
  - header: Group | Value, €m | Share | Cumulative
  - row: Nissan Motor | 4,554.3 | 13.56% | 13.56%
  - row: General Motors | 3,983.7 | 11.86% | 25.42%
  - row: Volkswagen Group | 3,523.0 | 10.49% | 35.91%
  - row: Toyota Group | 3,172.4 | 9.44% | 45.35%
  - row: Hyundai Motor Group | 2,759.5 | 8.22% | 53.57% | focal
source: Kartashov, Mexico: Automotive Market, Jan–Sep 2026, p.9 (CC BY 4.0)
```

**Build it anywhere.** PowerPoint / Google Slides: insert a table, remove the borders, keep only light horizontal rules, right-align the numbers, and fill one row in a light accent tint. Prompt: *"5-row table, minimal lines, the Hyundai row tinted blue because its cumulative share is the title's number."*

**Why it works:** the cumulative column turns a list into an answer, and the tint shows where to read.

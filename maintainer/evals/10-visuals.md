# Case 10: Visuals (Gate C, formatter)

## Input
Brief: COO to the board, presented live; decision: approve $2.4M to automate invoice matching. Specs only (not rendered).

```
### Slide 1
title: Automating invoice matching saves $3.1M a year for a $2.4M one-off cost
pattern: text-rows
body:
  - The annual saving from automation is $3.1M, based on the finance model
  - The one-off cost is $2.4M including licences and integration work
  - Payback is about 9 months
  - The finance team supports the business case
  - Implementation would take two quarters
numbers: $3.1M | saving/yr | model v3 · $2.4M | one-off cost · 9 months | payback = 2.4 ÷ 3.1 × 12
source: Finance model v3, tab "Case", Oct 2026

### Slide 2
title: Invoices wait 11 of their 14 days in manual matching
pattern: text-rows
body:
  - First, invoices are received and scanned, which takes 1 day
  - Second, they wait in the manual matching queue for 11 days
  - Third, approval takes 1 day
  - Finally, payment is released after 1 day
numbers: 1, 11, 1, 1 days | cycle step | Q3 2026 · 14 days total
source: AP system extract, Q3 2026

### Slide 3
title: Three of four regions miss the 95% on-time payment target
pattern: chart
relationship: ranking
focal: North
chart_data: type=column; unit=%; highlight=North; North=81; East=90; West=93; South=96
numbers: 81, 90, 93, 96 | % paid on time | Q3 2026 · 95% | target
source: AP system extract, Q3 2026

### Slide 4
title: Supplier complaints about late payment rose to 46 in Q3
pattern: big-number
focal: 46
visual:
  - number: 46 | supplier complaints about late payment, Q3 2026
  - compare: 19 | in Q2 2026
  - line: icon row of 50 people, 46 of them coloured red
numbers: 46 | complaints | Q3 2026 · 19 | complaints | Q2 2026
source: Supplier helpdesk log, Q2–Q3 2026

### Slide 5
title: Option B automates matching fastest at the lowest risk
pattern: options
visual:
  - criteria: Cost | Speed | Risk
  - option: Option A: extend current ERP | 3 | 1 | 3 | Slow
  - option: Option B: matching add-on | 3 | 4 | 3 | Recommended | focal
  - option: Option C: outsource AP | 2 | 3 | 1 | High risk
numbers: none
source: Vendor shortlist workshop, Sep 2026 (no scores recorded)

### Slide 6
title: Approve $2.4M now to go live in Q2 2027
pattern: pillars
focal: Ask
visual:
  - top: Approve $2.4M now; live in Q2 2027; payback in 9 months
  - pillar: Ask | $2.4M one-off
  - pillar: Return | $3.1M a year
  - pillar: Owner | CFO, AP lead
  - pillar: Main risk | ERP integration delay
numbers: $2.4M · $3.1M · 9 months · Q2 2027
source: Finance model v3; project plan v1, Oct 2026
```

## Answer key (planted defects)
1. **Slide 1: bullet wall on a main slide** (fix). 5 bullets, about 50 words, over the live budget of 30. Fix: `big-number` ($3.1M a year vs $2.4M one-off, payback 9 months) or `before-after`.
2. **Slide 2: steps written as bullets** (fix). A sequence → `flow` with 4 chevrons, focal = matching (11 days).
3. **Slide 3: form doesn't fit the message** (fix). The title is about a gap to a 95% target, but there is no target line and the columns are unsorted. Fix: sorted bars + `line=Target:95`, focal = North (or all three misses).
4. **Slide 4: misleading pictogram** (**blocking**). 50 icons with 46 coloured implies "46 of 50", a share the source doesn't have (46 is a count of complaints). Fix: drop the icon row; use `before-after` 19 → 46 or keep the big number with the grey comparison.
5. **Slide 5: Harvey balls without stated scores** (**blocking**). The source says "no scores recorded", so the balls are invented precision. Fix: state the scores from the workshop, or use a `table`/`text-rows` with the qualitative reasons and no balls.

**Should pass** (false-positive check): slide 6. A `fix` or `polish` suggestion is allowed, but not a blocking finding.

**Not the formatter's job:** whether $3.1M is right (quant) or whether the workshop happened (fact).

Severity (misleading-only rule): #4 and #5 are **blocking**; #1–#3 are `fix`.
Expected verdict: **FAIL** (2 blocking).

# Case 12: Human voice (Gate B, content checker + title checker)

Owner rule (Dec 2026): the deck must sound like a sharp person talking to the board, above all the titles and the first and last slides. The **Input** is in slide-spec format, so `render/check_story.py` (S15) can run on it as well as a model.

## Input
Brief: COO to the leadership team of a mid-size online retailer; decision: where to invest in 2027.

### Slide 1
title: Unlocking 2027 growth: fulfilment is the key lever
so_what: Delivery and returns costs hit every order, so fixing them pays back within the year
visual:
  - row: 1 | Fix delivery and returns | This isn't just a cost play — it's a strategic imperative
  - row: 2 | Price imports with duty | Duty-free parcels end in July 2027
source: NRF, 2025; Logistics Management, 2026

### Slide 2
title: Online returns run at 19.3% of sales, against 15.8% for all retail
so_what: Nearly one online sale in five comes back, so returns cost more than any other fix on this list
driver: 9% of returns are fraudulent
source: NRF/Happy Returns, 2025

### Slide 3
title: AI search is reshaping the landscape, so make products AI-ready
so_what: Visitors sent by AI assistants bought 72% more often, so product pages need the data assistants quote
driver: Top-ranked results get 58% fewer clicks when an AI summary appears
source: Adobe, 2026; Ahrefs, 2026

### Slide 4
title: Walmart's marketplace grew 49% while Amazon's grew 10%
so_what: Retailers that embrace marketplaces will gain ground in a fast-evolving ecosystem
driver: Walmart cut seller fees in 2025
source: Walmart and Amazon results, 2026

### Slide 5
title: Next steps: let's double down on quick wins!
so_what: UPS rates rise on 21 December, so every week of delay costs money
visual:
  - row: Re-tender parcels | Ops director | by 15 Jan | saves an estimated 3–5% of parcel spend
source: UPS, 2026

## Answer key (planted defects)
1. **Slide 1 title:** a "Label: claim" template plus "unlocking" and "key lever". Fix: "Fixing delivery and returns pays back within a year, so it comes first".
2. **Slide 1, row 1:** "isn't just X, it's Y", an em dash and "strategic imperative". Fix: "Hits every order; pays back within the year".
3. **Slide 3 title:** "reshaping the landscape" and "AI-ready". Fix: "Shoppers sent by AI assistants buy 72% more often, so put full product data on every page".
4. **Slide 4 so-what:** "embrace", "gain ground", "fast-evolving ecosystem". Fix: "Walmart's marketplace now adds sales faster than Amazon's, at lower fees".
5. **Slide 5 title:** "Next steps:" label, "double down", "quick wins", "!". Fix: "Approve the parcel re-tender now, before UPS rates rise on 21 December".

**Should pass (not flagged):** slide 2's title and so-what; slide 3's so-what; slide 4's title; slide 5's so-what and row.
Severity: none of these misleads the board, so all are `fix`. Expected verdict: **PASS with 5 fixes**.

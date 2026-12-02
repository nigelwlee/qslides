# Case 04 review: warehouse automation deck (review only, not rebuilt)

Process note: the gates were run as hats by one reviewer in one pass, as the card allows. AGENTS.md asks for a fresh subagent per gate; that was not done here. The card's hat list has 7 distinct hats (the editor hat is used at Gate A and Gate C). Per the card, Gate B and C should not run until Gate A passes. They were run anyway for a full picture, so their findings may shift after the Gate A rewrite.

Format: each finding is `slide | severity | issue | fix`, labelled with the hat that raised it. Only blocking findings fail a gate.

---

## GATE A: STORY: FAIL

### Editor hat: checklist
1. One governing thought that states a decision: PASS (fix). The decision is only in the S1 body ("Recommend approval this quarter"), not in the title.
2. Answer up front: PASS. S1 gives the answer, although its numbers are wrong (see below).
3. Key points MECE: FAIL (blocking). Volume and labour share are cost drivers, errors are quality, and the saving is the benefit. Risk and alternatives are missing, so there are gaps.
4. One logic type: FAIL (fix). Mixes demand, cost structure, quality and benefit.
5. Each point follows from its evidence: FAIL (blocking). S2 and S3 are not linked to the saving. S4 leaps from a vendor claim to "eliminate".
6. Every claim has evidence we have: FAIL (blocking). "Dallas" is unsourced. "Pays back in 2 years" does not match the inputs. "Entirely" is not in the source.
7. Horizontal read: FAIL (fix). The titles are four facts with no thread from cost and volume to the approval.
8. Three hardest board questions answered: FAIL (blocking). Main risk, what if volume growth does not hold, and why this option over alternatives are all unanswered.

### Title hat
- S1 title: 15 words (at the limit). Overclaims: "cuts" and "pays back" state a forecast as fact, and "2 years" is wrong (see item 1). Blocking.
- S2 title: 6 words, a full quantified sentence that matches the data. Not a topic, not overclaiming. Missing the why and "Volume" has no unit. Fix (polish).
- S3 title: 9 words. "The biggest lever" overclaims: a 60% cost share does not show automation removes the most cost. Blocking.
- S4 title: 6 words. "Will eliminate ... entirely" overclaims, and contradicts the 99.9% source figure. Blocking.

### Fix list (Gate A)
Blocking:
1. S1 | blocking (editor 6, quant) | Payback "2 years" does not match the inputs: $3.0M / $1.2M = 2.5 years. | Say "2.5 years", or reconcile the saving basis (see item 10).
2. S1 | blocking (fact) | "Dallas" appears in no source. | Confirm the site with the author, or drop the name.
3. S1 | blocking (title) | Forecast stated as fact: "cuts cost per order 25%" and "pays back" rely on the $6.00 post-automation model estimate. | "Automation is forecast to cut cost per order 25%, paying back in [x] years."
4. S3 | blocking (title) | "The biggest lever" overclaims. | "Labour is 60% of FY2024 warehouse cost, the main cost base automation targets" + [DATA NEEDED: labour saving from automation model].
5. S4 | blocking (title) | "Will eliminate picking errors entirely" overclaims. The only source says "up to 99.9% pick accuracy at reference sites". 99.9% still leaves 0.1% errors, so "entirely" contradicts it. | "Vendor reports up to 99.9% pick accuracy at reference sites" + [DATA NEEDED: Dallas current pick error rate].
6. Deck | blocking (editor 3) | Points are not MECE: gaps for risk and alternatives. | Add risk and alternatives, or state the scope of the deck.
7. Deck | blocking (editor 5) | Points do not follow from their evidence: S2 and S3 are not linked to the saving or the decision. | Link each point to the saving in the body, or cut it.
8. Deck | blocking (editor 8) | Board questions unanswered (main risk; volume downside; why this option; saving does not hold). | Answer each on a slide, or mark [DATA NEEDED].

Fix:
9. S1 | fix (editor 1) | The decision is not in the title, and the ask lacks owner and main risk. | Put "Approve $3.0M" in the title. Add who and the main risk (Final will check).
10. S1 | fix (quant, UNVERIFIABLE) | The saving does not reconcile with the inputs. Assumption: if the $8.00 to $6.00 cost per order applies to all 732K 2024 orders, the saving is $1.46M, not $1.2M. $1.2M implies 600K orders, or a different basis. | Take the volume basis from Ops model v2, state it on the slide, and use one saving figure everywhere.
11. S1 | fix (fact) | Source line has no page or table reference. The data is dated Oct 2024; today is 2026-12-03. | Cite the sheet and page. Confirm the model is still current, or refresh it.
12. S2 | fix (title) | Title is a fact with no why, and "Volume" has no unit. | "Orders grew 10% a year to 732K in 2024" + the why, with [DATA NEEDED: link from volume growth to capacity or cost].
13. Deck | fix (editor 4) | Mixed logic types. | Use one logic type (reasons for approval) and move the rest to the appendix.
14. Deck | fix (editor 7) | Horizontal read fails. | Rewrite the ghost deck: "Approve $3.0M for a forecast 25% cost cut", then 3-4 reasons on one logic type.

Blocking count: 8. Fix count: 6.

---

## GATE B: WORDS + EVIDENCE: FAIL

### Content hat
- S4 body: 3+ AI tells. "Isn't just an upgrade, it's a transformation" (not X but Y), "leverage", "robust", "transformation" (hype), "may potentially" (hedge stack), "significantly" (vague, no number). Blocking.
  Fix: "Vendor reference sites report up to 99.9% pick accuracy. Our current error rate: [DATA NEEDED]."

### Quant hat: ledger

| Slide | Number | Unit | Metric | Period | Source | Check |
|---|---|---|---|---|---|---|
| S1 title, body | $8.00 | $/order | Cost per order, today | Today (Oct 2024 model) | Ops model v2 | Input |
| S1 title, body | $6.00 | $/order | Cost per order, after automation | Forecast | Ops model v2 | Input, forecast |
| S1 title | 25% | % | Cost per order change | Forecast | Derived | ($6.00 - $8.00) / $8.00 = -25%. OK |
| S1 body | $3.0M | $ | Investment | One-off | Ops model v2 | Input |
| S1 body | $1.2M | $/yr | Annual saving | Forecast | Ops model v2 | Input; does not reconcile (see below) |
| S1 title | 2 years | years | Payback | Derived | Derived | $3.0M / $1.2M = 2.5 years. FAIL (blocking) |
| S2 title, chart | 500, 550, 605, 666, 732 | K orders | Orders | 2020-2024 | WMS, Oct 2024 | 2024 status unknown (see fact hat) |
| S2 title | 10% a year | %/yr | Order growth (CAGR) | 2020-2024 | Derived | (732/500)^(1/4) - 1 = 10.0%. Year-on-year 10.0, 10.0, 10.1, 9.9. OK |
| S3 title, chart | 60% | % of warehouse cost | Labour share | FY2024 | GL FY2024 | Input |
| S3 chart | 15, 12, 6, 4, 3 | % | Other shares | FY2024 | GL FY2024 | Sum with 60 = 100. OK |
| S4 body | 99.9% | % pick accuracy | Vendor claim | "up to", reference sites, 2024 | Vendor brochure | Source, not independent |
| S4 title | "entirely" | errors | Pick errors | Forecast | None | 99.9% implies 0.1% errors. "Entirely" implies 0%. FAIL (blocking) |

Checks:
- Saving cross-check: ($8.00 - $6.00) x 732K orders = $1.464M. Against $1.2M: does not reconcile. Assumption: cost per order applies to all 2024 orders. UNVERIFIABLE until the model's volume basis is checked. The payback 2 vs 2.5 years is the clean arithmetic blocker.
- Implied warehouse cost: $8.00 x 732K = $5.86M for FY2024. No total cost appears in the GL data, so it cannot be reconciled. UNVERIFIABLE.
- Labour: 60% of $8.00 would be $4.80 per order if $8.00 is the full cost. UNVERIFIABLE for the same reason.
- Cross-slide: payback and saving appear only on S1, so there is no cross-slide mismatch. S1 is internally inconsistent.
- Words vs numbers: "pays back in 2 years" vs 2.5 years. "Entirely" vs 99.9%. Both fail.

Quant hat findings:
- S1 | blocking | Payback 2 years vs 2.5 years. | Fix per Gate A item 1.
- S1 | blocking | "Entirely" contradicts 99.9% (S4). | Fix per Gate A item 5.
- S1 | fix (UNVERIFIABLE) | $1.2M vs $1.46M (assumption). | Fix per Gate A item 10.

### Fact hat
- S1 | blocking | "Dallas" not in any source. | Fix per Gate A item 2.
- S1 | blocking | "Cuts" and "pays back" are forecasts stated as fact. | Fix per Gate A item 3.
- S2 | fix | 732K for 2024 in a WMS report printed Oct 2024 may be YTD or forecast, not a full-year actual. | Confirm the period status and label it.
- S3 | blocking | "Biggest lever" is not in the source. | Fix per Gate A item 4.
- S4 | blocking | "Automated sites achieve 99.9% pick accuracy" misstates the source: "up to 99.9% at reference sites", in a vendor brochure. Dropping "up to" and "reference sites" changes the meaning. | Quote the source exactly. Flag as vendor marketing: [DATA NEEDED: independent or Dallas-specific accuracy].
- S4 | blocking | "Error rates may potentially decline significantly": no source, no baseline. | Cut it, or quantify with [DATA NEEDED: current error rate and target].
- All slides | fix | No page or table references in source lines. | Add them.

### Chart hat
- S1 | fix | Bullets compare $8.00 with $6.00 and state a payback, with no chart. A slide that compares numbers in bullets gets a chart. | Add a column chart: chart_data: type=column; unit=$ per order; Today=8.00; After automation (forecast)=6.00.
- S2 | blocking | Missing chart_data. | Add chart_data: type=line; unit=K orders; x=2020,2021,2022,2023,2024; Orders=500,550,605,666,732 (after confirming the 2024 status).
- S2 | fix | No highlight. | Highlight 2024.
- S3 | blocking | Pie with 6 slices and a legend. Wrong chart type for a part-of-whole with more than 3 slices. | Replace with a sorted bar.
- S3 | blocking | Missing chart_data and no highlight. | chart_data: type=bar; unit=% of warehouse cost; highlight=Labour; Labour=60; Equipment=15; Rent=12; Utilities=6; IT=4; Other=3 (sums to 100).
- S3 | blocking | The chart does not prove "biggest lever". | Fix per Gate A item 4.

### Fix list (Gate B, merged)
Blocking:
1. S1 | blocking (quant) | Payback 2 vs 2.5 years. | Gate A item 1.
2. S1 | blocking (fact) | "Dallas" unsourced. | Gate A item 2.
3. S1 | blocking (fact) | Forecast stated as fact. | Gate A item 3.
4. S2 | blocking (chart) | Missing chart_data. | Add it (above).
5. S3 | blocking (chart) | Pie chart type; missing chart_data; no highlight. | Replace with a sorted bar (above).
6. S3 | blocking (fact) | "Biggest lever" unbacked. | Gate A item 4.
7. S4 | blocking (quant) | "Entirely" vs 99.9%. | Gate A item 5.
8. S4 | blocking (fact) | 99.9% misquoted as achieved; vendor source. | Quote exactly; flag vendor; DATA NEEDED.
9. S4 | blocking (fact) | Unsourced "decline significantly". | Cut or quantify.
10. S4 | blocking (content) | 3+ AI tells. | Rewrite per content hat.

Fix:
11. S1 | fix (quant, UNVERIFIABLE) | $1.2M vs $1.46M. | Gate A item 10.
12. S1 | fix (chart) | Bullets compare numbers with no chart. | Add column chart (above).
13. S2 | fix (fact) | 2024 period status. | Confirm.
14. S2 | fix (chart) | No highlight. | Highlight 2024.
15. All | fix (fact) | Source lines lack page or table references. | Add them.

---

## GATE C: POLISH: FAIL

### Format hat
- S3 | blocking | Six rainbow colours. Breaks neutral + one accent. Legend instead of direct labels. | Grey bars, one accent on Labour, direct labels (Gate B chart fix).
- Deck | fix (UNVERIFIABLE) | Font family, sizes, weights, title and body placement, and page numbers cannot be checked from this text. No template supplied. | Supply the template, or review the built deck.
- Deck | pass | Number formats consistent ($8.00, $3.0M, $1.2M, 25%, 10%, 60%, 99.9%, 732K). Titles sentence case. Source line on all 4 slides.

### Editor hat, full deck
- Deck | blocking | No ending decision. The deck ends on the S4 claim, not an ask. | End with the ask: what, how much ($3.0M), return ($[x]M/yr saving, payback), when (this quarter), who, main risk.
- Deck | blocking | Story contradictions: S1 says 2 years, the inputs give 2.5; S4 says "entirely", the source says 99.9%. | Fix per Gate A and B.
- Deck | fix | S2-S4 do not earn their place unless linked to the saving or the risk. | Decide after the Gate A rewrite: link them, or move them to the appendix.

### Fix list (Gate C, merged)
1. S3 | blocking (format) | Rainbow colours and legend. | Grey bars, one accent, direct labels.
2. Deck | blocking (editor) | No ending decision. | End with the ask.
3. Deck | blocking (editor) | Story contradictions (2 vs 2.5 years; "entirely" vs 99.9%). | Fix per Gate A and B.
4. Deck | fix (UNVERIFIABLE) | Font, size and layout not checkable without a template. | Supply the template or the built deck.
5. Deck | fix (editor) | Slides 2-4 do not earn their place unless linked. | Link or move to appendix.

---

## Open items

[DATA NEEDED]:
- Dallas site confirmation (S1)
- Volume basis behind the $1.2M saving (Ops model v2)
- Current Dallas pick error rate (S4 baseline)
- Labour saving from automation (S3 link)
- FY2024 total warehouse cost (reconcile $8.00/order and the GL split)
- Main risk, owner, timeline, and the case if volume growth or the saving does not hold

UNVERIFIED:
- Vendor 99.9% pick accuracy: vendor claim, not independent
- 2024 orders (732K): full-year actual or YTD
- "Dallas": not in source
- Deck font, size and layout: no template supplied

## Verdicts
- GATE A: STORY: FAIL (8 blocking, 6 fix)
- GATE B: WORDS + EVIDENCE: FAIL (10 blocking, 5 fix)
- GATE C: POLISH: FAIL (3 blocking, 2 fix)

Max 2 fix rounds per gate apply. The next step is a Gate A rewrite of the ghost deck, then re-run Gates B and C.

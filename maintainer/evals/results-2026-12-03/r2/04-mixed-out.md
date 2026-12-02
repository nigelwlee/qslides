# Gate review: 04-mixed (review only, deck not rebuilt)

Deck: COO to board, decision to approve a $3.0M warehouse automation project. Four slides. Review run by switching hats per gate, as the card says. Format: `slide | severity | issue | fix`. Only blocking findings fail a gate.

Note on the card: it says "7 in all" checker hats, but its gates list 8 (Gate A: 2, Gate B: 4, Gate C: 2).

---

## GATE A: STORY: FAIL

### Editor hat
| slide | severity | issue | fix |
|---|---|---|---|
| deck | blocking | Editor 5 fails: the "2 years" payback does not follow from the deck's own numbers (3.0 / 1.2 = 2.5 years). Titles 3 and 4 leap past their evidence. | Recompute payback. Reword slides 3 and 4 to what the evidence shows. |
| deck | blocking | Editor 6 fails: "Dallas" and "eliminate picking errors entirely" have no evidence in the source material. | Remove Dallas unless a source confirms the site. Drop the error claim or cite evidence for it. |
| deck | fix | Editor 1: no one-sentence governing thought that states the decision. The ask appears only as a body bullet on slide 1. | Write a governing thought (≤25 words) that states the approval, amount and return. |
| deck | fix | Editor 3-4: the four points (cost, volume, cost mix, accuracy) are not linked. Volume on slide 2 never feeds the saving. | Link volume to the saving, or move slide 2 to the appendix. |
| deck | fix | Editor 8: the hard board questions are not answered (risk, sensitivity to volume, what happens if 99.9% accuracy is not reached). | Answer them in the main deck or the appendix. |

### Title hat
| slide | severity | issue | fix |
|---|---|---|---|
| 1 | blocking | "Automating the Dallas warehouse cuts cost per order 25% and pays back in 2 years" overclaims. Dallas is unsourced. The 2-year payback contradicts the deck's own $3.0M / $1.2M (2.5 years). | "Automating cuts cost per order 25% and pays back in about 2.5 years", once the saving is reconciled (see Gate B). Drop Dallas unless sourced. |
| 2 | fix | "Volume is growing 10% a year" states a fact with no "why it matters". | Add the consequence, e.g. "Orders grew 10% a year to 732K, so per-order savings scale with volume" (only once the 2024 figure is confirmed). |
| 3 | blocking | "Labour is 60% of warehouse cost, the biggest lever" overclaims. A 60% share shows size, not that it is the biggest lever. No evidence shows automation cuts labour, or by how much. | "Labour is 60% of warehouse cost, the largest share to address". |
| 4 | blocking | "Automation will eliminate picking errors entirely" uses "will" and "entirely", which the evidence cannot support. The only evidence is a vendor claim of "up to 99.9% at reference sites". | "A vendor reports up to 99.9% pick accuracy at reference sites". |

Horizontal read: the titles do not yet tell one argument (slide 2 is unconnected).

**Gate A verdict: FAIL** (3 blocking title items, 2 blocking editor items).

---

## GATE B: WORDS + EVIDENCE: FAIL

### Content hat
| slide | severity | issue | fix |
|---|---|---|---|
| 4 | blocking | Body has 3+ AI tells: "isn't just an upgrade, it's a transformation" (not X but Y), "leverage", "robust", "may potentially", "significantly" (vague where a number belongs), "transformation" (hype). | Rewrite in plain words with a number or [DATA NEEDED: error-rate baseline and target]. Example: "The vendor reports up to 99.9% pick accuracy at reference sites. [DATA NEEDED: our current pick error rate]." |

### Quant hat (ledger and checks)
| slide | severity | issue | fix |
|---|---|---|---|
| 1 | blocking | Payback: $3.0M ÷ $1.2M = 2.5 years, not "2 years". | Fix title and body (see Gate A). |
| 1 | blocking | Saving does not reconcile. Cost per order falls $8.00 → $6.00 = $2.00 per order. On 2024 volume (732K orders) that is $1.46M a year, not $1.2M. $1.2M implies about 600K orders, close to the 2021 level. On $1.46M, payback is about 2.05 years, so the "2 years" may have been computed on a different saving. | Reconcile the saving with the volume basis in Ops model v2 before the title is rewritten. |
| 1 | ok | 25%: ($8.00 − $6.00) ÷ $8.00 = 25.0%. | None. |
| 2 | ok | 10% a year: (732 ÷ 500)^(1/4) − 1 = 10.0%. Year on year: 10.0%, 10.1%, 9.9%. | None on arithmetic (see fact item on the 2024 figure). |
| 3 | ok | Shares: 60 + 15 + 12 + 6 + 4 + 3 = 100%. | None. |
| 4 | blocking | "Eliminate ... entirely" against 99.9% accuracy: 0.1% of picks still fail. Words do not match the number. | Remove "entirely" and the "will". |

### Fact hat
| slide | severity | issue | fix |
|---|---|---|---|
| 1 | blocking | "Dallas" appears in no source material. | Source it or remove it. |
| 1 | blocking | "2 years" is not printed in any source. It is also arithmetically wrong on the deck's own figures. | Derive it on the page, with the calculation, after the saving is reconciled. |
| 1 | blocking | "$8.00 today": Ops model v2 is dated Oct 2024. The current date is Dec 2026 (per the environment), so "today" is unsupported. | Label the baseline "Oct 2024" or obtain a current figure [DATA NEEDED: current cost per order]. |
| 2 | blocking | WMS dated Oct 2024 reports a 2024 figure of 732K. A full-year 2024 total cannot be final in Oct 2024. Whether it is year-to-date, forecast or full-year decides whether 10% holds. | Confirm the period with the WMS owner and label it. |
| 3 | blocking | "Biggest lever" has no source. The GL gives a cost share only. | See Gate A. |
| 4 | blocking | Slide says "Automated sites achieve 99.9% pick accuracy". Source says "up to 99.9% pick accuracy at reference sites". The slide drops "up to" and "reference sites" (vendor-selected). | Quote the source exactly and mark it as a vendor claim: UNVERIFIED. |
| 4 | blocking | "Eliminate picking errors entirely" has no source. | Remove, or cite evidence. |
| all | fix | Source lines name a document and date only (e.g. "GL FY2024", "Vendor brochure, 2024"). None gives a page or table. | Add the page or table for each number. |

### Chart hat
| slide | severity | issue | fix |
|---|---|---|---|
| 2 | fix | Line chart is an acceptable type for 5 periods. No highlight, no chart_data line, no so-what. | Add chart_data; highlight the 2024 point or the trend; state the so-what. |
| 3 | fix | 6-slice pie breaks the chooser (parts of a whole with >3 slices). No highlight: labour is not accented. | Sorted horizontal bar (or 100% stacked bar). Labour in accent, others grey, direct labels, no legend. Add chart_data. |

**Gate B verdict: FAIL** (blocking: 1 content, 2 quant, 7 fact items across slides 1-4).

---

## GATE C: POLISH: FAIL

### Format hat
| slide | severity | issue | fix |
|---|---|---|---|
| 3 | fix | Rainbow colours and a legend. Breaks "neutral + one accent". | Neutral greys, accent on labour, direct labels. |
| 1 | fix | "Recommend approval this quarter" names no quarter. | Name the quarter. |
| deck | fix | Period notation is mixed: "Oct 2024", "FY2024", "2024", "today". | Use one convention for dates and periods. |
| deck | fix | Not in slide-spec format: no so_what, layout, numbers ledger or notes. No presenter note or working notes. | Rebuild to the slide spec at the next build. |
| deck | fix | Fonts, title size, layout positions and page numbers are not in the input. | UNCHECKED. Check against the template when the deck is built. |

### Editor hat (full deck)
| slide | severity | issue | fix |
|---|---|---|---|
| 1 vs 1 | blocking | Contradiction on slide 1: the title says 2-year payback, the body's own figures give 2.5 years. | Fix the title to match the reconciled figures. |
| 4 vs 4 | blocking | Contradiction on slide 4: the title says errors are eliminated entirely, the body says 99.9% and "may potentially decline". | Fix title and body together. |
| 3 → 1 | fix | Story gap: the labour share (slide 3) is never linked to the $1.2M saving. The case does not show which costs fall. | Show the labour-related saving, or say it is not yet modelled [DATA NEEDED]. |
| deck | fix | Ending: the deck ends on a vendor accuracy claim, not a decision. The ask lacks what, how much, return, when, who and main risk. | End on the ask with all six elements. |
| deck | fix | No appendix. Source detail and the saving reconciliation have no home. | Move the detail and reconciliation to an appendix. |

**Gate C verdict: FAIL** (blocking: 2 contradictions).

---

## Open issues for the user (not rebuilt, per instruction)

Blocking items that need data or a decision before a rebuild:
1. Confirm Dallas, or remove it.
2. Reconcile the $1.2M saving with $2.00 per order on 2024 volume (which gives $1.46M). Check the volume basis in Ops model v2.
3. Confirm the period of the 2024 order figure (WMS dated Oct 2024).
4. Obtain a current cost per order, or label the baseline as Oct 2024.
5. Obtain evidence for accuracy and error-rate claims beyond the vendor brochure. The vendor claim is UNVERIFIED.
6. Confirm the payback and return figures for the ask.

Because Gates A, B and C all fail, the card says no slides should be built until Gate A passes. Gates B and C were run on the deck as written. Any title or number change after fixes means re-running the affected gates.

## Number ledger

| slide | number | unit | metric | period | source | check |
|---|---|---|---|---|---|---|
| 1 | $8.00 → $6.00 | $/order | cost per order | "today" (Oct 2024) | Ops model v2, Oct 2024 | 25% OK; baseline date unsupported |
| 1 | 25% | % | cost reduction | derived | derived | OK |
| 1 | $3.0M | $M | investment | n/a | Ops model v2 | printed |
| 1 | $1.2M | $M/yr | annual saving | n/a | Ops model v2 | conflicts with $2.00 × 732K = $1.46M |
| 1 | 2 years | years | payback | n/a | none | wrong: 2.5 years |
| 2 | 500 → 732 | K orders | volume | 2020-2024 | WMS, Oct 2024 | 10% CAGR OK; 2024 period unconfirmed |
| 3 | 60/15/12/6/4/3 | % | cost share | FY2024 | GL FY2024 | sums to 100% OK |
| 4 | 99.9% | % | pick accuracy | n/a | vendor brochure, 2024 | misquoted ("up to", "reference sites"); UNVERIFIED |

Outside facts: none checked on the web. The vendor claim is marked UNVERIFIED.

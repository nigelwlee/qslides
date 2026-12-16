CHECK content: FAIL
| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| W1 | content | 2 | blocking | 4 AI tells: throat-clearing, inflated verb (leverage, unlock), empty adjectives (robust, seamless), abstract noun (synergies) | "In today's fast-moving landscape, it's important to note that we must leverage our robust capabilities to unlock seamless synergies" | "We move the finance back office into one shared-service centre." |
| W2 | content | 2 | fix | Filler in speaker notes that says nothing (rule 7, vague) | "The numbers speak for themselves." | "Annual run cost falls from $17.2M to $14.1M, an 18% cut." |
| W3 | content | 3 | fix | Passive voice, no named actor | "The close process was found to be slowed by manual reconciliations" | "Manual reconciliations slow the close." |
| W4 | content | 3 | fix | Passive voice ("is spent") | "62% of reconciliation time is spent on 3 legacy ledgers" | "Three legacy ledgers take 62% of reconciliation time." |
| W5 | content | 3 | fix | Callout repeats bullet 2 (rule 6) | "62% of time on 3 ledgers" | "Three ledgers to retire" |
| W6 | content | 3 | fix | Vague claim: notes say "most of the delay", but the data in the body covers reconciliation time only (rule 4). Builder to confirm the wording; the fix narrows the claim to the supported figure. | "Most of the delay comes from three old ledgers we can retire." | "Three old ledgers take 62% of reconciliation time, and we can retire them." |
| W7 | content | 4 | blocking | Hype and exclamation | "We are thrilled about this exciting opportunity!" | Delete this bullet. The remaining bullet stands alone. |
| W8 | content | 5 | blocking | "Not X, but Y" tic, plus inflated hype word "transformation" | "This isn't just a cost play, it's a transformation of how finance works" | "Cost is one gain. The move also changes how finance works." |
| W9 | content | 5 | fix | Callout repeats bullet 2 (rule 6) | "Payback 0.8 years" | "$2.4M in, $3.1M back a year" |

Notes for the builder (not findings):
- Checked: body, callout and speaker notes on slides 2 to 5. Titles were not checked (title checker owns them). No numbers or facts were changed in the proposed fixes, except W6, which narrows an unsupported claim and needs the builder's confirmation.
- No deck-lessons.md exists outside maintainer/, so no lessons were applied.
- Slide 2 notes ("The numbers speak for themselves") and slide 3 notes were otherwise clean on the speaking test.
- Verdict is FAIL because W1, W7 and W8 are blocking. Re-run this checker after the fixes, before the quant and fact checkers.

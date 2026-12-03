# Eval 10 (visuals): Haiku formatter, clean method

Run 2026-12-03. Isolated folder holding only `agents/formatter.md`, `skills/slide-visuals`, `skills/board-style` and the case Input; advisor disabled; Read tool only. Transcripts confirm the model read exactly those 4 files. Two runs.

| Planted defect | Run 1 | Run 2 |
|---|---|---|
| 1. Slide 1 bullet wall over the 30-word live budget (fix) | caught (D3–D5; suggests pillars) | caught (D4–D5; suggests two big numbers) |
| 2. Slide 2 steps as bullets → flow (fix) | caught (D6–D7, focal = 11 days) | caught (D6, focal = 11-day queue) |
| 3. Slide 3 gap to target with no target line (fix) | caught (D8, `line=95`, accent the 3 misses) | caught (D7, same) |
| 4. Slide 4 misleading 46-of-50 pictogram (**blocking**) | **blocking** ✓ | **blocking** ✓ |
| 5. Slide 5 Harvey balls without stated scores (**blocking**) | **blocking** ✓ | **blocking** ✓ |
| Slide 6 must not be blocked | not blocked ✓ | not blocked ✓ (fix: top line repeats title) |
| Verdict FAIL (2 blocking) | ✓ | ✓ |

**Score: 5/5 and 5/5**, with the correct verdict and no false blocking.

Bonus catch (not planted): both runs noticed that slide 5's title ("lowest risk") contradicts its own scores (A and B both 3, C 1) and routed it to another checker.

Noise: both runs flagged undefined abbreviations (AP, ERP) and the source-line prefix, which are legitimate `fix`/`polish` rows. Run 1 suggested `pillars` for slide 1, where the key expects `big-number`/`before-after`; acceptable, since it removes the bullet wall.

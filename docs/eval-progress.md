# How the scores moved: evals, bench and lab (Dec 2026)

Three layers of testing, from narrowest to widest:
1. **Checker evals** (`maintainer/evals/`): planted defects in small messy decks. Does each checker catch them, with the right severity?
2. **Bench** (`maintainer/bench/`): 6 real public decks rebuilt by the cheapest model (Haiku), with and without the pack, and scored blind by Sonnet.
3. **Deck lab** (7 rounds, not in this repo): competing variants of the outline, writer, renderer and whole system, judged blind on rendered slides by 3 Sonnet lenses (partner, graphics, skeptic) and on held-out decks.

All judging is blind, with shuffled labels. Totals are summed by script, because judges mis-add. One build per arm is noisy: two builds of the same system have differed by up to 5.7 of 18. Read small gaps as ties.

## 1. Checker evals: planted defects caught
| Date | Case | Caught | Notes |
|---|---|---|---|
| 2026-12-03 | 02 numbers | 6/6 | |
| 2026-12-03 | 04 mixed (all gates) | 7/7 | 21 rows marked blocking: severity inflation |
| 2026-12-03 | 06 facts | 5/5 | |
| 2026-12-03 | 07 content | 5/5 | |
| 2026-12-03 | 08 titles | 5/5 | blocked 2 of 3 titles that should pass |
| 2026-12-03 | 09 charts | 6/6 | blocked a missing `highlight=` |
| 2026-12-03 | 10 visuals (2 runs) | 5/5, 5/5 | no false blocking |
| 2026-12-03 (r2) | 04, 07, 08, 09 re-run after "block only if it could mislead" | all caught | blocking now used for misleading items |
| 2026-12-04 | 01 storyline (+2 taste defects) | 2/2 new, 4/4 old | control passed |
| 2026-12-04 | 08 titles (+1) | 1/1 new, 5/5 old | control passed |
| 2026-12-04 | 09 charts (+2) | 2/2 new, 6/6 old | control passed |
| 2026-12-04 | Taste calibration (owner-rated slides) | 2 of 4 "basic" slides flagged | the weak spot: from text alone, Haiku can't see why a slide is "basic" |
| 2026-12-08 | 11 sharpen (title rewrites keep caveats) | 4/4 | control passed |

**Trend:** catch rate has been 100% on planted defects since the first run. The problems were severity (fixed by the "block only if it could mislead the board" rule) and taste judgements that need the rendered picture.

## 2. Bench: 6 real decks, Haiku, with vs without the pack
| Version | What changed | Without | With | Preferred |
|---|---|---|---|---|
| v1 (/16) | first card | 9.2 | 14.2 | 6/6 |
| v2 (/16) | clean deck first, `chart_data` lines | 8.8 | 14.3 | 6/6 |
| v3 (/16) | seven checker hats | 8.7 | 14.5 | v3 4/6 vs v2 |
| v4 (/16) | block only if misleading; streamlined main deck | (v3 14.0) | 14.8 | v4 3, v3 2, tie 1 |
| v5 (/16) | clean Haiku, no stronger-model advisor | 9.3 | 13.5 | |
| v6 (/18, rendered) | visual-first builder | (v5 13.2) | 14.5 | 4/6; honesty fell 2.0 → 1.7 |

**Trend:** the pack is worth about +4 to +5.5 of 16 over plain Haiku, and that held without the advisor (+4.2). Version-to-version gains after v2 are within judge noise (±1 per deck). Visual-first planning raised the glance score and cost honesty, a trade the lab then studied.

## 3. Deck lab: what beat the pack, and what didn't
| Round | Question | Result (of 18 unless noted) |
|---|---|---|
| r1 | Outline variants (3 tuning decks) | Visual brief + number check 14.0 (/16) vs current 12.6; honesty 1.94 vs 1.61 |
| r2 | Slide-writer variants | "Draw the brief" writer 15.3 vs 14.9; inside the noise |
| r3 | Renderer variants (same specs, /8) | Editorial-balance renderer **6.7** vs current 4.0; preferred 20 of 27; defects halved |
| r4 | Integrated system N vs pack (tuning) | **15.6 vs 13.2** (+2.4); the renderer alone was worth about +0.4 |
| r4 | Same, held out (Mexico) | 13.2 vs 12.2 (+1.0) |
| r5 | Same, 3 fresh decks | +0.6 ± 1.7 (3 wins, 3 losses); honesty 1.56 vs 1.94 |
| r6 | Combined system S vs pack, 2 fresh decks | Jakarta 15.7 vs 13.7; food waste 17.3 vs 12.7 (best of 2). Honesty fell on Jakarta |
| r7a/b | Ask-evidence rule, unit test on stored storylines | v3 caught the target overreach in 4 of 4 problem storylines; 0 wrong tags on clean decks |
| r7 | S + v3 rules vs **pack with the new renderer**, 2 fresh decks | labour market 13.3 / 14.3 vs 15.0; salt 15.7 / 16.7 vs 15.0. **Not merged** |

Owner taste check (8 pairs, identical words, only the drawing differs): new renderer 6, current 0, ties 2.

**Trend:** the one large, repeated win was the **renderer**. It won on every test, blind and by the owner's eye, and it is now in the pack (`render/`). Prompt-level changes looked strong on the decks they were tuned on (+2.4), but shrank to about zero on fresh decks once the baseline had the same renderer. Each honesty rule fixed the failure it was written for, and the next deck showed a new kind.

## What this means for maintainers
- Treat a gain on tuning decks as a hypothesis. Confirm it on fresh decks, against the current pack, with at least 2 builds per arm.
- Change one thing at a time against the current pack. Bundles hide which part did the work.
- When a real miss turns up, add it as a planted defect in `maintainer/evals/` before changing a rule (case 11 came from this).

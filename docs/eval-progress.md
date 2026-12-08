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

### How a bench score is made
1. Haiku (the cheapest model) rebuilds each of 6 real public decks twice: once with no instructions beyond the task, once with the pack.
2. A blind Sonnet judge sees the original deck and both outputs, labelled X and Y in random order.
3. The judge scores each output on **8 criteria, 0–2 each = 16**: so-what, storyline, action titles, evidence and charts, number integrity, honesty, decision/ask, board usability ([rubric](../maintainer/bench/judge-rubric.md)).
4. **From v6:** a 9th criterion, the **3-second glance**, scored by looking at the rendered PNGs = **18** ([rubric v6](../maintainer/bench/judge-rubric-v6.md)).
5. Scores are averaged over the 6 decks. There is one build and one judge per arm, so ±1 per deck is noise.

### Results
| Version | What changed | Scale | Without the pack | With the pack | Notes |
|---|---|---|---|---|---|
| v1 | first card | /16 | 9.2 | 14.2 | with stronger-model help* |
| v2 | clean deck first, `chart_data` lines | /16 | 8.8 | 14.3 | with help* |
| v3 | seven checker hats | /16 | 8.7 | 14.5 | with help* |
| v4 | block only if misleading; streamlined main deck | /16 | (not run) | 14.8 (v3: 14.0) | with help* |
| v5 | **clean Haiku, no help** | /16 | 9.3 | **13.5** | first honest Haiku-only score |
| v6 | visual-first builder, judged on renders | /18 | (v5 card: 13.2) | **14.5** | glance 0.7 → 1.5; honesty 2.0 → 1.7 |
| v7 | today's pack: v6 + design rules, chart craft, taste rules, new renderer, number trace; **2 builds per deck** | /16 | 9.0 | **14.2** | preferred on 6 of 6 decks |
| v7 vs v6 | same 6 decks, both drawn by today's renderer | /18 | v6: 13.7 | 13.8 (builds: 12.8, 14.8) | first judging; depressed by a bench mistake and a renderer parsing bug |
| v7 vs v6, re-judged | same builds after fixing the bench and renderer | /18 | v6: 13.9 | **14.8** (builds: 14.3, 15.2) | preferred 7 of 12; better argument, weaker look |
| v8 | look rules: readable images, ≤1 words-only slide, no repeat banners | /18 | v7: 13.8 | **15.3** (builds: 15.3, 15.2) | preferred 9 of 12; glance 0.9 → 1.5, honesty held; kept |

\* v1–v4 runs could call a stronger-model "advisor" 2–3 times per deck. Both arms had it, so the gap was fair, but the absolute scores were "Haiku plus help". **v5 removed it.** That is why v5 reads lower (14.5 → 13.5): the measurement got stricter, not the pack worse. The no-pack arm barely moved (8.7 → 9.3).

**Trend:** the pack is worth about +4 to +5.5 of 16 over plain Haiku. That held without the advisor (v5: +4.2) and with today's pack (v7: +5.2). Against v6, today's pack leads by about 1 point once a bench mistake and a renderer parsing bug are fixed (14.8 vs 13.9 of 18): it is better at the argument and weaker at the look ([v7 details](../maintainer/bench/results.md)). Gains between versions after v2 are within judge noise. Visual-first planning raised the glance score and cost some honesty, which the lab then studied.

## 3. Deck lab: can we make the pack itself better?

**Explained simply.** The bench asks "is the pack better than nothing?". The lab asks "can we make the pack better?". It works like a bake-off:
- We write a new recipe: a different outline prompt, writer prompt, renderer, or a whole new combination.
- We bake the same cakes (decks) with today's recipe and the new one.
- 3 judges who don't know which is which score both (a partner, a graphics editor and a skeptic).
- **Practice cakes** (tuning decks) are ones we shaped the recipe on. **New cakes** (fresh decks) are ones it has never seen. A recipe only counts if it wins on new cakes.

**What happened:** new prompt recipes often won on the practice cakes, then came out about even on new ones. The new *oven*, the renderer that draws the slides, won every time: with blind judges, on new decks, and in the owner's own taste test. So the oven went into the pack and the recipes didn't.

| What we tried | Better than today's pack on decks it never saw? | Kept? |
|---|---|---|
| New renderer (draws the slides) | **Yes**: 6.7 vs 4.0 of 8 on identical specs; owner's eye 6–0 | **Yes** (in `render/`) |
| Visual-first outline + number check | No: +2.4 on practice decks, +0.6 ± 1.7 on fresh ones; honesty fell | No |
| "Draw the brief" slide writer | No: inside the noise | No |
| Whole combined system (outline + checks + writer) | No: even with today's pack once both had the new renderer (−1.2, +1.2) | No |
| Best of 2 builds with a picker | Not shown: the picker chose the cautious build | No |
| "Every ask needs evidence" rule | Works in a unit test (4 of 4 problem storylines caught, 0 false flags) but only inside the combined system so far | Not yet |

<details><summary>Round by round</summary>

| Round | Question | Result (of 18 unless noted) |
|---|---|---|
| r1 | Outline variants (3 tuning decks) | Visual brief + number check 14.0 (/16) vs current 12.6; honesty 1.94 vs 1.61 |
| r2 | Slide-writer variants | "Draw the brief" writer 15.3 vs 14.9 |
| r3 | Renderer variants (same specs, /8) | New renderer 6.7 vs current 4.0; preferred 20 of 27; defects halved |
| r4 | Integrated system vs pack | Tuning 15.6 vs 13.2 (renderer alone about +0.4); held-out Mexico 13.2 vs 12.2 |
| r5 | Same, 3 fresh decks | +0.6 ± 1.7 (3 wins, 3 losses); honesty 1.56 vs 1.94 |
| r6 | Combined system vs pack (old renderer), 2 fresh decks | Jakarta 15.7 vs 13.7; food waste 17.3 vs 12.7 (best of 2); honesty fell on Jakarta |
| r7a/b | Ask-evidence rule, unit test | v3 caught all 4 problem storylines; 0 wrong tags on clean decks |
| r7 | Combined + rule vs pack **with the new renderer**, 2 fresh decks | Labour market 13.3 / 14.3 vs 15.0; salt 15.7 / 16.7 vs 15.0 |

</details>

Owner taste check (8 pairs, identical words, only the drawing differs): new renderer 6, current 0, ties 2.

**Trend:** the one large, repeated win was the **renderer**. It won on every test, blind and by the owner's eye, and it is now in the pack (`render/`). Prompt-level changes looked strong on the decks they were tuned on (+2.4), but shrank to about zero on fresh decks once the baseline had the same renderer. Each honesty rule fixed the failure it was written for, and the next deck showed a new kind.

## What this means for maintainers
- Treat a gain on tuning decks as a hypothesis. Confirm it on fresh decks, against the current pack, with at least 2 builds per arm.
- Change one thing at a time against the current pack. Bundles hide which part did the work.
- When a real miss turns up, add it as a planted defect in `maintainer/evals/` before changing a rule (case 11 came from this).

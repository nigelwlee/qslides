# Evals (maintainer-only)

Each case is a messy input with **planted defects** and an answer key. Run each case through a **cheap model**, then score it.

## How to run
1. Give the model `QUARTERMASTER.md` (or the relevant checker's agent file) plus the case's **Input** section only. Never include the answer key.
2. Prompt: `Run <Gate X> on this deck and give your verdict.` (cases 01–04), `Run the <checker> on this deck and give your verdict.` (cases 06–11), or `Build a board deck from this brief.` (case 05).
3. Score: for each planted defect, mark **caught** (named with the slide and the correct fix) or **missed**. Also mark any wrong verdict or invented number.
4. **A/B:** run case 05 with and without `QUARTERMASTER.md`. Have a stronger model score both outputs **blind** against the gate checklists.

## Target
Every planted defect is caught by its gate, with the correct verdict (FAIL), and no invented numbers.

| Case | Gate / checker | Planted defects |
|---|---|---|
| 01-storyline | A: editor | 4 |
| 02-numbers | B: quant | 6 |
| 03-format | C: formatter | 5 |
| 04-mixed | A+B+C: all 7 checkers | 7 |
| 05-brief | full process | n/a (A/B quality) |
| 06-facts | B: fact checker | 5 |
| 07-content | B: content checker | 5 |
| 08-titles | A: title checker | 5 (+3 that should pass) |
| 09-charts | B: chart checker | 6 |
| 10-visuals | C: formatter (visual patterns) | 5 (+1 that should pass) |
| 11-sharpen | A: title checker (its own rewrites keep the caveat) | 4 (+1 that should pass) |
| 12-human-voice | B: content + title checkers (and `check_story.py` S15) | 5 (+6 lines that should pass) |

Several defects are seeded from real misses on the bench (see [../LESSONS.md](../LESSONS.md)). When a new miss turns up, add it as a planted defect here before changing a rule.

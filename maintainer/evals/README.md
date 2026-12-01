# Evals (maintainer-only)

Each case is a messy input with **planted defects** and an answer key. Run each case through a **cheap model**, then score it.

## How to run
1. Give the model `QUARTERMASTER.md` (or the relevant agent file) plus the case's **Input** section only. Never include the answer key.
2. Prompt: `Run <Gate X> on this deck and give your verdict.` (cases 01–04), or `Build a board deck from this brief.` (case 05).
3. Score: for each planted defect, mark **caught** (named with the slide and the correct fix) or **missed**. Also mark any wrong verdict or invented number.
4. **A/B:** run case 05 with and without `QUARTERMASTER.md`. Have a stronger model score both outputs **blind** against the gate checklists.

## Target
Every planted defect is caught by its gate, with the correct verdict (FAIL), and no invented numbers.

| Case | Gate | Planted defects |
|---|---|---|
| 01-storyline | A | 4 |
| 02-numbers | B | 5 |
| 03-format | C | 5 |
| 04-mixed | A+B+C | 3 (one per gate) |
| 05-brief | full process | n/a (A/B quality) |

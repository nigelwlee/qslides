CHECK title: FAIL
| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| T1 | title | 1 | blocking | 6 evidence ceiling | "Repackaging the SMB plan lifts ARR $4.2M a year for a $1.5M one-off cost" | "Modeled SMB repackaging adds $4.2M ARR a year against a $1.5M cost" |
| T2 | title | 2 | blocking | 3 insight; 7 specific words | "SMB churn overview" | "SMB churn doubled to 4.0% a month in 2024, five times Enterprise's 0.8%" |
| T3 | title | 3 | blocking | 2 length (21 words); 4 one idea ("so" joins a second claim); 6 evidence ceiling ("underpriced for its value" is not shown) | "SMB churn doubled to 4.0% a month after the March price change, so the plan is now underpriced for its value" | "SMB churn doubled to 4.0% a month; 41% of leavers say it is too expensive" |
| T4 | title | 4 | blocking | 6 evidence ceiling (causal "caused"; no control group) | "The March price change caused the churn spike" | "Churn rose from 2.0% to 4.0% after March; no control group tests the cause" |
| T5 | title | 5 | blocking | 1 formula (no quantified fact, no why it matters) | "Competitors charge more" | "Our $39 plan undercuts competitors by $10 to $20, leaving room to reprice" |
| T6 | title | 6 | blocking | 6 evidence ceiling ("keeps" and "without discounting core" are not shown by the pilot) | "A lighter $29 tier keeps price-sensitive users without discounting core" | "A $29 tier in the pilot drew 18% of would-be churners" |
| T7 | title | 7 | blocking | 6 evidence ceiling ("will", "eliminate" overclaim a model output) | "Repackaging will eliminate SMB churn" | "Modeled repackaging cuts SMB churn from 4.0% to 3.1% a month" |
| T8 | title | 8 | fix | 7 specific words ("new" is empty) | "Approve $1.5M now to launch the new tiers in Q3" | "Approve the $1.5M now to launch repackaged SMB tiers in Q3" |

Notes for the editor and builder (not title-wording checks):
- T1 and T7 both use "Modeled" because the evidence is pricing model v4 output. Keep that qualifier on any slide that repeats the figures.
- T5: the slide lists "us $39" without saying it is the SMB plan price. Confirm that before the title ships. "Leaving room to reprice" is an inference from the list prices, not a figure on the slide.
- T2 and T4 both rely on the 2.0% to 4.0% churn change. Keep the same wording and years across both.
- No deck-lessons.md was found outside maintainer/, so no lessons were applied.

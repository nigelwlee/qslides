id: kenya-s3
deck: zenodo-16633170
locate: 2.18 | 1.58
if_absent: fail
kind: story, chart
found: v9 build 1, slide 3 (owner review, 2026-12-09)
job: Show that the net-benefit stove mix avoids more health cost than the KNCTS-target mix, what that benefit is, and why.
problem: Two big numbers side by side (2.18 vs 1.58 bn USD). The gap isn't drawn, "health costs avoided" isn't explained, and nothing says what makes the modelled mix better.
## Assertions
- machine: pattern=chart
- machine: chart_type=column,bar
- machine: annotated
- machine: renders
- judge: The chart marks the gap between the two mixes, as a difference bracket or one highlighted bar with the gap labelled. Either gap counts: health costs avoided (2.18 vs 1.58 bn USD) or deaths avoided (10,871 vs 7,988 a year).
- judge: The slide says in concrete terms what the health benefit is, using the source's printed figures (deaths avoided, 10,871 vs 7,988 a year), or flags the meaning of "health costs avoided" as [DATA NEEDED].
- judge: The slide itself (not only its speaker notes) names what differs between the two mixes, using printed values (for example, LPG's stove share is 89 vs 50, with the unit flagged if it is unclear).

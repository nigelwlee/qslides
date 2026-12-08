id: gao-s3
deck: gao-08-941r
locate: 33 | 31
if_absent: fail
kind: renderer, chart
found: v9 build 1, slide 3 (bench judge, 2026-12-08)
job: Show the Army and Air Force taking about twice the 15.8-month standard.
problem: highlight=Army and Air Force matched no bar, so the chart had no highlight. Fixed in patterns.py: "and" splits into two names, a short name matches a longer label, and a highlight that names nothing is refused.
## Assertions
- machine: pattern=chart
- machine: highlight
- machine: renders
- judge: The Army and Air Force bars are visibly highlighted, and the 15.8-month standard is drawn as a line.

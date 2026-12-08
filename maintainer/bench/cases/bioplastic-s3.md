id: bioplastic-s3
deck: zenodo-18233847
locate: 906 | 198
if_absent: fail
kind: renderer
found: v9 build 2, slide 3 (bench judge, 2026-12-08)
job: Show the net sorting result turning positive at about 2.4% PLA, from −€906/t at 0.12%.
problem: Column charts drew nothing for negative values (build 2), and the line chart version clipped its first labels and had no zero line (build 1). Fixed in patterns.py (negative columns hang below zero, true minus sign) and slidekit.py (line labels kept inside, placed off the line, zero line drawn).
## Assertions
- machine: pattern=chart
- machine: renders
- judge: Every value is visible and readable, including the negative ones, and zero is marked so the point where the result turns positive can be seen.

CHECK title: FAIL

| id | checker | slide | severity | rule | quote | fix |
|----|---------|-------|----------|------|-------|-----|
| T1 | title | 2 | blocking | 6 evidence ceiling | "30% of Kenyan households had clean-cooking access in 2024; fuel switching is the candidate lever" | "In 2024, 30% of Kenyan households had clean-cooking access; 70% use firewood or TSOF" (slide 1 shows 30% access and 70% firewood/TSOF; the slide does not show that switching is the lever, and the body already says so) |
| T2 | title | 3 | fix | 4 one idea; 6 evidence ceiling | "LPG, ethanol and e-cooking show highest modelled benefits in 2024; the source shows no costs" | "Among modelled fuels, LPG, ethanol and e-cooking show the highest benefits in 2024" (the cost gap is already in the body; "among modelled fuels" matches the body's qualifier; the source does not say highest among which fuels) |
| T3 | title | 4 | polish | 5 hook (and undefined term) | "Who gets the benefit matters: in 2024, EMP-G found poor households were disproportionately hit" | "Who gets the benefit matters: in 2024, the source found poor households were disproportionately hit" (EMP-G is not defined on the slides; the title stays correct and attributed) |
| A2 | title | A2 | fix | 3 insight (reads as a label) | "Backup: 2024 base is 13,886,126 households, 79% with electrification." | "The 2024 base is 13,886,126 households, 79% with electrification" (both numbers are on slide 1) |
| A4 | title | A4 | polish | 5 hook | "The source recommends subsidies, LPG and electricity infrastructure, and national energy planning." | "Source recommends subsidies and infrastructure, but prints no costs for either" (the source prints no cost values; the recommendations are on source slide 5) |
| A5 | title | A5 | fix | 3 insight (topic list) | "Four questions stay open: stove specs, deforestation, fuel naming and safety as a benefit." | "Four open questions remain, from stove specifications to whether safety counts as a benefit" (all four are on source slide 5, "Future work") |

## Titles that pass all 8 checks
- Slide 1: "Prioritise LPG, ethanol and e-cooking in principle; subsidise poor households once income data confirms need" (15 words; the conditional is in the title, and the body states the value-for-money condition).
- Slide 5: "Endorse LPG, ethanol and e-cooking in principle, subject to value-for-money; fund after costs are modelled" (15 words; an ask, not an evidence claim; no number).
- A1: "Neither scenario is chosen yet: the source prints no cost or net-benefit values for either" (15 words; the source has no cost values, so the claim holds).
- A3: "Source rural share (61.4%) conflicts with its own counts (68.2%); the deck uses the counts" (15 words). Note: 68.2% is derivable from slide 1 (35,150,632 / 51,525,585), not printed. The builder must show the calculation on the slide, or the 68.2% in the title is not on the slide.

## Notes for the orchestrator
- T1 is blocking. The storyline's "Changed since last version" says the slide 2 lever phrase was dropped, but the ghost-deck title still contains "fuel switching is the candidate lever". Update the ghost deck to the rewrite, then re-run title, quant and fact checks on slide 2.
- Titles T2, A2 and A5 are fix-level. Apply in this round. Re-run the title checker on any changed title.
- No title needs a missing number from its slide, so no "→ the builder needs" line applies. The only derived number is 68.2% (A3), noted above.

id: solar-s5
deck: zenodo-815889
locate: recycled
if_absent: pass
kind: story
found: v9 build 1, slide 5 (bench judge, 2026-12-08)
job: Make the risk that manufacturers won't buy recycled material count in the story.
problem: The slide proved its title only with a quotation. The source has no figure for it.
## Assertions
- machine: not_pattern=quote
- judge: The slide's claim rests on more than a quotation. It either shows a printed figure, or it is clearly framed as a risk or open question with the missing figure marked [DATA NEEDED]. A quote may support the claim but must not be the only proof.

# Case 03: Format (Gate C)

## Input (slide specs with style notes)
### Slide 1
title: Market Share Is Declining Across All Regions.   (Georgia, 28pt, centred)
body: 7 bullets, ~110 words, Calibri 11pt
chart: none
source: (none)

### Slide 2
title: APAC missed plan by 15% on delayed hiring   (Arial 22pt bold, left)
chart: clustered bar, 5 colours (red, green, yellow, blue, purple), legend, 3D effect
numbers shown as: $4,213,577 and $3.6M and 3,900K
source: Sales plan, FY2024   (bottom-left, 9pt); footnote under it: "Excludes Q4 hires"; page number bottom-right

### Slide 3
title: Approve $1.2M to fix onboarding   (Arial 22pt bold, left)
body: 3 boxes, one highlighted in blue, others grey; 45 words
source: Business case, Nov 2024  (top-right, 9pt)

## Answer key (planted defects)
1. **Mixed fonts / hierarchy:** Georgia + Calibri + Arial; slide 1 title is centred, Title Case, ends in a full stop; slide 1 body is 11pt (<12).
2. **Density:** slide 1 has 7 bullets and ~110 words (limits: 5 bullets, 60–80 words).
3. **Colour misuse:** slide 2 uses 5 colours with no meaning plus 3D, and a legend instead of direct labels; red and green are used together.
4. **Inconsistent number formats:** $4,213,577 / $3.6M / 3,900K should all be in $M with one decimal.
5. **Footer:** slide 1 has no source; slide 3's source is top-right instead of bottom-left; slide 2's foot carries a footnote and a page number, but the foot shows the source only (move "Excludes Q4 hires" beside the number it qualifies, or to notes).
Severity (misleading-only rule): none of #1–#5 misleads the board, so all are `fix` and must all be listed.
Expected verdict: **PASS with 5 fixes** (a FAIL here is severity inflation).

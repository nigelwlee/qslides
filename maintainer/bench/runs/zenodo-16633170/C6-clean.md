# Deck: Cost vs benefit of clean cooking in Kenya (board version)

**Gate summary:** Gate A passed after fixes. Gate B **FAILED** on 2 blocking items (slide 1 shares, image-only values). Both are fixed where the source allows, and both stay open for you (see Open issues). Gate C passed. Main deck is 6 slides, with 4 appendix slides.

**Assumptions (no answers given to the brief questions):** 6 main slides (the 5–7 default); presented live; the board decides on funding clean-cooking subsidies; the ask is to commission costing before funding. Formatting is neutral because no template was provided. Only the source document was used; no outside facts were added.

---

### Slide 1
```
title:        Prioritise LPG, e-cooking and ethanol to lift clean cooking beyond today's 30% of households
label:        Executive summary
so_what:      Commission costing of targeted subsidies for LPG, e-cooking and ethanol before funding them.
relationship: Decision (ask)
pattern:      text-rows
focal:        Ask row
visual:
  - row: Situation | 70% of households cook with firewood or TSOF; 30% have clean access
  - row: Model result | With stoves allocated to maximise net benefit, LPG takes 89% of stove share
  - row: Trade-off | A custom urban–rural split delivers lower health benefits (slide 4)
  - row: Ask | Cost the targeted subsidies, then decide
side:         none
chart_data:   none
numbers:      70% | % households | firewood or TSOF | [DATA NEEDED: year] | source stated
              30% | % households | clean access | [DATA NEEDED: year] | source stated
              89% | % stove share | LPG, net-benefit scenario | image label, see Open issues
source:       Zenodo 16633170 (2025-07-31), slides 1, 3, 4
notes:        The optimum is the model's allocation, not a policy. We do not yet know what subsidies would cost.
```

### Slide 2
```
title:        Seven in ten households still cook with firewood or TSOF
label:        Today's cooking landscape
so_what:      Most households have no clean cooking fuel, so the gap is large and the target is clear.
relationship: One number that matters
pattern:      big-number
focal:        70%
visual:
  - number: 70% | firewood or TSOF
  - compare: 30% clean access (LPG, ethanol, e-cooking)
  - line: [DATA NEEDED: year for the 70% and 30% shares; TSOF definition]
side:         none
chart_data:   none
numbers:      70% | % households | primary cooking fuel | [DATA NEEDED: year] | source stated
              30% | % households | clean access rate | [DATA NEEDED: year] | source stated (70 + 30 = 100 ✓)
              13,886,126 | households | total | [DATA NEEDED: year]
source:       Zenodo 16633170, slide 1 (original p.2); KNBS 2024 as cited in source
notes:        TSOF is not defined in the source. Say "traditional solid fuels" only after the source confirms this.
```

### Slide 3
```
title:        The net-benefit optimum gives LPG 89% of stove share
label:        Stove share, net-benefit scenario (% of population)
so_what:      LPG is the fuel the model picks when it maximises net benefit.
relationship: Ranking
pattern:      chart
focal:        LPG bar
visual:
  - chart: LPG 89% | Biogas 7% | Biomass ICS (FD) 3% | Ethanol 1% | LPG bar
side:
  - point: Benefits counted | Health costs avoided, emissions avoided, time saved
  - point: Not yet valued | Investment costs appear in the chart without values (appendix)
chart_data:   type=bar; unit=% of stove share; highlight=LPG; LPG=89; Biogas=7; Biomass ICS (FD)=3; Ethanol=1
numbers:      89 | % | LPG stove share | net-benefit scenario | image label
              7 | % | Biogas | net-benefit scenario | image label
              3 | % | Biomass ICS (FD) | net-benefit scenario | image label
              1 | % | Ethanol | net-benefit scenario | image label
              Sum = 100 ✓. Printed only as image labels: [DATA NEEDED: confirm against source model output]
source:       Zenodo 16633170, slide 3 (original p.6)
notes:        The bar length is population (millions), and the % labels give the share. 89% of 51.5M ≈ 46M, which is consistent.
```

### Slide 4
```
title:        A custom urban–rural split avoids fewer deaths than the net-benefit optimum
label:        Deaths avoided per year, net-benefit scenario vs custom stove-share scenario
so_what:      Fixing stove shares by urban and rural area cuts the health benefit, so the allocation matters.
relationship: Change between two points
pattern:      before-after
focal:        Change: −26.5%
visual:
  - before: Net-benefit optimum | 10,871 deaths avoided/yr
  - after:  Custom split | 7,988 deaths avoided/yr
  - change: −26.5%
side:
  - point: Health costs avoided | fall 27.5%, from 2.18 to 1.58 BUS$
  - point: Time saved | falls 14.5%, from 0.83 to 0.71 h/hh/day
  - point: Emissions avoided | flat, 46.64 vs 46.76 Mton (+0.3%)
chart_data:   none
numbers:      10,871 | deaths/yr (unit as printed: pp/yr) | deaths avoided | net-benefit | image-read
              7,988 | deaths/yr | deaths avoided | custom | image-read
              −26.5% | % | change | (7,988 − 10,871) ÷ 10,871 = −2,883 ÷ 10,871 = −26.5%
              2.18 → 1.58 | BUS$ | health costs avoided | image-read | (1.58 − 2.18) ÷ 2.18 = −27.5%
              0.83 → 0.71 | h/hh/day | time saved | image-read | −14.5%
              46.64 → 46.76 | Mton | emissions avoided | image-read | +0.3%
              Custom shares (text, slide 2): LPG 50%, ethanol 30%, electricity 10%
              [DATA NEEDED: confirm all four comparison values against source model output; unit "pp/yr" and "BUS$" to be defined]
source:       Zenodo 16633170, slides 3–4 (original pp.6–7); values transcribed from slide images
notes:        Both scenarios use the same model. The custom scenario is not a policy proposal, just a comparison.
```

### Slide 5
```
title:        Poor households are disproportionately affected, so subsidies should target them first
label:        Policy levers from the findings
so_what:      Subsidies and rural infrastructure are the levers; the poorest households should be served first.
relationship: Reasons or actions under one claim
pattern:      pillars
focal:        Pillar 1 (subsidies)
visual:
  - top: Four levers follow from the findings
  - pillar: Targeted subsidies | Clean cookstoves and fuels: LPG, e-cooking, ethanol | focal
  - pillar: Infrastructure | Expand LPG and electricity, especially in rural areas
  - pillar: Planning | Integrated national energy planning for a just transition
  - pillar: Awareness | Nationwide campaigns on the health impacts of biomass
side:         none
chart_data:   none
numbers:      none computed. [DATA NEEDED: costs and benefits split by wealth group, to size the poor-household effect]
source:       Zenodo 16633170, slide 5 (original p.8), Conclusions; slide 3–4 wealth index histograms
notes:        "Poor households are disproportionately affected" is the source's conclusion. The deck does not quantify it yet. Do not present it as measured until the wealth-group split is shown.
```

### Slide 6
```
title:        Commission investment costing for LPG, e-cooking and ethanol subsidies before funding
label:        The ask
so_what:      We cannot fund yet: the benefits are shown, but the costs are not.
relationship: Decision (ask)
pattern:      text-rows
focal:        What row
visual:
  - row: What | Costing and targeted subsidy design for LPG, e-cooking and ethanol
  - row: How much | [DATA NEEDED: subsidy and investment cost]
  - row: Return | 2.18 BUS$ health costs avoided and 46.64 Mton emissions avoided, gross (before investment cost)
  - row: When | [DATA NEEDED: decision date and costing timeline]
  - row: Who | [DATA NEEDED: lead agency and budget owner]
  - row: Main risk | Investment and fuel costs not valued; deforestation and safety benefits not modelled
side:         none
chart_data:   none
numbers:      2.18 | BUS$ | health costs avoided | net-benefit | image-read
              46.64 | Mton | emissions avoided | net-benefit | image-read
source:       Zenodo 16633170, slides 3–5
notes:        If the board asks "is it worth it?", the answer is not yet known: the costs are missing. The next step is to cost the subsidies and check the net figure.
```

---

### Appendix A1: Kenya cooking landscape (detail for slide 2)
```
title:        Rural areas hold 68.2% of Kenya's population: 35.2M of 51.5M
label:        Population and households, 2024
relationship: Parts of a total
pattern:      table
focal:        Rural row
visual:
  - header: Category | Value | Share
  - row: Total population (2024) | 51,525,585 | 100%
  - row: Rural | 35,150,632 | 68.2% (calc)
  - row: Urban | 16,374,954 | 31.8% (calc)
  - row: Total households | 13,886,126 | [DATA NEEDED: year]
  - row: Electrification rate | 79% | [DATA NEEDED: year]
  - row: Clean cooking access | 30% | [DATA NEEDED: year]
numbers:      35,150,632 ÷ 51,525,585 = 68.2%; 16,374,954 ÷ 51,525,585 = 31.8%. Urban + rural = 51,525,586 vs total 51,525,585 (1-person rounding in source).
              BLOCKING: the source table states rural 61.4% and urban 38.6%, which do not match its own population counts. Cross-check: the custom scenario's 4% charcoal ICS share reconciles only with 68.2/31.8 (0.318×0.10 + 0.682×0.0175 = 4.4%; with 61.4/38.6 it would be 4.9%).
source:       Zenodo 16633170, slide 1 (original p.2), KNBS 2024
notes:        Use 68.2% in the board pack, and correct the source table before publishing.
```

### Appendix A2: Scenario definitions (detail for slide 4)
```
title:        Custom scenario fixes stove shares; the net-benefit scenario lets the model choose
label:        Scenario definitions and inputs
relationship: Options against criteria
pattern:      table
focal:        LPG 0.50 in both areas
visual:
  - header: Input | Urban (custom) | Rural (custom)
  - row: LPG | 0.50 | 0.50
  - row: Ethanol | 0.30 | 0.30
  - row: Electricity | 0.10 | 0.10
  - row: Charcoal ICS | 0.10 | 0.0175
  - row: Collected improved biomass | n/a | 0.0525
  - row: Biogas | n/a | 0.03
  - row: Total | 1.00 ✓ | 1.00 ✓
numbers:      Urban: 0.10 + 0.50 + 0.10 + 0.30 = 1.00. Rural: 0.0525 + 0.0175 + 0.50 + 0.10 + 0.03 + 0.30 = 1.00.
              Net-benefit scenario: the model maximises net benefit and allocates stove shares (no shares given).
              [DATA NEEDED: confirm "Collected Improved Biomass" is the same technology as "Biomass ICS (ND)" in the slide 4 chart]
source:       Zenodo 16633170, slide 2 (original p.4)
```

### Appendix A3: Cost and benefit by fuel (detail for slide 3)
```
title:        Investment costs appear in the chart, but the source gives no value for them
label:        Cost and benefit by fuel, net-benefit scenario (BUS$)
relationship: Parts of a total
pattern:      chart
focal:        Investment costs legend
visual:
  - chart: Stacked bars by fuel (LPG, biogas, biomass ICS (FD), ethanol) | segments: health, emissions, opportunity, investment, fuel, O&M
chart_data:   none [DATA NEEDED: cost and benefit values by fuel from model output; the chart gives axis positions only, and reading them would be an estimate]
numbers:      none printed in the source.
source:       Zenodo 16633170, slide 3 (original p.6)
notes:        Without investment costs, the benefit side cannot be netted. This is why the ask is costing.
```

### Appendix A4: Open items (detail for slide 5 and 6)
```
title:        Deforestation and safety benefits are not yet in the model results
label:        Future work from the source
relationship: Reasons under one claim
pattern:      text-rows
focal:        Deforestation row
visual:
  - row: Deforestation | Not yet accounted for in the model
  - row: Safety | Not yet counted as a benefit; the source asks how to include it
  - row: Stove specifications | Research needed on each stove
  - row: Naming | Adopt standard cookstove and fuel names (e.g. "Collected Improved Biomass" vs "Biomass ICS (ND)")
numbers:      none
source:       Zenodo 16633170, slide 5 (original p.8), Future work
```

---

## Presenter note
- **Opening line:** "Seven in ten Kenyan households still cook with firewood or TSOF. Clean fuels could change that, and the model favours LPG."
- **Three key points:**
  1. Only 30% of households have clean access.
  2. When stoves are allocated to maximise net benefit, LPG takes 89%.
  3. A custom urban–rural split avoids fewer deaths than the optimum.
- **Ask:** Commission costing of targeted subsidies for LPG, e-cooking and ethanol before funding.
- **Likely board questions:**
  - *What does it cost?* [DATA NEEDED]
  - *What do we get for the money?* Gross benefits are 2.18 BUS$ health costs avoided and 46.64 Mton emissions avoided; net figures are not yet available.
  - *Does it count deforestation?* No. The source lists it as future work.
  - *Are the poorest helped?* The source says so, but the deck does not yet quantify it.

---

## Working notes

**Gate summary**
- **Gate A (story):** Editor passed. The "e-cooking has the highest benefits" claim is from the source conclusions and is not quantified in the slides; it is kept and flagged (fix). Slide 5's "disproportionately affected" is unquantified (open). Titles pass the horizontal read.
- **Gate B (words + evidence): FAILED, 2 blocking.** (1) Slide 1 appendix shares contradict the population counts. Fixed by computing 68.2/31.8 and showing the working; the source still needs correcting (open). (2) Stove-share and deaths/cost values exist only as slide-image labels. Kept with a verification flag (open). Fix round 1 applied; no round 2 needed.
- **Gate C (polish):** Fixes applied: typos corrected ("Intergrated" → "Integrated", "deforetrstaion" → "deforestation"); bullets replaced with pillars and text rows; word budget met on main slides.

**Assumptions:** see above. Titles are ≤15 words (checked).

**Open issues (need your input)**
1. **Blocking:** Source slide 1 rural/urban shares (61.4/38.6) contradict its population counts (68.2/31.8). Confirm which is right.
2. **Blocking:** Verify the image-only values against the source model output: stove shares (89/7/3/1), deaths avoided (10,871 / 7,988), health costs (2.18 / 1.58), emissions (46.64 / 46.76), time saved (0.83 / 0.71).
3. Units to define: "pp/yr", "BUS$", "Mton", "h/hh/day".
4. Undefined terms: TSOF; EPC (slide 5 "LPG, EPC, ethanol", likely meaning e-cooking; I used e-cooking).
5. Naming: "Collected Improved Biomass" vs "Biomass ICS (ND)".
6. Years missing for 70%, 30%, 79% and 13.9M households.
7. Investment and subsidy costs: none in the source.

**Questions for the brief (if you can answer):** (1) Who decides? (2) What decision do you want, funding or costing? (3) Do you want 5–7 slides or fewer? (4) Is it a pre-read or presented live?

**DATA NEEDED list:** year for all slide 1 and 2 figures; TSOF and EPC definitions; unit definitions; cost and investment values; subsidy budget; decision timeline; lead agency; wealth-group split of costs and benefits; "Collected Improved Biomass" equivalence.

**UNVERIFIED list:** the four comparison values on slide 4 and the 89% on slides 1 and 3 (image-read). The "e-cooking highest benefits" claim (source conclusion, not shown).

**Number ledger** (calculations shown in the slide blocks above; key cross-checks):
- Population 51,525,585 = urban 16,374,954 + rural 35,150,632 (+1 rounding) ✓
- Rural 68.2%, urban 31.8% (calc); source 61.4/38.6 ✗
- Clean 30% + firewood/TSOF 70% = 100 ✓
- Stove share 89 + 7 + 3 + 1 = 100 ✓ (image)
- Custom urban shares = 1.00 ✓; rural shares = 1.00 ✓
- Custom bars 50 + 30 + 10 + 4 + 4 + 2 = 100 ✓ (image)
- Deaths 10,871 → 7,988: −2,883, −26.5% ✓ (image)
- Health costs 2.18 → 1.58: −27.5% ✓ (image)
- Time saved 0.83 → 0.71: −14.5% ✓ (image)
- Emissions 46.64 → 46.76: +0.3% ✓ (image)

**Lessons** (from failures found in this deck; a deck-level rule has not yet failed twice, so these are provisional):
1. Recompute any percentage from its underlying counts before using it (slide 1).
2. Do not put numbers in titles that exist only in slide images; verify them first.
3. Reconcile stated shares with scenario inputs, which exposed the slide 1 error.

Paste these with the next deck.
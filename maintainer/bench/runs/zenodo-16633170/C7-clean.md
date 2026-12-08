I read QUARTERMASTER.md, `zenodo-16633170/input.md`, and all five slide images (the image paths in the input didn't resolve, so I used `zenodo-16633170/slide-N.png`). The brief asked nothing, so I assumed: 6 main slides, pre-read format (≤80 words per slide), and the decision is to adopt the net-benefit stove mix as the planning basis. I can't build a .pptx here, so these are the slide specs for you to build.

## Deck

**Visual system:** the accent colour marks the so-what on each slide. On comparison slides, the net-benefit mix is always accent and the target-based mix is always grey. Everything else is neutral grey.

### Main deck

```
### Slide 1
title:        Adopt the net-benefit mix as planning basis: it is modelled to avoid 36% more deaths
so_what:      Approve the net-benefit mix as the planning basis, and bring back costs before any spend.
relationship: Governing thought (executive summary)
pattern:      text-rows
focal:        Row 3, "Deaths avoided" (+36%)
visual:
  - Situation: 70% of households cook with firewood or TSOF; clean-cooking access is 30% [DATA NEEDED: confirm 70%/30% base is households]
  - Result: Net-benefit mix is modelled to avoid 10,871 deaths a year vs 7,988 for the target-based mix (+36%) | focal
  - Health: Health costs avoided 2.18 vs 1.58 bn US$ (+38%); emissions avoided nearly equal (46.64 vs 46.76 Mt)
  - Risk: Net-benefit mix puts 89% of users on LPG
  - Ask: Approve as planning basis. Investment cost, owner and timing [DATA NEEDED]
side:         none
chart_data:   none
numbers:      70% | % of households | primary cooking fuel | not stated | as printed
              30% | % | clean-cooking access | not stated | = 100% − 70%
              10,871 | deaths avoided per yr | net-benefit mix | model output | as printed (unit "pp/yr" to confirm)
              7,988 | deaths avoided per yr | target-based mix | model output | as printed
              +36% | change | deaths | model | (10,871 − 7,988) ÷ 7,988 = 36.1%
              2.18 vs 1.58 | bn US$ ("BUS$" printed) | health costs avoided | model | (2.18 − 1.58) ÷ 1.58 = +38.0%
              46.64 vs 46.76 | Mt | emissions avoided | model | −0.12 Mt = −0.26%
              89% | % of users | LPG share, net-benefit mix | model | as printed "89" (see notes)
source:       Zenodo 16633170 (2025-07-31), source deck pp. 2, 4, 6, 7
notes:        Open with the cooking gap, then the scenario result. Every figure is a model output, not an observed outcome. Cost, period, owner and timing are not in the source.
```

```
### Slide 2
title:        Seven in ten households still cook with firewood or TSOF; clean access is 30%
so_what:      Clean cooking is the gap the transition has to close.
relationship: One number that matters
pattern:      big-number
focal:        70% (firewood or TSOF)
visual:
  - number: 70% | firewood or TSOF, primary cooking fuel | focal
  - compare: 30% | clean-cooking access (LPG, ethanol, e-cooking)
  - line: Of 13,886,126 households [DATA NEEDED: confirm the 70%/30% base is households; year not stated]
side:         none
chart_data:   none
numbers:      70% | % of households | primary cooking fuel | not stated
              30% | % | clean-cooking access | not stated | = 100% − 70%
              13,886,126 | households | total | not stated
source:       Zenodo 16633170, source deck p. 2 (table). County map cites KNBS, 2024. [DATA NEEDED: underlying source and year for the table]
notes:        Define TSOF on the slide [DATA NEEDED: definition of TSOF]. The clean-access figure lists LPG, ethanol and e-cooking.
```

```
### Slide 3
title:        The net-benefit mix is modelled to avoid 36% more deaths a year
so_what:      Choosing the net-benefit mix avoids 2,883 more deaths a year.
relationship: Change between two points
pattern:      before-after
focal:        After: net-benefit mix, 10,871
visual:
  - before: Target-based mix | 7,988 deaths avoided a year
  - after: Net-benefit mix | 10,871 deaths avoided a year | focal
  - change: +2,883 (+36%)
label:        Deaths avoided per year, modelled (unit "pp/yr" as printed, to confirm)
side:         none
chart_data:   none
numbers:      10,871 | deaths avoided/yr | net-benefit mix | model output | as printed
              7,988 | deaths avoided/yr | target-based mix | model output | as printed
              +2,883 | deaths/yr | difference | model | 10,871 − 7,988
              +36% | % | difference | model | 2,883 ÷ 7,988 = 36.1%
source:       Zenodo 16633170, source deck pp. 6 and 7 (summary panels)
notes:        The unit appears as "pp/yr". Confirm the definition before the board meets. The target-based mix is defined by KNCTS targets [DATA NEEDED: spell out KNCTS].
```

```
### Slide 4
title:        The net-benefit mix avoids 38% more health costs, with emissions avoided nearly unchanged
so_what:      The health gain costs almost no emissions benefit: 0.12 Mt, or 0.26%.
relationship: Two linked points, each needing its own picture
pattern:      panels
focal:        Panel 1, net-benefit value 2.18
visual:
  - panel: 1 | Health costs avoided (bn US$, "BUS$" printed)
    - stat: 2.18 | net-benefit mix | focal
    - stat: 1.58 | target-based mix
  - panel: 2 | Emissions avoided (Mt)
    - stat: 46.64 | net-benefit mix
    - stat: 46.76 | target-based mix
side:         none
chart_data:   none
numbers:      2.18 | bn US$ | health costs avoided | model | as printed
              1.58 | bn US$ | health costs avoided | model | as printed
              +38% | % | health costs | model | (2.18 − 1.58) ÷ 1.58 = 38.0%
              46.64 | Mt | emissions avoided | model | as printed
              46.76 | Mt | emissions avoided | model | as printed
              −0.12 Mt, −0.26% | emissions | difference | model | 46.64 − 46.76 = −0.12; −0.12 ÷ 46.76 = −0.26%
source:       Zenodo 16633170, source deck pp. 6 and 7
notes:        [DATA NEEDED: period for health costs and emissions (annual or cumulative)]. Confirm the "BUS$" unit. Time saved is 0.83 vs 0.71 h per household per day (+17%); keep it in the appendix.
```

```
### Slide 5
title:        Net-benefit mix puts 89% of users on LPG, making LPG supply the key risk
so_what:      The net-benefit mix depends on one fuel, so LPG supply is the main risk to plan for.
relationship: Change between two points
pattern:      before-after
focal:        After: 89% LPG share
visual:
  - before: Target-based mix | 50% LPG share
  - after: Net-benefit mix | 89% LPG share | focal
  - change: +39 pp
label:        LPG share of stove mix, % (base to confirm)
side:
  - Ethanol: 1% in the net-benefit mix vs 30% in the target-based mix
  - Non-LPG: 11% of the net-benefit mix is biogas, biomass and ethanol
chart_data:   none
numbers:      89% | % | LPG share, net-benefit mix | model | as printed "89" (no % sign); shares sum to 100
              50% | % | LPG share, target-based mix | input | urban 0.50 and rural 0.50
              +39 pp | pp | difference | model | 89 − 50
              1% vs 30% | % | ethanol share | model | as printed
              11% | % | non-LPG share, net-benefit mix | model | 100 − 89
source:       Zenodo 16633170, source deck p. 6 (stove-share bar), p. 7, p. 4 (scenario inputs)
notes:        "Main risk" is our judgement, not a result in the source. The source's own recommendation to expand LPG infrastructure supports it. [DATA NEEDED: LPG supply and infrastructure capacity and cost]. Confirm the base of 89% (population or households).
```

```
### Slide 6
title:        Approve the net-benefit mix as planning basis, pending investment costs
so_what:      Approve the planning basis now; return with cost and funding before spending.
relationship: Ask (decision)
pattern:      text-rows
focal:        Row 1, "What"
visual:
  - What: Adopt the net-benefit stove mix as the planning basis for clean-cooking transition | focal
  - How much: [DATA NEEDED: investment cost for the net-benefit mix, US$]
  - Return: 10,871 deaths avoided a year and 2.18 bn US$ health costs avoided (modelled); emissions avoided 46.64 Mt
  - When: [DATA NEEDED: timeline and return date]
  - Who: [DATA NEEDED: accountable owner]
  - Main risk: 89% LPG reliance; [DATA NEEDED: LPG supply capacity and cost]
side:         none
chart_data:   none
numbers:      10,871 | deaths avoided/yr | net-benefit mix | model | as printed
              2.18 | bn US$ | health costs avoided | model | as printed
              46.64 | Mt | emissions avoided | model | as printed
              89% | % | LPG share | model | as printed
source:       Zenodo 16633170, source deck pp. 6 and 7
notes:        Likely board questions: What does it cost? Why not the target-based mix (emissions nearly identical, 2,883 fewer deaths a year)? Can LPG supply reach 89%? Are the outputs modelled or measured?
```

### Appendix

```
### Appendix A1
title:        Printed rural share (61.4%) conflicts with the counts, which give 68.2%
label:        Baseline, source deck p. 2
so_what:      Use the recomputed population shares until the source is corrected.
relationship: Exact values must stay
pattern:      table
focal:        Rural share row
visual:
  - header: Category | Printed | Check from printed counts | Status
  - row: Total population 2024 | 51,525,585 | urban + rural = 51,525,586 | +1 rounding; use 51.5M
  - row: Urban | 16,374,954 (38.6%) | 31.8% of total | printed share conflicts
  - row: Rural | 35,150,632 (61.4%) | 68.2% of total | printed share conflicts | focal
  - row: Total households | 13,886,126 | none | year not stated
  - row: Primary fuel, firewood and TSOF | 70% | 70% + 30% = 100% | TSOF undefined
  - row: Clean-cooking access | 30% | = 100% − 70% | basis and year not stated
  - row: Electrification | 79% | none | source and year not stated
side:         none
chart_data:   none
numbers:      51,525,585 | people | total population | 2024 | as printed
              16,374,954 / 51,525,585 = 31.8%; 35,150,632 / 51,525,585 = 68.2%
              38.6% and 61.4% printed; conflict with 31.8% and 68.2% (6.8 pp)
source:       Zenodo 16633170, source deck p. 2; map: KNBS 2024 (county distribution of clean-fuel households)
notes:        Add the county map (image= zenodo-16633170/slide-1.png) as the visual proof. [DATA NEEDED: source and year for the table; definition of the 61.4% rural share]
```

```
### Appendix A2
title:        Target-based mix sets urban and rural shares; net-benefit mix lets the model choose
label:        Scenario definitions, source deck p. 4
so_what:      Both scenarios are defined by stove shares; the input differences explain the output gap.
relationship: Exact values must stay
pattern:      table
focal:        Target-based row, LPG 0.50 both areas
visual:
  - header: Scenario | Description | Key assumptions
  - row: Net-benefit mix | Determine the net benefit and investment for transition | Model maximises net benefit and allocates stove shares
  - row: Target-based mix | Custom share between rural and urban, based on KNCTS targets | Urban: charcoal ICS 0.10, LPG 0.50, electricity 0.10, ethanol 0.30 (sum 1.00). Rural: collected improved biomass 0.0525, charcoal ICS 0.0175, LPG 0.50, electricity 0.10, biogas 0.03, ethanol 0.30 (sum 1.00) | focal
side:         none
chart_data:   none
numbers:      Urban shares sum: 0.10 + 0.50 + 0.10 + 0.30 = 1.00
              Rural shares sum: 0.0525 + 0.0175 + 0.50 + 0.10 + 0.03 + 0.30 = 1.00
source:       Zenodo 16633170, source deck p. 4
notes:        [DATA NEEDED: spell out KNCTS and define "collected improved biomass"]. The shares in the appendix chart match the inputs, which supports using the population split (about 32% urban, 68% rural), not the printed 61.4%/38.6%.
```

```
### Appendix A3
title:        Net-benefit mix: headline outputs are printed; component costs are not
label:        Scenario results, source deck pp. 6 and 7
so_what:      The board can see outputs, but not the cost side needed to decide.
relationship: Exact values must stay
pattern:      table
focal:        Health costs avoided row
visual:
  - header: Output | Net-benefit mix | Target-based mix | Unit as printed
  - row: Deaths avoided | 10,871 | 7,988 | pp/yr (to confirm)
  - row: Health costs avoided | 2.18 | 1.58 | BUS$ (to confirm) | focal
  - row: Emissions avoided | 46.64 | 46.76 | Mton
  - row: Time saved | 0.83 | 0.71 | h/hh.day
  - row: LPG share | 89% | 50% | printed as 89 with no % sign
  - row: Ethanol share | 1% | 30% | printed as %
  - row: Electricity share | not printed (0 in chart?) | 10% | [DATA NEEDED: confirm zero]
  - row: Net benefit total, investment cost | [DATA NEEDED] | [DATA NEEDED] | US$
  - row: Cost-benefit components by technology | [DATA NEEDED: values, which are not printed] | [DATA NEEDED] | US$bn
side:         none
chart_data:   none
numbers:      10,871; 7,988; 2.18; 1.58; 46.64; 46.76; 0.83; 0.71; 89%; 50%; 1%; 30%; 10%
              Net-benefit stove shares: 89 + 7 + 3 + 1 = 100
              Target-based stove shares: 50 + 30 + 10 + 4 + 4 + 2 = 100
source:       Zenodo 16633170, source deck pp. 6 and 7
notes:        The cost-benefit bars and wealth-index histograms carry no printed values, so they are not charted here. Biomass ICS is labelled "FD" on the net-benefit slide and "ND" on the target-based slide [DATA NEEDED: define FD and ND].
```

```
### Appendix A4
title:        Policy options need costs and evidence before the board can fund them
label:        Source conclusions, source deck p. 8
so_what:      Four recommendations are reasonable; none is costed in the source.
relationship: Choices against criteria
pattern:      table
focal:        Subsidy row (needs cost)
visual:
  - header: Source recommendation | Evidence in this deck | Gap
  - row: Targeted subsidies for clean cookstoves and fuels (LPG, EPC, ethanol) | Stove shares only | Cost [DATA NEEDED]; define EPC | focal
  - row: Expand LPG and electricity infrastructure, especially rural | Rural LPG share 50% in the target-based mix | Capacity and cost [DATA NEEDED]
  - row: Integrated national energy planning | None in deck | Evidence and owner [DATA NEEDED]
  - row: Nationwide awareness campaigns on biomass health | Deaths avoided (model) | Campaign cost [DATA NEEDED]
  - row: Future work: stove specs; deforestation; standard naming; safety as a benefit | Not assessed | Corrected text (see notes)
side:         none
chart_data:   none
numbers:      50% | rural LPG share | target-based mix | input | as printed
source:       Zenodo 16633170, source deck p. 8
notes:        Removed from the main deck: "LPG, e-cooking and ethanol have the highest benefits" (no per-technology totals; the cost-benefit chart is unlabelled) and "poor households are disproportionately affected" (no distributional figure in the deck) [DATA NEEDED: clean-access share by wealth group]. Typos fixed: "Intergrated" → "Integrated"; "deforetrstaion" → "deforestation"; "Stove_Share" → "Stove share".
```

## Presenter note

- **Opening line:** "Only 30% of households have clean cooking access. The net-benefit mix is modelled to avoid 36% more deaths than the target-based mix, with emissions nearly identical. We ask you to approve it as the planning basis, and to see costs before funding."
- **Three key points:** (1) the gap is large, 70% on firewood or TSOF; (2) the net-benefit mix avoids more deaths and health costs at near-identical emissions; (3) it depends on LPG for 89% of users, so LPG supply is the main risk.
- **Ask:** approve the net-benefit mix as planning basis; return with investment cost, owner and timing.
- **Likely board questions:** What does it cost? (DATA NEEDED.) Why not the target-based mix? (Emissions are almost equal; it avoids 2,883 fewer deaths a year.) Can LPG supply reach 89%? (DATA NEEDED.) Are these modelled or measured? (Modelled.)

## Working notes

**Gate summary**
- **Gate A (story): FAIL, then PASS.** Blocking: "LPG, e-cooking and ethanol have the highest benefits" (no per-technology totals; the cost bars for e-cooking appear to exceed its benefit bars, read by eye, so not used). Blocking: "poor households are disproportionately affected" (no figure). Both removed. The source had no decision; the ask is now slide 6.
- **Gate B (words and evidence): FAIL, then PASS with DATA NEEDED flags.** Blocking: printed rural share 61.4% conflicts with the counts (68.2%); replaced with recomputed shares. Blocking (arithmetic): urban + rural = 51,525,586 vs total 51,525,585; used rounded 51.5M. Fix: units "BUS$" and "pp/yr" to confirm; "89" printed without a % sign; undefined terms TSOF, KNCTS, EPC, FD/ND; typos.
- **Gate C (polish): PASS.** The source's bullet wall became a decision slide. Consistent formats: "bn US$", "Mt", "%". Layout: source line and page number in fixed positions. I reviewed the spec by reading; I did not render slides.

**Assumptions**
- 6 main slides and pre-read format (no answer given).
- The decision is "adopt the net-benefit mix as planning basis, pending investment costs". This is my recommendation; change it if the board's decision differs.
- 70%/30% are shares of households. Deaths "pp/yr" = deaths per year. "BUS$" = billion US$. "89" = 89% of population.

**Open issues**
- The "main risk" (LPG supply) is our judgement.
- The source gives no per-technology benefit totals, so no ranking of technologies is possible.

**[DATA NEEDED]**
1. Investment cost, budget and funding for the net-benefit mix.
2. Total net benefit (US$bn) and investment cost for each scenario.
3. Owner, timeline and return date for the decision.
4. Source and year for the population, household, fuel, access and electrification figures; whether 70%/30% is households or population.
5. Definition or correction of the 61.4% / 38.6% rural/urban shares.
6. Confirm units: "pp/yr", "BUS$", and the period (annual or cumulative) for health costs and emissions.
7. Confirm the base of "89" (population or households) and the zero electricity share in the net-benefit mix.
8. Definitions of TSOF, KNCTS, EPC, FD/ND and "collected improved biomass".
9. Component values for the cost-benefit charts (not printed).
10. Clean-access share by wealth group (supports the "poor households" claim, which is removed for now).
11. LPG supply capacity and cost.

**UNVERIFIED:** none. I used no outside facts.

**Number ledger**

| Number | Where | Unit | Period | Check |
|---|---|---|---|---|
| 51,525,585 | A1, S2 | people | 2024 | urban + rural = 51,525,586 (+1) |
| 16,374,954 / 35,150,632 | A1 | people | 2024 | 31.8% / 68.2% recomputed |
| 61.4% / 38.6% | A1 | % | not stated | conflicts with counts |
| 70% / 30% | S1, S2 | % households (confirm) | not stated | sums to 100 |
| 13,886,126 | S2, A1 | households | not stated | none |
| 10,871 vs 7,988 | S1, S3, S6, A3 | deaths/yr | modelled | +2,883 (+36.1%) |
| 2.18 vs 1.58 | S1, S4, S6, A3 | bn US$ (confirm) | not stated | +0.60 (+38.0%) |
| 46.64 vs 46.76 | S1, S4, S6, A3 | Mt | not stated | −0.12 (−0.26%) |
| 89% / 50% | S1, S5, A3 | % | modelled / input | +39 pp; 11% non-LPG |
| 0.83 vs 0.71 | A3 | h/hh/day | not stated | +17% (appendix only) |
| Stove shares | A3 | % | modelled | 89+7+3+1 = 100; 50+30+10+4+4+2 = 100 |
| Scenario inputs | A2 | share | input | urban 1.00, rural 1.00 |

## Lessons

1. Recompute every share from its printed counts before you write a title; the rural share failed this check.
2. Don't rank items unless the source prints a total for each one; "highest benefits" had no evidence.
3. Check every chart's unit label against its values; "89" with no % sign sat on a millions axis.
4. Derive titles from numbers you can calculate, not from the source's section names.

Paste these into the next deck's brief.
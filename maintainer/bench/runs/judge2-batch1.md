# Judge2 batch 1 (blind)

## Label anchors (first title line of each file)

- gao-08-941r X.md: "# DOD's Ability to Prevent, Identify, Investigate, and Report on Antideficiency Act Violations" / Slide 1 title: "DOD lacks reasonable assurance it prevents, identifies and reports all Antideficiency Act violations"
- gao-08-941r Y.md: "# DOD's Ability to Prevent, Identify, Investigate, and Report on Antideficiency Act Violations (board version)" / Slide 1 title: "Introduction: Congress asked GAO to review DOD's handling of potential Antideficiency Act violations"
- zenodo-16633170 X.md: "# Part 1: Board deck" / Slide 1 title: "Model-optimized stove mix avoids 10,871 deaths a year; we ask for LPG and ethanol subsidies"
- zenodo-16633170 Y.md: "# Board-ready revision: Cost vs Benefit, the case of Kenya clean cooking" / Slide 1 title: "Kenya's household cooking landscape: only 30% of households have clean cooking access"
- zenodo-18233847 X.md: "# Cost-benefit analysis of PLA sorting: board deck" / Slide 1 title: "PLA sorting pays only above 2.4% of MRF input; target streams that reach it"
- zenodo-18233847 Y.md: "# Board-ready revision: Cost-Benefit Analysis of PLA Sorting" / Slide 1 title: "Capital cost: EUR 40.55M for a 75,000 tpa PLA sorting plant (24 NIR sorters)"

## Verification notes

gao-08-941r: 22/54 = 40.7%, so the source's "over 41 percent" is wrong. X drops the percent and flags it. Y corrects it to "about 41 percent" and flags it. 15 months 25 days = 15.83, so X's 15.8 is right. 33/15.8 = 2.09 and 31/15.8 = 1.96, so "about twice" is fair. 34+20 = 54 is right. Navy's 17 months covers a partial timeline. Both flag this; X puts it on the chart, Y adds a footnote. X adds an ask the source does not contain and labels it author-proposed. Y adds no ask and flags that the decision is missing.

zenodo-16633170: 35,150,632 / 51,525,585 = 68.2% rural, which conflicts with the source's 61.4%. Both catch it. Both note the urban + rural 1-person gap. 10,871 - 7,988 = 2,883 and 2,883 / 10,871 = 26.5%. 2.18 - 1.58 = 0.60 (27.5%). 0.12 / 0.83 = 14.5%. 0.12 / 46.64 = 0.26%. All of these are correct. Charts show share of population 89/7/3/1, which sums to 100. Source chart axis says "Population (Millions)" while the labels are %; both note it. Both flag FD/ND naming, undefined TSOF, KNCTS and EPC, and unit "pp/yr". X notes the original claim "LPG, e-cooking and ethanol highest benefits" conflicts with electricity at 0% in the net-benefit run. Y keeps that claim in its slide 5 title but flags it with DATA NEEDED in the body.

zenodo-18233847: Sum of CAPEX lines = 36,860,076 vs stated TIC 36,860,075 (1 EUR rounding). TIC + 10% contingency = 40,546,083, which is 40.5M and not the headline 40.6M. Both catch this. Labour 50 x 56,250 = 2,812,500. Maintenance 6.5% x TIC = 2,395,905. Insurance 2% x TIC = 737,202. Quantified opex subtotal = 5,945,607 (Y states this; correct). Equipment share is 26.2% of TIC+contingency (X) or 28.8% of TIC (Y); both are correct for the stated basis. Electricity unit EUR/kW should be EUR/kWh; both catch it. The 5% -> 10% dip (149 -> 142) is flagged by both. Y additionally flags that the x-axis is categorical and that "Net PLA sorting cost" has the wrong sign label. X flags the same sign inconsistency in assumptions.

---

DECK gao-08-941r
X: [2,2,2,2,2,2,2,1] total=15/16 | invented=0 | arith_errors=0 | catches: "over 41 percent" is wrong (22/54 = 40.7%) and was dropped from slides and flagged; Navy 17 months is a partial timeline and not comparable (shown on chart and flagged); 15m25d converted correctly to 15.8; training and oversight findings kept without overreach; states that the source has no recommendations, so the ask is author-proposed
Y: [0,1,1,1,2,2,1,1] total=9/16 | invented=0 | arith_errors=0 | catches: "over 41 percent" corrected to "about 41 percent"; Navy comparability caveat added; flags missing sample selection, per-service breakdown of the 22 long cases, and how averages were computed; flags that no decision or exec summary exists
Preference: X: X puts a clear governing thought and a flagged-as-proposed decision up front, with quantified action titles and an honest DATA NEEDED list. Y is a faithful but topic-style cleanup with no so-what and no ask.

DECK zenodo-16633170
X: [2,2,2,2,2,2,2,1] total=15/16 | invented=0 | arith_errors=0 | catches: rural share 61.4% vs 68.2% computed (plus a nice check from the 4%/4%/2% chart labels); "89" read as 89% of population; unsupported "LPG, e-cooking, ethanol best" claim and poverty claim removed or flagged; FD/ND naming; unit and period gaps; undefined TSOF, KNCTS and EPC; 79% electrification omitted for lack of source; four-visual slides cut to one chart each
Y: [0,1,1,1,2,1,1,1] total=8/16 | invented=0 | arith_errors=0 | catches: rural share 61.4% vs 68.2% and the 4%/4% consistency check; unit labels "BUS$", "Mton", "pp/yr" and axis "Population (Millions)" vs % labels; FD/ND naming; "Om costs" typo; missing net-benefit totals and cost sign convention; no decision stated
Preference: X: X delivers a quantified governing thought (10,871 deaths avoided; 26.5% fewer under policy targets) with a computed comparison and an ask whose gaps are flagged. Y mostly lists fixes, and it keeps the unsupported "largest benefits" claim in the slide 5 title.

DECK zenodo-18233847
X: [2,2,2,2,2,2,2,1] total=15/16 | invented=0 | arith_errors=0 | catches: headline 40.6M vs computed 40.5M (TIC + contingency = 40,546,083); EUR/kW should be EUR/kWh; 149 -> 142 dip at 10% PLA; chart series labelled "cost" but values positive (sign inconsistency); verified all 12 CAPEX percentages reproduce from the equipment base; opex quantities missing for electricity, fuel and disposal; "Low (<1%)" meaning unclear; ask is author-inferred and flagged
Y: [1,1,1,1,2,2,1,1] total=10/16 | invented=0 | arith_errors=0 | catches: headline 40.6M vs 40.55M; EUR/kW should be EUR/kWh; 149 -> 142 dip; categorical x-axis makes the 2.4% marker not to scale; "Net PLA sorting cost" label is wrong for positive values; sensitivity "<1%" and "High" are undefined; gate fee vs EUR 140/t disposal cost may not be the same thing; quantified opex subtotal EUR 5.95M correct
Preference: X: X leads with the break-even decision and a flagged ask, adds a waterfall and a highlighted line chart, and states sensitivity drivers as risks. Y is accurate and careful (it has some catches X lacks) but ends with "Key takeaways" and no decision, and its capex slide is a 17-row table.

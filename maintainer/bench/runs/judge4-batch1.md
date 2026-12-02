# Judge 4, batch 1 (blind)

Label anchors: X first title: "DOD lacks reasonable assurance it has handled all potential Antideficiency Act violations" | Y first title: "DOD lacks reasonable assurance it has prevented, identified, investigated, and reported all potential ADA violations"
Main-deck slides: X=6, Y=5
```
DECK gao-08-941r
X: [2,2,2,2,2,1,2,2] total=15/16 | invented=0 | arith_errors=0 | catches: printed "over 41 percent" is really 40.7%; Navy 17 months excludes preliminary phase (not comparable); 15m25d converted to 15.8 and labelled approximate; no recommendation text in source (decision flagged as own synthesis); training/oversight findings lack evidence slides. Weakness: slide 6 states a concrete "direct DOD to close gaps" ask that the source does not make (flagged, but still presented as the ask).
Y: [2,2,2,2,2,2,2,1] total=15/16 | invented=0 | arith_errors=0 | catches: 41% vs 40.7%; Navy partial-process figure; no recommendations in excerpt so ask left as [DATA NEEDED]; "nature of" discipline qualifier kept; "about twice" target derived correctly (33/15.8, 31/15.8). Weakness: [DATA NEEDED] placeholders sit on main slides 1-3 and 5 (slide 1 so_what has no decision), inconsistent page cites (p.18 vs original p.20), averages' "period [DATA NEEDED]" over-flagged.
Preference: tie: X is cleaner and more actionable for a board but presents a synthesised ask; Y is more honest about the missing ask but its main deck is cluttered with placeholders.
```

Label anchors: X first title: "LPG-led cooking is projected to avoid 2,883 more deaths a year than the KNCTS-target mix" | Y first title: "An LPG-led mix delivers the most modelled benefit; the transition needs targeted support"
Main-deck slides: X=6, Y=6
```
DECK zenodo-16633170
X: [2,2,2,2,2,2,2,1] total=15/16 | invented=0 | arith_errors=0 | catches: rural share 61.4% printed vs 68.2% from counts (with cross-check against custom-mix shares); "89" label on a millions axis treated as % and flagged; ethanol/e-cooking subsidy recommendation conflicts with net-benefit mix (ethanol 1%, electricity 0%); "highest benefit" for e-cooking/ethanol and "poor households" claims unsupported and removed; undefined TSOF/KNCTS/EPC/FD-ND; no cost totals in source. All % differences verified (36.1, 38.0, 16.9, -0.26). Weakness: slides 1 and 3 repeat the same headline; heavy [DATA NEEDED] in main body.
Y: [1,1,2,2,2,1,2,1] total=12/16 | invented=0 | arith_errors=0 | catches: rural share conflict 61.4% vs 68.2%; "89" unit unclear; costs not printed; e-cooking/poverty claims unsupported and dropped from ask; FD vs ND naming; electricity bar below zero. Weaknesses: slide 1 title says "most modelled benefit" although net-benefit totals are not shown; governing thought (LPG and ethanol first) and slide 1 differ; ask recommends ethanol subsidies while its own slide 4 shows ethanol at 1% in the net-benefit mix, an uncaught internal contradiction; rural-share conflict sits on main slide 2.
Preference: X: it reaches a conditional, evidence-linked recommendation and catches the ethanol/electricity versus LPG-led contradiction that Y's ask walks straight into.
```

Label anchors: X first title: "Sorting PLA pays only above 2.4% of MRF input; gate it on measured PLA share" | Y first title: "PLA sorting breaks even at 2.4% of MRF input; hold the €40.5M line until then"
Main-deck slides: X=6, Y=6
```
DECK zenodo-18233847
X: [2,2,2,2,2,2,2,1] total=15/16 | invented=0 | arith_errors=0 | catches: header "40.6 M" vs computed 40.546M (€40.55M; 36.86M TIC + 10% contingency); TIC/equipment = 3.47x correct; 5%/10% dip as printed (10% = 142 below 5% = 149); "€/kW" electricity unit kept and flagged; annualised CAPEX basis unverifiable; "<1%" has no unit; "/t" basis unclear; PET-impact and sorting-efficiency claims unsupported (flagged); scope of capex unknown. Weakness: slides 1 and 4 overlap; placeholder-heavy bodies.
Y: [2,2,1,2,1,2,2,2] total=14/16 | invented=0 | arith_errors=1 (slide 2 title "€26.2M to €10.6M of equipment, reaching €40.5M" omits the €3.7M contingency; 10.6+26.2=36.8) | catches: header 40.6 vs 40.5; 247% indirect factors verified; contingency base stated as 10% of TIC; electricity unit corrected to kWh with assumption; uneven x-axis distortion; dip at 10%; unsupported PET and efficiency claims removed; annualisation rate missing. Also asserts the p.17 break-even arrow sits on the 3% tick, which is a slight misreading (it sits about 2.4% by interpolation), so not counted as a correct catch.
Preference: X: its numbers and titles are fully consistent, while Y's clearer defer-until-trigger framing is undercut by a title whose sum does not add up.
```

## Summary
gao-08-941r: X 15, Y 15, tie
zenodo-16633170: X 15, Y 12, X
zenodo-18233847: X 15, Y 14, X

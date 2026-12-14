# Lever bars for two segments, with a takeaway per row

**Job:** `composition` · **Recipe id:** `lever-bars-two-segments-takeaways`

**Use when** one total breaks into the same set of levers for two segments (business units, customer types, scenarios), and each lever needs one line on why the segments differ.
**Signal words:** by lever, by segment, where the value sits, higher in, both segments, key takeaways.

## Anatomy
1. Action title naming the total and which segment gains more
2. Chart header: measure and units
3. Header row: lever column, one coloured header per segment, "Key takeaways"
4. One row per lever: label, a build-up bar step in each segment column with its value, a one-line takeaway at right
5. Total row under a rule: a full-length bar per segment in the segment colour, the focal one marked

## Why it works
- Rows line up across both segments, so the eye compares the same lever side by side
- Bars step from where the last one ended, so each segment column reads as a build-up to its total
- The takeaway sits on the lever's own row: the reason is beside the number it explains

## Rules
- 3-6 levers plus a total; more belongs in a table
- Same scale in both segment columns (grid units per unit of value), so bar lengths compare across segments; the bars in each column must sum to its total bar
- Each takeaway is one bold lead-in ("**Higher in B:**") plus one short reason, two lines at most
- Print each value as the source states it (a range like 0.4-0.6 is fine); a lever with no value prints "n/a", never a guessed bar
- To add a lever row: copy one row's six objects (label, two bars, two values, takeaway), add 18 to every y, and move the rule and total row down by 18; for 4-6 levers shrink the row step to 14, 11 or 9 and the bar h to 7 or 6 so the total row stays near y=80. Keep the skeleton near 30 objects: past five levers, drop the per-row takeaways to the two that matter. To change the scale, keep 4 grid units per 1.0 and recompute each bar's x (previous bar's x + w) and w (value x 4)

## Spec (placeholder values, not data)
```
### Slide 1
tracker:  Section name
title:    FORMAT EXAMPLE: Three levers add 3.5 points in Segment A and 4.5 in Segment B
relationship: composition
recipe:   lever-bars-two-segments-takeaways
pattern:  canvas
focal:    Segment B total
scale:    dense
visual:
  - text: x=0 y=0 w=70 role=body bold color=accent-text | Measure by lever and segment (units)
  - text: x=0 y=12 w=20 role=body bold | Lever
  - box: x=22 y=10 w=24 h=9 pad=0 fill=accent color=on-accent role=body bold align=center valign=middle | Segment A
  - box: x=48 y=10 w=24 h=9 pad=0 fill=accent2 color=on-accent role=body bold align=center valign=middle | Segment B
  - text: x=76 y=12 w=24 role=body bold color=accent-text | Key takeaways
  - text: x=0 y=26 w=20 role=body align=right | Lever 1
  - box: x=22 y=24 w=8 h=9 fill=tint stroke=none
  - text: x=31 y=26 w=8 role=small | 2.0
  - box: x=48 y=24 w=4 h=9 fill=tint2 stroke=none
  - text: x=53 y=26 w=8 role=small | 1.0
  - text: x=76 y=24 w=24 role=small | **Higher in A:** one short reason for the gap
  - text: x=0 y=44 w=20 role=body align=right | Lever 2
  - box: x=30 y=42 w=4 h=9 fill=tint stroke=none
  - text: x=35 y=44 w=8 role=small | 1.0
  - box: x=52 y=42 w=6 h=9 fill=tint2 stroke=none
  - text: x=59 y=44 w=8 role=small | 1.5
  - text: x=76 y=42 w=24 role=small | **Higher in B:** one short reason for the gap
  - text: x=0 y=62 w=20 role=body align=right | Lever 3
  - box: x=34 y=60 w=2 h=9 fill=tint stroke=none
  - text: x=37 y=62 w=8 role=small | 0.5
  - box: x=58 y=60 w=8 h=9 fill=tint2 stroke=none
  - text: x=67 y=62 w=8 role=small | 2.0
  - text: x=76 y=60 w=24 role=small | **Mainly in B:** one short reason for the gap
  - line: x1=0 y1=75 x2=100 y2=75 color=grey width=1
  - text: x=0 y=82 w=20 role=body bold align=right | Total
  - box: x=22 y=80 w=14 h=9 fill=accent stroke=none
  - text: x=37 y=82 w=8 role=small bold | 3.5
  - box: x=48 y=80 w=18 h=9 fill=accent2 stroke=none | focal
  - text: x=67 y=82 w=8 role=small bold | 4.5
  - text: x=76 y=80 w=24 role=small | **Overall:** one line on which segment gains more
source:   placeholder
```

![redraw](lever-bars-two-segments-takeaways.png)

**Provenance:** owner-kept vault slide hunt-composition-r15-11; layout studied from it, spec and values are ours (placeholders).

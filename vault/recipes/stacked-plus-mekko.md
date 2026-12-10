# One stacked column beside a Mekko

**Job:** `composition` · **Recipe id:** `stacked-plus-mekko`

**Use when** the split of one total contrasts with how the same split varies across groups of different size.
**Signal words:** composition, exposure, very different from, mix by sector.

## Anatomy
1. Action title stating the contrast
2. Panel 1: one 100% column, segments labelled
3. Panel 2: Mekko, widths = group size
4. Each panel with its own title and units

## Why it works
- The single column sets the benchmark; the Mekko shows where groups differ
- Widths stop small groups looking as important as big ones

## Rules
- Shares sum to 100 in each column
- Mekko up to about 8 groups

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Tech is a third of public market value but most of buyout capital in its sector
relationship: parts
recipe:   stacked-plus-mekko
pattern:  panels
visual:
  - panel: 1 | Public market value by segment | % of total | width=32%
  - chart: type=stacked100; x=Year 1; Segment A=45; Segment B=15; Segment C=10; Segment D=30
  - panel: 2 | Buyout capital by sector | % of total, width = sector size
  - chart: type=mekko; x=Sector A:30,Sector B:15,Sector C:15,Sector D:15,Sector E:10,Sector F:15; Part 1=90,40,50,70,30,80; Part 2=10,60,50,30,70,20
source:   placeholder
```

![redraw](stacked-plus-mekko.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-stacked-plus-mekko`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

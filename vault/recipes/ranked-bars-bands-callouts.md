# Ranked bars with highlighted rows and callouts

**Job:** `ranking` · **Recipe id:** `ranked-bars-bands-callouts`

**Use when** a long ranking where a few rows tell two stories, with a second measure that contrasts.
**Signal words:** drivers, correlation, what matters vs what is said, stated vs revealed.

## Anatomy
1. Action title stating the contrast
2. Chart header with units
3. Bars ranked with values; second-measure column
4. Soft bands across the rows that matter
5. Callout boxes at right tied to each band

## Why it works
- Bands point to rows without recolouring the chart
- Callouts explain each story where it sits

## Rules
- Up to about 12 rows at a readable size
- Two bands at most
- Each callout under 10 words

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Being treated fairly predicts who leaves; pay ranks first but barely moves attrition
relationship: ranking
recipe:   ranked-bars-bands-callouts
pattern:  chart
visual:
  - label: Correlation with one-year attrition risk | coefficient
chart_data: type=bar; Factor A=0.30; Factor B=0.29; Factor C=0.28; Factor D=0.28; Factor E=0.27; Factor F=0.26; Factor G=0.25; Factor H=0.24; Factor I=0.23; Factor J=0.22; Factor K=0.21; Factor L=0.20; band=Factor D,Factor E,Factor F:Emotional needs drive retention; band=Factor J,Factor K:Stated top needs barely move attrition; col2=Stated rank:3,4,2,11,10,14,7,18,12,5,1,6
source:   placeholder
```

![redraw](ranked-bars-bands-callouts.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-bars-highlight-bands`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

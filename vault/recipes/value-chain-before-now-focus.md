# Value chain with before/now rows and a focus column

**Job:** `process-steps` · **Recipe id:** `value-chain-before-now-focus`

**Use when** a change touches every stage of a chain, the point is what it takes to win at each stage then versus now, and the deck goes on to look at one stage in depth.
**Signal words:** across the whole chain, every stage, what it took then, what it takes now, focus of this deck, end to end, feeds back.

## Anatomy
1. Action title: the change touches the whole chain; this deck looks at one stage
2. Feedback bracket over the top: a line from the last stage back to an early one, arrow down, a one-line caption above it
3. A row of chevrons, one per stage, in two shades for the two owners (legend chips at the bottom left)
4. A full-width band under the chevrons for the support work that spans every stage
5. Two rows of cells under each stage: "before" in muted text, "now" in ink, split by a thin rule, row heads at the left
6. An outlined, tinted column on the focal stage, labelled at its foot ("scope of this deck")

## Why it works
- Reading across gives the chain; reading down a column gives the shift at that stage
- The outlined column says where the rest of the deck goes without a second slide
- The bracket shows the chain is a loop, so later stages pay back the earlier ones

## Rules
- 4–6 stages; one focus column only
- Cells 1–4 words; the before/now pair in a column must contrast
- Two owner shades at most, with a legend chip for each
- Keep the band to one short line; drop it if no work spans every stage
- To change the stage count: re-space the chevrons evenly across x=12.7–99.6 and move each column's cells and the focus box with them

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Table service changes most, so the next pages look at it closely
title-style: band+rule
relationship: sequence
recipe:   value-chain-before-now-focus
pattern:  canvas
scale:    dense
focal:    Serve
visual:
  - box: x=70.5 y=41 w=14.6 h=46 fill=soft stroke=accent round
  - bracket: x1=34 y1=12 x2=92.6 y2=12 side=above color=accent width=1.5 size=15 | Guest ratings shape buying
  - line: x1=92.6 y1=12 x2=92.6 y2=19 color=accent width=1.5
  - arrow: x1=34 y1=12 x2=34 y2=19 color=accent width=1.5
  - polygon: points=12.7,19 25.7,19 27.1,24.5 25.7,30 12.7,30 fill=muted
  - text: x=12.7 y=19 w=12.6 h=11 size=15 bold align=center valign=middle color=on-accent plain pad=0 | Menu
  - polygon: points=27.2,19 40.2,19 41.6,24.5 40.2,30 27.2,30 28.6,24.5 fill=muted
  - text: x=28.6 y=19 w=11.2 h=11 size=15 bold align=center valign=middle color=on-accent plain pad=0 | Buy
  - polygon: points=41.7,19 54.7,19 56.1,24.5 54.7,30 41.7,30 43.1,24.5 fill=muted
  - text: x=43.1 y=19 w=11.2 h=11 size=15 bold align=center valign=middle color=on-accent plain pad=0 | Prep
  - polygon: points=56.2,19 69.2,19 70.6,24.5 69.2,30 56.2,30 57.6,24.5 fill=accent
  - text: x=57.6 y=19 w=11.2 h=11 size=15 bold align=center valign=middle color=on-accent plain pad=0 | Seat
  - polygon: points=70.7,19 83.7,19 85.1,24.5 83.7,30 70.7,30 72.1,24.5 fill=accent
  - text: x=72.1 y=19 w=11.2 h=11 size=15 bold align=center valign=middle color=on-accent plain pad=0 | Serve
  - polygon: points=85.2,19 98.2,19 99.6,24.5 98.2,30 85.2,30 86.6,24.5 fill=accent
  - text: x=86.6 y=19 w=11.2 h=11 size=15 bold align=center valign=middle color=on-accent plain pad=0 | Rate
  - polygon: points=12.7,31.5 98.5,31.5 99.6,35.5 98.5,39.5 12.7,39.5 fill=ink
  - text: x=12.7 y=31.5 w=85 h=8 size=15 align=center valign=middle color=on-accent plain pad=0 | Cleaning and upkeep
  - text: x=0 y=43 w=12 h=8 size=17 bold plain pad=0 color=muted | Before
  - text: x=0 y=65 w=12 h=8 size=17 bold plain pad=0 | Now
  - line: x1=0 y1=62 x2=100 y2=62 color=grey width=1
  - text: x=12.7 y=43 w=13.2 h=17 size=17 plain pad=0 color=muted | Chef's taste
  - text: x=12.7 y=65 w=13.2 h=18 size=17 plain pad=0 | Sales data
  - text: x=27.0 y=43 w=13.2 h=17 size=17 plain pad=0 color=muted | Weekly order
  - text: x=27.0 y=65 w=13.2 h=18 size=17 plain pad=0 | Daily order
  - text: x=41.3 y=43 w=13.2 h=17 size=17 plain pad=0 color=muted | Batch prep
  - text: x=41.3 y=65 w=13.2 h=18 size=17 plain pad=0 | Prep to forecast
  - text: x=55.9 y=43 w=13.2 h=17 size=17 plain pad=0 color=muted | Walk-ins
  - text: x=55.9 y=65 w=13.2 h=18 size=17 plain pad=0 | Online booking
  - text: x=71.5 y=43 w=12.6 h=17 size=17 plain pad=0 color=ink | Wait for staff
  - text: x=71.5 y=65 w=12.6 h=18 size=17 bold plain pad=0 | Order at table
  - text: x=86.2 y=43 w=13.2 h=17 size=17 plain pad=0 color=muted | Comment cards
  - text: x=86.2 y=65 w=13.2 h=18 size=17 plain pad=0 | Live ratings
  - text: x=71.5 y=78 w=12.6 h=8 size=15 bold align=center valign=middle plain pad=0 | Next pages
  - box: x=0 y=90 w=8 h=8 fill=muted stroke=none size=15 bold align=center valign=middle color=on-accent pad=0 | Kitchen
  - polygon: points=8,90 9.2,94 8,98 fill=muted
  - box: x=9.6 y=90 w=8 h=8 fill=accent stroke=none size=15 bold align=center valign=middle color=on-accent pad=0 | Floor
  - polygon: points=17.6,90 18.8,94 17.6,98 fill=accent
source:   placeholder
```

![redraw](value-chain-before-now-focus.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-process-steps-r16-03`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

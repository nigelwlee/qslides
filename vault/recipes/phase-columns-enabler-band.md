# Phase columns with durations and an enabler band

**Job:** `roadmap` · **Recipe id:** `phase-columns-enabler-band`

**Use when** a transformation or programme runs in 3–4 phases, each with a rough duration and a few actions, on top of something that runs under all of them.
**Signal words:** phase, journey, wave, roadmap, first ... then, months, underpinned by, enablers.

## Anatomy
1. Action title saying what the sequence means (total time, or which phase sets the pace)
2. Phase header per column: "Phase N" over a 2–4 word name, with an arrow underneath carrying the eye right
3. A duration chip under each header; the focal phase's chip in the accent, the rest light
4. 2–4 bullets per phase, one bold key phrase each
5. A full-width band at the foot for the enabler that runs under every phase

## Why it works
- Columns read left to right as time without needing a date axis
- The duration chips make pace visible at a glance; one accent chip says which phase matters
- The foot band separates "what we do in order" from "what we keep investing in throughout"

## Rules
- 3–4 phases; 5+ or exact dates belong in `gantt-phases` or `timeline-milestones`
- Durations only as printed in the source ("~3 months", "Long-term"); never compute or invent them
- At most 3 bullets per phase and one bold phrase per bullet; keep the live words near the 30-word budget
- No durations and no shared enabler? Use `phase-chevrons-detail-panels` instead
- One accent chip only; the band text is a sentence of its own, not a repeat of the title
- To change the phase count: for 3 phases use x=0, 34, 68 with w=32 (arrows x2 = x+32); for 4 keep x=0, 25.5, 51, 76.5 with w=23 (last w=23.5). Add or drop all four objects of a column together (header text, arrow, chip, bullets)

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Four phases reach full roll-out in about 20 months, and Phase 2 sets the pace
relationship: sequence
recipe:   phase-columns-enabler-band
pattern:  canvas
focal:    Phase 2
visual:
  - text: x=0 y=0 w=23 h=14 size=16 bold plain color=accent pad=0 | Phase 1 | Phase name
  - arrow: x1=0 y1=16 x2=23 y2=16 color=accent width=1.5
  - box: x=0 y=20 w=23 h=8 fill=light size=14 align=center valign=middle pad=0 | 2–3 months
  - text: x=0 y=32 w=23 h=46 size=14 plain bullet=accent pad=0 | • Action one, with a **key phrase** | • Action two | • Action three
  - text: x=25.5 y=0 w=23 h=14 size=16 bold plain color=accent pad=0 | Phase 2 | Phase name
  - arrow: x1=25.5 y1=16 x2=48.5 y2=16 color=accent width=1.5
  - box: x=25.5 y=20 w=23 h=8 fill=accent color=on-accent size=14 align=center valign=middle pad=0 | 4–6 months
  - text: x=25.5 y=32 w=23 h=46 size=14 plain bullet=accent pad=0 | • Action one, with a **key phrase** | • Action two | • Action three
  - text: x=51 y=0 w=23 h=14 size=16 bold plain color=accent pad=0 | Phase 3 | Phase name
  - arrow: x1=51 y1=16 x2=74 y2=16 color=accent width=1.5
  - box: x=51 y=20 w=23 h=8 fill=light size=14 align=center valign=middle pad=0 | 6–12 months
  - text: x=51 y=32 w=23 h=46 size=14 plain bullet=accent pad=0 | • Action one, with a **key phrase** | • Action two
  - text: x=76.5 y=0 w=23.5 h=14 size=16 bold plain color=accent pad=0 | Phase 4 | Phase name
  - arrow: x1=76.5 y1=16 x2=100 y2=16 color=accent width=1.5
  - box: x=76.5 y=20 w=23.5 h=8 fill=light size=14 align=center valign=middle pad=0 | Ongoing
  - text: x=76.5 y=32 w=23.5 h=46 size=14 plain bullet=accent pad=0 | • Action one, with a **key phrase** | • Action two
  - box: x=0 y=82 w=100 h=14 fill=light size=15 bold align=center valign=middle color=accent | Enabler that runs under every phase, in one line
source:   placeholder
```

![redraw](phase-columns-enabler-band.png)

**Provenance:** owner-kept vault slides hunt-roadmap-r15-03, hunt-roadmap-r15-15; layout studied from them, spec and values are ours (placeholders).

# Phase columns with a workplan row and an output row

**Job:** `roadmap` · **Recipe id:** `phase-workplan-outputs-rows`

**Use when** a 3-phase plan needs to show both what gets done in each phase and what each phase hands over, with a rough duration per phase.
**Signal words:** phased plan, workplan, deliverables, outputs, within weeks, pilot, mobilize, scale.

## Anatomy
1. Action title in a dark band, with a step tracker tag at top right placing the slide in the wider sequence
2. Phase header per column ("Phase N" over a 2–4 word name), with an accent arrow under it carrying the eye right
3. Workplan row: a light card per phase, topped by an accent duration banner, with 2–3 bullets
4. A rule across each column with a down-chevron disc in its centre, linking the activities to what they produce
5. Output row: three stacked light chips per phase, one deliverable each
6. Row labels at left ("Workplan", "Output"), each with a vertical accent rule spanning its row

## Why it works
- Two rows separate effort from result, so the board sees what it gets for each phase, not only what is done
- Duration banners make the pace visible before any bullet is read
- The chevron discs read as "this produces that" without any extra words

## Rules
- Exactly 3 phases; for 4+ phases or exact dates use `gantt-phases` or `timeline-milestones`
- Durations only as printed in the source; never compute or invent them
- 2–3 bullets per card and 3 output chips per phase; one- or two-word chips keep the slide inside the 100-word budget
- Keep a single accent: banners, arrows, chevron discs, row rules and the phase headers
- To keep the tracker tag, say where the slide sits in a sequence the deck really has; drop it otherwise

## Spec (placeholder values, not data)
```
### Slide 1
tracker:  Step 2: Workstream name
tracker-align: right
title:    FORMAT EXAMPLE: Three phases deliver a working pilot within a quarter and scale it after
title-style: band+rule
relationship: sequence
recipe:   phase-workplan-outputs-rows
pattern:  canvas
scale:    dense
visual:
  - text: x=13 y=0 w=26.6 h=11.5 size=15 color=accent plain | **Phase 1** | **Phase name**
  - arrow: x1=13 y1=12.5 x2=39.6 y2=12.5 color=accent width=1.5
  - box: x=13 y=14 w=26.6 h=36 fill=light stroke=none
  - box: x=14.0 y=16 w=24.6 h=6.5 fill=accent stroke=none
  - text: x=14.0 y=16 w=24.6 h=6.5 size=15 color=on-accent align=center valign=middle plain | **2–4 weeks**
  - text: x=14.0 y=24 w=24.6 h=25 size=15 bullet=accent plain | • Agree **scope** and measures | • Name owners
  - line: x1=13.5 y1=55 x2=39.1 y2=55 color=grey width=1
  - circle: x=24.9 y=52.5 w=2.8 h=5 fill=accent stroke=none
  - line: x1=25.70 y1=54.3 x2=26.30 y2=56 color=on-accent width=2.5
  - line: x1=26.30 y1=56 x2=26.90 y2=54.3 color=on-accent width=2.5
  - box: x=13 y=60.0 w=26.6 h=11 fill=light stroke=none
  - text: x=13 y=60.0 w=26.6 h=11 size=14 color=accent align=center valign=middle plain | Scope
  - box: x=13 y=72.6 w=26.6 h=11 fill=light stroke=none
  - text: x=13 y=72.6 w=26.6 h=11 size=14 color=accent align=center valign=middle plain | Measures
  - box: x=13 y=85.2 w=26.6 h=11 fill=light stroke=none
  - text: x=13 y=85.2 w=26.6 h=11 size=14 color=accent align=center valign=middle plain | Owners
  - text: x=43.1 y=0 w=26.6 h=11.5 size=15 color=accent plain | **Phase 2** | **Phase name**
  - arrow: x1=43.1 y1=12.5 x2=69.7 y2=12.5 color=accent width=1.5
  - box: x=43.1 y=14 w=26.6 h=36 fill=light stroke=none
  - box: x=44.1 y=16 w=24.6 h=6.5 fill=accent stroke=none
  - text: x=44.1 y=16 w=24.6 h=6.5 size=15 color=on-accent align=center valign=middle plain | **8–12 weeks**
  - text: x=44.1 y=24 w=24.6 h=25 size=15 bullet=accent plain | • Launch with **pilot teams** | • Train and collect feedback
  - line: x1=43.6 y1=55 x2=69.2 y2=55 color=grey width=1
  - circle: x=55.0 y=52.5 w=2.8 h=5 fill=accent stroke=none
  - line: x1=55.80 y1=54.3 x2=56.40 y2=56 color=on-accent width=2.5
  - line: x1=56.40 y1=56 x2=57.00 y2=54.3 color=on-accent width=2.5
  - box: x=43.1 y=60.0 w=26.6 h=11 fill=light stroke=none
  - text: x=43.1 y=60.0 w=26.6 h=11 size=14 color=accent align=center valign=middle plain | Adoption
  - box: x=43.1 y=72.6 w=26.6 h=11 fill=light stroke=none
  - text: x=43.1 y=72.6 w=26.6 h=11 size=14 color=accent align=center valign=middle plain | Feedback
  - box: x=43.1 y=85.2 w=26.6 h=11 fill=light stroke=none
  - text: x=43.1 y=85.2 w=26.6 h=11 size=14 color=accent align=center valign=middle plain | Templates
  - text: x=73.4 y=0 w=26.6 h=11.5 size=15 color=accent plain | **Phase 3** | **Phase name**
  - arrow: x1=73.4 y1=12.5 x2=100.0 y2=12.5 color=accent width=1.5
  - box: x=73.4 y=14 w=26.6 h=36 fill=light stroke=none
  - box: x=74.4 y=16 w=24.6 h=6.5 fill=accent stroke=none
  - text: x=74.4 y=16 w=24.6 h=6.5 size=15 color=on-accent align=center valign=middle plain | **>3 months**
  - text: x=74.4 y=24 w=24.6 h=25 size=15 bullet=accent plain | • Extend to **all units** | • Review value quarterly
  - line: x1=73.9 y1=55 x2=99.5 y2=55 color=grey width=1
  - circle: x=85.3 y=52.5 w=2.8 h=5 fill=accent stroke=none
  - line: x1=86.10 y1=54.3 x2=86.70 y2=56 color=on-accent width=2.5
  - line: x1=86.70 y1=56 x2=87.30 y2=54.3 color=on-accent width=2.5
  - box: x=73.4 y=60.0 w=26.6 h=11 fill=light stroke=none
  - text: x=73.4 y=60.0 w=26.6 h=11 size=14 color=accent align=center valign=middle plain | Roadmap
  - box: x=73.4 y=72.6 w=26.6 h=11 fill=light stroke=none
  - text: x=73.4 y=72.6 w=26.6 h=11 size=14 color=accent align=center valign=middle plain | Cadence
  - box: x=73.4 y=85.2 w=26.6 h=11 fill=light stroke=none
  - text: x=73.4 y=85.2 w=26.6 h=11 size=14 color=accent align=center valign=middle plain | Budget
  - line: x1=10.3 y1=14 x2=10.3 y2=50 color=accent width=2
  - line: x1=10.3 y1=60 x2=10.3 y2=97.8 color=accent width=2
  - text: x=0 y=28.5 w=9.5 h=6 size=15 color=accent plain | **Workplan**
  - text: x=0 y=76 w=9.5 h=6 size=15 color=accent plain | **Output**
source:   placeholder
```

![redraw](phase-workplan-outputs-rows.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-roadmap-r16-09`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

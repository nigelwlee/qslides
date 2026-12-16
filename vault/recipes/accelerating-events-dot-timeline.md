# Accelerating events on a dated dot timeline

**Job:** `timeline` · **Recipe id:** `accelerating-events-dot-timeline`

**Use when** a run of 4–6 events is speeding up (shorter gaps, rising severity), and the slide must show both the pattern and what each event did.
**Signal words:** more frequent, accelerating, interval, shorter gaps, shocks, waves, disruptions, what comes next.

## Anatomy
1. Action title naming the trend, with a one-line subtitle claim in the accent colour under it
2. A thick grey arrow timeline with a date label over each dot; dots spaced to the real dates so the gaps visibly shrink
3. Dots that darken from light to dark along the line, and a final ink dot for the open "...?" event
4. One column per event: coloured name, picture slot, a 3–5 word description with one bold figure
5. A takeaway strip at the foot: soft tint, accent edge bar, bold "So what" lead-in

## Why it works
- Uneven dot spacing shows the acceleration directly; no chart needed
- The colour ramp on the dots adds a second signal (intensity) without a legend
- Pictures make each event recognisable at a glance; the open last column turns history into a question for the board

## Rules
- 4–6 events plus the open "...?" column; equal column widths even though the dots are spaced by date
- Space the dots by the real dates; never even them out, and never invent dates
- One bold figure per description, only as printed in the source
- Picture slots are placeholders: name what the picture should show; a later visuals step fills them
- The strip is one sentence; it states the consequence, not a repeat of the title

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Disruptive events now arrive every year, so resilience planning must run continuously
relationship: sequence
recipe:   accelerating-events-dot-timeline
pattern:  canvas
scale:    dense
title-size: small
visual:
  - text: x=0 y=0 w=80 h=7 size=20 bold plain color=accent | Gaps between events keep closing
  - line: x1=0 y1=17 x2=100 y2=17 color=grey width=4
  - arrow: x1=94 y1=17 x2=100 y2=17 color=grey width=4 head=14
  - dots: points=3.2,17 r=9 color=ramp5-5
  - dots: points=29.9,17 r=9 color=ramp4-5
  - dots: points=52.5,17 r=9 color=ramp3-5
  - dots: points=66.3,17 r=9 color=ramp2-5
  - dots: points=80.2,17 r=9 color=ramp1-5
  - dots: points=92.6,17 r=9 color=ink
  - text: x=0.0 y=9.5 w=7 h=4.5 size=14 bold plain | Year 0
  - text: x=26.7 y=9.5 w=7 h=4.5 size=14 bold plain | +3
  - text: x=49.3 y=9.5 w=7 h=4.5 size=14 bold plain | +5
  - text: x=63.1 y=9.5 w=7 h=4.5 size=14 bold plain | +6
  - text: x=77.0 y=9.5 w=7 h=4.5 size=14 bold plain | +7
  - text: x=0 y=23 w=15.4 h=5.5 size=16 bold align=center plain color=ramp3-5 | Event 1
  - image: x=0 y=30 w=15.4 h=25 plain | photo
  - text: x=0 y=57.5 w=15.4 h=18 size=16 plain | **−2%** output, supplies strained
  - text: x=16.9 y=23 w=15.4 h=5.5 size=16 bold align=center plain color=ramp3-5 | Event 2
  - image: x=16.9 y=30 w=15.4 h=25 plain | photo
  - text: x=16.9 y=57.5 w=15.4 h=18 size=16 plain | **Prices** reset costs
  - text: x=33.8 y=23 w=15.4 h=5.5 size=16 bold align=center plain color=ramp2-5 | Event 3
  - image: x=33.8 y=30 w=15.4 h=25 plain | photo
  - text: x=33.8 y=57.5 w=15.4 h=18 size=16 plain | **8%** of trade flows hit
  - text: x=50.7 y=23 w=15.4 h=5.5 size=16 bold align=center plain color=ramp2-5 | Event 4
  - image: x=50.7 y=30 w=15.4 h=25 plain | photo
  - text: x=50.7 y=57.5 w=15.4 h=18 size=16 plain | New **risk** class appears
  - text: x=67.7 y=23 w=15.4 h=5.5 size=16 bold align=center plain color=ramp1-5 | Event 5
  - image: x=67.7 y=30 w=15.4 h=25 plain | photo
  - text: x=67.7 y=57.5 w=15.4 h=18 size=16 plain | **Route** closed
  - text: x=84.6 y=23 w=15.4 h=5.5 size=16 bold align=center plain color=ink | ...?
  - image: x=84.6 y=30 w=15.4 h=25 plain | photo
  - text: x=84.6 y=57.5 w=15.4 h=18 size=16 plain | **Timing** unknown
  - box: x=0 y=81 w=100 h=14 fill=light stroke=none
  - box: x=0 y=81 w=0.8 h=14 fill=accent stroke=none
  - text: x=2.5 y=82 w=95 h=12 size=16 valign=middle plain | **So what:** the next event will land **before recovery** ends
source:   placeholder
```

![redraw](accelerating-events-dot-timeline.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-timeline-r18-22`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

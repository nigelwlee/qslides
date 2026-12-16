# Timeline with icon nodes and phases alternating above and below

**Job:** `timeline` · **Recipe id:** `alternating-phase-timeline-icons`

**Use when** 3–5 dated phases lead to one end event (a close, launch or go-live), and each phase needs a name and two short actions.
**Signal words:** in the course of, by H2, phase, preparation, execution, completion, sign-to-close, go-live.

## Anatomy
1. Action title saying when the end event lands and what the team does meanwhile
2. A horizontal ink line from a start dot (with a short stem up to the trigger event) to an arrow that ends in an accent end-state box
3. One accent icon disc per phase sitting on the line
4. Phase blocks alternating above and below the line (period in accent, bold phase name, two bullets), each fenced by a thin vertical leader
5. A full-width takeaway strip at the foot: bold lead-in, then one line on the cost, risk or ask

## Why it works
- Alternating blocks give each phase twice the width a single row would, so the text stays large
- Icon discs give the eye a stop per phase and make the line read as a journey
- The end-state box names the destination, and the strip says what it costs to get there

## Rules
- 3–5 phases plus a start event; for more, use `timeline-milestones` or `gantt-phases`
- Periods only as the source gives them; never invent dates
- At most 2 bullets per phase, about 3 words each, so the slide stays inside the word budget
- One accent: start dot, icon discs, periods and the end box; the strip uses a soft warm tint, not the accent
- Icons are placeholders: name or glyph each slot by what the phase does; a later visuals step swaps in real icons

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The deal closes in the second half of next year, while the team keeps delivering
relationship: sequence
recipe:   alternating-phase-timeline-icons
pattern:  canvas
scale:    dense
title-style: soft
visual:
  - line: x1=5.2 y1=43 x2=85.5 y2=43 color=ink width=2
  - arrow: x1=80 y1=43 x2=85.5 y2=43 color=ink
  - circle: cx=3.7 cy=43 w=1.9 fill=accent
  - line: x1=3.7 y1=33 x2=3.7 y2=43 color=ink width=2
  - icon: cx=14.2 cy=43 w=7.6 disc=accent | ⇲
  - icon: cx=33 cy=43 w=7.6 disc=accent | ⇄
  - icon: cx=51.8 cy=43 w=7.6 disc=accent | ☰
  - icon: cx=70.6 cy=43 w=7.6 disc=accent | ✋
  - box: x=86.5 y=38.5 w=12.5 h=9 fill=accent size=16 pad=0 align=center valign=middle bold | End state
  - line: x1=26.1 y1=2 x2=26.1 y2=37 color=ink width=1
  - line: x1=63.7 y1=2 x2=63.7 y2=37 color=ink width=1
  - line: x1=44.9 y1=49 x2=44.9 y2=86 color=ink width=1
  - text: x=0 y=14 w=22 h=8 size=20 pad=0 bold color=accent | Month 0
  - text: x=0 y=22.5 w=20 h=9 size=16 pad=0 color=accent | Trigger event
  - text: x=30.1 y=2 w=30 h=8 size=20 pad=0 serif color=accent | Period 2
  - text: x=30.1 y=10.5 w=30 h=7 size=18 pad=0 bold | Phase name
  - text: x=30.1 y=18.5 w=32 h=17 size=16 pad=0 plain | • Draft the **blueprint** | • Prepare first steps
  - text: x=67.7 y=2 w=30 h=8 size=20 pad=0 serif color=accent | Period 4
  - text: x=67.7 y=10.5 w=30 h=7 size=18 pad=0 bold | Phase name
  - text: x=67.7 y=18.5 w=30 h=17 size=16 pad=0 plain | • Close the **deal** | • Clear approvals
  - text: x=11.4 y=52 w=30 h=8 size=20 pad=0 serif color=accent | Period 1
  - text: x=11.4 y=60.5 w=30 h=7 size=18 pad=0 bold | Phase name
  - text: x=11.4 y=68.5 w=32 h=17 size=16 pad=0 plain | • Set **scope** | • Build the team
  - text: x=48.9 y=52 w=30 h=8 size=20 pad=0 serif color=accent | Period 3
  - text: x=48.9 y=60.5 w=30 h=7 size=18 pad=0 bold | Phase name
  - text: x=48.9 y=68.5 w=32 h=17 size=16 pad=0 plain | • Start **delivery** | • Weigh options
  - box: x=0 y=88 w=100 h=11 bleed=left,right fill=warn-tint size=18 pad=0 valign=middle color=ink | **Cost to complete:** first estimate, one line
source:   placeholder
```

![redraw](alternating-phase-timeline-icons.png)

**Provenance:** layout studied from an owner-liked slide, private vault `hunt-timeline-r14-30`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

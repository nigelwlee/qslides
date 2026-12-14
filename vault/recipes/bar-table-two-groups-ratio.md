# Bar table: two groups and their ratio

**Job:** `table-detail` · **Recipe id:** `bar-table-two-groups-ratio`

**Use when** a list of items (use cases, capabilities, practices) is measured for two groups, and the message is how far ahead one group is on each.
**Signal words:** leaders vs laggards, advanced vs emerging, times as likely, differential, multiple, % using.

## Anatomy
1. Action title stating the gap in plain words ("two to three times as often")
2. Header row: item column, one column per group with its unit, a ratio column at right
3. One row per item: label, the comparison group's bar in muted, the lead group's bar in accent, each value printed beside its bar
4. Ratio column right-aligned; the row the title leans on carries a light band and its ratio in accent

## Why it works
- Bars on one scale show the size of each gap; the printed ratio makes it exact
- Sorting by ratio puts the biggest gap first, where the eye starts

## Rules
- 3–6 rows, sorted by ratio (or grouped, with a light band per group); labels under 8 words
- Bar width = value × one scale for both groups (here 0.4 per point, so the largest value fits in about 22 units); never a separate scale per column
- Each ratio is the source's printed one or computed from the two printed values; check it before it goes on the slide
- Add a row: copy the row's six objects (label, muted bar, value, accent bar, value, ratio) at the next y (rows step 18; with 5–6 rows use h=8 and step 14). Change a bar: set its w to value × scale and its value text x to the bar's end + 0.8

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Leaders use every capability two to three times as often as the rest
relationship: detail
recipe:   bar-table-two-groups-ratio
pattern:  canvas
scale:    dense
focal:    Capability A ratio
visual:
  - text: x=0 y=6 w=36 h=8 size=14 bold color=accent valign=bottom | Capability
  - text: x=40 y=0 w=24 h=14 size=12 plain valign=bottom | Group A: other companies (% using)
  - text: x=66 y=0 w=22 h=14 size=12 plain valign=bottom | Group B: leaders (% using)
  - text: x=90 y=6 w=10 h=8 size=12 plain align=right valign=bottom | Ratio
  - box: x=0 y=18 w=100 h=18 fill=light stroke=none
  - line: x1=0 y1=16 x2=100 y2=16 color=ink width=1
  - text: x=0 y=22 w=38 h=10 size=13 plain valign=middle | Capability A
  - box: x=40 y=22 w=3.2 h=10 fill=muted stroke=none
  - text: x=44 y=22 w=6 h=10 size=13 bold valign=middle | 8
  - box: x=66 y=22 w=9.6 h=10 fill=accent stroke=none
  - text: x=76.4 y=22 w=6 h=10 size=13 bold valign=middle | 24
  - text: x=90 y=22 w=10 h=10 size=13 bold color=accent align=right valign=middle | 3.0x
  - text: x=0 y=40 w=38 h=10 size=13 plain valign=middle | Capability B
  - box: x=40 y=40 w=4.4 h=10 fill=muted stroke=none
  - text: x=45.2 y=40 w=6 h=10 size=13 bold valign=middle | 11
  - box: x=66 y=40 w=10.8 h=10 fill=accent stroke=none
  - text: x=77.6 y=40 w=6 h=10 size=13 bold valign=middle | 27
  - text: x=90 y=40 w=10 h=10 size=13 bold align=right valign=middle | 2.5x
  - text: x=0 y=58 w=38 h=10 size=13 plain valign=middle | Capability C
  - box: x=40 y=58 w=5.6 h=10 fill=muted stroke=none
  - text: x=46.4 y=58 w=6 h=10 size=13 bold valign=middle | 14
  - box: x=66 y=58 w=12 h=10 fill=accent stroke=none
  - text: x=78.8 y=58 w=6 h=10 size=13 bold valign=middle | 30
  - text: x=90 y=58 w=10 h=10 size=13 bold align=right valign=middle | 2.1x
  - text: x=0 y=76 w=38 h=10 size=13 plain valign=middle | Capability D
  - box: x=40 y=76 w=8 h=10 fill=muted stroke=none
  - text: x=48.8 y=76 w=6 h=10 size=13 bold valign=middle | 20
  - box: x=66 y=76 w=16.8 h=10 fill=accent stroke=none
  - text: x=83.6 y=76 w=6 h=10 size=13 bold valign=middle | 42
  - text: x=90 y=76 w=10 h=10 size=13 bold align=right valign=middle | 2.1x
footnote: Ratio = Group B share / Group A share
footnote-style: plain
source:   placeholder
```

![redraw](bar-table-two-groups-ratio.png)

**Provenance:** owner-kept vault slides hunt-table-detail-r13-21, hunt-table-detail-r12-20; layout studied from them, spec and values are ours (placeholders).

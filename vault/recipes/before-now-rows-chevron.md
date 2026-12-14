# Before → now rows: each stage, the old way, a chevron, the new way

**Job:** `before-after` · **Recipe id:** `before-now-rows-chevron`

**Use when** a change is described in words, stage by stage: how each step of a process, journey or role worked before and how it works now.
**Signal words:** used to, now, today vs tomorrow, from … to, changes every step, old way, new way.

## Anatomy
1. Action title naming what changes and across how many stages
2. Left panel (soft fill, bled to the slide edge): one icon slot and one stage name per row
3. Two column heads with accent rules: "How it used to work" | "How it works now"
4. One row per stage: the old way (muted), an accent chevron, the new way, a thin rule between rows
5. A takeaway callout (style=rule) under the two columns with the key phrase in the accent

## Why it works
- The stage names anchor the eye; each row reads left to right as old → new
- Repeating the chevron on every row makes "change" the device, not a list of bullets

## Rules
- 3–4 stages; 2 is a plain before-after, 5+ belongs in a table
- Each cell ≤12 words, the old way and the new way written in parallel (same verb form)
- No numbers in the cells unless the source has them; put a measured result in the takeaway
- Add or remove a row: rows sit every 22 units (cy=22, 44, 66; add cy=88 and move the callout below, or drop the last row and its rules); row rules sit 11 units below each row centre (y=33, 55); columns stay at x=33 w=29 (old), chevron cx=64, x=67 w=33 (new)

## Spec (placeholder values, not data)
```
### Slide 1
tracker:  Section name
title:    FORMAT EXAMPLE: The new model changes how every stage works, from finding to buying
relationship: change
recipe:   before-now-rows-chevron
pattern:  canvas
scale:    dense
focal:    The "now" column, read row by row against the old way
visual:
  - box: x=0 y=0 w=30 h=100 fill=soft bleed=left,bottom
  - text: x=33 y=1 w=29 size=20 bold color=accent-text | How it used to work
  - line: x1=33 y1=11 x2=61 y2=11 color=accent width=3
  - text: x=67 y=1 w=33 size=20 bold color=accent-text | How it works now
  - line: x1=67 y1=11 x2=100 y2=11 color=accent width=3
  - icon: cx=6 cy=22 w=7 circle | search
  - text: x=12 cy=22 w=17 size=20 bold color=accent-text | Stage one
  - text: x=33 cy=22 w=29 h=18 size=15 color=muted | Old way: one or two short lines on what people did before
  - chevron: cx=64 cy=22 w=2 h=10 color=accent width=2
  - text: x=67 cy=22 w=33 h=18 size=15 color=muted | New way: one or two short lines on what happens now
  - line: x1=2 y1=33 x2=28 y2=33 color=grey width=1
  - line: x1=33 y1=33 x2=100 y2=33 color=grey width=1
  - icon: cx=6 cy=44 w=7 circle | review
  - text: x=12 cy=44 w=17 size=20 bold color=accent-text | Stage two
  - text: x=33 cy=44 w=29 h=18 size=15 color=muted | Old way: what people did before at this stage
  - chevron: cx=64 cy=44 w=2 h=10 color=accent width=2
  - text: x=67 cy=44 w=33 h=18 size=15 color=muted | New way: what happens now at this stage
  - line: x1=2 y1=55 x2=28 y2=55 color=grey width=1
  - line: x1=33 y1=55 x2=100 y2=55 color=grey width=1
  - icon: cx=6 cy=66 w=7 circle | bag
  - text: x=12 cy=66 w=17 size=20 bold color=accent-text | Stage three
  - text: x=33 cy=66 w=29 h=18 size=15 color=muted | Old way: what people did before at this stage
  - chevron: cx=64 cy=66 w=2 h=10 color=accent width=2
  - text: x=67 cy=66 w=33 h=18 size=15 color=muted | New way: what happens now at this stage
  - callout: x=33 y=84 w=67 style=rule | The change reaches *every stage of the process*, so the playbook needs a rethink
source:   placeholder
```

![redraw](before-now-rows-chevron.png)

**Provenance:** owner-kept vault slide hunt-before-after-r9-16; layout studied from it, spec and values are ours (placeholders).

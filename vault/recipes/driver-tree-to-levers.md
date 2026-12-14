# Driver tree to levers and owners

**Job:** `framework` · **Recipe id:** `driver-tree-to-levers`

**Use when** an outcome splits into 2-4 linked drivers, and each driver has its own set of management levers and an owner, strategy or workstream.
**Signal words:** driven by, sources of, levers, what management can pull, owned by, interlinked, value drivers.

## Anatomy
1. Action title naming the outcome and how many drivers feed it
2. Three column heads in accent: Drivers, Levers, Owner (or the source's words)
3. Left: the outcome box joined by a bracket line through a small function disc to the driver boxes; double arrows between drivers show they interact
4. Middle: the levers for each driver as bullets, rows split by thin rules aligned to each driver
5. Right: the owner of each row, coloured name plus a one-line remit

## Why it works
- Reading left to right goes from what moves the number to what you can do about it to who does it
- Rules carry each driver's row across the slide, so the eye never loses which lever belongs to which driver

## Rules
- 2-4 drivers; 1-4 levers per driver, each under about 8 words
- The focal driver is the one the title names: fill it accent, the others tint with ink text
- Leave out the double arrows if the source does not say the drivers interact; leave out the Owner column if it has none (widen Levers to w=64)
- To add or remove a driver: row centres sit at 20/52/84 for 3 rows (for 4, use 16/40/64/88 and boxes h=12); set each driver box y=centre−7, branch lines at the centres, rules halfway between centres, the trunk from the first to the last centre broken around the disc at the root's centre
- Keep the live words low: levers are short phrases, not sentences; long detail goes to the appendix

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: The outcome is driven by three linked sources, each with its own levers and owner
relationship: structure
recipe:   driver-tree-to-levers
pattern:  canvas
scale:    dense
focal:    Driver two
visual:
  - text: x=0 y=0 w=30 role=head color=accent | Drivers
  - text: x=36 y=0 w=40 role=head color=accent | Levers
  - text: x=80 y=0 w=20 role=head color=accent | Owner
  - box: x=0 y=46 w=7 h=12 fill=ink stroke=none color=paper role=body bold valign=middle | Total
  - line: x1=7 y1=52 x2=8 y2=52 color=accent width=1.5
  - line: x1=10 y1=20 x2=10 y2=47 color=accent width=1.5
  - line: x1=10 y1=57 x2=10 y2=84 color=accent width=1.5
  - line: x1=10 y1=20 x2=14 y2=20 color=accent width=1.5
  - line: x1=12 y1=52 x2=14 y2=52 color=accent width=1.5
  - line: x1=10 y1=84 x2=14 y2=84 color=accent width=1.5
  - circle: cx=10 cy=52 w=3.6 fill=accent2 stroke=none role=body color=on-accent bold | ƒ
  - box: x=14 y=13 w=18 h=14 fill=tint stroke=none role=body color=ink bold valign=middle | Driver one
  - box: x=14 y=45 w=18 h=14 fill=accent stroke=none role=body bold valign=middle | Driver two | focal
  - box: x=14 y=77 w=18 h=14 fill=tint stroke=none role=body color=ink bold valign=middle | Driver three
  - arrow: x1=23 y1=29 x2=23 y2=43 color=ink both width=1
  - arrow: x1=23 y1=61 x2=23 y2=75 color=ink both width=1
  - text: x=36 y=8 w=40 h=26 role=body valign=middle plain | • Lever one for driver one | • Lever two for driver one
  - line: x1=36 y1=36 x2=76 y2=36 color=ink width=1
  - text: x=36 y=38 w=40 h=28 role=body valign=middle plain | • Lever one for driver two | • Lever two for driver two | • Lever three for driver two
  - line: x1=36 y1=68 x2=76 y2=68 color=ink width=1
  - text: x=36 y=70 w=40 h=28 role=body valign=middle plain | • Lever one for driver three | • Lever two for driver three
  - text: x=80 y=8 w=20 h=26 role=body valign=middle | {accent2:Owner one} | What this owner manages, in one line
  - line: x1=80 y1=36 x2=100 y2=36 color=ink width=1
  - text: x=80 y=38 w=20 h=28 role=body valign=middle | {accent2:Owner two} | What this owner manages, in one line
  - line: x1=80 y1=68 x2=100 y2=68 color=ink width=1
  - text: x=80 y=70 w=20 h=28 role=body valign=middle | {accent2:Owner three} | What this owner manages, in one line
source:   placeholder
```

![redraw](driver-tree-to-levers.png)

**Provenance:** owner-kept vault slide hunt-framework-r17-05; layout studied from it, spec and values are ours (placeholders).

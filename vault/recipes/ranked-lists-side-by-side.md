# Ranked lists side by side

**Job:** `ranking` · **Recipe id:** `ranked-lists-side-by-side`

**Use when** two to four groups each rank the same set of items (survey answers, priorities, reasons), and the message is where their orders agree and where one item moves.
**Signal words:** top reasons, ranked by, first-gen vs continuing, by segment, perceived advantages, top five.

## Anatomy
1. Action title naming what is shared and the one item that moves
2. One short header per group over its column
3. Rank numbers 1–N down the left of the grid
4. A tile per rank and group holding the item's name; tiles in light
5. The item that moves in the accent where it ranks highest, and in tint where it sits elsewhere, so the eye follows it across columns
6. Optional narrative column at left: one line on what is shared, one on what differs

## Why it works
- Reading across a row shows agreement; one coloured item shows the shift without any numbers
- Tiles keep long answer labels legible where a bar chart would need a legend

## Rules
- 2–4 groups, 3–6 ranks; tile labels 1–4 words, the same wording in every column
- Colour one item only (accent at its notable rank, tint elsewhere); every other tile stays light. A second moving item belongs on a second slide or in the narrative
- Ranks come from the source's order; if the source prints shares, put them in a footnote or use a table instead
- Add a group: copy one tile per rank with a new x and narrow every column (four groups: x=32,49,66,83 with w=15). Add a rank: copy the rank number and one tile per column at the next y (rows step 18; with 6 ranks use h=12 and step 15)

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: All three groups rank Item A and Item B first; only Group B puts Item E in its top three
relationship: detail
recipe:   ranked-lists-side-by-side
pattern:  canvas
scale:    dense
focal:    Item E, the one item whose rank differs
visual:
  - text: x=32 y=0 w=20 h=6 size=13 bold align=center valign=middle | Group A
  - text: x=56 y=0 w=20 h=6 size=13 bold align=center valign=middle | Group B
  - text: x=80 y=0 w=20 h=6 size=13 bold align=center valign=middle | Group C
  - text: x=0 y=10 w=24 h=8 size=13 plain | The top two are shared.
  - text: x=0 y=28 w=24 h=40 size=13 plain | Item E splits them: third for Group B, fifth elsewhere.
  - text: x=27 y=10 w=3 h=14 size=14 bold align=center valign=middle | 1
  - text: x=27 y=28 w=3 h=14 size=14 bold align=center valign=middle | 2
  - text: x=27 y=46 w=3 h=14 size=14 bold align=center valign=middle | 3
  - text: x=27 y=64 w=3 h=14 size=14 bold align=center valign=middle | 4
  - text: x=27 y=82 w=3 h=14 size=14 bold align=center valign=middle | 5
  - box: x=32 y=10 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item A
  - box: x=56 y=10 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item A
  - box: x=80 y=10 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item A
  - box: x=32 y=28 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item B
  - box: x=56 y=28 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item B
  - box: x=80 y=28 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item B
  - box: x=32 y=46 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item C
  - box: x=56 y=46 w=20 h=14 fill=accent stroke=none size=12 bold color=on-accent align=center valign=middle | Item E
  - box: x=80 y=46 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item C
  - box: x=32 y=64 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item D
  - box: x=56 y=64 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item C
  - box: x=80 y=64 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item D
  - box: x=32 y=82 w=20 h=14 fill=tint stroke=none size=12 bold align=center valign=middle | Item E
  - box: x=56 y=82 w=20 h=14 fill=light stroke=none size=12 bold align=center valign=middle | Item D
  - box: x=80 y=82 w=20 h=14 fill=tint stroke=none size=12 bold align=center valign=middle | Item E
footnote: Rank = order of mentions in each group
footnote-style: plain
source:   placeholder
```

![redraw](ranked-lists-side-by-side.png)

**Provenance:** owner-kept vault slide hunt-table-detail-r12-22; layout studied from it, spec and values are ours (placeholders).

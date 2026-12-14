# Layer definitions beside a hierarchy tree

**Job:** `framework` · **Recipe id:** `layer-definitions-beside-tree`

**Use when** a structure has 3–5 layers (roles, agents, levels of an organisation) and the reader needs both what each layer does and how the layers link and fan out. If only the layers and their duties matter, with no links, use `pyramid-layers-capabilities`.
**Signal words:** hierarchy, layers, roles, coordinates, delegates, reports to, calls, operating model.

## Anatomy
1. Action title naming the layer that matters
2. Two small accent headings: what each layer does (left), how the layers connect (right)
3. Left: one row per layer, a numbered shaded label and a light box of 1–2 bullets
4. Right: a light panel holding a small tree, each tree level centred on its row
5. The focal layer's label and its tree node are the only accent blocks

## Why it works
- Each row lines up with its tree level, so the definition and the position read together
- The tree shows fan-out (one coordinator, many units) that a list cannot

## Rules
- 3–5 layers; at most 3 nodes on the widest tree level
- Bullets under 8 words, two per layer at most; node labels 1–2 words, same layer names on both sides
- Shade each layer's label and nodes alike (tint, accent for the focal one, tint, light or paper)
- Arrows use from=/to= node ids with elbow, so moving a node moves its links; add both for a two-way link
- To add or remove a layer, re-space the rows: 4 rows are y=12/34/56/78 with h=20; 3 rows h=27 at y=12, 41, 70; 5 rows h=16 at y=12, 30, 48, 66, 84 with one bullet each and the label on one line ("1. Layer one"). Then set each tree node's y to its row's centre minus 5 and end the right panel at the last row's bottom. To add a node on a level, shrink node w and spread x across 62–100

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Four layers split the work, and layer two decides who does what
relationship: framework
recipe:   layer-definitions-beside-tree
pattern:  canvas
focal:    Layer two
visual:
  - text: x=0 y=0 w=58 h=8 size=18 color=accent plain | What each layer does
  - text: x=62 y=0 w=38 h=8 size=18 color=accent plain | How the layers connect
  - box: x=0 y=12 w=14 h=20 fill=tint color=ink size=14 valign=middle | 1. | Layer one
  - box: x=15 y=12 w=44 h=20 fill=light size=13 valign=middle plain | • Role of this layer, in one line | • What it passes down
  - box: x=0 y=34 w=14 h=20 fill=accent color=on-accent size=14 valign=middle focal | 2. | Layer two
  - box: x=15 y=34 w=44 h=20 fill=light size=13 valign=middle plain | • Role of this layer, in one line | • What it passes down
  - box: x=0 y=56 w=14 h=20 fill=tint color=ink size=14 valign=middle | 3. | Layer three
  - box: x=15 y=56 w=44 h=20 fill=light size=13 valign=middle plain | • Role of this layer, in one line | • What it passes down
  - box: x=0 y=78 w=14 h=20 fill=light color=ink size=14 valign=middle | 4. | Layer four
  - box: x=15 y=78 w=44 h=20 fill=light size=13 valign=middle plain | • Role of this layer, in one line
  - box: x=62 y=12 w=38 h=86 fill=light
  - box: id=n1 x=75 y=17 w=12 h=10 fill=tint color=ink size=12 align=center valign=middle pad=0 plain | Layer one
  - box: id=n2 x=74 y=39 w=14 h=10 fill=accent color=on-accent size=12 align=center valign=middle pad=0 plain | Layer two
  - box: id=n3 x=65 y=61 w=14 h=10 fill=tint color=ink size=12 align=center valign=middle pad=0 plain | Node A
  - box: id=n4 x=83 y=61 w=14 h=10 fill=tint color=ink size=12 align=center valign=middle pad=0 plain | Node B
  - box: id=n5 x=64 y=83 w=10 h=10 fill=paper color=ink size=12 align=center valign=middle pad=0 plain | Node C
  - box: id=n6 x=76 y=83 w=10 h=10 fill=paper color=ink size=12 align=center valign=middle pad=0 plain | Node D
  - box: id=n7 x=88 y=83 w=10 h=10 fill=paper color=ink size=12 align=center valign=middle pad=0 plain | Node E
  - arrow: from=n1 to=n2 both color=ink width=1
  - arrow: from=n2 to=n3 elbow color=ink width=1
  - arrow: from=n2 to=n4 elbow color=ink width=1
  - arrow: from=n3 to=n5 elbow color=ink width=1
  - arrow: from=n3 to=n6 elbow color=ink width=1
  - arrow: from=n4 to=n7 elbow color=ink width=1
source:   placeholder
```

![redraw](layer-definitions-beside-tree.png)

**Provenance:** owner-kept vault slide hunt-framework-r15-05; layout studied from it, spec and values are ours (placeholders).

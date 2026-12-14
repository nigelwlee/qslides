# Ranked bars, then the leader broken down

**Job:** `ranking` · **Recipe id:** `ranked-bars-drill-into-leader`

**Use when** a short ranking has a clear leader, and the source also says what that leader is made of or which actions matter most within it.
**Signal words:** most common, leads, and within that, of which, most important, top actions, drill down.

## Anatomy
1. Action title naming the leader and what leads inside it
2. Left panel (wider): ranked bars with values, the leader in the accent
3. A chevron on the rule between the panels: "this one, opened up"
4. Right panel: bars for the parts or actions within the leader, its own leader in the accent; the header names the leader ("Inside Option A: ...")

## Why it works
- The reader gets the ranking and the answer to "why that one" on one slide
- The chevron and the repeated name tie the right panel to one bar on the left

## Rules
- Left: 3-6 bars, sorted largest first; right: 2-5 bars, sorted
- Each panel keeps its own unit and base in its header (the two often differ: % of staff vs % of respondents)
- The right panel's header must name the left-hand leader; one accent bar per panel
- Use `ranked-bars-leader` instead when there is no breakdown of the leader in the source

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Option A is the most used response, and Action 1 leads within it
relationship: ranking
recipe:   ranked-bars-drill-into-leader
pattern:  panels
focal:    Option A
visual:
  - panel: 1 | Share of staff affected, by response | % of staff, Year 5 | width=55%
  - chart: type=bar; unit=%; highlight=Option A; Option A=30; Option B=20; Option C=15
  - panel: 2 | Inside Option A: top actions | % of respondents | arrow
  - chart: type=bar; unit=%; highlight=Action 1; Action 1=50; Action 2=45; Action 3=25
source:   placeholder
```

![redraw](ranked-bars-drill-into-leader.png)

**Provenance:** owner-kept vault slide hunt-ranking-r11-04; layout studied from it, spec and values are ours (placeholders).

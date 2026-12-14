# Tier rows read across: items, use, meaning, quote

**Job:** `framework` · **Recipe id:** `tier-rows-takeaway-quote`

**Use when** a set of items sorts into 2–4 ranked tiers and each tier needs its members, how it is used, what it means and a quote as evidence.
**Signal words:** tiers, core vs secondary, prioritised, used by all, used selectively, levels of importance, interview quotes.

## Anatomy
1. Action title naming the tier that matters
2. Full-width scope band: how every tier is cut (never repeats the title)
3. Small muted column heads: tier and items, how used, what it means, in their words
4. One row per tier: shaded tier label, its items, a plain usage note, a shaded meaning box, a quote with the speaker's role in muted
5. Shades step down from the top tier (accent, tint, soft, light); the focal tier's label is the only accent block. This shade ramp and the styled quote are what `pattern: grid` cannot draw; without them use a plain table instead

## Why it works
- Each row reads across from what, to how it is used, to why it matters, to proof
- The shade ramp shows rank without numbers
- Quotes sit beside the claim they support

## Rules
- 2–4 tiers; with 3 tiers up to 3 items per tier as bullets; meaning boxes under 10 words; quotes under 20 words with one bold phrase, speaker by role only
- Accent on the focal tier label only; other boxes use tint, soft and light so the accent budget holds
- No quotes in the source: delete the quote texts and their head and widen the meaning boxes to x=56 w=44
- To add a fourth tier: set every row object to h=19 at y=17, 38, 59, 80; then items go on one line ("Items A, B, C"), and quotes stay under 8 words. To drop the usage column: delete its head and texts, move the meaning column to x=39 w=24 and the quote column to x=65 w=35

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Many items are tracked, but only tier one drives the decision
relationship: framework
recipe:   tier-rows-takeaway-quote
pattern:  canvas
focal:    Tier one
visual:
  - box: x=0 y=0 w=100 h=10 fill=light color=ink bold align=center valign=middle size=14 pad=0 | Scope line: how every tier is cut
  - text: x=0 y=11 w=36 h=5 size=12 color=muted plain | Tier and its items
  - text: x=39 y=11 w=15 h=5 size=12 color=muted plain | How it is used
  - text: x=56 y=11 w=20 h=5 size=12 color=muted plain | What it means
  - text: x=78 y=11 w=22 h=5 size=12 color=muted plain | In their words
  - box: x=0 y=17 w=14 h=26 fill=accent color=on-accent bold valign=middle size=14 focal | Tier one
  - box: x=15 y=17 w=22 h=26 fill=tint color=ink valign=middle size=13 plain | • Item A | • Item B | • Item C
  - text: x=39 y=17 w=15 h=26 size=13 valign=middle plain | How this tier is used
  - box: x=56 y=17 w=20 h=26 fill=tint color=ink bold valign=middle size=13 | What this tier means, in one line
  - text: x=78 y=17 w=22 h=26 size=13 valign=middle plain | “Quote text that backs this tier, with **the key phrase** in bold.” {muted:– Speaker role}
  - box: x=0 y=45 w=14 h=26 fill=tint color=ink bold valign=middle size=14 | Tier two
  - box: x=15 y=45 w=22 h=26 fill=soft color=ink valign=middle size=13 plain | • Item D | • Item E | • Item F
  - text: x=39 y=45 w=15 h=26 size=13 valign=middle plain | How this tier is used
  - box: x=56 y=45 w=20 h=26 fill=soft color=ink bold valign=middle size=13 | What this tier means, in one line
  - text: x=78 y=45 w=22 h=26 size=13 valign=middle plain | “Second quote text, with **the key phrase** in bold.” {muted:– Speaker role}
  - box: x=0 y=73 w=14 h=26 fill=light color=ink bold valign=middle size=14 | Tier three
  - box: x=15 y=73 w=22 h=26 fill=light color=ink valign=middle size=13 plain | • Item G | • Item H
  - text: x=39 y=73 w=15 h=26 size=13 valign=middle plain | How this tier is used
  - box: x=56 y=73 w=20 h=26 fill=light color=ink bold valign=middle size=13 | What this tier means, in one line
  - text: x=78 y=73 w=22 h=26 size=13 valign=middle plain | “Third quote text, with **the key phrase** in bold.” {muted:– Speaker role}
footnote: Items are non-exhaustive
source:   placeholder
```

![redraw](tier-rows-takeaway-quote.png)

**Provenance:** owner-kept vault slide hunt-framework-r13-05; layout studied from it, spec and values are ours (placeholders).

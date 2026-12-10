# Line over a cycle beside ranked bars

**Job:** `trend-over-time` · **Recipe id:** `line-plus-bars`

**Use when** a pattern over a cycle (a day, a year) and a ranked total for the same items tell one story.
**Signal words:** throughout the day, over the year, time spent, usage.

## Anatomy
1. Action title linking the pattern and the ranking
2. Panel 1: lines labelled at their ends, one focal
3. Panel 2: bars with values
4. Each panel with its own title and units

## Why it works
- The line shows when; the bars show how much
- Same focal item in both panels links them

## Rules
- Up to four lines
- Same item highlighted in both panels

## Spec (placeholder values, not data)
```
### Slide 1
title:    FORMAT EXAMPLE: Users are on the apps all day, and messaging takes the most time
relationship: over time
recipe:   line-plus-bars
pattern:  panels
visual:
  - panel: 1 | Users logged on, through the day | % of users | width=60%
  - chart: type=line; unit=%; highlight=Messaging; x=0h,4h,8h,12h,16h,20h,24h; Messaging=30,10,40,50,60,55,40; Video=60,20,50,70,70,75,70; Music=50,20,60,70,72,76,64
  - panel: 2 | Daily time per user | minutes
  - chart: type=bar; unit=min; highlight=Messaging; Messaging=90; Video=75; Games=45
source:   placeholder
```

![redraw](line-plus-bars.png)

**Provenance:** layout studied from an owner-liked slide, private vault `liked-line-plus-bars`. Only the composition is reused; the spec, values and drawing are ours, in the neutral base theme.

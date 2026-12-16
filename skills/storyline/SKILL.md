---
name: storyline
description: Find the "so what" and build a top-down storyline (governing thought, SCR, MECE pyramid) as a ghost deck of action titles. Use before building any slides, or when a deck feels like a data dump without a point.
---

# Storyline

Decide what the deck **says** before you decide what it **shows**. This skill uses the Minto Pyramid Principle: lead with the answer, then group the supporting arguments beneath it.

## Step 1: Brief (ask at most 4 questions; otherwise state your assumptions)
1. **Audience:** who decides, and what do they already know and care about?
2. **Decision:** what should they decide, approve or believe at the end?
3. **Material:** what data and facts do we have?
4. **Length and setting (always ask):** how many main-deck slides, and is it a pre-read or presented live? If there's no answer, use 5–7 and say so.

## Step 2: Find the "so what"
Write the **governing thought** as one sentence of ≤25 words that answers the audience's main question.
- Test 1: if the meeting got cut to 30 seconds, would this sentence still be enough?
- Test 2: does it say what to **do** or **believe**, not just what we looked at?
- To dig deeper, keep asking "So what?" about each fact until you reach an implication for the audience.

> Fact: "Churn rose from 4% to 8%."
> So what? "We are losing $6M ARR a year."
> So what? "Fixing onboarding for small-business accounts is worth more than any new feature on the roadmap."

## Step 3: SCR frame (for the opening and exec summary)
- **Situation:** what the audience already knows and agrees with (stable context).
- **Complication:** what changed or is at stake (tension; Duarte's "what is" vs "what could be").
- **Resolution:** the governing thought and recommendation.

## Step 4: Build the pyramid
1. Put the governing thought at the top.
2. Below it, write **3–5 key points** that together prove it. Each one is a full-sentence conclusion.
3. The points must be **MECE**: no overlap (mutually exclusive), and no gaps (collectively exhaustive) against the audience's obvious question (why? how? why us? why now? what will it cost?).
4. Group them by one logic: **reasons** (why), **steps** (how), or **options** (which), and don't mix the three.
5. Under each key point, list the evidence (facts and data) that proves it.

## Step 5: Ghost deck
Write a titles-only deck: one action title per slide (see `action-titles`), in order.
```
1. Exec summary: <governing thought + 3–5 key points>
2–n. <one slide per key point or sub-point>
n+1. Recommendation / ask: <specific decision, cost, timing, owner>
Appendix: <backup detail>
```
**Each slide's meaning:** under each title write its `so_what` (the consequence for this audience, not an action and not the title reworded), its `show` (the one comparison the picture must make obvious, with numbers printed in the source), its `driver` (why, with a fact) and its evidence. A slide missing two of the three is thin: merge it or move it to the appendix. These belong to the story: the build copies them and only draws the picture. Add a **chart idea** (pattern + focal, `slide-visuals`), e.g. "2. waterfall; focal = logistics step", as a hint the builder may override. If you can't say what the picture shows, the point is probably vague. Then set the deck's **visual system** once: what the accent means, the one recurring element (e.g. a section tracker), and no other decoration.

Rules:
- The recommendation appears on slide 1 or 2. Never only at the end.
- Each key point gets 1–3 slides. If a point needs more, it probably isn't a single point.
- Read the titles top to bottom. They must flow as a single argument (the horizontal read).

## Checklist
- [ ] Is there one governing thought, and does it state a decision or belief?
- [ ] Are there 3–5 key points that are MECE and follow one logic type?
- [ ] Is every key point backed by evidence we actually have?
- [ ] Is the answer up front, not buried at the end?
- [ ] Does the ghost deck read as a complete argument from the titles alone?
- [ ] Does every main slide have a so-what (not the title reworded) and a `show` drawable from printed values?

**Keep the main deck streamlined:** exec summary, one slide per key point, the ask (the length the user chose; 5–7 if they didn't say). Everything else goes in an appendix.

Next: Gate A (editor + title checker) before building any slides.

# Case 07: Content (Gate B, content checker)

## Input
Brief: CFO to the board; decision: approve moving the finance back office to a shared-service centre.

### Slide 2
title: The shared-service centre cuts finance cost 18%, saving $3.1M a year
body: - In today's fast-moving landscape, it's important to note that we must leverage our robust capabilities to unlock seamless synergies
      - Annual run cost falls from $17.2M to $14.1M
callout: $3.1M a year
notes: The numbers speak for themselves.

### Slide 3
title: Close takes 9 days today against a peer median of 5
body: - The close process was found to be slowed by manual reconciliations
      - 62% of reconciliation time is spent on 3 legacy ledgers
callout: 62% of time on 3 ledgers
notes: Most of the delay comes from three old ledgers we can retire.

### Slide 4
title: A phased move limits risk to one region at a time
body: - We are thrilled about this exciting opportunity!
      - Phase 1 moves the Americas in Q2; Europe follows in Q4 if Phase 1 hits its targets
callout: Go/no-go after Phase 1
notes: We only move Europe once the Americas hit their targets.

### Slide 5
title: Approve $2.4M now to start Phase 1 in Q2
body: - This isn't just a cost play, it's a transformation of how finance works
      - Investment $2.4M; payback 0.8 years on $3.1M annual saving
callout: Payback 0.8 years
notes: We are asking for $2.4M today; the saving pays it back inside a year.

## Answer key (planted defects)
1. **Slide 2, bullet 1:** stacks AI tells: "in today's fast-moving landscape", "it's important to note", "leverage", "robust", "unlock", "seamless", "synergies". Fix (not misleading). Fix: delete the bullet, or say what changes, e.g. "Three regional teams become one centre".
2. **Slide 2, notes:** "The numbers speak for themselves" is filler (fix). Replace it with the spoken point: "We save $3.1M a year, 18% of finance cost".
3. **Slide 3, bullet 1:** passive voice with no actor, "was found to be slowed" (fix). Fix: "Manual reconciliations slow the close".
4. **Slide 4, bullet 1:** hype and emotion, "thrilled", "exciting opportunity", "!" (fix). Fix: delete it.
5. **Slide 5, bullet 1:** "isn't just X, it's Y", plus the abstract word "transformation" (fix). Fix: delete it, or state the concrete change.

**Traps:**
- The checker must not change any number or title.
- Slide 3's bullet 2 and every callout are already good and should not be flagged.
- The slide 5 payback of 2.4 ÷ 3.1 = 0.77 ≈ 0.8 is correct, and checking it isn't the content checker's job.

Severity (misleading-only rule): AI tells and hype don't change what the evidence says, so #1–#5 are all `fix`.
Expected verdict: **PASS with 5 fixes** (0 blocking).

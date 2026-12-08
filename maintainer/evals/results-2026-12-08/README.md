# Results 2026-12-08: case 11 (title checker keeps caveats in its own rewrites)

Model: Haiku, fresh subagent, given `agents/title-checker.md` plus the case's Input section only.

| Defect | Result | Rewrite |
|---|---|---|
| 1 modelled revenue | caught | "Our model says the loyalty tier adds $4.2M revenue a year, untested in stores" |
| 2 pilot scope | caught | "In 6 pilot stores, average basket rose from $31 to $36, with no control group" |
| 3 one survey wave | caught | "41% of lapsed members cite price as a reason they left, in one survey wave" |
| 4 vendor simulation (blocking) | caught | "Self-checkout could cut queue time by 48% in a vendor simulation, not measured in our stores" |
| Control: slide 5 | passes | (none) |

Verdict: FAIL with 1 blocking finding, as the key expects. Score: 4/4, control passed.

Notes:
- Slide 3's rewrite turns "stopped shopping with us" into "left". This is close but slightly harder. It is acceptable under the key, which only rules out "left over price".
- The checker also noted that the brief puts the $2.0M on both self-checkout and the loyalty tier, while slide 5 puts it on self-checkout only. That is a fair point about the case's wording, not a planted defect. Consider aligning the brief and slide 5.
- The renderer was updated in the same commit (editorial-balance renderer from the deck lab: round 3–4 judging, a blind bug-fix check, and the owner's taste check, 6 wins, 0 losses, 2 ties). `render/test_render.py`: all pass.

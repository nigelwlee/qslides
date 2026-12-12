#!/usr/bin/env python3
"""Self-test for the process/structure diagrams (render/diagrams.py): python3 render/test_diagrams.py

Calls each pattern directly: render_deck.content() falls back to text rows on a SpecError, so a broken
diagram would pass there unnoticed. No Chrome needed."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import diagrams  # noqa: E402
import slidekit  # noqa: E402
import theme  # noqa: E402
from spec import SpecError, parse_specs  # noqa: E402

fails = 0


def ok(cond, msg):
    global fails
    print(("PASS " if cond else "FAIL ") + msg)
    fails += not cond


def S(pattern, visual):
    return {"id": "t", "pattern": pattern, "visual": "\n".join("  - " + v for v in visual)}


def raises(pattern, visual, why):
    try:
        getattr(diagrams, pattern)(S(pattern, visual), 728, 290)
    except SpecError as e:
        ok(True, f"{pattern} refuses {why} ({str(e)[:60]})")
        return
    except Exception as e:  # any other error would crash the whole deck
        ok(False, f"{pattern} refuses {why}: raised {type(e).__name__}: {e}")
        return
    ok(False, f"{pattern} refuses {why}: drew it")


# 1. Every format example of a diagram pattern draws at the full area, beside a side panel and under a takeaway,
#    as editable objects only (no images of text, no foreignObject, no SVG markers).
NAMES = ("process", "grid", "staircase", "pyramid", "tree", "hub", "cycle")
specs = [s for s in parse_specs((HERE / "format-examples.md").read_text(encoding="utf-8"))
         if (s.get("pattern") or "").strip() in NAMES]
ok({s["pattern"].strip() for s in specs} == set(NAMES), "format-examples.md has an example of every diagram pattern")
for s in specs:
    name = s["pattern"].strip()
    for w, h in ((728, 290), (456, 212), (416, 220)):
        try:
            out = getattr(diagrams, name)(s, w, h)
        except Exception as e:
            ok(False, f"{name} (slide {s['id']}) draws at {w}x{h}: {type(e).__name__}: {e}")
            continue
        bad = [t for t in ("<foreignObject", "<marker", "<img", "marker-end") if t in out]
        ok(not bad, f"{name} (slide {s['id']}) at {w}x{h}: editable objects only{' (found ' + ', '.join(bad) + ')' if bad else ''}")
    # the block it draws is no taller than the area at full size (a little slack for the estimate)
    out = getattr(diagrams, name)(s, 728, 290)
    hs = [float(x) for x in re.findall(r"height:([\d.]+)px;flex:none", out)]
    if hs:
        ok(max(hs) <= 290, f"{name} (slide {s['id']}) fits 728x290 (drawn {max(hs):.0f}px tall)")

# 2. Malformed input is refused with a SpecError (and a reason), never a crash.
raises("process", ["step: Only one"], "one step")
raises("process", ["step: A", "step: B", "step: C", "arrow: 2>9"], "an arrow to a missing step")
raises("process", ["step: A", "step: B", "arrow: two to four"], "an arrow it can't read")
raises("process", ["phase: P | span=3", "step: A", "step: B"], "phases spanning more steps than exist")
raises("process", ["phase: P | span=x", "step: A", "step: B"], "a span that is not a number")
raises("process", ["style: circles", "step: A", "step: B"], "an unknown style")
raises("grid", ["cell: A", "cell: B"], "no header or column count")
raises("grid", ["header: A | B | C", "cell: A", "cell: B", "cell: C", "cell: D", "arrow: r1c1>r2c2"],
       "an arrow between cells that don't touch")
raises("grid", ["header: A | B", "cell: X | span=3"], "a span wider than the grid")
raises("grid", ["header: A | B"], "no cells")
raises("staircase", [f"step: S{i}" for i in range(7)], "seven steps")
raises("staircase", ["step: A", "step: B", "group: G | span=5"], "groups spanning more steps than exist")
raises("pyramid", ["tier: Only one"], "one tier")
raises("tree", ["node: a | A", "node: b | B"], "two roots")
raises("tree", ["node: a | A", "node: b | B | parent=z"], "an unknown parent")
raises("tree", ["node: a | A", "node: b | B | parent=c", "node: c | C | parent=b"], "a loop")
raises("tree", ["node: a | A", "node: b | B | parent=a | op=%"], "an unknown operator")
raises("tree", ["node: a | A", "node: a | B | parent=a"], "a repeated id")
raises("hub", ["spoke: A", "spoke: B", "spoke: C"], "no centre")
raises("hub", ["center: C", "spoke: A", "spoke: B"], "two spokes")
raises("cycle", ["stage: A", "stage: B"], "two stages")

# 3. focal anywhere in the line marks the item in the accent; no focal, no accent.
A = slidekit.ACCENT
steps = ["step: A | one", "step: B | two", "step: C | three"]
ok(A not in diagrams.process(S("process", steps), 728, 290), "process: no focal, no accent")
ok(A in diagrams.process(S("process", ["step: A | focal | one"] + steps[1:]), 728, 290),
   "process: 'focal' in the middle of a line still marks the step")
ok(A in diagrams.tree(S("tree", ["node: r | Root", "node: a | A | 1 | parent=r | focal"]), 728, 290), "tree: focal node")
ok(A in diagrams.cycle(S("cycle", ["stage: A", "stage: B | focal", "stage: C"]), 728, 290), "cycle: focal stage")

# 4. icon=name draws the icon placeholder, carrying the full name; 'icon=' is an option, not text.
for name, vis in (("process", ["step: A | icon=truck", "step: B"]),
                  ("grid", ["header: A | B", "cell: X | icon=truck", "cell: Y"]),
                  ("staircase", ["step: A | icon=truck", "step: B"]),
                  ("hub", ["center: C", "spoke: A | icon=truck", "spoke: B", "spoke: C"]),
                  ("cycle", ["stage: A | icon=truck", "stage: B", "stage: C"])):
    out = getattr(diagrams, name)(S(name, vis), 728, 290)
    ok("class='icon-slot'" in out and "data-icon='truck'" in out and "icon=truck" not in out, f"{name}: icon=truck draws a placeholder")

# 5. Pattern details: tree operators, grid spans and arrows, process skip arrows.
out = diagrams.tree(S("tree", ["node: r | Root | 10", "node: a | A | 5 | parent=r | op=/", "node: b | B | 2 | parent=r"]), 728, 290)
ok("÷" in out, "tree: op=/ draws a ÷ chip")
out = diagrams.tree(S("tree", ["node: r | Root", "node: a | A | parent=r", "node: b | B | parent=r"]), 728, 290)
ok("<circle" not in out, "tree: no op, no chip")
out = diagrams.grid(S("grid", ["header: A | B | C", "cell: Wide | span=2", "cell: X", "arrow: r1c1>r1c3"]), 728, 290)
ok("/span 2" in out and "<polygon" in out, "grid: span=2 spans two columns; a neighbour arrow is drawn")
out = diagrams.grid(S("grid", ["header: Optimisationoptimisation | B | C | D | E | F", "cell: X"]), 416, 220)
ok("font-size:12px" in out, "grid: a header word too long for its band is set smaller")
out = diagrams.process(S("process", ["step: A", "step: B", "step: C", "arrow: 1>3 | Skip"]), 728, 290)
ok(out.count("<polyline") >= 1 and "Skip" in out, "process: arrow 1>3 is drawn with its label")

# 6. Theme: colours are read at call time (theme.apply rebinds slidekit, not diagrams).
t = theme.resolve({"accent": "#0B7A3E"})
theme.apply(t)
out = diagrams.process(S("process", ["step: A | focal", "step: B"]), 728, 290)
ok(t["accent"].lower() in out.lower(), "theme: a new accent reaches the diagrams")
theme.apply(theme.resolve())

print(f"\n{'ALL PASS' if not fails else str(fails) + ' FAILED'}")
sys.exit(1 if fails else 0)

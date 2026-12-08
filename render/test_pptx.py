#!/usr/bin/env python3
"""PowerPoint output self-test: python3 render/test_pptx.py (needs python-pptx and headless Chrome; skips without them).

Checks what a .pptx reader relies on: native charts hold the spec's numbers, every shape sits on the slide,
the title and source come through as text, and a waterfall that dips below zero is drawn as shapes instead.
"""
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

try:
    import pptx  # noqa: F401
except ImportError:
    print("SKIP test_pptx: python-pptx is not installed (pip install python-pptx)")
    sys.exit(0)

import slidekit  # noqa: E402

try:
    CHROME = slidekit.find_chrome()
except Exception:  # noqa: BLE001
    CHROME = None
if not CHROME:
    print("SKIP test_pptx: headless Chrome not found")
    sys.exit(0)

import subprocess  # noqa: E402

from pptx import Presentation  # noqa: E402

fails = 0


def ok(cond, msg):
    global fails
    print(("PASS " if cond else "FAIL ") + msg)
    fails += not cond


DECK = """### Slide 1
title: Army and Air Force took about twice the 15.8-month standard
pattern: chart
chart_data: type=bar; highlight=Army; line=FMR standard:15.8; Army=33; Air Force=31; Navy=17
source: GAO-08-941R, p.17
notes: Navy covers only the formal and OSD phases.

### Slide 2
title: Chinese brands' value share held near 15% through Q3
pattern: chart
chart_data: type=column; unit=%; highlight=Q3; x=Q1,Q2,Q3; Share=15.00,15.91,15.34
source: Zenodo 24016445, p.30

### Slide 3
title: Equipment is a quarter of the build
pattern: chart
chart_data: type=waterfall; unit=€M; start=Equipment:10.62; Installation=7.97; Buildings=8.07; end=Total
source: Zenodo 18233847, p.15

### Slide 4
title: A loss year takes the running total below zero
pattern: chart
chart_data: type=waterfall; unit=€M; start=Opening:5; Loss=-12; Recovery=4; end=Closing
source: Illustrative test data
"""

with tempfile.TemporaryDirectory() as tmp:
    spec = Path(tmp) / "deck.md"
    spec.write_text(DECK, encoding="utf-8")
    r = subprocess.run([sys.executable, str(HERE / "render_deck.py"), str(spec), str(Path(tmp) / "out"), "--pptx"],
                       capture_output=True, text=True)
    path = Path(tmp) / "out" / "deck.pptx"
    ok(r.returncode == 0 and path.exists(), "render_deck --pptx writes deck.pptx" + ("" if path.exists() else f": {r.stderr[-400:]}"))
    if not path.exists():
        sys.exit(1)
    prs = Presentation(str(path))
    sw, sh = prs.slide_width, prs.slide_height
    slides = list(prs.slides)
    ok(len(slides) == 4, "one PowerPoint slide per spec")

    def charts(s):
        return [x.chart for x in s.shapes if x.has_chart]

    def texts(s):
        return " ".join(x.text_frame.text for x in s.shapes if x.has_text_frame)

    c1 = charts(slides[0])
    ok(len(c1) == 1 and list(c1[0].plots[0].series[0].values) == [17.0, 31.0, 33.0],
       "bar: a native chart holding the spec's values (bottom-up, as PowerPoint draws bars)")
    ok(len(c1) == 1 and list(c1[0].plots[0].categories) == ["Navy", "Air Force", "Army"], "bar: native categories match")
    c2 = charts(slides[1])
    ok(len(c2) == 1 and [round(v, 2) for v in c2[0].plots[0].series[0].values] == [15.0, 15.91, 15.34],
       "column: a native chart holding the spec's values")
    c3 = charts(slides[2])
    vis = [s for s in c3[0].plots[0].series] if c3 else []
    ok(len(c3) == 1 and len(vis) == 2 and [round(v, 2) for v in vis[1].values] == [10.62, 7.97, 8.07, 26.66],
       "waterfall: a native stacked chart (hidden base + visible steps), steps equal the spec")
    ok(not charts(slides[3]), "waterfall below zero: drawn as shapes, not a native chart")

    ok("FMR standard: 15.8" in texts(slides[0]), "annotations (the reference line label) come through as editable text")
    for i, s in enumerate(slides):
        t = texts(s)
        ok(DECK.split("### Slide")[i + 1].split("title: ")[1].split("\n")[0] in t, f"slide {i + 1}: title is text")
        ok("Source:" in t, f"slide {i + 1}: source line is text")
        off = [x.name for x in s.shapes if x.left < -sw * 0.001 or x.top < -sh * 0.001
               or x.left + x.width > sw * 1.002 or x.top + x.height > sh * 1.002]
        ok(not off, f"slide {i + 1}: every shape sits on the slide" + (f" (off: {off[:3]})" if off else ""))
    ok("formal and OSD" in slides[0].notes_slide.notes_text_frame.text, "speaker notes come from the spec's notes")

print("\nALL PASS" if not fails else f"\n{fails} FAILED")
sys.exit(1 if fails else 0)

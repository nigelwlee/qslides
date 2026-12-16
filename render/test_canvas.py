#!/usr/bin/env python3
"""Canvas self-test: python3 render/test_canvas.py (no Chrome needed)."""
import contextlib
import io
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import canvas  # noqa: E402
from patterns import PATTERNS  # noqa: E402
from render_deck import content  # noqa: E402
from spec import SpecError, parse_specs, words  # noqa: E402
import trace_numbers  # noqa: E402

fails = 0


def ok(cond, msg):
    global fails
    print(("PASS " if cond else "FAIL ") + msg)
    fails += not cond


def V(lines):
    return "\n".join("  - " + l for l in lines)


def draw(lines, w=728, h=290):
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        html = canvas.canvas({"pattern": "canvas", "visual": V(lines)}, w, h)
    return html, err.getvalue()


def refuses(lines, what):
    try:
        draw(lines)
        ok(False, f"refuses {what}")
    except SpecError:
        ok(True, f"refuses {what}")


# 1. Registered, and the format example draws through render_deck (no silent fallback to text rows).
ok(PATTERNS.get("canvas") is not None, "canvas is a registered pattern")
ex = [s for s in parse_specs((HERE / "format-examples.md").read_text(encoding="utf-8")) if s.get("pattern") == "canvas"]
ok(len(ex) >= 1, "format-examples.md has a canvas example")
for s in ex:
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        html = content(s)
    ok("class='canvas'" in html and "FALLBACK" not in err.getvalue(), f"format example {s['id']} draws as a canvas")
    ok("CANVAS" not in err.getvalue(), f"format example {s['id']} fits its grid (no fit/off-grid warnings)")

# 2. Every object draws, and only as shapes the PowerPoint export reads (no markers, gradients, images, foreignObject).
ALL = ["grid: 100x100",
       "plot: id=p x=10 y=10 w=40 h=70 xrange=0,10 yrange=0,100 xticks=0,5,10 yticks=0,100 | X label | Y label",
       "curve: in=p points=0,0 3,10 5,50 7,90 10,100 smooth fill=soft dots",
       "dots: in=p points=2,5 8,95 color=ink | First | Second",
       "line: in=p x1=5 y1=0 x2=5 y2=50 dash color=ink",
       "box: id=a x=60 y=0 w=15 h=20 | Head | line",
       "box: id=b x=85 y=0 w=15 h=20 fill=accent | Other",
       "arrow: from=a to=b | go",
       "arrow: x1=60 y1=30 x2=90 y2=45 elbow",
       "chevron: x=78 y=50 w=2 h=8",
       "ellipse: x=60 y=60 w=14 h=14 | Oval",
       "circle: cx=84 cy=66 w=7 fill=ink role=body bold | 42%",
       "icon: x=92 y=55 w=6 | icon",
       "bracket: x1=60 y1=88 x2=99 y2=88 side=below curly | Span",
       "text: x=60 y=24 w=30 role=small color=muted | A *key* note"]
html, err = draw(ALL)
ok(all(t not in html.lower() for t in ("<marker", "marker-end", "foreignobject", "<image", "gradient", "url(")),
   "no SVG markers, gradients, images or foreignObject")
tags = set(re.findall(r"<(\w+)[\s>/]", html)) - {"div", "b", "svg", "g"}
ok(tags <= {"line", "polyline", "polygon", "path", "circle", "ellipse", "rect", "text"},
   f"SVG marks are only the types pptx_out extracts ({sorted(tags)})")
paths = re.findall(r"<path d='([^']+)'", html)
ok(paths and all(p.count("M") == 1 for p in paths), "every curved path is a single subpath (the export samples it)")
for word in ("Head", "Other", "Oval", "42%", "First", "Second", "Span", "X label", "Y label", "go"):
    ok(re.search(r">[^<>]*" + re.escape(word), html) and f">{word}</text>" not in html, f"'{word}' is real HTML text")
ok("<b style='color:" in html, "*phrase* draws an accent run inside the same text block")
ok("icon-slot" in html, "icon draws slidekit's icon slot")
ok("CANVAS" not in err, "the all-objects canvas fits")

# 3. A chart object is drawn by patterns.chart: checks and the native-chart tag survive.
ch, _ = draw(["chart: x=0 y=0 w=50 h=100 | type=column; highlight=B; A=1; B=2"])
ok("data-native" in ch, "chart object keeps the native PowerPoint chart tag")
ch2, e2 = draw(["chart: x=0 y=0 w=50 h=100 | type=column; diff=A>B:+50%; A=10; B=12"])
ok("+50%" not in ch2 and "<svg" in ch2, "chart object: a wrong annotation is still dropped")

# 4. Malformed objects raise SpecError (render_deck shows 'Not rendered'), never draw something else.
refuses(["blob: x=1 y=1"], "an unknown object")
refuses(["box: x=1 y=1 w=10 h=10 colour=accent | A"], "an unknown option")
refuses(["box: Text first | x=1"], "text before geometry")
refuses(["box: x=1 y=1 w=10 | A"], "a box without h=")
refuses(["box: x=1 y=1 w=10 h=10 fill=purple | A"], "a colour that is not a theme role")
refuses(["box: id=a x=1 y=1 w=10 h=10", "arrow: from=a to=zz"], "an arrow to an unknown id")
refuses(["curve: in=q points=0,0 1,1"], "in= naming no plot")
refuses(["curve: points=0,0"], "a one-point curve")
refuses(["dots: points=1,1 2,2 | only one"], "dots with fewer labels than points")
refuses(["plot: x=0 y=0 w=10 h=10 xrange=0,1 yrange=0,1"], "a plot without id")
refuses(["chart: x=0 y=0 w=10 h=10"], "a chart without data")
refuses(["grid: twelve"], "a bad grid line")
from render_deck import slide_html  # noqa: E402
with contextlib.redirect_stderr(io.StringIO()):
    sh = slide_html({"id": "9", "title": "t", "pattern": "canvas", "visual": V(["blob: x=1"])}, 9)
ok("Not rendered" in sh, "a malformed canvas shows 'Not rendered' on the slide, not text rows")

# 5. Fit: text that won't fit its box, and objects off the canvas, are reported.
_, e = draw(["box: x=0 y=0 w=10 h=5 | a sentence far too long to fit in this tiny box at body size"])
ok("CANVAS FIT" in e, "overfull box is reported")
_, e = draw(["box: x=90 y=0 w=20 h=10 | A"])
ok("OFF-GRID" in e, "a box past the right edge is reported")
_, e = draw(["grid: 12x8", "box: x=0 y=0 w=6 h=2 | Half width"])
ok("OFF-GRID" not in e and "width:364.0px" in _, "grid: 12x8 units: w=6 is half the width")

# 6. Curves: a monotone S-curve never overshoots its plateau; an area closes to the plot floor.
c, _ = draw(["plot: id=p x=0 y=0 w=100 h=100 xrange=0,10 yrange=0,100 noaxis",
             "curve: in=p points=0,0 4,5 5,50 6,95 7,100 10,100 smooth"])
ys = [float(y) for y in re.findall(r"[ ,C]-?[\d.]+,(-?[\d.]+)", c.split("<path d='")[1].split("'")[0])]
ok(min(ys) >= -0.05, "monotone curve stays at or under the 100 line (no overshoot)")

# 7. Theme: colours are read at draw time, so a theme swap reaches the canvas.
import theme  # noqa: E402
theme.apply(theme.resolve({"accent": "#AA3300", "soft": "#FBEFEA"}))
t1, _ = draw(["box: x=0 y=0 w=20 h=20 | A | focal"])
theme.apply(theme.resolve())
t2, _ = draw(["box: x=0 y=0 w=20 h=20 | A | focal"])
ok("#AA3300" in t1 and "#FBEFEA" in t1 and "#AA3300" not in t2, "theme tokens are read at call time")
ok("#FFFFFF" in draw(["box: x=0 y=0 w=20 h=20 fill=ink | Dark"])[0], "text on a dark fill switches to a contrasting colour")

# 8. Word budget and number trace read the drawn text only, never geometry.
s = {"pattern": "canvas", "visual": V(["box: x=10 y=20 w=30 h=40 fill=soft round | Two words", "line: x1=1 y1=2 x2=3 y2=4 dash",
                                         "chart: x=50 y=0 w=50 h=100 | type=column; Alpha=1; Beta=2"])}
ok(words(s) == 2, f"word budget counts text parts only ({words(s)} words)")
deck = """### Slide 1
title: t
pattern: canvas
visual:
  - plot: id=p x=17 y=30 w=72 h=58 xrange=3,10 yrange=0,100 xticks=3,4,5 yticks=0,20,40 | Score | Share (%)
  - circle: cx=40 cy=20 w=6.5 fill=ink | 28%
  - text: x=55 y=40 w=30 | 37% of firms
  - chart: x=0 y=0 w=30 h=30 | type=column; A=640; B=700
"""
rows = trace_numbers.check("Shares printed: 28%. Units: A 640, B 700.", deck)
quotes = {r["quote"] for r in rows}
ok("37%" in quotes and "28%" not in quotes, "trace: a drawn figure missing from the source flags; a sourced one doesn't")
ok(not quotes & {"72", "58", "17", "30", "6.5", "55", "20", "40"}, f"trace: coordinates and ticks are not read as figures ({sorted(quotes)})")
ok("640" not in quotes, "trace: a chart object's data is still traced")

# 9. Restrained callouts (band / rule / bar) and a bent arrow, all native objects; an unknown style refuses.
c, _ = draw(["callout: x=0 y=2 w=100 style=band | AI will touch *every step* of the journey",
             "callout: x=0 y=30 w=48 style=rule | One in four *held*", "callout: x=52 y=30 w=48 style=bar | Margins *widen*",
             "arrow: x1=10 y1=90 x2=60 y2=65 bend=-0.25 | 70%"])
ok("every step" in c and "<line" in c and "width='3'" in c, "callouts draw band, rule and bar")
ok(c.count("<polyline") >= 1 and "<path" not in c.split("70%")[0][-400:], "a bent arrow is one editable polyline plus a head")
try:
    draw(["callout: x=0 y=0 w=50 style=glow | x"]); ok(False, "unknown callout style refuses")
except Exception as e:
    ok("callout style" in str(e), "unknown callout style refuses")

# 10. Second hue and pale negative zone are theme roles (lint accepts them); a bottom-bled panel moves the source aside.
c, _ = draw(["box: x=0 y=0 w=20 h=20 fill=tint2 | A", "box: x=30 y=0 w=20 h=20 fill=red-tint | B", "box: x=60 y=0 w=20 h=20 fill=accent2 | C"])
ok(canvas.colour("accent2") in c and canvas.colour("red-tint") in c, "accent2 / tint2 / red-tint resolve to theme colours")
import render_deck as _R  # noqa: E402
from spec import parse_specs as _ps  # noqa: E402
_h = _R.slide_html(_ps("""## Slide 1
title: t
pattern: canvas
visual:
  - box: x=0 y=0 w=30 h=100 fill=soft bleed=left,bottom |
  - text: x=40 y=10 w=50 | words here
source: somewhere
""")[0], 1)
ok("<div class='src' style='left:" in _h, "the source line starts beside a bottom-bled left panel")

# 11. Image slots, plain multi-part text with hanging bullets, and a title band / rule.
c, _ = draw(["image: x=0 y=0 w=50 h=30 | aerial photo", "text: x=0 y=40 w=40 plain | Lead | • a bullet that wraps"])
ok("data-image-slot='aerial photo'" in c and "Image: aerial photo" in c, "image: draws a labelled slot a later step fills")
ok("text-indent:-.62em" in c and "font-weight:700" not in c.split("Lead")[0][-120:], "plain text has no bold first line; bullets hang")
_b = _R.slide_html(_ps("## Slide 1\ntitle: t\ntitle-style: band\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nsource: s\n")[0], 1)
_r = _R.slide_html(_ps("## Slide 1\ntitle: t\ntitle-style: rule\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nsource: s\n")[0], 1)
ok("class='tband'" in _b and "on-band" in _b and "class='trule'" in _r, "title-style band / rule draw header shapes")

# 12. A panel bled to the slide's top edge narrows the title beside it; a source band tints the foot.
_p = _R.slide_html(_ps("""## Slide 1
title: Aspirational targets sit well above what most insurers deliver today
source-style: band
pattern: canvas
visual:
  - box: x=72 y=0 w=28 h=100 fill=ink bleed=page-top,bottom,right |
  - text: x=0 y=10 w=65 | Body
source: s
""")[0], 1)
ok("<div class='t' style='right:" in _p and "class='srcband'" in _p, "page-top panel narrows the title; source-style band draws a strip")

# 13. A light title with a bold run, a small title, no page number, and footnotes set above a source band.
_f = _ps("""## Slide 1
title: Open data can unlock **$3.2 trillion** in value
title-size: small
source-style: band
page-number: off
pattern: canvas
visual:
  - text: x=0 y=10 w=65 | Body
source: s
footnote: 1. US only. | NOTE: rounding.
""")[0]
_fh = _R.slide_html(_f, 1)
ok(_f["title"].count("**") == 0 and "<b style='font-weight:700'>$3.2 trillion</b>" in _fh and "data-light" in _fh,
   "a title's **run** is bold on a light title; the plain title has no markup")
ok("t-small" in _fh and "no-pg" in _fh and "class='fnotes'" not in _fh and "US only" not in _fh,
   "small title; the foot shows the source only: no page number, no footnotes (owner rule)")

# 14. Status colours, an evenly spaced impact scale, and italic runs.
c, _ = draw(["box: x=0 y=0 w=20 h=20 fill=good-tint | On track", "box: x=30 y=0 w=20 h=20 fill=warn | At risk",
             "text: x=0 y=40 w=60 | Lever {italic:How we work} here"])
ok(canvas.colour("good-tint") in c and canvas.colour("warn") in c and "<i>How we work</i>" in c, "status colours and italic runs")
_sc = [canvas.colour(f"scale{k}-5") for k in range(1, 6)]
_l = [sum(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in _sc]
ok(all(b - a > 60 for a, b in zip(_l, _l[1:])), f"impact scale steps are evenly distinct ({_sc})")

# 15. Serif display text, a band with a rule, and the original's page number.
c, _ = draw(["text: x=0 y=0 w=40 serif role=key | 42%"])
ok("font-family:Georgia, \"Times New Roman\", serif'" in c or "font-family:Georgia, \"Times New Roman\", serif;" in c,
   "serif flag sets the whole display-serif stack (no quote breaks the style attribute)")
_g = _R.slide_html(_ps("## Slide 1\ntitle: t\ntitle-style: band+rule\npage-number: 18\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nsource: s\n")[0], 1)
ok("class='tband'" in _g and "class='trule'" in _g and "no-pg" in _g, "band+rule header; page-number: 18 is not drawn (source only)")

# 16. Icon labels fit their slot; accent-bright reads on ink.
import slidekit as _K  # noqa: E402
_ic = _K.icon_slot(0, 0, 30, "touchscreen", "circle")
_fs = float(re.search(r"font-size='([\d.]+)'", _ic).group(1))
_lab = re.search(r">([^<]+)</text>", _ic).group(1)
ok(_fs * 0.56 * len(_lab) <= 30 * 0.75 and "data-icon='touchscreen'" in _ic, f"a long icon label fits a circle slot ({_lab!r} at {_fs}px)")
import theme as _T  # noqa: E402
ok(_T.contrast(canvas.colour("accent-bright"), _K.INK) >= 4.5, "accent-bright passes contrast on ink")

# 17. A fully light title, dashed polygon outlines and superscript runs.
_w = _R.slide_html(_ps("## Slide 1\ntitle: t\ntitle-weight: light\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nsource: s\n")[0], 1)
ok("data-light" in _w, "title-weight: light sets the whole title light")
c, _ = draw(["polygon: points=0,0 10,0 5,8 fill=none stroke=grey dash", "text: x=0 y=40 w=40 | Revenue{sup:1}"])
ok("stroke-dasharray='5 4'" in c and "<sup" in c, "dashed polygon outline; superscript run")

# 18. A left panel run to the top moves the title beside it; a running footer sits beside a bled panel too.
_lp = _R.slide_html(_ps("""## Slide 1
title: Joint ventures work best when one business carries a joint P&L
footer: Study 2025 | August 2025
pattern: canvas
visual:
  - box: x=0 y=0 w=30 h=100 fill=good-tint bleed=page-top,left,bottom |
  - text: x=35 y=10 w=60 | Body
source: s
""")[0], 1)
ok("<div class='t' style='left:" in _lp and "class='ftr'" not in _lp, "left page-top panel: title beside it; no running footer")

# 19. Footnotes: 'Notes.' kept as printed, {sup:1} markers, and footnote-style plain.
ok(_K._lab("Notes. Rounded", 0) == "<b>Notes.</b> Rounded" and "<sup" in _K._lab("{sup:1} US only", 0)
   and _K._lab("Note: x", 0, True) == "Note: x", "footnote labels as the original prints them")

# 20. Gradient boxes (an SVG rect PowerPoint gets as a gradient fill) and letter-spaced caps.
c, _ = draw(["box: x=0 y=0 w=30 h=40 fill=accent gradient=tb round | Concentrate", "text: x=40 y=0 w=40 tracking=0.25 | FURTHER INFO"])
ok("linearGradient" in c and "data-grad=" in c and "letter-spacing:0.25em" in c, "box gradient=tb; text tracking=")

# 21. Polygon gradient (a funnel band shading smoothly).
c, _ = draw(["polygon: points=0,0 50,0 40,30 10,30 fill=good gradient=tb"])
ok("linearGradient" in c and "<polygon" in c and "data-grad=" in c, "polygon gradient=tb")

# 22. Gradient light-end strength; a circled title badge.
c, _ = draw(["polygon: points=0,0 50,0 40,30 10,30 fill=good gradient=lr:0.6"])
ok(f"stop-color='{canvas._tint(canvas.colour('good'), 0.6)}'" in c, "gradient=lr:0.6 sets the light end")
_bd = _R.slide_html(_ps("## Slide 1\ntitle: t\ntitle-badge: 6\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nsource: s\n")[0], 1)
ok("class='tbadge'" in _bd and "left:72px" in _bd, "title-badge: a circled marker before the title")

# 23. An accent title lead-in; a section label set top-right.
_ac = _R.slide_html(_ps("## Slide 1\ntitle: {accent:**HR transformation** |} GenAI frees HR time\ntracker: How to transform\ntracker-align: right\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nsource: s\n")[0], 1)
ok("trk trk-r" in _ac and "HR transformation" in _ac and "{accent:" not in _ac, "accent title lead-in; tracker-align: right")

# 24. Two-colour gradient; a box open at the top; an accent title run on a dark band is lightened.
c, _ = draw(["polygon: points=0,0 50,0 40,30 10,30 fill=good gradient=lr:warn,good", "box: x=60 y=0 w=30 h=40 stroke=accent open=top | Focus"])
ok(f"stop-color='{canvas.colour('warn')}'" in c and "border-top:none" in c, "gradient=lr:warn,good; box open=top")
_ab = _R.slide_html(_ps("## Slide 1\ntitle: {accent:**Upskilling** |} rest\ntitle-style: band\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nsource: s\n")[0], 1)
ok(canvas._tint_on_dark() in _ab, "accent title run on a dark band reads (accent-bright)")

# 25. Section tabs, a right-set label on a dark band (lint sees the band), a pale title band, icons on discs.
_tb = _R.slide_html(_ps("## Slide 1\ntitle: t\ntracker: 01 Growth | [03 Digital] | 04 Resilience\ntracker-style: tab\ntitle-style: soft\npattern: canvas\nvisual:\n  - icon: x=0 y=0 w=8 disc=good | gear\nsource: s\n")[0], 1)
ok("tab on'>03 Digital" in _tb and "on-soft" in _tb and "<circle" in _tb, "tracker tabs; title-style soft; icon disc=")
_rr = _R.slide_html(_ps("## Slide 1\ntitle: t\ntracker: How to transform\ntracker-align: right\ntitle-style: band\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nsource: s\n")[0], 1)
ok("trk trk-r' data-bg=" in _rr, "a right-set label on a dark band tells the lint its background")

# 26. A scale of a second hue: the levels of one colour family stay distinct.
_g = [canvas.colour(f"scale{k}-4-good") for k in range(1, 5)]
ok(len(set(_g)) == 4 and canvas.colour("scale2-4") == canvas.scale_step(2, 4), "scaleK-N-good: distinct steps of another hue")

# 27. Soft pill tabs; a plain image caption.
_pl = _R.slide_html(_ps("## Slide 1\ntitle: t\ntracker: 01 Growth | [03 Digital]\ntracker-style: pill\npattern: canvas\nvisual:\n  - image: x=0 y=0 w=20 h=20 plain | Acme logo\nsource: s\n")[0], 1)
ok("trk-pills" in _pl and "Image: Acme" not in _pl and "Acme logo" in _pl, "tracker-style: pill; image plain caption")

# 28. Accent bullet markers.
c, _ = draw(["text: x=0 y=0 w=50 bullet=accent | • First point | • Second point"])
ok(f"<span style='color:{canvas.colour('accent')}'>•</span>" in c, "bullet=accent colours the marker only")

# 29. A curve area blending two colours (a red-to-green adoption curve).
c, _ = draw(["curve: points=0,30 50,10 100,0 fill=good gradient=lr:red,good"])
ok(f"stop-color='{canvas.colour('red')}'" in c, "curve gradient=lr:red,good")

# 30. The source keeps the original's label ('Sources:').
_sr = _R.slide_html(_ps("## Slide 1\ntitle: t\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nsource: Sources: IMF; World Bank\n")[0], 1)
ok("<b>Sources:</b> IMF" in _sr and "Source: Sources" not in _sr, "source keeps 'Sources:'")

# 31. hatch=fine: thin pale stripes, packed close; plain hatch unchanged.
c, _ = draw(["box: x=0 y=0 w=40 h=20 fill=accent hatch=fine | Header"])
ok("stroke-width='0.8'" in c and ",fine'" in c, "hatch=fine draws thin stripes")
c, _ = draw(["box: x=0 y=0 w=40 h=20 fill=accent hatch | Header"])
ok("stroke-width='2.5'" in c and ",fine'" not in c, "plain hatch unchanged")

# 32. footnote-style: plain keeps a printed 'Note:' label as written.
_np = _R.slide_html(_ps("## Slide 1\ntitle: t\npattern: canvas\nvisual:\n  - text: x=0 y=0 w=50 | w\nfootnote: Note: pp = percentage point\nfootnote-style: plain\n")[0], 1)
ok("percentage point" not in _np, "footnotes are not drawn: the foot shows the source only")

# 33. bleed=page: an image slot (or box) runs to every slide edge, a full-bleed background.
c, w_ = draw(["image: x=0 y=0 w=100 h=100 bleed=page plain | artwork"])
ok("data-image-slot='artwork'" in c and "left:-" in c and "OFF-GRID" not in w_, "bleed=page full-slide slot")

print("\nALL PASS" if not fails else f"\n{fails} FAILED")
sys.exit(1 if fails else 0)


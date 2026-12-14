#!/usr/bin/env python3
"""Render a deck of slide specs to one PNG per slide plus an HTML deck.

    python3 render/render_deck.py deck.md [out_dir] [--html-only] [--theme=theme.json] [--pptx] [--scale=1.5] [--no-fill]

--pptx also writes out_dir/deck.pptx: native, editable PowerPoint charts with our checked annotations as
shapes, and editable text (needs: pip install python-pptx). See render/pptx_out.py.

A theme.json next to the deck (or --theme=) swaps colours, font and corner radius; see render/theme.py.

Stdlib + headless Chrome (set CHROME=/path if it isn't found). The spec is the source of truth:
any tool (PowerPoint, Google Slides, Canva, Copilot) can build the same slide from it by hand.
This renderer is one consumer of the format, used for previews, tests and the gallery.
"""
import re
import sys
from html import escape as esc
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from patterns import CH, CW, GAP, IMG_BASE, PATTERNS, SIDE_W, banner, side, side_height, text_rows, tw  # noqa: E402
from slidekit import CSS, INK, MUTED, RED, good, screenshot  # noqa: E402
from spec import SpecError, drawn_driver, items, parse_specs, words  # noqa: E402
import slidekit  # noqa: E402
import theme  # noqa: E402


def _none(v):
    return not v or v.strip().lower().strip("`") in ("none", "n/a", "-", "")


def v1_upgrade(slide):
    """A v1 spec (layout/body, no pattern) that has chart values is drawn as a chart, with its callout
    and up to two body lines beside it, so v1 decks are not shown as text when they planned a chart."""
    from spec import chart_data
    cd = chart_data(slide.get("chart_data"))
    if slide.get("pattern") or not (cd and cd[1]):
        return slide
    s = dict(slide, pattern="chart")
    pts = ([] if _none(slide.get("callout")) else [slide["callout"]]) + \
          [b.strip().lstrip("-").strip() for b in (slide.get("body") or "").splitlines() if b.strip()]
    if pts:
        s["side"] = "\n".join("- " + p for p in pts[:3])
    return s


def _wrap_count(text, cols):
    """Lines a text takes when word-wrapped at cols characters."""
    lines, cur = 1, 0
    for w_ in str(text).split():
        if cur and cur + 1 + len(w_) > cols:
            lines, cur = lines + 1, len(w_)
        else:
            cur += (1 if cur else 0) + len(w_)
    return lines


def _title_w(slide):
    """Title width in px: a canvas panel bled to the slide top (bleed=page-top) narrows the title beside it."""
    vis = slide.get("visual") or ""
    vis = "\n".join(vis) if isinstance(vis, list) else str(vis)
    w = CW - 4 - (36 if slide.get("title-badge") else 0)  # a title badge moves the title right
    for line in vis.splitlines():
        if "page-top" not in line:
            continue
        mx, mw = re.search(r"\bx=([\d.]+)", line), re.search(r"\bw=([\d.]+)", line)
        if not mx:
            continue
        x = float(mx.group(1))
        if x > 30:  # a right panel
            w = min(w, (CW - 4) * x / 100 - 12)
        elif x <= 1 and mw:  # a left panel
            w = min(w, (CW - 4) * (1 - float(mw.group(1)) / 100) - 16)
    return w


def _tfac(slide):
    """title-size: small sets the title at 18px instead of 22px: characters and lines shrink by that much."""
    return 18 / 22 if (slide.get("title-size") or "").strip().lower() == "small" else 1.0


def _title_h(slide):
    """Height of the title block (section label + title + subtitle) from the slide top, as layout() estimates it."""
    import math
    title_lines = max(1, math.ceil(len(slide.get("title", "")) * 11.6 * (0.86 if _tfac(slide) < 1 else 1) / (CW - 4)))
    if (slide.get("pattern") or "").strip().lower() == "canvas":
        title_lines = _wrap_count(slide.get("title", ""), _title_w(slide) / (9.8 * (0.86 if _tfac(slide) < 1 else 1)))
    trk = 18 if not _none(slide.get("tracker") or "") and (slide.get("tracker-align") or "").strip().lower() != "right" else 0
    return int(26 + trk + title_lines * 27.5 * _tfac(slide) + 14)


def layout(slide):
    """(top, height) of the content area. A two-line title plus a long subtitle would run into content
    set at the usual top=112, so the area starts below the estimated header and loses that height."""
    import math
    title_lines = max(1, math.ceil(len(slide.get("title", "")) * 11.6 * (0.86 if _tfac(slide) < 1 else 1) / (CW - 4)))
    sub = sub_line(slide)
    sub_h = (6 + sum(math.ceil(len(x) * 8.1 / (CW - 4)) for x in sub.split(" | ")) * 21) if sub else 0
    trk = 18 if not _none(slide.get("tracker") or "") and (slide.get("tracker-align") or "").strip().lower() != "right" else 0  # the section label pushes the title down (not one set top-right)
    if (slide.get("pattern") or "").strip().lower() == "canvas":  # word-wrapped at the title's real ~9.8px a character
        title_lines = _wrap_count(slide.get("title", ""), _title_w(slide) / (9.8 * (0.86 if _tfac(slide) < 1 else 1)))
    head = int(26 + trk + title_lines * 27.5 * _tfac(slide) + sub_h + 14)
    # canvas copies a kept slide's composition: its area starts right under the title, not at the house top line
    # the house top line sits just under a one-line title (was 112): a tall gap under the title read as unfinished
    top = head + 8 if (slide.get("pattern") or "").strip().lower() == "canvas" else max(TOP + trk, head + 6)
    # a source too long for one line wraps upward (10px, ~137 characters a line); the content area gives up that room
    src = (slide.get("source") or "").removeprefix("Source:").strip()
    src_lines = max(1, math.ceil(len("Source: " + src) * 5.0 / (800 - 36 - 60)))
    note = (slide.get("footnote") or "").strip()
    if not _none(note):  # each footnote part (split on ' | ') is its own line under the source, wrapping the same way
        src_lines += sum(max(1, math.ceil(len("Note: " + p_) * 5.0 / (800 - 36 - 60))) for p_ in note.split(" | "))
    bottom = 44 if src_lines == 1 else 16 + math.ceil(src_lines * 12.5) + 10
    if (slide.get("source-style") or "").strip().lower() == "band":  # source in a 40px foot band, footnotes above it
        fl = sum(max(1, math.ceil(len(p_) * 5.0 / (800 - 72))) for p_ in note.split(" | ")) if not _none(note) else 0
        bottom = 48 + (math.ceil(fl * 12.5) + 8 if fl else 0)
    return top, 450 - bottom - top


TOP = 92  # content top under a one-line title with no subtitle


def scale_of(slide):
    """'scale: dense' (or a number such as 0.75): the content area is laid out larger and zoomed down, so every
    element (type, marks, gaps) shrinks together to the density of a consulting slide. 1 = house size.
    With no scale set, the fill pass may set slide['_grow'] (>1): content that stops well short of the
    slide foot is laid out narrower and zoomed up, so it fills the frame instead of leaving the bottom empty."""
    v = (slide.get("scale") or "").strip().lower()
    if not v or v in ("normal", "default", "none"):
        return float(slide.get("_grow") or 1.0)
    if v.startswith("dense"):
        return 0.8
    try:
        return min(1.0, max(0.6, float(v)))
    except ValueError:
        print(f"  SCALE IGNORED: '{v}' (use dense or a number 0.6-1)", file=sys.stderr)
        return 1.0


def content(slide, h=CH):
    k = scale_of(slide)
    if k == 1.0:
        return _content(slide, h)
    g = globals()
    cw0 = g["CW"]
    g["CW"] = int(cw0 / k)
    try:
        inner = _content(slide, int(h / k))
    finally:
        g["CW"] = cw0
    return f"<div class='dense' style='zoom:{k};width:{int(cw0 / k)}px'>{inner}</div>"


def _content(slide, h=CH):
    slide = v1_upgrade(slide)
    name = ((slide.get("pattern") or "").strip().lower().split() or [""])[0].strip(",;()")  # "chart (column)" -> chart
    fn0 = PATTERNS.get(name, text_rows)

    take = next((" | ".join(p) for r, p, _ in items(slide.get("visual")) if r == "takeaway"), "") \
        if name not in ("flow", "pillars", "panels") else ""  # those draw their own takeaway strip

    def fn(s, w_, h_):
        if take:  # the takeaway strip under any other picture (a chart, table, matrix): the picture gives up the room
            bh = 44 if tw(take) < w_ - 40 else 66
            return (f"<div style='width:{w_}px;display:flex;flex-direction:column'>{fn1(s, w_, h_ - bh - 12)}"
                    f"<div style='margin-top:12px'>{banner(take)}</div></div>")
        return fn1(s, w_, h_)

    def fn1(s, w_, h_):
        """A pattern whose lines don't fit its shape shows the slide's own lines as text rows, not an error box.
        Charts still refuse: a chart whose numbers don't hold must not be drawn."""
        try:
            return fn0(s, w_, h_)
        except (SpecError, ValueError, IndexError) as e:
            if name in ("chart", "canvas") or fn0 is text_rows:  # a canvas's lines are geometry, not text rows
                raise
            print(f"  PATTERN FALLBACK: {name} drawn as text rows ({str(e)[:90]})", file=sys.stderr)
            return text_rows(s, w_, h_)
    if slide.get("side") and slide["side"].strip().lower() not in ("none", "n/a", "-"):
        # long side points get a wider column (up to 1/3 more) before anything is shrunk to fit
        # beside a chart the plot keeps its width: the side column widens by 40px at most, then shrinks its own text
        widths = (SIDE_W, SIDE_W + 40) if name == "chart" else (SIDE_W, SIDE_W + 40, SIDE_W + 80)
        sw = next((x for x in widths if side_height(slide, x - (GAP - 8) - 1) <= h), widths[-1])
        # 'safe center': a side column taller than the area runs down (and the auto-fit shrinks it), never up into the title
        # min-height, not height: a side column taller than the area grows the box, so the auto-fit sees it and
        # shrinks the whole slide, instead of the column running into the 'Why' strip below
        return (f"<div style='display:flex;gap:{GAP}px;min-height:{h}px'>{fn(slide, CW - sw - GAP, h)}"
                f"<div style='border-left:1px solid #E5E7EB;padding-left:{GAP - 8}px;display:flex;flex-direction:column;"
                f"justify-content:safe center'><div class='fith' data-maxh='{h}'>{side(slide, sw - (GAP - 8) - 1)}</div></div></div>")
    return fn(slide, CW, h)


def budget(slide):
    """Live word budget: 45 words of running text, 75 for panels (2-3 linked points, each with its own visual)."""
    return 75 if (slide.get("pattern") or "").strip().lower().startswith("panels") else 45


MEASURE = """<pre id="fill"></pre><script>
// how far down its area each slide's content reaches (1 = to the foot), after the auto-fit has run
document.getElementById('fill').textContent = JSON.stringify([...document.querySelectorAll('.good .c')].map(c => {
  const box = c.getBoundingClientRect(); let b = box.top;
  // only what the eye sees: text, drawn shapes, pictures and filled boxes (not empty layout boxes)
  c.querySelectorAll('*').forEach(e => { if (e.closest('.bleed')) return; const r = e.getBoundingClientRect();
    if (!r.width || !r.height) return;
    const cs = getComputedStyle(e), txt = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    const shape = e instanceof SVGGraphicsElement && e.tagName.toLowerCase() !== 'svg' && e.tagName.toLowerCase() !== 'g';
    const fill = cs.backgroundColor && !/rgba[(]0, 0, 0, 0[)]|transparent/.test(cs.backgroundColor);
    const line = parseFloat(cs.borderBottomWidth) > 0 || parseFloat(cs.borderTopWidth) > 0;
    if (txt || shape || fill || line || e.tagName === 'IMG') b = Math.max(b, r.bottom); });
  return [(b - box.top) / box.height, (c.closest('.panel').dataset.shrunk || 100) / 100];
}));
</script>"""


def measure_fill(panels):
    """[(reach, shrink)] per panel: how far down the content area the content reaches, measured in Chrome."""
    import json, subprocess, tempfile
    html = page_html("".join(panels)).replace("</body></html>", MEASURE + "</body></html>")
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
    dom = subprocess.run([slidekit.find_chrome(), "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                          "--window-size=900,900", "--virtual-time-budget=6000", "--dump-dom", Path(f.name).as_uri()],
                         capture_output=True, text=True, timeout=300).stdout
    m = re.search(r'<pre id="fill">(.*?)</pre>', dom, re.S)
    import html as _h
    return json.loads(_h.unescape(m.group(1))) if m else []


def grow_to_fill(slides, panels):
    """Fill pass: a slide whose content stops short of the foot (reach < 0.92) is laid out narrower and zoomed
    up by up to 30%, so the picture and its type grow into the empty band. Skipped: canvas (its own geometry),
    slides with an explicit scale:, and slides the auto-fit already shrank."""
    try:
        reach = measure_fill(panels)
    except Exception as e:  # no Chrome or a failed measure: keep the slides as drawn
        print(f"  fill pass skipped: {e}", file=sys.stderr)
        return panels
    todo = {}
    for i, (s, m) in enumerate(zip(slides, reach)):
        r_, shrunk = m
        pat = (s.get("pattern") or "").strip().lower()
        if r_ >= 0.92 or shrunk < 1 or pat.startswith("canvas") or (s.get("scale") or "").strip():
            continue
        todo[i] = (panels[i], round(min(1.3, 0.97 / max(r_, 0.3)), 2))
    # a narrower layout can wrap taller than the zoom gains: a grown slide the auto-fit had to shrink tries half the
    # growth, then goes back to its first drawing (never trade a fit for a fill)
    for step in (1.0, 0.5, 0.0):
        if not todo:
            break
        for i, (orig, k) in todo.items():
            slides[i]["_grow"] = round(1 + (k - 1) * step, 3) if step else None
            panels[i] = slide_html(slides[i], slides[i]["id"]) if step else orig
        if not step:
            break
        try:
            again = measure_fill(panels)
        except Exception:
            again = []
        todo = {i: v for i, v in todo.items() if i < len(again) and (again[i][1] < 1 or again[i][0] > 1.02)}
    return panels


def sub_line(slide):
    """Subtitle under the title: the chart/visual label + unit, taken from the `visual` 'label:' line if any."""
    # 'label: Chart title | units' is the chart header: a bold chart title over a muted units line (vault/ANATOMY.md)
    lab = next((" | ".join(x.strip() for x in p[:2] if x.strip()) for r, p, _ in items(slide.get("visual")) if r == "label"), "")
    return lab or (slide.get("label") or "").strip()  # 'label:' written as a field of its own, not inside visual:


def slide_html(slide, page_no):
    top, h = layout(slide)
    import canvas as _cv  # a canvas box with bleed= runs to the slide's edges: it needs the frame around its area
    k = scale_of(slide)
    _cv.FRAME = {"left": 36 / k, "right": 36 / k, "bottom": (450 - top - h) / k, "top": (top - 8 - _title_h(slide)) / k,
                 "page": top / k}
    _cv.BLEED_BOTTOM.clear(); _cv.BLEED_TOP.clear()
    drv = drawn_driver(slide)  # what drives a gain or gap, drawn so it can't hide in the notes
    try:
        if drv:  # a 'Why' strip under the picture; the picture gives up its height
            dh = 30 if len(drv) < 95 else 50
            body = (content(slide, h - dh - 10) + f"<div style='margin-top:10px;height:{dh}px;border-top:1px solid #E5E7EB;"
                    f"padding-top:7px;font-size:15px;line-height:1.35;color:{INK}'><b>Why:</b> {esc(drv)}</div>")
        else:
            body = content(slide, h)
    except (SpecError, ValueError, KeyError, IndexError) as e:
        body = (f"<div style='border:2px dashed {RED};padding:16px;color:{RED};font-size:14px'>"
                f"Not rendered: {esc(str(e))}</div>")
        print(f"  slide {slide['id']}: NOT RENDERED: {e}", file=sys.stderr)
    src = (slide.get("source") or "").removeprefix("Source:").strip()
    out = good(slide["title"], body, src, page_no, sub=sub_line(slide), top=top, tracker=_frame(slide, "tracker"),
               footnote=_frame(slide, "footnote"), stamp=_frame(slide, "stamp"), title_style=_frame(slide, "title-style"),
               source_style=_frame(slide, "source-style"), title_runs=slide.get("title_runs", ""),
               title_size=_frame(slide, "title-size"), page_number=_frame(slide, "page-number"),
               title_weight=_frame(slide, "title-weight"), footer=_frame(slide, "footer"),
               footnote_style=_frame(slide, "footnote-style"), title_badge=_frame(slide, "title-badge"),
               tracker_align=_frame(slide, "tracker-align"), tracker_style=_frame(slide, "tracker-style"))
    # a panel bled to the slide's top edge: the title (and its label and stamp) stop short of it
    tr = max([36 + (cw - x0) * k + 16 for x0, x1, cw in _cv.BLEED_TOP if x1 >= cw - 1] or [0])
    tl = max([36 + x1 * k + 16 for x0, x1, cw in _cv.BLEED_TOP if x0 <= 1] or [0])
    if tl:  # a left panel run to the top: the title and its label start beside it
        out = out.replace("<div class='t'", f"<div class='t' style='left:{tl:.0f}px'", 1) if "<div class='t' style=" not in out \
            else out.replace("<div class='t' style='", f"<div class='t' style='left:{tl:.0f}px;", 1)
        out = out.replace("<div class='trk'", f"<div class='trk' style='left:{tl:.0f}px'", 1)
    if tr:
        out = out.replace("<div class='t'", f"<div class='t' style='right:{tr:.0f}px'", 1) if "<div class='t' style=" not in out \
            else out.replace("<div class='t' style='", f"<div class='t' style='right:{tr:.0f}px;", 1)
    # a panel bled to the bottom edge: set the source line beside it, never across its edge
    l_, r_ = 36.0, 60.0
    for x0, x1, cw in _cv.BLEED_BOTTOM:
        if x0 <= 1:  # a left panel: start the source after it
            l_ = max(l_, 36 + x1 * k + 12)
        elif x1 >= cw - 1:  # a right panel: stop the source before it
            r_ = max(r_, 36 + (cw - x0) * k + 12)
    if (l_, r_) != (36.0, 60.0) and l_ < 800 - r_ - 120:
        out = out.replace("<div class='src'>", f"<div class='src' style='left:{l_:.0f}px;right:{r_:.0f}px'>", 1)
        out = out.replace("<div class='ftr'>", f"<div class='ftr' style='left:{l_:.0f}px;right:{r_:.0f}px'>", 1)
    # a dense slide's source and notes shrink with it (kept slides set them in small grey type)
    return out.replace("<div class='src'", "<div class='src sm'", 1) if k < 1 else out


def _frame(slide, key):
    v = (slide.get(key) or "").strip()
    return "" if _none(v) else v

FIT = """<script>
// Auto-fit, like PowerPoint's 'shrink text on overflow': scale the content area down until it fits.
document.querySelectorAll('.good .c').forEach(c => {
  const t = c.parentElement.querySelector('.t');   // a header taller than estimated pushes the content down
  if (t && t.getBoundingClientRect().bottom + 8 > c.getBoundingClientRect().top)
    c.style.top = (t.offsetTop + t.offsetHeight + 10) + 'px';
  const src = c.parentElement.querySelector('.src');   // a source that wraps to two lines takes room from the content
  if (src && src.offsetHeight > 16) c.style.bottom = Math.max(44, src.offsetHeight + 16 + 10) + 'px';
  const fn = c.parentElement.querySelector('.fnotes');   // footnotes set above a source band
  if (fn) c.style.bottom = Math.max(parseFloat(getComputedStyle(c).bottom), 48 + fn.offsetHeight + 8) + 'px';
  // one-line values (big numbers, stat and comparison values) shrink in their own box before anything else does
  c.querySelectorAll('.fitw').forEach(el => {
    const max = parseFloat(el.dataset.maxw); let fs = parseFloat(getComputedStyle(el).fontSize);
    while (el.scrollWidth > max + 1 && fs > 16) { fs -= 2; el.style.fontSize = fs + 'px'; }
    if (el.scrollWidth > max + 1) { el.style.whiteSpace = 'normal'; el.style.width = max + 'px'; }
  });
  // a side column taller than the area shrinks on its own (to 80%) before the whole slide is zoomed
  c.querySelectorAll('.fith').forEach(el => {
    const max = parseFloat(el.dataset.maxh); let z = 1;
    const inner = el.firstElementChild, w0 = inner ? inner.offsetWidth : 0;
    while (el.scrollHeight * z > max && z > 0.8) { z -= 0.05; el.style.zoom = z; if (inner) inner.style.width = (w0 / z) + 'px'; }
  });
  const cs = getComputedStyle(c), box = ['top', 'left', 'right', 'bottom'].map(k => [k, parseFloat(cs[k])]);
  let s = 1;
  const bl = [...c.querySelectorAll('.bleed')];  // a panel meant to run to the slide edge is not overflow
  bl.forEach(e => e.style.display = 'none');
  // a few px past the box is invisible (it sits in the margin above the source line): shrink only for real overflow
  while ((c.scrollHeight > c.clientHeight + 8 || c.scrollWidth > c.clientWidth + 1) && s > 0.6) {
    s -= 0.05; c.style.zoom = s;
    // Chrome scales a zoomed box's own offsets too: undo that so the box stays put under the title and above the source
    box.forEach(([k, v]) => { c.style[k] = (v / s) + 'px'; });
  }
  bl.forEach(e => e.style.display = '');
  if (s < 0.95) c.closest('.panel').dataset.shrunk = Math.round(s * 100);
});
</script>"""


def page_html(panel):
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{slidekit.CSS} body{{background:{slidekit.BG}}}"
            f" .panel{{border:none}}</style></head><body style='margin:0'>{panel}{FIT}</body></html>")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    src = Path(args[0])
    out = Path(args[1]) if len(args) > 1 else src.with_suffix("")
    out.mkdir(parents=True, exist_ok=True)
    t = theme.apply(theme.find_for_deck(src, sys.argv))
    if t["name"] != theme.DEFAULT["name"]:
        print(f"theme: {t['name']}" + ("  (pale accent: focal text in ink, accent as fill/underline)" if t["pale_accent"] else ""))
    SCALE = next((float(a.split("=", 1)[1]) for a in sys.argv if a.startswith("--scale=")), 2)  # 2 = 1600x900 PNGs
    slides = parse_specs(src.read_text(encoding="utf-8"))
    IMG_BASE[0] = src.resolve().parent  # image paths in the spec are relative to the deck file
    panels = [slide_html(s, s["id"]) for s in slides]
    if "--no-fill" not in sys.argv:
        panels = grow_to_fill(slides, panels)
    for s, panel in zip(slides, panels):
        wc = words(s)
        cap = budget(s)
        flag = f"  ⚠ over the {cap}-word live budget" if wc > cap and not str(s["id"]).startswith("A") else ""
        print(f"slide {s['id']:>3}  pattern={s.get('pattern', '-'):12}  words={wc}{flag}")
        if "--html-only" not in sys.argv:
            screenshot(page_html(panel), str(out / f"slide-{s['id']}.png"), width=800, height=450, scale=SCALE)
    deck = (f"<!doctype html><html><head><meta charset='utf-8'><title>{esc(src.stem)}</title><style>{slidekit.CSS}"
            " body{background:#E5E7EB} .panel{margin:24px auto} </style></head><body>"
            + "".join(panels) + FIT + "</body></html>")
    (out / "deck.html").write_text(deck, encoding="utf-8")
    print(f"wrote {len(slides)} slides to {out}")
    if "--pptx" in sys.argv:
        import pptx_out
        pptx_out._need_pptx()
        font = slidekit.FONT.split(",")[0].strip().strip("'\"") or "Arial"
        measured = pptx_out.extract(deck, slidekit.find_chrome())
        report = pptx_out.write(slides, measured, out / "deck.pptx", src.resolve().parent, font)
        tot = [0, 0, 0]
        for sid, a, b, c in report:
            print(f"pptx slide {sid:>3}  native charts={a}  shapes={b}  pictures={c}")
            tot = [tot[0] + a, tot[1] + b, tot[2] + c]
        print(f"wrote {out / 'deck.pptx'}: {tot[0]} native charts, {tot[1]} shapes and text boxes, {tot[2]} pictures")


if __name__ == "__main__":
    main()

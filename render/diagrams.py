"""Process and structure diagrams drawn from the kept consulting slides (vault/DEVICES.md, Dec 2026).

One function per pattern, each `name(slide, w, h) -> html` for the content area:
  process    phase header bands over chevrons (or boxes), a detail block under each step, skip-ahead arrows
  grid       a rows x columns framework: coloured header bands, row headers, cells that span and grow with text
  staircase  steps rising left to right, a step arrow between each, optional group brackets underneath
  pyramid    tiers top to bottom, the detail for each tier beside it
  tree       a driver tree left to right, elbow connectors and operator chips (+ − × ÷) between siblings
  hub        a centre with 3-8 spokes around it (detail blocks left and right, connector lines)
  cycle      3-6 stages around a ring of arrow segments, detail blocks left and right

Everything is drawn as editable objects: HTML boxes and text, SVG rect/line/polygon/circle/text. No images of
text, no foreignObject, no SVG markers (render/pptx_out.py turns each object into a PowerPoint shape).

Shared spec rules (lines from `visual:`, parts split on '|'):
  - `focal` anywhere in a line marks the one item in the accent; `icon=name` draws an icon placeholder
    (slidekit.icon_slot) that a later step swaps for a real icon.
  - `*phrase*` in any text sets that phrase in bold.
  - Options are `key=value` parts; only the keys a pattern knows are read, other text stays text.
Malformed input raises spec.SpecError with the reason (render_deck then draws the slide as text rows).
"""
import math
import re
from html import escape as esc

import slidekit as K  # read colours as K.ACCENT etc. at call time: theme.apply rebinds slidekit, not this module
from patterns import stage
from spec import SpecError, items

F_T, F_D, F_S = 16, 14, 12   # titles/labels (bold), detail text, small labels (chips, arrow labels, icon names)
LH = 1.3                     # line height for every text block
ICON = 44                    # icon placeholder size (its name is set at 12px, cut to ~6 letters)


# ------------------------------------------------------------------ shared helpers
def _opts(parts, keys, focal=False):
    """Split a line's parts into text parts, whitelisted key=value options, and the focal flag (anywhere)."""
    text, o = [], {}
    for p in parts:
        s = p.strip()
        if s.lower() == "focal":
            focal = True
            continue
        m = re.match(r"^([A-Za-z]+)\s*=\s*(.*)$", s)
        if m and m.group(1).lower() in keys:
            o[m.group(1).lower()] = m.group(2).strip()
            continue
        if s:
            text.append(s)
    return text, o, focal


def _int(v, what, lo=1, hi=99):
    try:
        n = int(str(v).strip())
    except (TypeError, ValueError):
        raise SpecError(f"{what} must be a whole number, not '{v}'")
    if not lo <= n <= hi:
        raise SpecError(f"{what} must be {lo}-{hi}, not {n}")
    return n


def _cw(size, bold):
    return size * (0.56 if bold else 0.52)  # average glyph width (Arial), a touch generous so text never overflows


def _lines(s, width, size=F_D, bold=False):
    """Greedy word wrap to a pixel width; returns the lines (an over-long word gets a line of its own)."""
    s = re.sub(r"\*", "", str(s))
    per = max(1, int(width / _cw(size, bold)))
    out, cur = [], ""
    for wd in s.split():
        if cur and len(cur) + 1 + len(wd) > per:
            out.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    if cur:
        out.append(cur)
    return out or [""]


def _th(s, width, size=F_D, bold=False):
    """Estimated height in px of a wrapped text block."""
    return len(_lines(s, width, size, bold)) * size * LH


def _bh(lines, width, size=F_D):
    """Estimated height of a detail block: one line -> a paragraph, several -> bullets (hanging indent)."""
    if not lines:
        return 0
    if len(lines) == 1:
        return _th(lines[0], width, size)
    return sum(_th(x, width - size * 0.9, size) for x in lines) + 3 * (len(lines) - 1)


def _fit_size(s, width, size=F_T, bold=True):
    """The largest type size (down to 12px) at which the longest word of s fits the width: a single long word
    can't wrap, so it would run out of its box."""
    longest = max((len(x) for x in re.sub(r"\*", "", str(s)).split()), default=0)
    for fs in range(size, F_S - 1, -1):
        if longest * _cw(fs, bold) <= width:
            return fs
    return F_S


def _rich(s):
    """Escape, then *phrase* -> bold."""
    return re.sub(r"\*([^*]+)\*", r"<b>\1</b>", esc(str(s)))


def _detail(lines, size=F_D, color=None):
    """Detail text as HTML: one line is a paragraph, several are bullets with a hanging indent."""
    color = color or K.INK
    if not lines:
        return ""
    if len(lines) == 1:
        return f"<div style='font-size:{size}px;line-height:{LH};color:{color}'>{_rich(lines[0])}</div>"
    return "".join(f"<div style='font-size:{size}px;line-height:{LH};color:{color};padding-left:0.9em;text-indent:-0.9em;"
                   f"margin-top:{3 if i else 0}px'>•&nbsp;{_rich(x)}</div>" for i, x in enumerate(lines))


def _at(x, y, wd, inner, extra=""):
    """An absolutely placed HTML block."""
    return f"<div style='position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{max(wd, 1):.1f}px;{extra}'>{inner}</div>"


def _label(s, size=F_T, color=None, weight=700, align="left"):
    color = color or K.INK
    return (f"<div style='font-size:{size}px;line-height:{LH};font-weight:{weight};color:{color};text-align:{align}'>"
            f"{_rich(s)}</div>")


def _canvas(w, H, shapes, html):
    """A fixed-size drawing: an SVG layer of shapes under absolutely placed HTML text."""
    return (f"<div style='position:relative;width:{w:.0f}px;height:{H:.0f}px;flex:none'>"
            f"<div style='position:absolute;left:0;top:0'>{K.svg(int(math.ceil(w)), int(math.ceil(H)), ''.join(shapes))}</div>"
            f"{''.join(html)}</div>")


def _stext(x, yc, lines, size=F_T, fill=None, anchor="middle", weight="bold"):
    """Text on an SVG shape (chevron, band, tier, circle) as SVG text, one <text> per line, centred on yc.
    SVG text, not HTML over the shape, so the lint's contrast check sees the shape behind it."""
    fill = fill or K.INK
    lh = size * LH
    y0 = yc - lh * (len(lines) - 1) / 2 + size * 0.35
    return "".join(K.text(x, y0 + j * lh, ln, size, fill, anchor, weight) for j, ln in enumerate(lines))


def _hbox(x, y, wd, ht, fill, inner, extra=""):
    """A filled box as an HTML block (its text sits on its own background, which PowerPoint and the lint both read)."""
    return (f"<div style='position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{wd:.1f}px;height:{ht:.1f}px;"
            f"box-sizing:border-box;background:{fill};border-radius:{K.RADIUS}px;{extra}'>{inner}</div>")


def _icon(x, y, size, name):
    """slidekit's icon placeholder, its name set at 12px (the lint floor) and cut to what fits the box."""
    name = str(name or "").strip()
    keep = max(0, int((size - 6) / (F_S * 0.52)))
    g = K.icon_slot(x, y, size, "")
    g = g.replace("data-icon=''", f"data-icon='{esc(name)}'", 1)
    if name and keep >= 3:
        lab = name if len(name) <= keep else name[:keep - 1] + "…"
        g = g.replace("</g>", f"<text x='{x + size / 2:.1f}' y='{y + size / 2 + F_S * 0.35:.1f}' font-size='{F_S}' "
                              f"fill='{K.ACCENT_TEXT}' text-anchor='middle'>{esc(lab)}</text></g>")
    return g


def _icon_html(size, name):
    return K.svg(size, size, _icon(0.6, 0.6, size - 1.2, name))


def _ramp(i, n):
    """Neutral fill ramp light -> dark across n items, with the text colour that reads on it."""
    shades = [(K.LIGHT, K.INK), (K.GREY, K.INK), (K.MUTED, K.PAPER), (K.INK, K.PAPER)]
    k = 0 if n <= 1 else round(i * (len(shades) - 1) / (n - 1))
    return shades[k]


def _poly(pts, fill, stroke="none", sw=0, extra=""):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    s = f" stroke='{stroke}' stroke-width='{sw}'" if stroke != "none" else ""
    return f"<polygon points='{p}' fill='{fill}'{s} {extra}/>"


def _line(x1, y1, x2, y2, color=None, width=1.2, dash=""):
    d = f" stroke-dasharray='{dash}'" if dash else ""
    return (f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{color or K.GREY}' "
            f"stroke-width='{width}'{d}/>")


def _rect(x, y, wd, ht, fill, stroke="none", sw=0, rx=None):
    rx = K.RADIUS if rx is None else rx
    s = f" stroke='{stroke}' stroke-width='{sw}'" if stroke != "none" else ""
    return f"<rect x='{x:.1f}' y='{y:.1f}' width='{wd:.1f}' height='{ht:.1f}' rx='{rx}' fill='{fill}'{s}/>"


def _accent_ok(area):
    """A solid accent fill only on a small shape: the slide's accent budget is 8% (~28,800 px²); stay well under."""
    return area <= 16000


# ------------------------------------------------------------------ process
def process(slide, w, h):
    """Phase header bands over chevrons (or boxes), with a detail block under each step.

      - style: chevrons | boxes                      (default chevrons)
      - phase: Name | span=3                         a header band over the next 3 steps (optional; focal allowed)
      - step: Title | detail | detail | icon=name | focal
      - arrow: 2>4 | label | dashed                  an extra arrow between steps (skip-ahead or loop back), drawn above
    2-8 steps (3-7 reads best)."""
    it = items(slide.get("visual"))
    style, phases, steps, arrows = "chevrons", [], [], []
    for role, parts, f in it:
        if role == "style" and parts:
            style = parts[0].strip().lower()
        elif role == "phase":
            t, o, fx = _opts(parts, {"span"}, f)
            phases.append([t[0] if t else "", o.get("span"), fx])
        elif role == "step":
            t, o, fx = _opts(parts, {"icon"}, f)
            if not t:
                raise SpecError("process step needs a title: '- step: Title | detail'")
            steps.append((t[0], t[1:], o.get("icon"), fx))
        elif role == "arrow":
            t, o, _ = _opts(parts, set(), f)
            m = re.match(r"^\s*(\d+)\s*(?:>|->|→)\s*(\d+)\s*$", t[0] if t else "")
            if not m:
                raise SpecError(f"process arrow '{' | '.join(parts)}' must read 'arrow: 2>4 | label'")
            lab = [x for x in t[1:] if x.lower() != "dashed"]
            arrows.append((int(m.group(1)) - 1, int(m.group(2)) - 1, lab[0] if lab else "",
                           any(x.lower() == "dashed" for x in t[1:])))
    n = len(steps)
    if not 2 <= n <= 8:
        raise SpecError(f"process needs 2-8 'step:' lines (3-7 reads best); got {n}")
    if style not in ("chevrons", "boxes"):
        raise SpecError(f"process style must be chevrons or boxes, not '{style}'")
    for a, b, _, _ in arrows:
        if not (0 <= a < n and 0 <= b < n) or a == b:
            raise SpecError(f"process arrow {a + 1}>{b + 1} must join two different steps of 1-{n}")
    if len(arrows) > 3:
        raise SpecError("process takes at most 3 'arrow:' lines")
    # phase spans: given, or the steps split evenly when no phase gives one
    if phases:
        if all(p[1] is None for p in phases) and n % len(phases) == 0:
            for p in phases:
                p[1] = n // len(phases)
        for p in phases:
            p[1] = _int(p[1] if p[1] is not None else 1, f"phase '{p[0]}' span", 1, n)
        if sum(p[1] for p in phases) > n:
            raise SpecError(f"process phases span {sum(p[1] for p in phases)} steps; there are {n}")

    chev = style == "chevrons"
    tip = 14 if chev else 0
    gapb = 0 if chev else 26
    sw = (w + tip * (n - 1)) / n if chev else (w - gapb * (n - 1)) / n
    X = [i * (sw - tip) if chev else i * (sw + gapb) for i in range(n)]
    tw_ = sw - 2 * tip - 12 if chev else sw - 18          # title width inside a step shape
    colw = (sw - tip - 14) if chev else sw - 4            # detail column width
    colx = [X[i] + (tip * 0.5 if chev and i else 0) + (6 if chev else 2) for i in range(n)]

    def heights(ft, fd):
        tl = max(len(_lines(t, tw_, ft, True)) for t, _, _, _ in steps)
        ch = max(46, tl * ft * LH + 16)
        ic = ICON + 8 if any(s[2] for s in steps) else 0
        dh = max(_bh(d, colw, fd) for _, d, _, _ in steps)
        return ch, ic, dh

    pb = (max(len(_lines(p[0], (sw - tip) * p[1] - 2 * 12 - 16, F_T, True)) for p in phases) * F_T * LH + 12) if phases else 0
    pb = max(pb, 32) if phases else 0
    lane = 26 * len(arrows)
    for ft, fd in ((F_T, F_D), (F_T, 13), (F_D, 13), (F_D, F_S)):  # shrink the detail first, then the step titles
        ch, ic, dh = heights(ft, fd)
        H = pb + (8 if pb else 0) + lane + ch + (14 if dh or ic else 0) + ic + dh
        if H <= h:
            break
    shapes, html = [], []
    y = 0
    # phase bands
    if phases:
        i0 = 0
        for k, (name, span, fx) in enumerate(phases):
            xa, xb = X[i0], X[i0 + span - 1] + sw
            t = 12
            pts = [(xa, y), (xb - t, y), (xb, y + pb / 2), (xb - t, y + pb), (xa, y + pb)]
            if k:
                pts.append((xa + t, y + pb / 2))
            fill = K.ACCENT if fx else K.INK
            shapes.append(_poly(pts, fill, K.PAPER, 2))
            shapes.append(_stext((xa + (t if k else 0) + xb - t) / 2, y + pb / 2,
                                 _lines(name, xb - xa - 2 * t - 16, F_T, True), F_T, K.ON_ACCENT if fx else K.PAPER))
            i0 += span
        y += pb + 8
    cx = [X[i] + (sw + (tip if chev and i else 0)) / 2 - (tip / 2 if chev else 0) for i in range(n)]
    # extra arrows above the steps, the longest on the outer lane
    ytop = y + lane
    for k, (a, b, lab, dashed) in enumerate(sorted(arrows, key=lambda r: -abs(r[1] - r[0]))):
        ly = y + 10 + k * 26
        pts = [(cx[a] + (8 if b > a else -8), ytop - 1), (cx[a] + (8 if b > a else -8), ly),
               (cx[b] - (8 if b > a else -8), ly), (cx[b] - (8 if b > a else -8), ytop - 2)]
        shapes.append(K.elbow_arrow(pts, K.MUTED, 1.4, 7) if not dashed else
                      f"<polyline points='{' '.join(f'{p:.1f},{q:.1f}' for p, q in pts[:-1])}' fill='none' "
                      f"stroke='{K.MUTED}' stroke-width='1.4' stroke-dasharray='5 3'/>"
                      + K.arrow(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], K.MUTED, 1.4, 7))
        if lab:
            lw = min(len(lab) * F_S * 0.55 + 12, abs(cx[b] - cx[a]) - 24)
            mx = (cx[a] + cx[b]) / 2
            shapes.append(_rect(mx - lw / 2, ly - 9, lw, 18, K.PAPER, rx=0))
            html.append(_at(mx - lw / 2, ly - F_S * LH / 2, lw,
                            _label(lab, F_S, K.MUTED, 400, "center"), "white-space:nowrap;overflow:hidden"))
    y = ytop
    # the steps
    for i, (title, det, icon, fx) in enumerate(steps):
        x = X[i]
        if chev:
            pts = [(x, y), (x + sw - tip, y), (x + sw, y + ch / 2), (x + sw - tip, y + ch), (x, y + ch)]
            if i:
                pts.append((x + tip, y + ch / 2))
            fill = K.ACCENT if fx else K.LIGHT
            shapes.append(_poly(pts, fill, K.PAPER, 3))
            shapes.append(_stext(x + (tip if i else 0) / 2 + (sw - tip) / 2, y + ch / 2, _lines(title, tw_, ft, True),
                                 ft, K.ON_ACCENT if fx else K.INK))
        else:
            fill = K.ACCENT if fx else K.LIGHT
            if i < n - 1:
                shapes.append(K.arrow(x + sw + 4, y + ch / 2, x + sw + gapb - 4, y + ch / 2, K.MUTED, 2, 8))
            html.append(_hbox(x, y, sw, ch, fill, _label(title, ft, K.ON_ACCENT if fx else K.INK, 700, "center"),
                              "display:flex;align-items:center;justify-content:center;padding:0 9px"))
    yd = y + ch + 14
    for i, (title, det, icon, fx) in enumerate(steps):
        if fx and (det or icon):  # the focal step's column sits on the soft tint
            shapes.append(_rect(colx[i] - 6, yd - 8, colw + 8, H - yd + 8, K.SOFT, rx=K.RADIUS))
        if i < n - 1 and chev:
            xs = X[i] + sw - tip / 2
            shapes.append(_line(xs, yd, xs, H, K.LIGHT, 1))
        yy = yd
        if icon:
            shapes.append(_icon(colx[i] + (colw - ICON) / 2, yy, ICON, icon))
        yy += ic  # every column's text starts below the icon row, so the detail lines up across steps
        if det:
            html.append(_at(colx[i], yy, colw - 6, _detail(det, fd)))
    return stage(_canvas(w, H, shapes, html), w, h)


# ------------------------------------------------------------------ grid
def grid(slide, w, h):
    """A rows x columns framework whose boxes grow with their text and can span.

      - header: Col A | Col B | Col C                coloured header bands (one line, one part per column)
        or one line per header: '- header: Group | span=2 | focal'
      - columns: 3                                   the column count when there is no header
      - rowhead: Name | sub line                     starts a new row, with a row header on the left
      - cell: Title | detail | detail | span=2 | rows=2 | icon=name | focal
                                                     boxes fill each row left to right, then wrap
      - band: Full-width text | focal                a row of its own across every column
      - arrow: r1c1>r1c2                             an arrow between two neighbouring cells (row, column; 1-based)
    """
    it = items(slide.get("visual"))
    heads, ncols = [], None
    for role, parts, f in it:
        if role == "header":
            t, o, fx = _opts(parts, {"span"}, f)
            if len(t) > 1:
                heads += [(x, 1, False) for x in t]
            elif t:
                heads.append((t[0], _int(o.get("span", 1), f"header '{t[0]}' span", 1, 6), fx))
        elif role == "columns" and parts:
            ncols = _int(parts[0], "columns", 1, 6)
    ncols = ncols or sum(s for _, s, _ in heads)
    if not ncols or not 1 <= ncols <= 6:
        raise SpecError("grid needs a 'header: A | B | C' line or 'columns: N' (1-6 columns)")
    if heads and sum(s for _, s, _ in heads) != ncols:
        raise SpecError(f"grid headers span {sum(s for _, s, _ in heads)} columns; 'columns:' says {ncols}")
    occ, cells, rowheads, bands, arrows = {}, [], {}, {}, []
    r, c = 0, 0

    def used(row):
        return row in rowheads or row in bands or any(k[0] == row for k in occ)

    for role, parts, f in it:
        if role == "rowhead":
            t, o, fx = _opts(parts, {"icon"}, f)
            if used(r):
                r, c = r + 1, 0
            rowheads[r] = (t, o.get("icon"), fx)
        elif role == "band":
            t, o, fx = _opts(parts, {"icon"}, f)
            if used(r):
                r += 1
            bands[r] = (t, fx)
            for cc in range(ncols):
                occ[(r, cc)] = -1
            r, c = r + 1, 0
        elif role == "cell":
            t, o, fx = _opts(parts, {"span", "rows", "icon"}, f)
            cs = _int(o.get("span", 1), "cell span", 1, ncols)
            rs = _int(o.get("rows", 1), "cell rows", 1, 8)
            for _ in range(60):
                while c + cs <= ncols and any((r + dr, c + dc) in occ for dr in range(rs) for dc in range(cs)):
                    c += 1
                if c + cs <= ncols:
                    break
                r, c = r + 1, 0
            idx = len(cells)
            cells.append(dict(t=t, icon=o.get("icon"), f=fx, r=r, c=c, cs=cs, rs=rs))
            for dr in range(rs):
                for dc in range(cs):
                    occ[(r + dr, c + dc)] = idx
            c += cs
        elif role == "arrow":
            t, _, _ = _opts(parts, set(), f)
            m = re.match(r"^\s*r(\d+)\s*c(\d+)\s*(?:>|->|→)\s*r(\d+)\s*c(\d+)\s*$", (t[0] if t else ""), re.I)
            if not m:
                raise SpecError(f"grid arrow '{' | '.join(parts)}' must read 'arrow: r1c1>r1c2' (row, column)")
            arrows.append(tuple(int(g) - 1 for g in m.groups()))
    if not cells and not bands:
        raise SpecError("grid needs 'cell:' lines")
    nrows = max([k[0] for k in occ] + list(rowheads) + [0]) + 1
    if nrows > 8:
        raise SpecError(f"grid has {nrows} rows; keep it to 8")
    # arrows: only between neighbouring cells, drawn in the gutter
    arrow_of = {}
    for r1, c1, r2, c2 in arrows:
        a, b = occ.get((r1, c1)), occ.get((r2, c2))
        if a is None or b is None or a < 0 or b < 0 or a == b:
            raise SpecError(f"grid arrow r{r1 + 1}c{c1 + 1}>r{r2 + 1}c{c2 + 1} must join two cells")
        A, B = cells[a], cells[b]
        rows_meet = A["r"] < B["r"] + B["rs"] and B["r"] < A["r"] + A["rs"]
        cols_meet = A["c"] < B["c"] + B["cs"] and B["c"] < A["c"] + A["cs"]
        if rows_meet and A["c"] + A["cs"] == B["c"]:
            d = "right"
        elif rows_meet and B["c"] + B["cs"] == A["c"]:
            d = "left"
        elif cols_meet and A["r"] + A["rs"] == B["r"]:
            d = "down"
        elif cols_meet and B["r"] + B["rs"] == A["r"]:
            d = "up"
        else:
            raise SpecError(f"grid arrow r{r1 + 1}c{c1 + 1}>r{r2 + 1}c{c2 + 1} must join neighbouring cells")
        arrow_of.setdefault(a, []).append(d)
    gap = 18 if arrows else 8
    has_rh = bool(rowheads)
    rhw = 0
    if has_rh:
        longest = max(max((len(x) for x in t[:1] or [""]), default=0) for t, _, _ in rowheads.values())
        rhw = max(96, min(0.2 * w, longest * _cw(F_T, True) / 2 + 24))
    colw = (w - rhw - (gap if has_rh else 0) - gap * (ncols - 1)) / ncols

    def cell_h(cell, fd):
        cw = colw * cell["cs"] + gap * (cell["cs"] - 1) - 20
        t = cell["t"]
        ih = (ICON + 6) if cell["icon"] else 0
        if not t:
            return ih + 16
        if len(t) == 1:
            return ih + _th(t[0], cw, fd) + 16
        return ih + _th(t[0], cw, fd, True) + 4 + _bh(t[1:], cw, fd) + 16

    hh = max([_th(x, colw * s + gap * (s - 1) - 16, F_T, True) for x, s, _ in heads] + [0]) + 12 if heads else 0
    for fd in (F_D, 13, F_S):
        rowh = [0.0] * nrows
        for cell in cells:
            if cell["rs"] == 1:
                rowh[cell["r"]] = max(rowh[cell["r"]], cell_h(cell, fd))
        for rr, (t, _) in bands.items():
            rowh[rr] = max(rowh[rr], _th(" ".join(t), w - rhw - 24, fd, True) + 16)
        for rr, (t, ic, _) in rowheads.items():
            rowh[rr] = max(rowh[rr], (_th(t[0], rhw - 16, F_T, True) if t else 0) + (_bh(t[1:], rhw - 16, fd) if len(t) > 1 else 0)
                           + (ICON + 6 if ic else 0) + 16)
        for cell in cells:  # a box spanning rows: its rows share whatever extra height it needs
            if cell["rs"] > 1:
                need = cell_h(cell, fd) - sum(rowh[cell["r"]:cell["r"] + cell["rs"]]) - gap * (cell["rs"] - 1)
                if need > 0:
                    for rr in range(cell["r"], cell["r"] + cell["rs"]):
                        rowh[rr] += need / cell["rs"]
        est = hh + (gap if heads else 0) + sum(rowh) + gap * (nrows - 1)
        if est <= h:
            break
    H = h if est >= h * 0.72 else max(est * 1.25, min(h, est + 60))  # fill the area, but don't stretch a light grid far
    cols_css = (f"{rhw:.0f}px " if has_rh else "") + f"repeat({ncols},minmax(0,1fr))"
    rows_css = ("auto " if heads else "") + " ".join(f"minmax({x:.0f}px,{max(x, 1):.0f}fr)" for x in rowh)
    off_r, off_c = (2 if heads else 1), (2 if has_rh else 1)
    out = []
    if heads:
        cc = 0
        for name, span, fx in heads:
            hs_ = _fit_size(name, colw * span + gap * (span - 1) - 16, F_T)
            out.append(f"<div style='grid-row:1;grid-column:{off_c + cc}/span {span};background:{K.ACCENT if fx else K.INK};"
                       f"color:{K.ON_ACCENT if fx else K.PAPER};font-size:{hs_}px;font-weight:700;overflow-wrap:anywhere;line-height:{LH};"
                       f"padding:6px 8px;text-align:center;border-radius:{K.RADIUS}px;display:flex;align-items:center;"
                       f"justify-content:center'>{_rich(name)}</div>")
            cc += span
    for rr, (t, ic, fx) in rowheads.items():
        inner = (f"<div style='margin-bottom:6px'>{_icon_html(ICON, ic)}</div>" if ic else "") + \
                (_label(t[0], _fit_size(t[0], rhw - 20, F_T), K.ACCENT_TEXT if fx else K.INK) if t else "") + _detail(t[1:], fd, K.INK)
        out.append(f"<div style='grid-row:{off_r + rr};grid-column:1;background:{K.LIGHT};padding:8px 10px;"
                   f"border-radius:{K.RADIUS}px;display:flex;flex-direction:column;justify-content:center'>{inner}</div>")
    for rr, (t, fx) in bands.items():
        txt = "; ".join(t)
        out.append(f"<div style='grid-row:{off_r + rr};grid-column:{off_c}/-1;background:{K.SOFT if fx else K.LIGHT};"
                   f"border:{'2px solid ' + K.ACCENT if fx else 'none'};padding:7px 12px;border-radius:{K.RADIUS}px;"
                   f"display:flex;align-items:center;justify-content:center;text-align:center'>"
                   f"{_label(txt, fd, K.ACCENT_TEXT if fx else K.INK)}</div>")
    for idx, cell in enumerate(cells):
        t, fx = cell["t"], cell["f"]
        body = ""
        if cell["icon"]:
            body += f"<div style='margin-bottom:6px'>{_icon_html(ICON, cell['icon'])}</div>"
        if len(t) == 1:
            body += f"<div style='font-size:{fd}px;line-height:{LH};color:{K.INK}'>{_rich(t[0])}</div>"
        elif t:
            body += (f"<div style='font-size:{_fit_size(t[0], colw * cell['cs'] + gap * (cell['cs'] - 1) - 20, fd)}px;"
                     f"line-height:{LH};font-weight:700;overflow-wrap:break-word;color:{K.ACCENT_TEXT if fx else K.INK};"
                     f"margin-bottom:4px'>{_rich(t[0])}</div>" + _detail(t[1:], fd))
        arr = ""
        for d in arrow_of.get(idx, []):
            if d in ("right", "left"):
                x0, x1 = (1, gap - 1) if d == "right" else (gap - 1, 1)
                pos = f"left:100%" if d == "right" else f"right:100%"
                arr += (f"<div style='position:absolute;{pos};top:calc(50% - 8px);width:{gap}px;height:16px'>"
                        f"{K.svg(gap, 16, K.arrow(x0, 8, x1, 8, K.MUTED, 2, 8))}</div>")
            else:
                y0, y1 = (1, gap - 1) if d == "down" else (gap - 1, 1)
                pos = "top:100%" if d == "down" else "bottom:100%"
                arr += (f"<div style='position:absolute;{pos};left:calc(50% - 8px);width:16px;height:{gap}px'>"
                        f"{K.svg(16, gap, K.arrow(8, y0, 8, y1, K.MUTED, 2, 8))}</div>")
        bg = K.PAPER if fx else K.LIGHT
        border = f"border:2px solid {K.ACCENT};" if fx else ""
        out.append(f"<div style='position:relative;grid-row:{off_r + cell['r']}/span {cell['rs']};"
                   f"grid-column:{off_c + cell['c']}/span {cell['cs']};background:{bg};{border}padding:{6 if fx else 8}px "
                   f"{8 if fx else 10}px;border-radius:{K.RADIUS}px;display:flex;flex-direction:column;"
                   f"justify-content:{'flex-start' if len(t) > 1 else 'center'}'>{body}{arr}</div>")
    g = (f"<div style='display:grid;width:{w}px;height:{H:.0f}px;grid-template-columns:{cols_css};"
         f"grid-template-rows:{rows_css};gap:{gap}px'>{''.join(out)}</div>")
    return stage(g, w, h)


# ------------------------------------------------------------------ staircase
def staircase(slide, w, h):
    """Steps rising left to right (a maturity or evolution path).

      - step: Label | detail | icon=name | focal     3-6 steps, lowest first; mark the current step focal
      - axis: Increasing value to the business       optional text in the open space above the first steps
      - group: Name | span=2                         optional brackets under the steps (in order)
    """
    it = items(slide.get("visual"))
    steps, groups, axis = [], [], ""
    for role, parts, f in it:
        if role == "step":
            t, o, fx = _opts(parts, {"icon"}, f)
            if not t:
                raise SpecError("staircase step needs a label")
            steps.append((t[0], t[1:], o.get("icon"), fx))
        elif role == "group":
            t, o, fx = _opts(parts, {"span"}, f)
            groups.append((t[0] if t else "", _int(o.get("span", 1), "group span", 1, 6), fx))
        elif role == "axis":
            axis = " ".join(_opts(parts, set())[0])
    n = len(steps)
    if not 2 <= n <= 6:
        raise SpecError(f"staircase needs 2-6 'step:' lines; got {n}")
    if groups and sum(s for _, s, _ in groups) > n:
        raise SpecError(f"staircase groups span {sum(s for _, s, _ in groups)} steps; there are {n}")
    gap = 6
    sw = (w - gap * (n - 1)) / n
    gh = 30 if groups else 0
    H = h
    avail = H - gh - (8 if gh else 0)
    inner = sw - 14
    for fd in (F_D, 13, F_S):
        req = [10 + (ICON + 6 if ic else 0) + _th(lab, inner, F_T, True) + 6 + _bh(d, inner, fd) + 10
               for lab, d, ic, _ in steps]
        if max(req) <= avail:
            break
    tall = avail
    lo = max(req[0], tall * 0.34)
    for _ in range(200):  # lowest step as short as the text allows, every step tall enough for its own text
        hs = [lo + i * (tall - lo) / (n - 1) for i in range(n)]
        if all(hs[i] >= req[i] for i in range(n)) and (n < 2 or hs[1] - hs[0] >= 26):
            break
        lo += 4
        if lo >= tall:
            hs = [tall] * n
            break
    shapes, html = [], []
    base = avail
    for i, (lab, det, ic, fx) in enumerate(steps):
        x, top = i * (sw + gap), base - hs[i]
        if fx and _accent_ok(sw * hs[i]):
            fill, tc, dc = K.ACCENT, K.ON_ACCENT, K.ON_ACCENT
        elif fx:
            fill, tc, dc = K.SOFT, K.ACCENT_TEXT, K.INK
        else:
            fill, tc = _ramp(i, n)
            dc = tc
        border = (f"border:2px solid {K.ACCENT};border-top-width:6px;padding:4px 5px 0" if fill == K.SOFT
                  else "padding:10px 7px 0")
        body = ((f"<div style='display:flex;justify-content:center;margin-bottom:6px'>{_icon_html(ICON, ic)}</div>" if ic else "")
                + _label(lab, F_T, tc, 700, "center")
                + (f"<div style='margin-top:6px;text-align:center'>{_detail(det, fd, dc)}</div>" if len(det) == 1 else "")
                + (f"<div style='margin-top:6px'>{_detail(det, fd, dc)}</div>" if len(det) > 1 else ""))
        html.append(_hbox(x, top, sw, hs[i], fill, body, border))
        if i < n - 1:  # the step arrow: up from this step, across into the next
            nt = base - hs[i + 1]
            ax = x + sw * 0.5
            ay = nt + min(16, (top - nt) / 2)
            if top - nt >= 22:
                shapes.append(K.elbow_arrow([(ax, top - 4), (ax, ay), (x + sw + gap - 1, ay)], K.MUTED, 1.4, 7))
    if axis:
        aw = sw * max(1, n // 2) - 10
        html.append(_at(0, 0, aw, _label(axis, F_T, K.MUTED, 400)))
    if groups:
        i0, gy = 0, base + 8
        for name, span, fx in groups:
            gx = i0 * (sw + gap)
            gw = span * sw + (span - 1) * gap
            shapes.append(_rect(gx, gy, gw, gh, K.PAPER, K.ACCENT if fx else K.INK, 1.5))
            html.append(_at(gx + 4, gy + (gh - F_T * LH) / 2, gw - 8, _label(name, F_T, K.ACCENT_TEXT if fx else K.INK, 700, "center"),
                            "white-space:nowrap;overflow:hidden"))
            i0 += span
    return stage(_canvas(w, H, shapes, html), w, h)


# ------------------------------------------------------------------ pyramid
def pyramid(slide, w, h):
    """Tiers top to bottom, each tier's detail beside it.

      - header: Left heading | Right heading         optional headings over the pyramid and the detail
      - tier: Label | detail | detail | sub=short line | icon=name | focal
                                                     2-6 tiers, top first; 'Lead: text' details set the lead in bold
    """
    it = items(slide.get("visual"))
    tiers, head = [], None
    for role, parts, f in it:
        if role == "tier":
            t, o, fx = _opts(parts, {"sub", "icon"}, f)
            if not t:
                raise SpecError("pyramid tier needs a label")
            tiers.append((t[0], t[1:], o.get("sub"), o.get("icon"), fx))
        elif role == "header":
            head = _opts(parts, set())[0]
    n = len(tiers)
    if not 2 <= n <= 6:
        raise SpecError(f"pyramid needs 2-6 'tier:' lines; got {n}")
    pw = min(0.4 * w, 300)
    gapx = 40
    dx = pw + gapx
    dw = w - dx
    hh = 0
    shapes, html = [], []
    if head:
        hh = max(_th(head[0], pw, F_T, True), _th(head[1] if len(head) > 1 else "", dw, F_T, True)) + 10
        html.append(_at(0, 0, pw, _label(head[0], F_T)))
        if len(head) > 1:
            html.append(_at(dx, 0, dw, _label(head[1], F_T)))
        shapes.append(_line(0, hh - 2, pw, hh - 2, K.INK, 1.5))
        shapes.append(_line(dx, hh - 2, w, hh - 2, K.INK, 1.5))
        hh += 10

    for fd in (F_D, 13, F_S):
        need = [max(_bh(d, dw - 4, fd), (_th(lab, pw * 0.5, F_T, True) + (F_D * LH if sub else 0))) + 14
                for lab, d, sub, _, _ in tiers]
        if hh + sum(need) <= h:
            break
    H = h
    avail = H - hh
    gap = 6
    th_ = [(avail - gap * (n - 1)) * x / sum(need) for x in need]
    eq = (avail - gap * (n - 1)) / n  # tiers look best near equal: blend toward equal where the text allows
    th_ = [max(need[i], 0.5 * th_[i] + 0.5 * eq) for i in range(n)]
    scale = (avail - gap * (n - 1)) / sum(th_)
    th_ = [x * scale for x in th_]

    def width_at(yy):  # right-angled pyramid: right edge vertical, left edge slants out to the base
        return pw * (0.36 + 0.64 * (yy - hh) / avail)

    y = hh
    for i, (lab, det, sub, ic, fx) in enumerate(tiers):
        y0, y1 = y, y + th_[i]
        w0, w1 = width_at(y0), width_at(y1)
        pts = [(pw - w0, y0), (pw, y0), (pw, y1), (pw - w1, y1)]
        fill, tc = _ramp(i, n)
        area = (w0 + w1) / 2 * th_[i]
        if fx:
            fill, tc = (K.ACCENT, K.ON_ACCENT) if _accent_ok(area) else (K.SOFT, K.ACCENT_TEXT)
        shapes.append(_poly(pts, fill, K.ACCENT if fx and fill == K.SOFT else "none", 2 if fx and fill == K.SOFT else 0))
        lw = w0 - 22
        for _ in range(3):  # the text's top line is the narrowest part of the tier it sits in
            ll = _lines(lab, lw, F_T, True)
            txt_h = len(ll) * F_T * LH + (F_D * LH if sub else 0)
            lw = width_at(y0 + max(0, (th_[i] - txt_h) / 2)) - 22
        ll = _lines(lab, lw, F_T, True)
        ty = y0 + (th_[i] - txt_h) / 2
        # the label sits on a box of the tier's own colour (invisible), so its background is readable to the lint
        # and the label is one editable text box in PowerPoint
        bx = max(len(x) for x in ll) * _cw(F_T, True) + 4
        if sub:
            bx = max(bx, len(sub) * _cw(F_D, False) + 4)
        bx = min(bx, lw)
        html.append(_hbox(pw - 12 - bx, ty, bx, txt_h, fill, _label(lab, F_T, tc, 700, "right")
                          + (f"<div style='font-size:{F_D}px;line-height:{LH};color:{tc};text-align:right'>{_rich(sub)}</div>"
                             if sub else ""), "border-radius:0"))
        if ic:
            shapes.append(_icon(pw - w1 + 6, y1 - ICON - 6, ICON, ic) if w1 - lw > ICON + 30 else "")
        # chevron marker, then the detail
        my = y0 + th_[i] / 2
        shapes.append(f"<polyline points='{pw + 14:.1f},{my - 7:.1f} {pw + 21:.1f},{my:.1f} {pw + 14:.1f},{my + 7:.1f}' "
                      f"fill='none' stroke='{K.ACCENT if fx else K.MUTED}' stroke-width='2'/>")
        dets = [re.sub(r"^([^:*]{2,40}):\s", r"*\1:* ", x) for x in det]  # 'Lead: text' -> lead in bold
        html.append(_at(dx, y0, dw - 4, f"<div style='height:{th_[i]:.1f}px;display:flex;flex-direction:column;"
                                        f"justify-content:center'>{_detail(dets, fd)}</div>"))
        if i < n - 1:
            shapes.append(_line(dx, y1 + gap / 2, w, y1 + gap / 2, K.GREY, 1, "2 3"))
        y = y1 + gap
    return stage(_canvas(w, H, shapes, html), w, h)


# ------------------------------------------------------------------ tree
_OPS = {"+": "+", "-": "−", "−": "−", "x": "×", "*": "×", "×": "×", "/": "÷", "÷": "÷", "=": "="}


def tree(slide, w, h):
    """A driver tree, root on the left, drivers to the right.

      - node: id | Label | value | parent=id | op=+ | focal
        one root (no parent); value optional. op= sits on a child: on the first child it sets the operator
        between every sibling in its group; on a later child, the operator between it and the sibling above
        (+, -, x, /), drawn as a chip in the gap.
    Up to 5 levels and 14 leaves."""
    it = items(slide.get("visual"))
    nodes, order = {}, []
    for role, parts, f in it:
        if role != "node":
            continue
        t, o, fx = _opts(parts, {"parent", "op", "icon"}, f)
        if len(t) < 2:
            raise SpecError(f"tree node '{' | '.join(parts)}' must read 'node: id | Label | value | parent=id'")
        nid = t[0]
        if nid in nodes:
            raise SpecError(f"tree node id '{nid}' is used twice")
        op = o.get("op")
        if op is not None and op not in _OPS:
            raise SpecError(f"tree node '{nid}' op must be one of + - x /, not '{op}'")
        nodes[nid] = dict(id=nid, lab=t[1], val=t[2] if len(t) > 2 else "", parent=o.get("parent"),
                          op=_OPS.get(op) if op else None, icon=o.get("icon"), f=fx, kids=[])
        order.append(nid)
    if not nodes:
        raise SpecError("tree needs 'node:' lines")
    roots = [k for k in order if not nodes[k]["parent"]]
    if len(roots) != 1:
        raise SpecError(f"tree needs exactly one root node (no parent=); found {len(roots)}")
    for k in order:
        p = nodes[k]["parent"]
        if p:
            if p not in nodes:
                raise SpecError(f"tree node '{k}' names parent '{p}', which is not a node")
            nodes[p]["kids"].append(k)
    depth = {}

    def walk(k, d, seen):
        if k in seen:
            raise SpecError(f"tree node '{k}' is its own ancestor")
        depth[k] = d
        for c in nodes[k]["kids"]:
            walk(c, d + 1, seen | {k})
    walk(roots[0], 0, frozenset())
    if len(depth) != len(nodes):
        raise SpecError("tree has nodes not connected to the root")
    L = max(depth.values()) + 1
    leaves = [k for k in order if not nodes[k]["kids"]]
    if L > 5 or len(leaves) > 14:
        raise SpecError(f"tree has {L} levels and {len(leaves)} leaves; keep it to 5 levels and 14 leaves")
    cg = (40 if L <= 3 else 30) if L > 1 else 0
    bw = (w - cg * (L - 1)) / L
    anc = {}
    for k in order:  # path from the root down to each node
        p, path = k, []
        while p:
            path.append(p)
            p = nodes[p]["parent"]
        anc[k] = path[::-1]

    def chip_between(x, y):
        """The operator drawn between siblings x (above) and y, if any."""
        kids = nodes[nodes[y]["parent"]]["kids"]
        return nodes[y]["op"] or nodes[kids[0]]["op"]

    def gap_after(i):
        """Gap between leaf i and leaf i+1: room for an operator chip where their branches meet, else small."""
        a_, b_ = anc[leaves_dfs[i]], anc[leaves_dfs[i + 1]]
        j = next(j for j in range(min(len(a_), len(b_))) if a_[j] != b_[j])
        if chip_between(a_[j], b_[j]):
            return 24
        return 6 if j == len(a_) - 1 == len(b_) - 1 else 12

    leaves_dfs = []

    def dfs(k):
        if not nodes[k]["kids"]:
            leaves_dfs.append(k)
        for c in nodes[k]["kids"]:
            dfs(c)
    dfs(roots[0])
    gaps0 = [gap_after(i) for i in range(len(leaves_dfs) - 1)]
    # operator chips sit in the gap between sibling boxes; in a crowded tree they move onto the connector spine
    for fs, vs, minh, pad, spine in ((F_T if L <= 3 else F_D, F_T, 42, 16, False), (F_D, F_D, 34, 10, False),
                                     (F_D, F_D, 34, 10, True), (F_S, F_S, 28, 8, True)):
        gaps = [min(g, 8) for g in gaps0] if spine else list(gaps0)
        def box_h(nd):
            vw = (len(nd["val"]) * _cw(vs, True) + 10) if nd["val"] else 0
            return max(minh, _th(nd["lab"], bw - 20 - vw, fs, True) + pad)
        hts = {k: box_h(nodes[k]) for k in order}
        unit = max(hts[k] for k in leaves_dfs)  # one slot height for every leaf
        total = len(leaves_dfs) * unit + sum(gaps)
        if total <= h:
            break
    if total < h * 0.9 and gaps:  # a short tree spreads out to fill the area (gaps up to 2.5x)
        k_ = min(2.5, 1 + (h * 0.95 - total) / sum(gaps))
        gaps = [g * k_ for g in gaps]
    ypos, cursor = {}, [0.0]
    for i, k in enumerate(leaves_dfs):
        ypos[k] = cursor[0] + unit / 2
        cursor[0] += unit + (gaps[i] if i < len(gaps) else 0)

    def place(k):
        kids = nodes[k]["kids"]
        if kids:
            for c in kids:
                place(c)
            ypos[k] = (ypos[kids[0]] + ypos[kids[-1]]) / 2
    place(roots[0])
    H = max(ypos[k] for k in order) + unit / 2
    shapes, html = [], []
    fill_for = [(K.INK, K.PAPER), (K.MUTED, K.PAPER)]
    for k in order:
        nd, d = nodes[k], depth[k]
        # every box one height, as on the kept slides; a parent with several children may grow into their span
        span_k = ypos[nd["kids"][-1]] - ypos[nd["kids"][0]] if nd["kids"] else 0
        x, yc, bh = d * (bw + cg), ypos[k], max(unit, min(hts[k], span_k + unit))
        fill, tc = fill_for[d] if d < 2 else (K.LIGHT, K.INK)
        if nd["f"]:
            fill, tc = K.ACCENT, K.ON_ACCENT
        val = (f"<div style='flex:none;font-size:{vs}px;font-weight:700;margin-left:8px'>{esc(nd['val'])}</div>"
               if nd["val"] else "")
        html.append(_hbox(x, yc - bh / 2, bw, bh, fill,
                          f"<div style='font-size:{fs}px;line-height:{LH};font-weight:700'>{_rich(nd['lab'])}</div>{val}",
                          f"display:flex;align-items:center;justify-content:space-between;padding:0 10px;color:{tc}"))
        kids = nd["kids"]
        if kids:
            sx = x + bw + cg / 2
            shapes.append(_line(x + bw, yc, sx, yc, K.MUTED, 1.2))
            shapes.append(_line(sx, ypos[kids[0]], sx, ypos[kids[-1]], K.MUTED, 1.2))
            for j, c in enumerate(kids):
                shapes.append(_line(sx, ypos[c], x + bw + cg, ypos[c], K.MUTED, 1.2))
                op = chip_between(kids[j - 1], c) if j else None
                if j and op:  # the operator chip in the gap between this child and the one above (or on the spine)
                    py = (ypos[kids[j - 1]] + unit / 2 + ypos[c] - unit / 2) / 2 if not spine else \
                        (ypos[kids[j - 1]] + ypos[c]) / 2
                    px = x + bw + cg + bw / 2 if not spine else sx
                    shapes.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='9' fill='{K.PAPER}' stroke='{K.INK}' stroke-width='1.2'/>")
                    shapes.append(K.text(px, py + 5, op, F_T, K.INK, "middle", "bold"))
    return stage(_canvas(w, H, shapes, html), w, h)


# ------------------------------------------------------------------ hub and cycle: blocks left and right of a centre
def _side_blocks(blocks, x, wd, H, align):
    """Stack detail blocks in a column, evenly spaced; returns (html, shapes, anchor points (x, y) for leaders)."""
    k = len(blocks)
    slot = H / max(1, k)
    html, shapes, anchors = [], [], []
    for j, (lab, det, ic, fx, num, fd) in enumerate(blocks):
        y0 = j * slot
        iw = (ICON + 10) if ic else 0
        hl = _th(lab, wd - iw, F_T, True)
        est = max(hl, ICON if ic else 0) + 8 + _bh(det, wd, fd)
        top = y0 + max(0, (slot - est) / 2)
        rule_y = top + max(hl, ICON if ic else 0) + 4
        col = K.ACCENT if fx else K.INK
        shapes.append(_line(x, rule_y, x + wd, rule_y, col, 2))
        lx = x + (iw if align == "left" else 0)
        if ic:
            shapes.append(_icon(x if align == "left" else x + wd - ICON, rule_y - 4 - ICON, ICON, ic))
        html.append(_at(lx, rule_y - 4 - hl, wd - iw,
                        _label(lab, F_T, K.ACCENT_TEXT if fx else K.INK, 700, "left" if align == "left" else "right")))
        html.append(_at(x, rule_y + 6, wd, _detail(det, fd)))
        anchors.append((x + (0 if align == "left" else wd), rule_y))
    return html, shapes, anchors


def _ring_layout(n, mids):
    """Split blocks into a left and right column by the side of the centre their item sits on."""
    left, right = [], []
    for i in range(n):
        s = math.sin(math.radians(mids[i]))
        (right if s > 1e-6 or (abs(s) <= 1e-6 and len(right) <= len(left)) else left).append(i)
    left.sort(key=lambda i: -math.cos(math.radians(mids[i])))   # top first
    right.sort(key=lambda i: -math.cos(math.radians(mids[i])))
    return left, right


def _fit_fd(entries, cw, H, k):
    for fd in (F_D, 13, F_S):
        if all(_th(lab, cw - (ICON + 10 if ic else 0), F_T, True) + 8 + _bh(det, cw, fd) <= H / max(1, k) - 6
               for lab, det, ic, _ in entries):
            return fd
    return F_S


def hub(slide, w, h):
    """A centre with 3-8 spokes around it: the spokes are detail blocks left and right, joined to the centre.

      - center: Label | sub line | focal
      - spoke: Label | detail | detail | icon=name | focal
    """
    it = items(slide.get("visual"))
    center, spokes = None, []
    for role, parts, f in it:
        if role in ("center", "centre"):
            t, o, fx = _opts(parts, {"icon"}, f)
            center = (t[0] if t else "", t[1:], o.get("icon"), fx)
        elif role == "spoke":
            t, o, fx = _opts(parts, {"icon"}, f)
            if not t:
                raise SpecError("hub spoke needs a label")
            spokes.append((t[0], t[1:], o.get("icon"), fx))
    if not center or not center[0]:
        raise SpecError("hub needs a 'center: Label' line")
    n = len(spokes)
    if not 3 <= n <= 8:
        raise SpecError(f"hub needs 3-8 'spoke:' lines; got {n}")
    H = h
    R = min(H / 2 - 6, w * 0.15)
    lead = 40
    cw = (w - 2 * R - 2 * lead) / 2
    cx, cy = w / 2, H / 2
    k = math.ceil(n / 2)
    fd = _fit_fd(spokes, cw, H, k)
    idx = list(range(n))
    left, right = idx[k:][::-1], idx[:k]  # spokes run clockwise from top right; the left column reads top down
    shapes, html = [], []
    for side, ids in (("right", right), ("left", left)):
        blocks = [(spokes[i][0], spokes[i][1], spokes[i][2], spokes[i][3], i + 1, fd) for i in ids]
        x = w - cw if side == "right" else 0
        hh, ss, anchors = _side_blocks(blocks, x, cw, H, "left" if side == "right" else "right")
        html += hh
        shapes += ss
        for (ax, ay), i in zip(anchors, ids):
            ang = math.atan2(ay - cy, ax - cx)
            ex, ey = cx + (R + 2) * math.cos(ang), cy + (R + 2) * math.sin(ang)
            col = K.ACCENT if spokes[i][3] else K.GREY
            shapes.append(_line(ex, ey, ax, ay, col, 1.5))
            shapes.append(f"<circle cx='{ex:.1f}' cy='{ey:.1f}' r='4' fill='{col}'/>")
    lab, sub, ic, fx = center
    area = math.pi * R * R
    fill, tc = (K.ACCENT, K.ON_ACCENT) if fx and _accent_ok(area * 0.6) else (K.INK, K.PAPER)
    shapes.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{R:.1f}' fill='{fill}'/>")
    shapes.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{R + 8:.1f}' fill='none' stroke='{K.LIGHT}' stroke-width='1.5' stroke-dasharray='3 3'/>")
    iw = R * 1.5
    ll = _lines(lab, iw, F_T, True)
    sl = _lines(sub[0], iw, fd) if sub else []
    ih = (ICON + 6 if ic else 0) + len(ll) * F_T * LH + (len(sl) * fd * LH + 4 if sl else 0)
    ty = cy - ih / 2
    if ic:
        shapes.append(_icon(cx - ICON / 2, ty, ICON, ic))
        ty += ICON + 6
    shapes.append(_stext(cx, ty + len(ll) * F_T * LH / 2, ll, F_T, tc))
    if sl:
        shapes.append(_stext(cx, ty + len(ll) * F_T * LH + 4 + len(sl) * fd * LH / 2, sl, fd, tc, "middle", "normal"))
    return stage(_canvas(w, H, shapes, html), w, h)


def _arc(cx, cy, r, a0, a1, step=4):
    """Points along a circle from angle a0 to a1 (degrees, 0 = top, clockwise), sampled so the shape exports
    as one polygon."""
    k = max(2, int(abs(a1 - a0) / step) + 1)
    return [(cx + r * math.sin(math.radians(a0 + (a1 - a0) * j / (k - 1))),
             cy - r * math.cos(math.radians(a0 + (a1 - a0) * j / (k - 1)))) for j in range(k)]


def cycle(slide, w, h):
    """3-6 stages around a ring of arrow segments (a flywheel), with each stage's detail left or right.

      - center: Label                                optional text in the middle of the ring
      - stage: Label | detail | detail | icon=name | focal
    Stages run clockwise from the top."""
    it = items(slide.get("visual"))
    center, stages = None, []
    for role, parts, f in it:
        if role in ("center", "centre"):
            center = _opts(parts, set(), f)[0]
        elif role == "stage":
            t, o, fx = _opts(parts, {"icon"}, f)
            if not t:
                raise SpecError("cycle stage needs a label")
            stages.append((t[0], t[1:], o.get("icon"), fx))
    n = len(stages)
    if not 3 <= n <= 6:
        raise SpecError(f"cycle needs 3-6 'stage:' lines; got {n}")
    H = h
    R = min(H / 2 - 4, w * 0.17)
    t = max(30, R * 0.36)
    r = R - t
    rm = (R + r) / 2
    lead = 44
    cw = (w - 2 * R - 2 * lead) / 2
    cx, cy = w / 2, H / 2
    seg = 360 / n
    start = 0 if n % 2 == 0 else -seg / 2  # an odd ring starts with a stage straddling the top: blocks split evenly
    ga = math.degrees(8 / rm)    # gap between segments
    ta = math.degrees(t * 0.42 / rm)  # how far each arrow tip runs on
    mids = [start + seg * (i + 0.5) for i in range(n)]
    shapes, html = [], []
    for i, (lab, det, ic, fx) in enumerate(stages):
        a0 = start + seg * i + ga / 2
        a1 = start + seg * (i + 1) - ga / 2 - ta
        pts = _arc(cx, cy, R, a0, a1) + _arc(cx, cy, rm, a1 + ta, a1 + ta, 1)[:1] + _arc(cx, cy, r, a1, a0) \
            + _arc(cx, cy, rm, a0 + ta, a0 + ta, 1)[:1]
        fill, tc = _ramp(i, n)
        if fx:
            fill, tc = K.ACCENT, K.ON_ACCENT
        shapes.append(_poly(pts, fill))
        mx = cx + rm * math.sin(math.radians(mids[i] - ta / 2))
        my = cy - rm * math.cos(math.radians(mids[i] - ta / 2))
        shapes.append(K.text(mx, my + F_T * 0.36, str(i + 1), F_T, tc, "middle", "bold"))
    if center:
        iw = r * 1.6
        ch = sum(_th(x, iw, F_T, True) for x in center[:1])
        html.append(_at(cx - iw / 2, cy - ch / 2, iw, _label(center[0], F_T, K.INK, 700, "center")))
    left, right = _ring_layout(n, mids)
    k = max(len(left), len(right))
    fd = _fit_fd(stages, cw, H, k)
    for side, ids in (("right", right), ("left", left)):
        blocks = [(f"{i + 1}  {stages[i][0]}", stages[i][1], stages[i][2], stages[i][3], i + 1, fd) for i in ids]
        x = w - cw if side == "right" else 0
        hh, ss, anchors = _side_blocks(blocks, x, cw, H, "left" if side == "right" else "right")
        html += hh
        shapes += ss
        for (ax, ay), i in zip(anchors, ids):
            # start on the stage's own segment, at the point of its outer edge nearest the block (never across the ring)
            ex, ey = min(_arc(cx, cy, R + 6, start + seg * i + ga, start + seg * (i + 1) - ga - ta, 2),
                         key=lambda q: (q[0] - ax) ** 2 + (q[1] - ay) ** 2)
            col = K.ACCENT if stages[i][3] else K.GREY
            shapes.append(_line(ex, ey, ax + (-6 if side == "right" else 6), ay, col, 1.2))
    return stage(_canvas(w, H, shapes, html), w, h)

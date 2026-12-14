"""Shared slide-rendering helpers (HTML/SVG) for the renderer, the gallery and the bench. Stdlib only."""

import re
import math
import os
import shutil
import subprocess
import sys
import tempfile
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GALLERY = ROOT / "gallery"

INK, MUTED, GREY, LIGHT = "#1F2937", "#6B7280", "#C7CCD4", "#E5E7EB"
ACCENT, RED = "#1D4ED8", "#B91C1C"
ACCENT2 = "#0F766E"  # optional second hue (theme accent2)
SERIF = 'Georgia, "Times New Roman", serif'  # display serif (theme serif)
GOOD, WARN = "#15803D", "#CA8A04"  # status colours (theme good / warn)
# Theme tokens (render/theme.py rebinds all of these; defaults = board style)
SOFT, ON_ACCENT, ACCENT_TEXT, PAPER, BG = "#EEF2FF", "#FFFFFF", "#1D4ED8", "#FFFFFF", "#FFFFFF"
FONT, RADIUS, PALE_ACCENT = "Arial, Helvetica, sans-serif", 0, False
RAINBOW = ["#e6194b", "#3cb44b", "#ffe119", "#4363d8", "#f58231", "#911eb4", "#42d4f4"]

W, H = 800, 450  # slide panel, 16:9

def build_css():
    return f"""
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #F3F4F6; font-family: {FONT}; }}
.wrap {{ display: flex; gap: 40px; padding: 22px 40px 26px; }}
.lab {{ font-weight: 700; font-size: 13px; letter-spacing: .08em; margin-bottom: 8px; }}
.lab.b {{ color: {MUTED}; }} .lab.a {{ color: {ACCENT}; }}
.panel {{ width: {W}px; height: {H}px; position: relative; background: {BG};
          overflow: hidden; border: 1px solid #D1D5DB; }}
.good {{ font-family: {FONT}; color: {INK}; font-variant-numeric: tabular-nums; }}
.good .t {{ position: absolute; left: 36px; right: 36px; top: 26px;
            font-size: 22px; font-weight: 700; line-height: 1.25; }}
.good .tbadge {{ position: absolute; left: 36px; width: 26px; height: 26px; border: 2px solid {ACCENT}; border-radius: 50%;
                 box-sizing: border-box; color: {ACCENT}; font-size: 14px; font-weight: 700; line-height: 22px; text-align: center; }}
.good.on-band .tbadge {{ color: #FFFFFF; border-color: #FFFFFF; }}
.good .sub {{ display: block; font-size: 16px; font-weight: 400; line-height: 1.3; color: {MUTED}; margin-top: 6px; }}
.good .sub .ct {{ display: block; font-weight: 700; color: {INK}; margin-top: 4px; }}
.good .sub .un {{ display: block; font-size: 14px; color: {MUTED}; }}
.good .c {{ position: absolute; left: 36px; right: 36px; top: 112px; bottom: 44px; }}
.good .c > svg, .good .c > div > svg {{ display: block; }}  /* no inline descender gap under a full-height chart */
.good .src {{ position: absolute; left: 36px; right: 60px; bottom: 16px; font-size: 10px; line-height: 1.25; text-wrap: balance; color: {MUTED}; }}  /* stops short of the page number; a long source wraps upward */
.good .trk {{ position: absolute; left: 36px; top: 22px; font-size: 11px; font-weight: 700; letter-spacing: .06em;
             text-transform: uppercase; color: {ACCENT_TEXT}; }}
.good .trk-tabs {{ display: flex; gap: 2px; letter-spacing: 0; text-transform: none; }}
.good .trk-tabs .tab {{ padding: 2px 9px; background: #FFFFFF; border: 1px solid {LIGHT}; color: {INK}; font-weight: 400; }}
.good .trk-tabs .tab.on {{ background: {ACCENT}; border-color: {ACCENT}; color: #FFFFFF; font-weight: 700; }}
.good .trk-pills .tab {{ border-radius: 999px; border-color: {LIGHT}; }}
.good .trk-pills .tab.on {{ background: {SOFT}; border-color: {SOFT}; color: {ACCENT_TEXT}; }}
.good .trk.trk-r {{ left: auto; right: 36px; top: 8px; text-align: right; }}
.good .stamp {{ position: absolute; right: 36px; top: 8px; font-size: 10px; font-weight: 700; padding: 2px 7px;
               border: 1px solid {INK}; color: {INK}; background: {BG}; }}
.good .note {{ margin-bottom: 2px; }}
.good .tband {{ position: absolute; left: 0; right: 0; top: 0; }}
.good .t[data-light] {{ font-weight: 400; }}
.good.t-small .t {{ font-size: 18px; }}
.good.no-pg .pg {{ display: none; }}
.good.src-band .src {{ bottom: 13px; }}
.good .fnotes {{ position: absolute; left: 36px; right: 36px; bottom: 48px; font-size: 10px; line-height: 1.25; color: {MUTED}; }}
.good .ftr {{ position: absolute; left: 36px; right: 60px; bottom: 5px; font-size: 9px; color: {MUTED}; white-space: nowrap; overflow: hidden; }}
.good.has-ftr .src {{ bottom: 20px; }}
.good.has-ftr .pg {{ bottom: 5px; }}
.good .srcband {{ position: absolute; left: 0; right: 0; bottom: 0; height: 40px; }}
.good.src-band .src, .good.src-band .pg {{ color: {INK}; }}
.good .trule {{ position: absolute; left: 36px; right: 36px; height: 2px; }}
.good.on-band .t, .good.on-band .t .sub, .good.on-band .t .ct, .good.on-band .t .un, .good.on-band .trk, .good.on-band .stamp {{ color: {ON_ACCENT}; border-color: {ON_ACCENT}; }}
.good .src.sm {{ font-size: 9px; line-height: 1.2; }}
.good .pg {{ position: absolute; right: 36px; bottom: 16px; font-size: 10px; color: {MUTED}; }}
.box {{ border-top: 3px solid {GREY}; padding-top: 10px; }}
.box.hl {{ border-top-color: {ACCENT}; }}
.big {{ font-size: 34px; font-weight: 700; line-height: 1.1; }}
.big.hl {{ color: {ACCENT_TEXT}; }}
.small {{ font-size: 13px; line-height: 1.4; color: {INK}; margin-top: 6px; }}
"""


CSS = build_css()


# ---------------------------------------------------------------- helpers
def page(before, after):
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
            f"<div class='wrap'><div><div class='lab b'>✗ BEFORE</div>{before}</div>"
            f"<div><div class='lab a'>✓ AFTER</div>{after}</div></div></body></html>")



def _sup(html):
    """{sup:1} in a footnote: a superscript marker."""
    return re.sub(r"\{sup:(.+?)\}", r"<sup style='font-size:0.7em'>\1</sup>", html)


def _lab(part, i, plain=False):
    """A footnote line: a leading 'Label:' (Note:, SLA:, Sources:) or 'Notes.' / 'Source.' set in bold; the first
    unlabelled line gets 'Note:'. plain (footnote-style: plain): printed as written, no bold and no added label."""
    if plain:
        return _sup(esc(part))
    m = re.match(r"^([A-Z][A-Za-z ]{0,18}):\s*(.*)$", part) or re.match(r"^(Notes?|Sources?)(\.)\s*(.*)$", part)
    if m and m.lastindex == 3:  # 'Notes.' as the original prints it
        return f"<b>{esc(m.group(1))}.</b> {_sup(esc(m.group(3)))}"
    if m:
        return f"<b>{esc(m.group(1))}:</b> {_sup(esc(m.group(2)))}"
    numbered = part[:1] in "¹²³⁴⁵*†" or re.match(r"^(\d{1,2}[.)]\s|\{sup:)", part)  # a numbered footnote keeps its own number
    return _sup(esc(part)) if i or numbered else f"<b>Note:</b> {_sup(esc(part))}"

def good(title, content, source, pg, sub="", top=None, tracker="", footnote="", stamp="", title_style="", source_style="", title_runs="", title_size="", page_number="", title_weight="", footer="", footnote_style="", title_badge="", tracker_align="", tracker_style=""):
    if " | " in sub:  # chart header: chart title (bold, ink) over its units line (muted)
        ct, unit = sub.split(" | ", 1)
        sub_html = f"<span class='sub'><b class='ct'>{esc(ct)}</b><span class='un'>{esc(unit)}</span></span>"
    else:
        sub_html = f"<span class='sub'>{esc(sub)}</span>" if sub else ""
    top_css = f" style='top:{top}px'" if top and top != 112 else ""
    # frame extras the kept slides use (vault/DEVICES.md): a small section label over the title, a status stamp
    # ('Illustrative') at the top right, and a 'Note:' line (sample sizes, method) of its own above the source
    trk = f"<div class='trk'>{esc(tracker)}</div>" if tracker else ""
    if tracker and (tracker_style or "").strip().lower() in ("tab", "pill"):
        # tracker-style: tab = the label as a filled tab; 'a | [b] | c' = a row of section tabs, the bracketed one current
        tabs = [t_.strip() for t_ in tracker.split(" | ") if t_.strip()]
        if len(tabs) == 1:
            tabs = [f"[{tabs[0].strip('[]')}]"]
        trk = f"<div class='trk trk-tabs{' trk-pills' if tracker_style.strip().lower() == 'pill' else ''}'>" + "".join(
            f"<span class='tab{' on' if t_.startswith('[') else ''}'>{esc(t_.strip('[]'))}</span>" for t_ in tabs) + "</div>"
    if tracker and (tracker_align or "").strip().lower() == "right":  # the section label in the top-right corner
        trk = trk.replace("<div class='trk", "<div class='trk trk-r", 1)
    stp = f"<div class='stamp'>{esc(stamp)}</div>" if stamp else ""
    t_css = " style='top:44px'" if tracker and "trk-r" not in trk else ""
    # 'Note: x | ¹ y | ² z': each part its own line (a note, then numbered footnotes), as kept slides set them
    plain_fn = (footnote_style or "").strip().lower() == "plain"  # plain keeps a printed 'Note:' as written
    parts = [p_.strip() for p_ in (footnote if plain_fn else footnote.removeprefix("Note:")).split(" | ") if p_.strip()] if footnote else []
    note = "".join(f"<div class='note'>{_lab(p_, i, plain_fn)}</div>"
                   for i, p_ in enumerate(parts))
    # the source keeps the label the original prints ('Sources:', 'Source.'), else 'Source:'
    sm = re.match(r"^(Sources?)([:.])\s*(.*)$", source or "", re.S)
    src_lab, source = (f"{sm.group(1)}{sm.group(2)}", sm.group(3)) if sm else ("Source:", source)
    src_html = (f"<div class='src'><div class='note'><b>{src_lab}</b> {esc(source)}</div>{note}</div>" if source else f"<div class='src'>{note}</div>")
    # title-style: band = a full-width dark band behind the title (kept slides' dark header); rule = a thin accent rule
    # under it. Both are plain boxes, so they stay editable shapes on export.
    ts, deco, cls = (title_style or "").strip().lower(), "", ""
    if ts == "soft":  # a light-grey band behind the title, ink text (kept slides' pale header)
        deco, cls = f"<div class='tband' style='height:{(top or 112) - 14}px;background:{LIGHT}'></div>", " on-soft"
        t_css += f" data-bg='{LIGHT}'"
    if ts not in ("", "band", "rule", "band+rule", "soft"):
        import sys
        print(f"  TITLE-STYLE IGNORED: '{ts}' (band or rule)", file=sys.stderr)
    if ts in ("band", "band+rule"):
        deco, cls = f"<div class='tband' style='height:{(top or 112) - 14}px;background:{INK}'></div>", " on-band"
        if ts == "band+rule":  # a bright accent rule along the band's foot
            deco += f"<div class='trule' style='top:{(top or 112) - 14}px;left:0;right:0;height:3px;background:{ACCENT}'></div>"
    elif ts == "rule":
        deco = f"<div class='trule' style='top:{(top or 112) - 12}px;background:{ACCENT}'></div>"
    if ts in ("band", "band+rule"):  # the band is a separate shape: tell the contrast lint what the header text sits on
        if "trk-tabs" not in trk:
            trk = re.sub(r"<div class='(trk[^']*)'>", rf"<div class='\1' data-bg='{INK}'>", trk, count=1)
        stp = stp.replace("<div class='stamp'>", f"<div class='stamp' data-bg='{INK}'>")
        t_css += f" data-bg='{INK}'"
    # source-style: band = a light tinted strip across the slide foot carrying the source and page number
    if (source_style or "").strip().lower() == "band":
        deco += f"<div class='srcband' style='background:{SOFT}'></div>"
        cls += " src-band"
        src_in = f"<div class='note'><b>{src_lab}</b> {esc(source)}</div>" if source else ""
        src_html = (f"<div class='fnotes'>{note}</div>" if note else "") + f"<div class='src' data-bg='{SOFT}'>{src_in}</div>"
    # a title with **bold** runs is set light, its runs bold; {muted:...} greys a clause (kept slides' two-tone titles)
    t_html = esc(title)
    if title_runs or "{muted:" in title or "{accent:" in title:
        t_html = re.sub(r"\*\*(.+?)\*\*", r"<b style='font-weight:700'>\1</b>", esc(title_runs or title))
        t_html = re.sub(r"\{muted:(.+?)\}", rf"<span style='color:{MUTED}'>\1</span>", t_html)
        # {accent:...}: a lead-in in the accent ('HR transformation |' before the claim), as kept slides set one
        acc = ACCENT_TEXT
        if ts in ("band", "band+rule"):  # on the dark title band the accent is lightened until it reads (4.5:1)
            import canvas as _cv
            acc = _cv._tint_on_dark()
        t_html = re.sub(r"\{accent:(.+?)\}", rf"<span style='color:{acc}'>\1</span>", t_html)
        if title_runs:
            t_css += " data-light='1'"
    if (title_weight or "").strip().lower() == "light" and "data-light" not in t_css:  # a fully light title
        t_css += " data-light='1'"
    if (title_size or "").strip().lower() == "small":
        cls += " t-small"
    pn = (page_number or "").strip().lower()
    if pn in ("off", "none", "no"):
        cls += " no-pg"
    elif pn.isdigit():  # the original's own page number
        pg = pn
    if footer:  # the original's running footer (report name, firm, date), small along the slide foot
        deco += f"<div class='ftr'>{esc(footer)}</div>"
        cls += " has-ftr"
    if title_badge:  # a circled step number or letter before the title (kept slides' 'section 6' / 'A' marker)
        ttop = 44 if tracker else 26
        bg_ = f" data-bg='{INK}'" if ts in ("band", "band+rule") else ""
        deco += (f"<div class='tbadge'{bg_} style='top:{ttop + 1}px'>{esc(title_badge.strip()[:3])}</div>")
        t_css = (t_css.replace("style='", "style='left:72px;", 1) if "style='" in t_css else t_css + " style='left:72px'")
    return (f"<div class='panel good{cls}'>{deco}{trk}{stp}<div class='t'{t_css}>{t_html}{sub_html}</div>"
            f"<div class='c'{top_css}>{content}</div>{src_html}"
            f"<div class='pg'>{pg}</div></div>")


def bad(inner, style=""):
    return f"<div class='panel' style='{style}'>{inner}</div>"


def svg(w, h, body):
    return f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' font-family=\"{FONT}\">{body}</svg>"


def text(x, y, s, size=12, fill=None, anchor="start", weight="normal", extra=""):
    fill = INK if fill is None else (ACCENT_TEXT if fill == ACCENT else fill)
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' "
            f"text-anchor='{anchor}' font-weight='{weight}' {extra}>{esc(str(s))}</text>")


def hbar(items, w, h, fmt, label_w=None, colors=None, zero_line=False, size=16):
    """items: (label, value, highlight). Supports negatives (variance bars)."""
    n = len(items)
    vals = [v for _, v, _ in items]
    size = min(size, max(11, int(h / n * 0.74)))  # many thin rows: smaller type, so a label never spills into the next row
    if label_w is None:  # sized to the longest label at this type size
        label_w = min(0.34 * w, max(len(str(l)) for l, _, _ in items) * size * 0.55 + 8)
    lo, hi = min(0, min(vals)), max(0, max(vals))
    plot_w = w - label_w - 80
    scale = plot_w / (hi - lo)
    x0 = label_w + (-lo) * scale + 12
    row = h / n
    bh = min(row * (0.74 if row < 30 else 0.6), 46)
    out = []
    for i, (lab, v, hl) in enumerate(items):
        y = i * row + (row - bh) / 2
        if colors:
            col = colors[i]
        else:
            col = (RED if v < 0 else ACCENT) if hl else GREY
        x = x0 if v >= 0 else x0 + v * scale
        out.append(f"<rect x='{x:.1f}' y='{y:.1f}' width='{abs(v) * scale:.1f}' height='{bh:.1f}' fill='{col}'/>")
        ls = _wrap_px(str(lab), label_w - 4, size)  # a label longer than its column wraps instead of running off the slide
        for j, ln in enumerate(ls):
            out.append(text(label_w, y + bh / 2 + size * 0.36 + (j - (len(ls) - 1) / 2) * (size * 1.2), ln, size, INK, "end",
                            "bold" if hl else "normal"))
        if v >= 0:
            out.append(text(x0 + v * scale + 8, y + bh / 2 + size * 0.36, fmt(v), size, col if hl else INK,
                            "start", "bold" if hl else "normal"))
        elif abs(v) * scale >= len(fmt(v)) * size * 0.55 + 14 and bh >= size + 2:  # inside the bar, so it can't collide with the category label
            out.append(text(x + 8, y + bh / 2 + size * 0.36, fmt(v), size, ON_ACCENT, "start", "bold"))
        else:  # too short to hold it: just right of the zero line, where this row has no bar
            out.append(text(x0 + 8, y + bh / 2 + size * 0.36, fmt(v), size, RED, "start", "bold"))
    if zero_line:
        out.append(f"<line x1='{x0:.1f}' x2='{x0:.1f}' y1='0' y2='{h}' stroke='{MUTED}' stroke-width='1'/>")
    return svg(w, h, "".join(out))


def _wrap_px(s, width, size):
    """Word wrap to a pixel width (Arial estimate, 0.55em per glyph); a slash is a break point too."""
    import re
    lines, cur = [], ""
    for wd in re.sub(r"/(?=\S)", "/ ", s).split():
        sep = "" if cur.endswith("/") else " "
        if cur and (len(cur) + len(sep) + len(wd)) * size * 0.55 > width:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + sep + wd) if cur else wd
    return lines + [cur]


def place_labels(vals, X, Y, fmt, w, bottom, zero=None, keep_out=None):
    """Value labels for a line's points, each at the first candidate spot that clears the other labels, the line,
    the zero line, the series name and the chart edges. The first candidate follows the line's shape (up-left on a
    climb, up-right on a fall, above a peak, below a dip); a label never sits on the wrong side of zero, where a
    positive value would read as negative. Returns (x, baseline_y, anchor, text) per point."""
    n, pts = len(vals), [(X(i), Y(v)) for i, v in enumerate(vals)]
    placed = [keep_out] if keep_out else []

    def box(x, y, anc, lw):
        x0 = x - lw if anc == "end" else x - lw / 2 if anc == "middle" else x
        return (x0, y - 14, x0 + lw, y + 4)

    def on_line(b):
        return any(b[0] - 2 <= x1 + (x2 - x1) * t / 12 <= b[2] + 2 and b[1] - 2 <= y1 + (y2 - y1) * t / 12 <= b[3] + 2
                   for (x1, y1), (x2, y2) in zip(pts, pts[1:]) for t in range(13))

    def cost(b, v, i):  # worst first: misread sign, cut off, on another label, read as a neighbour's, touching the line
        cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        d = lambda p: math.hypot(cx - p[0], cy - p[1])
        c = 5 * any(d(p) < d(pts[i]) - 2 for j, p in enumerate(pts) if j != i)
        if zero is not None:
            c += 40 * ((v >= 0 and b[3] > zero + 2) or (v < 0 and b[1] < zero - 2)) + 6 * (b[1] - 1 <= zero <= b[3] + 1)
        c += 20 * (b[0] < 0 or b[2] > w or b[1] < 0 or b[3] > bottom)
        c += 10 * any(not (b[2] < p[0] - 4 or b[0] > p[2] + 4 or b[3] <= p[1] or b[1] >= p[3]) for p in placed)
        return c + 3 * on_line(b)

    out = []
    for i, v in enumerate(vals):
        a, b_ = v - (vals[i - 1] if i else v), (vals[i + 1] if i < n - 1 else v) - v
        s, lw, x0, y0 = fmt(v), len(fmt(v)) * 16 * 0.55, X(i), Y(v)
        if i == 0 and b_:  # the first point: beside it, on the side away from the line
            first = (x0 + 10, y0 - 4, "start") if b_ > 0 else (x0 - 4, y0 - 12, "start")
        elif a > 0 and b_ > 0:
            first = (x0 - 8, y0 - 6, "end")
        elif a < 0 and b_ < 0:
            first = (x0 + 8, y0 - 6, "start")
        elif a <= 0 and b_ >= 0 and (a or b_):
            first = (x0, y0 + 26, "middle")
        else:
            first = (x0, y0 - 12, "middle")
        cands = [first, (x0, y0 - 12, "middle"), (x0, y0 + 26, "middle"), (x0 - 8, y0 - 6, "end"), (x0 + 8, y0 - 6, "start"),
                 (x0 - 8, y0 + 22, "end"), (x0 + 8, y0 + 22, "start"), (x0 + 10, y0 + 6, "start"), (x0 - 10, y0 + 6, "end"),
                 (x0, y0 - 32, "middle"), (x0, y0 + 46, "middle")]  # a second row, 20px off the first
        best = min(cands, key=lambda c: (cost(box(*c, lw), v, i), cands.index(c)))
        placed.append(box(*best, lw))
        out.append((*best, s))
    return out


def line_chart(series, labels, w, h, lo, hi, end_labels=True, pad_r=150, grid=None, markers=False,
               point_labels=False, fmt=str, axis_labels=None):
    """series: (name, values, color, width, label_bold)."""
    if end_labels and pad_r == 150:  # room for the longest series name at 16px, not a fixed 150
        pad_r = min(0.4 * w, max(len(s[0]) for s in series) * 16 * 0.55 + 16)
    left, bottom = 52 if axis_labels else 16, 30
    if point_labels:  # the first point's value label and x label are centred on it: keep both inside the chart
        left = max(left, max(len(fmt(s[1][0])) for s in series) * 9 * 0.55 + 6, len(str(labels[0])) * 16 * 0.3 + 4)
    top_ = 26 if point_labels else 10
    if point_labels:  # labels wider than the gap between points: headroom for a second row, so they can alternate
        lab_w = max(len(fmt(v)) for s in series for v in s[1]) * 16 * 0.55
        if lab_w > (w - left - pad_r) / max(len(labels) - 1, 1) - 6:
            top_ = 46
    pw, ph = w - left - pad_r, h - bottom - top_
    n = len(labels)
    X = lambda i: left + i * pw / (n - 1)
    Y = lambda v: top_ + ph - (v - lo) / (hi - lo) * ph
    out = []
    if grid:
        for g in grid:
            out.append(f"<line x1='{left}' x2='{left + pw}' y1='{Y(g):.1f}' y2='{Y(g):.1f}' stroke='#9CA3AF' stroke-width='1'/>")
            out.append(text(left - 6, Y(g) + 5, axis_labels(g), 16, INK, "end"))
    out.append(f"<line x1='{left}' x2='{left + pw}' y1='{top_ + ph}' y2='{top_ + ph}' stroke='{MUTED}'/>")
    if lo < 0 < hi:  # values on both sides of zero: draw the zero line so the crossing point shows
        out.append(f"<line x1='{left}' x2='{left + pw}' y1='{Y(0):.1f}' y2='{Y(0):.1f}' stroke='{INK}' stroke-dasharray='4,3'/>")
        out.append(text(left + pw + 6, Y(0) + 5, fmt(0), 14, MUTED, "start"))
    step = max(1, math.ceil(len(labels) * max(len(str(l)) for l in labels) * 9 / max(pw, 1)))  # thin x labels if crowded
    for i, lab in enumerate(labels):
        if i % step == 0 or i == n - 1:
            out.append(text(X(i), h - 8, lab, 16, MUTED, "middle"))
    ends = spread([Y(s[1][-1]) + 6 for s in series], 20)
    for k, (name, vals, col, sw, bold) in enumerate(series):
        pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vals))
        out.append(f"<polyline points='{pts}' fill='none' stroke='{col}' stroke-width='{sw}' stroke-linejoin='round'/>")
        if markers:
            for i, v in enumerate(vals):
                out.append(f"<circle cx='{X(i):.1f}' cy='{Y(v):.1f}' r='4' fill='{col}' stroke='{PAPER}'/>")
        if point_labels:  # each label goes where nothing else is (see place_labels)
            name_box = (X(n - 1) + 10, ends[k] - 14, X(n - 1) + 10 + len(name) * 16 * 0.55, ends[k] + 4) if end_labels else None
            zero = Y(0) if lo < 0 < hi else None
            for x, y, anc, s in place_labels(vals, X, Y, fmt, w, top_ + ph, zero, name_box):
                out.append(text(x, y, s, 16, INK, anc))
        if end_labels:
            out.append(text(X(n - 1) + 10, ends[k], name, 16, col if bold else MUTED,
                            "start", "bold" if bold else "normal"))
    return svg(w, h, "".join(out)), X, Y


def columns(items, w, h, fmt, top_pad=22, bottom=24, col_w=0.55):
    """items: (label, value, highlight). Bars start at zero."""
    n = len(items)
    hi = max(v for _, v, _ in items)
    ph = h - top_pad - bottom
    slot = w / n
    out = []
    for i, (lab, v, hl) in enumerate(items):
        bw = slot * col_w
        x = i * slot + (slot - bw) / 2
        bh_ = v / hi * ph
        y = top_pad + ph - bh_
        col = ACCENT if hl else GREY
        out.append(f"<rect x='{x:.1f}' y='{y:.1f}' width='{bw:.1f}' height='{bh_:.1f}' fill='{col}'/>")
        out.append(text(x + bw / 2, y - 6, fmt(v), 12, col if hl else INK, "middle", "bold" if hl else "normal"))
        out.append(text(x + bw / 2, h - 7, lab, 11, MUTED, "middle"))
    out.append(f"<line x1='0' x2='{w}' y1='{top_pad + ph}' y2='{top_pad + ph}' stroke='{MUTED}'/>")
    return svg(w, h, "".join(out))


def waterfall(deltas, total_label, w, h, fmt):
    """deltas: (label, value, highlight); starts at zero, ends with a total bar."""
    total = sum(v for _, v, _ in deltas)
    n = len(deltas) + 1
    top, bottom = 24, 34
    ph = h - top - bottom
    Y = lambda v: top + ph - v / total * ph
    slot = w / n
    bw = slot * 0.6
    out, run = [], 0.0
    for i, (lab, v, hl) in enumerate(deltas):
        x = i * slot + (slot - bw) / 2
        col = ACCENT if hl else GREY
        out.append(f"<rect x='{x:.1f}' y='{Y(run + v):.1f}' width='{bw:.1f}' height='{Y(run) - Y(run + v):.1f}' fill='{col}'/>")
        out.append(text(x + bw / 2, Y(run + v) - 6, fmt(v), 12, col if hl else INK, "middle", "bold" if hl else "normal"))
        out.append(text(x + bw / 2, h - 18, lab, 11, INK, "middle", "bold" if hl else "normal"))
        nx = (i + 1) * slot + (slot - bw) / 2
        run += v
        out.append(f"<line x1='{x + bw:.1f}' x2='{nx:.1f}' y1='{Y(run):.1f}' y2='{Y(run):.1f}' stroke='{MUTED}' stroke-dasharray='3,3'/>")
    x = (n - 1) * slot + (slot - bw) / 2
    out.append(f"<rect x='{x:.1f}' y='{Y(total):.1f}' width='{bw:.1f}' height='{Y(0) - Y(total):.1f}' fill='{INK}'/>")
    out.append(text(x + bw / 2, Y(total) - 6, fmt(total), 12, INK, "middle", "bold"))
    out.append(text(x + bw / 2, h - 18, total_label, 11, INK, "middle", "bold"))
    out.append(f"<line x1='0' x2='{w}' y1='{Y(0):.1f}' y2='{Y(0):.1f}' stroke='{MUTED}'/>")
    return svg(w, h, "".join(out))


def slope(items, left_lab, right_lab, w, h, lo, hi, fmt):
    """items: (label, start, end, highlight)."""
    size = 16
    cw_ = lambda s_: len(s_) * size * 0.55
    lw = max(cw_(f"{fmt(b)}  {lab}") for lab, _, b, _ in items) + 14   # right labels: value then name
    names_left = w - 2 * lw > 150                                      # room for names on the left too?
    lwl = max(cw_(f"{lab}  {fmt(a)}" if names_left else fmt(a)) for lab, a, _, _ in items) + 14
    x1, x2 = lwl, w - lw
    Y = lambda v: 34 + (hi - v) / (hi - lo) * (h - 54)
    out = [text(x1, 16, left_lab, size, MUTED, "middle", "bold"), text(x2, 16, right_lab, size, MUTED, "middle", "bold")]
    ly = spread([Y(a) + 6 for _, a, _, _ in items], 21, 40, h - 4)  # kept inside the box: never clipped at the bottom
    ry = spread([Y(b) + 6 for _, _, b, _ in items], 21, 40, h - 4)
    for k, (lab, a, b, hl) in enumerate(items):
        col = ACCENT if hl else GREY
        sw = 4 if hl else 2.5
        out.append(f"<line x1='{x1}' x2='{x2}' y1='{Y(a):.1f}' y2='{Y(b):.1f}' stroke='{col}' stroke-width='{sw}'/>")
        for x, v in ((x1, a), (x2, b)):
            out.append(f"<circle cx='{x}' cy='{Y(v):.1f}' r='5' fill='{col}'/>")
        wt = "bold" if hl else "normal"
        out.append(text(x1 - 12, ly[k], f"{lab}  {fmt(a)}" if names_left else fmt(a), size, col if hl else INK, "end", wt))
        out.append(text(x2 + 12, ry[k], f"{fmt(b)}  {lab}", size, col if hl else INK, "start", wt))
    return svg(w, h, "".join(out))


def pie3d(items, w, h):
    """Deliberately bad: tilted '3D' pie with rainbow colours and a legend."""
    cx, cy, r = w * 0.36, h * 0.5, min(w, h) * 0.42
    out = [f"<g transform='translate(0,{cy * 0.35:.1f}) scale(1,0.65)'>"]
    out.append(f"<ellipse cx='{cx}' cy='{cy + 22}' rx='{r}' ry='{r}' fill='#555'/>")
    a0, total = -math.pi / 2, sum(v for _, v in items)
    for i, (lab, v) in enumerate(items):
        a1 = a0 + v / total * 2 * math.pi
        large = 1 if a1 - a0 > math.pi else 0
        p0 = (cx + r * math.cos(a0), cy + r * math.sin(a0))
        p1 = (cx + r * math.cos(a1), cy + r * math.sin(a1))
        out.append(f"<path d='M{cx},{cy} L{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 {large} 1 {p1[0]:.1f},{p1[1]:.1f} Z' "
                   f"fill='{RAINBOW[i % len(RAINBOW)]}' stroke='{PAPER}' stroke-width='2'/>")
        mid = (a0 + a1) / 2
        out.append(text(cx + r * 0.62 * math.cos(mid), cy + r * 0.62 * math.sin(mid) + 5, f"{v}%", 15, "#000", "middle", "bold"))
        a0 = a1
    out.append("</g>")
    for i, (lab, _) in enumerate(items):
        y = 70 + i * 26
        out.append(f"<rect x='{w * 0.74}' y='{y - 11}' width='14' height='14' fill='{RAINBOW[i % len(RAINBOW)]}'/>")
        out.append(text(w * 0.74 + 22, y + 1, lab, 13, "#000"))
    return svg(w, h, "".join(out))


def spread(ys, gap=15, lo=None, hi=None):
    """Nudge label y positions apart so none are closer than `gap`. Returns list in input order.
    With lo/hi, labels pushed past the bottom are pushed back up, and if they still don't fit the gap shrinks:
    a label is never moved out of the box."""
    order = sorted(range(len(ys)), key=lambda i: ys[i])
    if hi is not None and lo is not None and len(order) > 1:
        gap = min(gap, (hi - lo) / (len(order) - 1))
    out = list(ys)
    for k in range(1, len(order)):
        a, b = order[k - 1], order[k]
        if out[b] - out[a] < gap:
            out[b] = out[a] + gap
    if hi is not None and order and out[order[-1]] > hi:
        out[order[-1]] = hi
        for k in range(len(order) - 2, -1, -1):
            a, b = order[k], order[k + 1]
            out[a] = min(out[a], out[b] - gap)
    if lo is not None:
        for i in order:
            out[i] = max(out[i], lo)
    return out


M = lambda v: f"${v:.1f}M"
P = lambda v: f"{v:g}%"


def find_chrome():
    for c in [os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")]:
        if c and Path(c).exists():
            return c
    sys.exit("Chrome/Chromium not found. Set CHROME=/path/to/chrome")




def screenshot(html, out_png, chrome=None, width=1720, height=530, scale=2):
    """Render an HTML string to PNG with headless Chrome."""
    import tempfile
    chrome = chrome or find_chrome()
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    f"--force-device-scale-factor={scale}", f"--window-size={width},{height}",
                    f"--screenshot={out_png}", Path(f.name).as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


# ---------------------------------------------------------------- shared drawing pieces for vault devices (Dec 2026)
def icon_slot(x, y, size, name="", shape="square", fill=None, stroke=None, ink=None):
    """A placeholder where the original slide has an icon: a pale rounded square with the icon's name, drawn from
    plain shapes so PowerPoint/Canva show it as an editable box. A later 'add visuals' step swaps in real icons."""
    r = size / 2 if shape == "circle" else size * 0.18  # circle: the round icon badges kept slides use
    lab = esc(str(name))[:14]
    fs = max(9, min(12, size * 0.22))
    if lab:  # the label fits inside the slot (a circle has less room across): shrink it rather than spill out
        room = size * (0.72 if shape == "circle" else 0.86)
        fs = min(fs, room / (0.56 * len(str(name)[:14])))
        if fs < 7:  # too long even small: keep 7px and cut the label (the full name stays in data-icon)
            fs, keep = 7, max(1, int(room / (0.56 * 7)) - 1)
            lab = esc(str(name)[:keep]) + "…"
    return (f"<g class='icon-slot' data-icon='{esc(str(name))}'><rect x='{x:.1f}' y='{y:.1f}' width='{size:.1f}' height='{size:.1f}' rx='{r:.1f}' "
            f"fill='{fill or SOFT}' stroke='{stroke or ACCENT}' stroke-width='1.2' stroke-dasharray='3 2'/>"
            + (f"<text x='{x + size / 2:.1f}' y='{y + size / 2 + fs * 0.35:.1f}' font-size='{fs:.0f}' fill='{ink or ACCENT_TEXT}' "
               f"text-anchor='middle'>{lab}</text>" if lab else "") + "</g>")


def icon_slot_html(size=36, name=""):
    """The same placeholder as an inline HTML block (for patterns laid out with HTML, not SVG)."""
    return svg(size, size, icon_slot(0.6, 0.6, size - 1.2, name))


def arrow(x1, y1, x2, y2, color=None, width=1.6, head=7, dash=""):
    """A straight arrow drawn as a line plus a filled triangle head (no SVG markers: they don't survive the
    PowerPoint export), so it stays an editable line and shape."""
    color = color or MUTED
    import math as _m
    ang = _m.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * _m.cos(ang), y2 - head * _m.sin(ang)
    px, py = head * 0.55 * _m.sin(ang), -head * 0.55 * _m.cos(ang)
    d = f" stroke-dasharray='{dash}'" if dash else ""
    return (f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{bx:.1f}' y2='{by:.1f}' stroke='{color}' stroke-width='{width}'{d}/>"
            f"<polygon points='{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}' fill='{color}'/>")


def elbow_arrow(pts, color=None, width=1.6, head=7):
    """An arrow through a list of points (an elbow connector): a polyline, then the head on the last leg."""
    color = color or MUTED
    body = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts[:-1])
    (ax, ay), (bx, by) = pts[-2], pts[-1]
    return (f"<polyline points='{body} {ax:.1f},{ay:.1f}' fill='none' stroke='{color}' stroke-width='{width}'/>"
            + arrow(ax, ay, bx, by, color, width, head))

"""One renderer per visual pattern. Each takes the parsed slide and returns HTML for the content area.

The renderer draws only what the spec states. Annotations (diff, cagr, total) are recomputed from the
data and must match the stated label, or the slide fails to render (SpecError) instead of misleading.
"""
import base64
import math
import re
import sys
from pathlib import Path
from html import escape as esc

from slidekit import ACCENT, GREY, INK, LIGHT, MUTED, RED, hbar, line_chart, slope, svg, text  # noqa: F401
from slidekit import ACCENT_TEXT, BG, FONT, ON_ACCENT, PAPER, PALE_ACCENT, RADIUS  # noqa: F401  (theme.apply rebinds)
from spec import split_list, SpecError, chart_data, items, num

CW, CH = 728, 290      # content area of an 800x450 slide (render_deck passes a smaller h under a tall header)
SIDE_W, GAP = 244, 28  # optional side panel (chart left, short points right)
# Type scale, the same on every slide (board style: modest, consistent; nothing on the slide under 16px but the source)
F_BODY, F_HEAD, F_KEY, F_STAT = 16, 20, 28, 44
CHAR = 0.5             # average Arial glyph width in em, for sizing label columns from text length


def tw(s, size=F_BODY, bold=False):
    """Estimated width in px of a one-line string."""
    return len(str(s)) * size * (CHAR + (0.05 if bold else 0))


def stage(inner, w, h, justify="safe center", gap=0):
    """The composed block: content centred (optically, a touch high) in the full content area, so whitespace sits
    above and below instead of pooling at the bottom, with the gap under the title capped at TOP_CAP.
    A too-tall block never spills up into the title."""
    # Optical centre: the free space splits 1 : 1.35 (a touch above true centre) and the space under the title is
    # capped at TOP_CAP, so a small block on a sparse slide doesn't float far from its title; the rest of the free
    # space goes below. Both spacers shrink to zero first, so a too-tall block still runs down (never up), as 'safe' did.
    # min-height, and a block that never shrinks below its content: a too-tall block grows the stage, so the slide's
    # auto-fit sees the overflow and shrinks the whole slide, instead of the block spilling into the 'Why' strip
    if justify != "safe center":
        return (f"<div style='width:{w}px;min-height:{h}px;display:flex;flex-direction:column;justify-content:{justify};"
                f"gap:{gap}px'>{inner}</div>")
    return (f"<div style='width:{w}px;min-height:{h}px;display:flex;flex-direction:column'>"
            f"<div style='flex:1 1 0;min-height:0;max-height:{TOP_CAP}px'></div>"
            f"<div style='flex:0 0 auto;display:flex;flex-direction:column;gap:{gap}px'>{inner}</div>"
            f"<div style='flex:1.35 1 0;min-height:0'></div></div>")


TOP_CAP = 64  # most space a centred block leaves between itself and the title/subtitle
SOFT = "#EEF2FF"       # light tint of the accent, for focal fills (theme token)


IMG_BASE = [Path.cwd()]  # folder that relative image paths resolve from; render_deck sets it to the deck's folder
DP = {"n": None}  # decimals for the chart being drawn: one precision per chart (board-style rule)


def fmt_num(v, unit=""):
    if DP["n"] is not None:
        s = f"{v:,.{DP['n']}f}"
    else:
        s = f"{v:,.2f}".rstrip("0").rstrip(".") if abs(v) < 100 else f"{v:,.0f}"
    neg = s.startswith("-")
    if neg:
        s = s[1:]  # a true minus sign, ahead of any currency: −€170, not €-170
    if unit in ("%", "pp"):
        s = s + unit
    elif unit.startswith(("$", "€", "£")):
        s = unit[0] + s + unit[1:]
    return ("−" if neg else "") + s


def signed(v, unit=""):
    return ("+" if v > 0 else "−" if v < 0 else "") + fmt_num(abs(v), unit)


def numfmt(unit, vals, signed_=False):
    """An Excel number format that prints values the way fmt_num does, for native PowerPoint data labels."""
    if DP["n"] is not None:
        dp = DP["n"]
    else:
        dp = max((len(f"{abs(v):.2f}".rstrip("0").split(".")[1]) if abs(v) < 100 and "." in f"{abs(v):.2f}".rstrip("0") else 0)
                 for v in vals) if vals else 0
    core = "#,##0" + ("." + "0" * dp if dp else "")
    pre, suf = "", ""
    if unit in ("%", "pp"):
        suf = unit
    elif unit.startswith(("$", "€", "£")):
        pre, suf = unit[0], unit[1:]
    q = lambda t: f'"{t}"' if t else ""
    pos = q(pre) + core + q(suf)
    return ('"+"' + pos + ';"−"' + pos + ";" + pos) if signed_ else pos


def native(svg_html, spec):
    """Tag a chart's SVG with what a native PowerPoint chart needs to redraw its data marks (elements with
    class 'nd'). The PPTX writer puts the native chart under the remaining shapes (labels, arrows, lines),
    which stay exactly where they are; the PNG path ignores the tag."""
    import json
    blob = esc(json.dumps(spec, ensure_ascii=False), quote=True)
    return svg_html.replace("<svg ", f"<svg data-native=\"{blob}\" ", 1)


ND = "class='nd'"


def _is_mult(lab):
    """'2.0x', '~12x', '3×': a multiplier label (B divided by A), not a difference."""
    return str(lab).strip().rstrip().lower().endswith(("x", "×"))


def _diff_calc(lab, va, vb):
    """The value a diff label states for A>B: a multiplier (B/A), a % change, or a plain difference."""
    lab = str(lab).strip()
    if _is_mult(lab):
        return vb / va
    return (vb / va - 1) * 100 if lab.endswith("%") else vb - va


def check(stated, calc, what):
    """Stated annotation must match the recomputed value to the precision it was written with.
    A '~' (about) label is checked to the nearest whole unit it states: ~12x accepts 11.5–12.5."""
    s = str(stated).strip().lstrip("~≈").strip()
    dec = len(s.split(".")[1].rstrip("%pMx×").strip()) if "." in s else 0
    tol = 0.5 * 10 ** -dec + 1e-9
    if abs(num(s.replace("+", "").replace("−", "-")) - calc) > tol:
        raise SpecError(f"{what}: stated {s} but the data gives {calc:.2f}")


def hl(html, focal=True):
    """Mark a key number. A pale brand accent can't be text colour (contrast), so it underlines instead."""
    if focal and PALE_ACCENT:
        return f"<span style='background:linear-gradient(transparent 62%,{ACCENT} 62%)'>{html}</span>"
    return html


def banner(txt, extra=""):
    """The one takeaway/next-step strip, same on every pattern: 'Bold label: regular text' on the soft tint
    with an accent rail. A full accent bar would blow the accent budget (board-style)."""
    parts = [x.strip() for x in txt.split("|") if x.strip()]
    if len(parts) > 1 and parts[-1].lower() == "focal":  # a role flag, not text
        parts = parts[:-1]
    txt = "; ".join(parts)  # 'a | b' reads as two clauses, never a literal pipe
    lab, sep, rest = txt.partition(":")
    body = f"<b>{rich(lab)}:</b>{rich(rest)}" if sep and rest.strip() and len(lab.split()) <= 5 else rich(txt)
    # The so-what bar of the kept consulting slides: a quiet full-width grey band, the sentence centred in ink with its
    # key words bold. Not a tinted card with a coloured rail (that reads as generated UI; owner review, Dec 2026).
    return (f"<div style='background:#F3F4F6;border-radius:{RADIUS}px;padding:9px 18px;text-align:center;text-wrap:balance;"
            f"font-size:{F_BODY}px;line-height:1.3;color:{INK};{extra}'>{body}</div>")


_NUM = re.compile(r"^[~≈<>+\-−]?\s*(A\$|US\$|\$|£|€)?[\d.,]+\s*(%|[KMB]|pp|x|×|bn)?(\s*[–-]\s*[\d.,]+\s*(%|[KMB])?)?$")


def _numeric_col(rows, i):
    """A column is numeric (right-aligned) only if every filled cell is a number; text columns stay left."""
    cells = [p[i].strip() for p, _ in rows if i < len(p) and p[i].strip() not in ("", "—", "-")]
    return bool(cells) and all(_NUM.match(c) for c in cells)


_BOLD = re.compile(r"\*\*(.+?)\*\*")


def rich(s):
    """Escaped text with **key phrase** drawn bold: kept slides bold the words a reader should catch in running text."""
    return _BOLD.sub(r"<b>\1</b>", esc(str(s)))


def para(s, size=F_BODY, color=None, weight=400, extra=""):
    color = INK if color is None else (ACCENT_TEXT if color == ACCENT else color)
    return f"<div style='font-size:{size}px;line-height:1.35;color:{color};font-weight:{weight};{extra}'>{rich(s)}</div>"


# ------------------------------------------------------------------ big number
def big_number(slide, w=CW, h=CH):
    it = items(slide.get("visual"))
    get = lambda role: next((p for r, p, _ in it if r == role), None)
    n, line = get("number"), get("line")
    cmps = [p for r, p, _ in it if r == "compare"]
    if not n:
        raise SpecError("big-number needs a 'number:' line")
    cmps = cmps[:3]
    # the number fits on one line in at most ~60% of the width (no wrapped "Early / 2040s"); 96px tops
    big = int(max(36, min(96, (0.6 * w if cmps else 0.9 * w) / (0.56 * max(len(n[0]), 1)))))
    num_cell = gap_cell(n[0]) if is_gap(n[0]) else (
        f"<div class='fitw' data-maxw='{int(w - 48 - 0.36 * w) if cmps else int(w)}' style='font-size:{big}px;font-weight:700;color:{ACCENT_TEXT};line-height:1;white-space:nowrap;width:max-content'>"
        f"{hl(esc(n[0]))}</div>")  # box hugs the digits (the accent budget measures it)
    cap = lambda s, col, x="": para(s, F_BODY, col, 400, "margin-top:10px" + x)
    rule = f"border-left:3px solid {GREY};padding-left:20px"
    # Column 1 is sized by the number, never by its caption (a long caption would take the max-content width
    # and squeeze the comparisons to one word per line); the caption wraps under the number instead.
    col1 = min(max(tw(n[0], big, True), 0.42 * w), w - 48 - 0.36 * w) if cmps else w  # never squeezes the comparisons below ~1/3
    col2 = w - col1 - 48 - 23  # minus the column gap and the grey rule + its padding
    caph = lambda c, cw: (10 + 21.6 * math.ceil(tw(c[1]) / max(cw, 1))) if len(c) > 1 else 0
    # One size for every comparison value, kept on one line: the largest step that fits the column and the height
    room = h - (34 + 50 if line else 0)
    cgap = 22 if len(cmps) < 3 else 14  # space between comparisons; tighter when there are three
    csize, nowrap = F_HEAD, all(tw(c[0], F_HEAD, True) <= col2 for c in cmps)  # a long value at 20px may wrap
    for sz in (F_STAT, F_KEY):
        if cmps and all(tw(c[0], sz, True) <= col2 for c in cmps) and \
                max(big, sz * 1.2) + sum(sz * 1.2 + caph(c, col2) for c in cmps[1:]) + caph(cmps[0], col2) \
                + cgap * (len(cmps) - 1) <= room:  # the first value shares a row with the big number
            csize = sz
            break
    # each comparison keeps its own value and its own label: joining them risks pinning a label on the wrong number.
    # The first comparison sits on the number's baseline (one reading line: number, then what it is measured against).
    cval = lambda c: (f"<div class='fitw' data-maxw='{int(col2)}' style='font-size:{csize}px;font-weight:700;color:{MUTED};"
                      f"line-height:1.2;{'white-space:nowrap' if nowrap or csize > F_HEAD else ''}'>{esc(c[0])}</div>")
    cells = [f"<div style='grid-column:1;grid-row:1;align-self:baseline'>{num_cell}</div>"]
    if len(n) > 1:
        # the caption spans every row beside the comparisons, so a 3-line caption doesn't push comparison 2 down
        span = f"2 / span {max(1, 2 * len(cmps) - 1)}"
        cells.append(f"<div style='grid-column:1;grid-row:{span}'>{cap(n[1], INK, ';width:0;min-width:100%' if cmps else '')}</div>")
    for i, c in enumerate(cmps):
        r0 = 1 + 2 * i
        cells.append(f"<div style='grid-column:2;grid-row:{r0};align-self:baseline;{rule};"
                     f"{f'margin-top:{cgap}px' if i else ''}'>{cval(c)}</div>")
        cells.append(f"<div style='grid-column:2;grid-row:{r0 + 1};{rule}'>{cap(c[1], MUTED) if len(c) > 1 else ''}</div>")
    cols = f"minmax({col1:.0f}px, max-content) minmax({0.36 * w:.0f}px, 1fr)" if cmps else "1fr"
    grid = (f"<div style='display:grid;grid-template-columns:{cols};column-gap:48px;"
            f"align-items:start'>{''.join(cells)}</div>")
    foot = para(line[0], F_BODY, INK, 400, f"border-top:1px solid {LIGHT};padding-top:12px") if line else ""
    return stage(grid + foot, w, h, gap=34)


def _proof(s, focal):
    """A number is set large (it is evidence); words stay at body size (they are a label)."""
    if any(c.isdigit() for c in s) and len(s) <= 18:
        return f"<div style='font-size:{F_KEY}px;font-weight:700;color:{ACCENT_TEXT if focal else INK};margin-top:8px'>{esc(s)}</div>"
    return para(s, F_BODY, MUTED, 400, "margin-top:6px")


# ------------------------------------------------------------------ flow (chevrons)
def flow(slide, w=CW, h=CH):
    it = items(slide.get("visual"))
    steps = [(p, f) for r, p, f in it if r == "step"]
    take = next((p for r, p, _ in it if r == "takeaway"), None)
    if not 2 <= len(steps) <= 6:
        raise SpecError("flow needs 2-6 'step:' lines")
    n, tip, ch = len(steps), 18, 72
    sw = (w + tip * (n - 1)) / n
    out = []
    for i, (p, f) in enumerate(steps):
        x = i * (sw - tip)
        pts = (f"{x},0 {x + sw - tip},0 {x + sw},{ch / 2} {x + sw - tip},{ch} {x},{ch}"
               + ("" if i == 0 else f" {x + tip},{ch / 2}"))
        out.append(f"<polygon points='{pts}' fill='{ACCENT if f else LIGHT}' stroke='{PAPER}' stroke-width='3'/>")
        cx = x + (sw + (tip if i else 0)) / 2 - tip / 2
        lines = _wrap(p[0], max(6, int((sw - tip - 10) / (F_BODY * 0.55))))[:2]
        for j, ln in enumerate(lines):
            out.append(text(cx, ch / 2 + 6 + (j - (len(lines) - 1) / 2) * 19, ln, F_BODY, ON_ACCENT if f else INK, "middle", "bold"))
    chev = svg(w, ch, "".join(out))
    cols = "".join(
        f"<div style='width:{sw - tip - 8:.0f}px'>"
        + (_proof(p[1], f) if len(p) > 1 else "")
        + (para(p[2], F_BODY, MUTED, 400, "margin-top:6px") if len(p) > 2 else "") + "</div>"
        for p, f in steps)
    foot = banner(" | ".join(take)) if take else ""
    return stage(f"<div>{chev}</div><div style='display:flex;gap:{tip + 8}px;padding-left:6px'>{cols}</div>{foot}",
                 w, h, gap=24)


# ------------------------------------------------------------------ options (Harvey balls)
def harvey(score, size=20, color=None):
    color = INK if color is None else color
    s, r, c = max(0, min(4, int(score))), size / 2 - 1.5, size / 2
    body = f"<circle cx='{c}' cy='{c}' r='{r}' fill='{PAPER}' stroke='{color}' stroke-width='1.5'/>"
    if s == 4:
        body += f"<circle cx='{c}' cy='{c}' r='{r}' fill='{color}'/>"
    elif s:
        a = s / 4 * 2 * math.pi
        x, y = c + r * math.sin(a), c - r * math.cos(a)
        body += f"<path d='M{c},{c} L{c},{c - r} A{r},{r} 0 {1 if s > 2 else 0} 1 {x:.1f},{y:.1f} Z' fill='{color}'/>"
    return svg(size, size, body)


def options(slide, w=CW, h=CH):
    it = items(slide.get("visual"))
    crit = next((p for r, p, _ in it if r == "criteria"), None)
    opts = [(p, f) for r, p, f in it if r == "option"]
    scale = next((p for r, p, _ in it if r == "scale"), None)
    if not crit or not opts:
        raise SpecError("options needs a 'criteria:' line and 'option:' lines")
    for p, _ in opts:
        if len(p) != len(crit) + 2:
            raise SpecError(f"option '{p[0]}' needs a name, {len(crit)} scores (0-4) and a verdict")
    def score(s):
        try:
            v = num(s)
            return v if 0 <= v <= 4 and re.fullmatch(r"\s*[0-4](\.\d+)?\s*", s) else None
        except SpecError:
            return None
    scored = all(score(s) is not None for p, _ in opts for s in p[1:-1])  # all 0-4: Harvey balls; else words as written
    head = "".join(f"<th style='font-size:{F_BODY}px;color:{MUTED};font-weight:700;padding:0 8px 8px;text-align:{'center' if scored else 'left'};vertical-align:bottom'>{esc(c)}</th>"
                   for c in crit)
    rows = []
    for p, f in opts:
        col = ACCENT if f else INK
        cells = "".join(f"<td style='text-align:center;padding:12px 8px'>{harvey(num(s), 24, col)}</td>" if scored else
                        f"<td style='padding:12px 8px;font-size:{F_BODY}px;color:{ACCENT_TEXT if f else INK};vertical-align:top'>{esc(s)}</td>"
                        for s in p[1:-1])
        rows.append(f"<tr style='border-top:1px solid {LIGHT};{'background:' + SOFT if f else ''}'>"
                    f"<td style='padding:12px 10px;font-size:{F_BODY}px;font-weight:700;color:{ACCENT_TEXT if f else INK};"
                    f"border-left:4px solid {ACCENT if f else 'transparent'}'>{esc(p[0])}</td>{cells}"
                    f"<td style='padding:12px 10px;font-size:{F_BODY}px;color:{ACCENT_TEXT if f else INK};font-weight:{700 if f else 400}'>{esc(p[-1])}</td></tr>")
    legend = (f"<div style='font-size:{F_BODY}px;color:{MUTED};margin-top:12px'>{harvey(0, 14, MUTED)} {esc(scale[0])} "
              f"&nbsp;→&nbsp; {harvey(4, 14, MUTED)} {esc(scale[1] if len(scale) > 1 else '')}</div>") if scale and scored else ""
    return stage(f"<div style='width:{w}px'><table style='border-collapse:collapse;width:100%'>"
                 f"<tr><th></th>{head}<th style='font-size:{F_BODY}px;color:{MUTED};text-align:left;padding:0 10px 8px'>Verdict</th></tr>"
                 f"{''.join(rows)}</table>{legend}</div>", w, h)


# ------------------------------------------------------------------ annotated charts
def _is_hl(k, hl):
    """highlight=Army,Air Force marks both."""
    # the whole value first, so a label with a comma ('People, org and processes') still matches
    return bool(hl) and (k == hl.strip() or k in [x.strip() for x in re.split(r",(?![^()]*\))", hl)])


def resolve(name, labels):
    """The one label that a short or loose name means, or None. In order: exact; any case; the text after
    'Group: ' or without a '(note)'; a unique start ('CB4' -> 'CB4 2036–40', 'KNCTS' -> 'KNCTS-based mix')."""
    p = name.strip()
    if p in labels:
        return p
    bare = lambda s: re.sub(r"\s*\([^)]*\)\s*$", "", s.split(": ", 1)[-1]).strip().casefold()
    for test in (lambda k: k.casefold() == p.casefold(), lambda k: bare(k) == bare(p),
                 lambda k: re.match(re.escape(bare(p)) + r"(\s|\(|-|$)", bare(k)),
                 lambda k: bare(k).endswith(" " + bare(p)),  # 'Standard' -> 'FMR standard'
                 lambda k: re.sub(r"[\W_]+", "", k).casefold() == re.sub(r"[\W_]+", "", p).casefold()):  # 'α10' -> 'α=10'
        hits = [k for k in labels if test(k)]
        if len(hits) == 1:
            return hits[0]
    return None


def _norm_hl(hl, labels):
    """'Army and Air Force' names two bars: split on and/& only when the whole phrase is not itself a label
    and every piece is one. A highlight that names no label at all is refused, not silently dropped."""
    if not hl:
        return hl
    full = lambda p: resolve(p, labels)
    out = []
    for part in [x.strip() for x in re.split(r",(?![^()]*\))", hl) if x.strip()]:
        pieces = [p.strip() for p in re.split(r"\s+(?:and|&)\s+", part) if p.strip()]
        if not full(part) and len(pieces) > 1 and all(full(p) for p in pieces):
            out += [full(p) for p in pieces]
        else:
            out.append(full(part) or part)
    if not any(p in labels for p in out):  # draw the chart without a highlight rather than lose the chart
        print(f"  HIGHLIGHT IGNORED: '{hl}' matches no label ({', '.join(labels)})", file=sys.stderr)
        return ""
    return ",".join(out)


def grouped(meta, xs, series, w, h):
    """Several series over x as side-by-side columns: 'x=2030,2040; Low=190,4500; High=840,5400'.
    highlight= may name an x group (all its columns) or a series (its columns in every group)."""
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    ns, nx = len(series), len(xs)
    vals = [v for _, s in series for v in s]
    if min(vals) < 0:
        raise SpecError("grouped columns with negative values are not supported yet")
    top, bottom = 52, 30
    lines = [(l.split(":")[0], num(l.split(":")[1])) for l in meta["line"]]
    hi = max(vals + [v for _, v in lines]) * 1.08
    ph = h - top - bottom
    Y = lambda v: top + ph - v / hi * ph
    slot = w / nx
    bw = min(slot * 0.72 / ns, 90)
    shades = ["#6B7280", GREY, "#374151", LIGHT]  # each series its own shade, so the legend tells them apart
    out, legend_x = [], 0
    for j, (name, _) in enumerate(series):
        col = ACCENT if _is_hl(name, hl) else shades[j % len(shades)]
        out.append(f"<rect x='{legend_x}' y='6' width='14' height='14' fill='{col}'/>")
        out.append(text(legend_x + 20, 18, name, F_BODY, INK, "start", "normal"))
        legend_x += 20 + tw(name, F_BODY) + 26
    for i, x in enumerate(xs):
        cx = i * slot + slot / 2
        if _is_hl(x, hl):  # a highlighted group: a pale accent band behind it; the series keep their shades
            out.append(f"<rect x='{cx - slot * 0.45:.1f}' y='{top - 22:.1f}' width='{slot * 0.9:.1f}' height='{Y(0) - top + 22:.1f}' "
                       f"fill='{ACCENT}' fill-opacity='0.08'/>")
        for j, (name, s) in enumerate(series):
            v = s[i]
            focal = _is_hl(x, hl) or _is_hl(name, hl)
            col = ACCENT if _is_hl(name, hl) else shades[j % len(shades)]
            bx = cx - ns * bw / 2 + j * bw + 2
            out.append(f"<rect x='{bx:.1f}' y='{Y(v):.1f}' width='{bw - 4:.1f}' height='{Y(0) - Y(v):.1f}' fill='{col}'/>")
            lab = fmt_num(v, unit)
            fs = max(11, min(F_BODY, int(F_BODY * (bw + 6) / max(1, tw(lab, F_BODY)))))  # never wider than its column
            out.append(text(bx + (bw - 4) / 2, Y(v) - 7, lab, fs, ACCENT if focal else INK, "middle", "bold" if focal else "normal"))
        out.append(text(cx, Y(0) + 22, x, F_BODY, INK if _is_hl(x, hl) else MUTED, "middle", "bold" if _is_hl(x, hl) else "normal"))
    out.append(f"<line x1='0' x2='{w}' y1='{Y(0):.1f}' y2='{Y(0):.1f}' stroke='{MUTED}'/>")
    out += [_ref_line(name, v, Y(v), w, unit) for name, v in lines]
    names = [n for n, _ in series]
    for d in meta.get("diff", []):  # diff=2030:High>Low:+342%: a bracket between two columns of one group
        try:
            g, pair, lab = [x.strip() for x in d.split(":", 2)]
            i = xs.index(resolve(g, xs)) if resolve(g, xs) else None
            a_, b_ = [resolve(x.strip(), names) for x in pair.split(">")]
            if i is None or not a_ or not b_:
                raise SpecError(f"diff {d}: names no group or series")
            va, vb = series[names.index(a_)][1][i], series[names.index(b_)][1][i]
            calc = lambda p, q: _diff_calc(lab, p, q)  # '2x' a multiplier, '+40%' a % change, else a difference
            try:
                check(lab, calc(vb, va), f"diff {d}")
            except SpecError:
                check(lab, calc(va, vb), f"diff {d}")
            cx = i * slot + slot / 2 + ns * bw / 2 + 10
            y1, y2 = Y(va), Y(vb)
            out.append(f"<path d='M{cx - 6:.1f},{y1:.1f} H{cx:.1f} V{y2:.1f} H{cx - 6:.1f}' fill='none' stroke='{ACCENT}' stroke-width='2'/>")
            gx = i * slot + slot / 2  # label above the group's value labels, inside its own slot
            out.append(text(gx, min(y1, y2) - 36, lab, F_BODY, ACCENT, "middle", "bold"))
        except (SpecError, ValueError, ZeroDivisionError) as e:
            print(f"  ANNOTATION DROPPED: {e}", file=sys.stderr)
    return svg(w, h, "".join(out))


def chart(slide, w=CW, h=CH):
    if slide.get("vega"):  # escape hatch: a full Vega-Lite spec with inline data
        import vegalite
        return vegalite.to_svg(vegalite.from_json(slide["vega"], w, h))
    cd = chart_data(slide.get("chart_data"))
    if not cd or not cd[1]:
        note = (slide.get("chart_data") or "none").removeprefix("none").strip() or "[DATA NEEDED: chart values]"
        return (f"<div style='width:{w}px;height:{min(h, 200)}px;border:2px dashed {GREY};display:flex;align-items:center;"
                f"justify-content:center;text-align:center;padding:20px;color:{MUTED};font-size:{F_BODY}px'>Chart not drawn: no printed values.<br>{esc(note)}</div>")
    meta, data = cd
    for k in meta.pop("_ignored", []):
        if not k.lower().startswith(("label=", "title=", "subtitle=", "sort", "source=")):  # harmless: drawn elsewhere or implied
            print(f"  KEY IGNORED: '{k[:60]}' is not chart data", file=sys.stderr)
    t = meta.get("type", "column").lower()
    import vegalite
    vt = vegalite.vega_type(t)
    if vt:  # any other chart: Vega-Lite, house theme, annotations checked
        return vegalite.chart_svg(meta, data, vt, w, h)
    t = next((n for n in ("paired", "dumbbell", "waterfall", "mekko", "slope", "line", "column", "bar") if n in t), t)  # "horizontal bar" -> bar
    raw = [x for _, v in data for x in re.split(r"[,>]", v)] + [l.split(":")[-1] for l in meta["line"]]
    DP["n"] = max([len(x.strip().split(".")[1].rstrip("%")) if "." in x else 0 for x in raw] + [0]) if t != "mekko" else None
    try:
        return _chart(meta, data, t, w, h)
    finally:
        DP["n"] = None


def _chart(meta, data, t, w, h):
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    if t in ("column", "bar") and meta.get("x") and len(data) == 1 and "," in data[0][1]:
        xs = split_list(meta["x"])  # one series over x: 'x=Q1,Q2,Q3; Share=15.00,15.91,15.34'
        vs = [v.strip() for v in data[0][1].split(",")]
        if len(xs) != len(vs):
            raise SpecError("x labels and values differ in count")
        data = list(zip(xs, vs))
    if t in ("column", "bar") and meta.get("x") and len(data) > 1 and all("," in v for _, v in data):
        xs = split_list(meta["x"])  # several series over x: grouped columns
        series = [(k, [num(x) for x in v.split(",")]) for k, v in data]
        if any(len(s) != len(xs) for _, s in series):
            raise SpecError("x labels and values differ in count")
        meta["highlight"] = _norm_hl(meta.get("highlight", ""), xs + [k for k, _ in series])
        return grouped(meta, xs, series, w, h)
    if t in ("column", "bar", "slope", "line"):  # a line's highlight may name a series or an x point
        xs_ = split_list(meta.get("x", "")) if t == "line" else []
        meta["highlight"] = hl = _norm_hl(hl, [k for k, _ in data] + xs_)
    if t == "column":
        return ann_columns(meta, [(k, num(v)) for k, v in data], w, h)
    if t == "waterfall":
        data = list(data)
        if not meta.get("start") and data and not data[0][1].lstrip().startswith(("+", "-", "−")):
            meta["start"] = f"{data[0][0]}:{data[0][1]}"  # v1: first unsigned value is the base
            data = data[1:]
        is_sub = lambda v: bool(re.match(r"\s*sub\s*(:|$)", v, re.I))  # 'Gross margin=sub' or 'sub:36.86': a subtotal bar
        if data and data[-1][0].lower() in ("total", "end", "final") and not data[-1][1].lstrip().startswith(("+", "-", "−")):
            e_lab, e_val = data.pop()  # v1: a closing 'Total=40.5' bar; check it against the steps
            calc = num(meta["start"].split(":")[1]) + sum(num(v) for _, v in data if not is_sub(v))
            check(e_val, calc, f"waterfall end '{e_lab}'")
            meta.setdefault("end", e_lab)
        steps = [(k, v.strip().lower().replace(" ", "") if is_sub(v) else num(v)) for k, v in data]
        if str(meta.get("orient", "")).strip().lower().startswith("h"):
            return waterfall_h(meta, steps, w, h)
        return ann_waterfall(meta, steps, w, h)
    if t == "bar":
        if any(meta.get(k) for k in ("group", "band", "col2", "note", "chip")):
            return bars_plus(meta, [(k, num(v)) for k, v in data], w, h)
        if meta["cagr"] or (meta["diff"] and len(data) <= 6):  # few bars: columns, where the bracket reads best
            print("  NOTE: type=bar with diff= or cagr= drawn as columns, so the bracket shows", file=sys.stderr)
            return ann_columns(meta, [(k, num(v)) for k, v in data], w, h)
        return ann_bars(meta, [(k, num(v)) for k, v in data], w, h)
    if t == "mekko":
        return mekko(meta, data, w, h)
    if t == "dumbbell":
        return dumbbell(meta, data, w, h)
    if t == "paired":
        return paired(meta, data, w, h)
    if t == "slope":
        rows = [(k, num(v.split(">")[0]), num(v.split(">")[1]), _is_hl(k, hl)) for k, v in data]
        vals = [x for _, a, b, _ in rows for x in (a, b)]
        lo, hi = min(vals), max(vals)
        pad = (hi - lo) * 0.1 or 1
        xs = [x.strip() for x in meta.get("x", "Before,After").split(",")]
        return slope(rows, xs[0], xs[-1], w, h, lo - pad, hi + pad, lambda v: fmt_num(v, unit))
    if t == "line":
        return ann_line(meta, data, w, h)
    raise SpecError(f"chart type '{t}' not supported yet")


def ann_line(meta, data, w, h):
    """Line chart with the annotations kept slides use: reference lines (line=Name:v), a shaded forecast span
    (forecast=2025F,2026F or forecast=2025F+ for 'from here on'), CAGR / difference labels on the focal series
    (cagr=2020>2025:+12%, diff=A>B:+3.1), and event markers (event=2017:Peak production). Each is checked or dropped."""
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    xs = split_list(meta["x"])
    series = [(k, [num(x) for x in v.split(",")]) for k, v in data]
    if any(len(v) != len(xs) for _, v in series):
        raise SpecError("x labels and values differ in count")
    refs = []
    for l in meta["line"]:
        try:
            nm, v = l.rsplit(":", 1)
            refs.append((nm.strip(), num(v)))
        except (ValueError, SpecError):
            _drop(f"reference line '{l}' has no value")
    vals = [x for _, s_ in series for x in s_] + [v for _, v in refs]
    anns = meta["diff"] + meta["cagr"]
    lo, hi = min(0, min(vals)), max(vals) * 1.1
    top_room = 30 * len(anns) + (26 if meta.get("forecast") else 0) + _callout_h(meta)
    ser = [(k, s_, ACCENT if _is_hl(k, hl) else GREY, 3.5 if _is_hl(k, hl) else 2, _is_hl(k, hl)) for k, s_ in series]
    if str(meta.get("palette", "")).lower().startswith("ramp"):  # series told apart by shades of the accent
        rc = ramp(len(series) + 1)[:len(series)]
        ser = [(k, s_, rc[i], 3.5 if f else 2.5, f) for i, (k, s_, _, _, f) in enumerate(ser)]
    fmt = lambda v: fmt_num(v, unit)
    body, X, Y = line_chart(ser, xs, w, h - top_room, lo, hi, point_labels=len(series) == 1, fmt=fmt)
    inner = body[body.index(">") + 1:body.rindex("</svg>")]
    under, over = [], []
    pw_right = X(len(xs) - 1)
    # forecast span: shaded behind the lines, headed 'Forecast'
    fc = meta.get("forecast", "").strip()
    if fc:
        names = [x.strip() for x in fc.rstrip("+").split(",") if x.strip()]
        idx = [i for i, x in enumerate(xs) if any(resolve(n, xs) == x for n in names)]
        if fc.endswith("+") and idx:
            idx = list(range(idx[0], len(xs)))
        if idx:
            i0 = idx[0]
            x0 = (X(i0 - 1) + X(i0)) / 2 if i0 else X(0)
            under.append(f"<rect x='{x0:.1f}' y='{-top_room + 4:.1f}' width='{pw_right + 6 - x0:.1f}' height='{h - 30:.1f}' fill='#F3F4F6'/>")
            under.append(f"<line x1='{x0:.1f}' x2='{x0:.1f}' y1='{-top_room + 4:.1f}' y2='{h - top_room - 30:.1f}' stroke='{MUTED}' stroke-dasharray='4,3'/>")
            over.append(text(x0 + 8, -top_room + 22, "Forecast", F_BODY, MUTED, "start", "bold"))
        else:
            _drop(f"forecast '{fc}' names no x label")
    for nm, v in refs:
        over.append(_ref_line(nm, v, Y(v), pw_right, unit))
    if meta.get("span") or meta.get("callout"):
        slot_ = (X(1) - X(0)) if len(xs) > 1 else w
        _foc = next((s_ for k, s_ in series if _is_hl(k, hl)), series[0][1])
        _u, _o = _spans_callouts(meta, xs, X, slot_, lambda i: Y(_foc[i]) - 6 + top_room, -top_room + 4, h - top_room - 30, pw_right + 40)
        under += _u
        over += [f"<g transform='translate(0,{-top_room})'>{''.join(_o)}</g>"]
    # CAGR / difference on the focal (or only) series, checked against its own values
    foc = next((s_ for k, s_ in series if _is_hl(k, hl)), series[0][1] if len(series) == 1 else None)
    for n_, a_ in enumerate(anns):
        kind = "cagr" if a_ in meta["cagr"] else "diff"
        try:
            if foc is None:
                raise SpecError("name the series in highlight= so the label knows which line it measures")
            span, stated = a_.split(":", 1)
            a, b = [resolve(x.strip(), xs) for x in span.split(">")]
            ia, ib = xs.index(a), xs.index(b)
            va, vb = foc[ia], foc[ib]
            if kind == "cagr":
                yrs = abs(ib - ia) or 1
                check(stated.strip(), ((vb / va) ** (1 / yrs) - 1) * 100, f"cagr {a}–{b}")
            else:
                check(stated.strip(), _diff_calc(stated, va, vb), f"diff {a}>{b}")
            lab = f"{'CAGR ' if kind == 'cagr' else ''}{a}–{b}: {stated.strip()}"
            ty = -top_room + 22 + 30 * n_ + (26 if fc else 0)
            by = max(ty + 22, min(Y(va), Y(vb)) - 14)  # a span bracket under the label, above both points
            over.append(f"<path d='M{X(ia):.1f},{by + 6:.1f} V{by:.1f} H{X(ib):.1f} V{by + 6:.1f}' fill='none' stroke='{INK}' stroke-width='1.2'/>"
                        f"<line x1='{(X(ia) + X(ib)) / 2:.1f}' x2='{(X(ia) + X(ib)) / 2:.1f}' y1='{ty + 15:.1f}' y2='{by:.1f}' stroke='{INK}' stroke-width='1.2'/>")
            lw = tw(lab, F_BODY, True) + 14
            mx = min(max((X(ia) + X(ib)) / 2, lw / 2), w - lw / 2)
            over.append(f"<rect x='{mx - lw / 2:.1f}' y='{ty - 9:.1f}' width='{lw:.1f}' height='24' rx='12' fill='{PAPER}' stroke='{INK}'/>"
                        + text(mx, ty + 8, lab, F_BODY, INK, "middle", "bold"))
        except (SpecError, ValueError, ZeroDivisionError) as e:
            _drop(f"{kind} '{a_}': {e}")
    # event markers: a numbered dot on the focal line and the event named beside it
    for n_, ev in enumerate(meta.get("event", []) or []):
        at, _, what = ev.partition(":")
        x = resolve(at.strip(), xs)
        if x not in xs or foc is None:
            _drop(f"event '{ev}' names no x label (or no highlighted series)")
            continue
        i = xs.index(x)
        cx, cy = X(i), Y(foc[i])
        over.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='11' fill='{INK}' stroke='{PAPER}' stroke-width='2'/>"
                    + text(cx, cy + 5, str(n_ + 1), 13, PAPER, "middle", "bold"))
        if what.strip():
            lw = tw(what.strip(), 14)
            tx = min(max(cx - lw / 2, 0), w - lw)
            ty = cy - 20 if cy > 40 else cy + 30
            over.append(f"<rect x='{tx - 4:.1f}' y='{ty - 14:.1f}' width='{lw + 8:.1f}' height='19' fill='{PAPER}' fill-opacity='.85'/>"
                        + text(tx, ty, what.strip(), 14, INK))
    return svg(w, h, f"<g transform='translate(0,{top_room})'>{''.join(under)}{inner}{''.join(over)}</g>")


def ramp(n, dark_first=True):
    """n shades of the accent, dark to light: series told apart by colour the way kept slides do (one hue, so the
    slide keeps one accent family). The lightest stays dark enough to show on white."""
    import vegalite
    dark = vegalite._mix(ACCENT, "#000000", 0.35)
    fs = [i / max(n - 1, 1) for i in range(n)]
    out = [vegalite._mix(dark, ACCENT, f * 2) if f <= 0.5 else vegalite._mix(ACCENT, "#FFFFFF", (f - 0.5) * 1.3) for f in fs]
    return out if dark_first else out[::-1]


def _chg_ok(stated, a, b, dp):
    """A printed % change between two printed (rounded) values: accept it if any pair of unrounded values that round
    to the printed ones gives it, so '+85%' from 10 -> 18 passes (9.5..10.5 -> 17.5..18.5 spans +67%..+95%)."""
    h = 0.5 * 10 ** -dp
    lo_a, hi_a, lo_b, hi_b = a - h, a + h, b - h, b + h
    if lo_a <= 0:
        return False
    s = num(str(stated).replace("+", "").replace("−", "-").rstrip("%"))
    return (lo_b / hi_a - 1) * 100 - 0.5 <= s <= (hi_b / lo_a - 1) * 100 + 0.5


def paired(meta, data, w, h):
    """type=paired; x=Before,After; Row=10>18: two bars per row (before in grey, after in colour), an elbow arrow from
    the end of the first to the end of the second and the % change in a pill. chip.<Row>=+85% prints the source's own
    change (checked against the printed values, allowing for their rounding); else the change is computed.
    palette=ramp colours each row's 'after' bar a shade of the accent, as kept slides do; highlight= keeps one accent."""
    unit, hl_ = meta.get("unit", ""), meta.get("highlight", "")
    rows = []
    for k, v in data:
        if ">" not in v:
            raise SpecError(f"paired row '{k}' needs 'before>after' (e.g. {k}=10>18)")
        a, b = v.split(">", 1)
        rows.append((k, num(a), num(b)))
    hl_ = _norm_hl(hl_, [k for k, *_ in rows])
    xs = (split_list(meta.get("x", "")) + ["Before", "After"])[:2]
    chips = meta.get("chip", {}) or {}
    dp = max([len(x.split(".")[1]) if "." in x else 0 for _, v in data for x in v.split(">")] + [0])
    pal = str(meta.get("palette", "")).lower()
    cols = (ramp(len(rows))[::-1] if pal.startswith("ramp-rev") else ramp(len(rows))) if pal.startswith("ramp") else \
        [ACCENT if (_is_hl(k, hl_) or not hl_) else MUTED for k, *_ in rows]
    fs, small = F_BODY, 14
    lab_w = min(0.28 * w, max(tw(k, fs, True) for k, *_ in rows) + 24)
    leg_br = str(meta.get("legend", "")).lower().startswith("bottom")  # legend=bottom-right, as kept slides place it
    leg_h = 0 if leg_br else 26
    n = len(rows)
    rh = (h - leg_h) / n
    bh = min(30, rh * 0.36)
    vmax = max(max(a, b) for _, a, b in rows) or 1
    pill_w = 64
    x0 = lab_w + 12
    plot_w = w - x0 - pill_w - 30
    X = lambda v: x0 + v / vmax * plot_w
    fmt = lambda v: fmt_num(v, unit)
    if leg_br:  # stacked in the bottom-right corner, clear of the bars (the plot gives up that width)
        lw_ = max(tw(xs[0], small), tw(xs[1], small)) + 26
        plot_w -= lw_
        X = lambda v: x0 + v / vmax * plot_w
        lx_, ly_ = w - lw_, h - 44
        out = [f"<rect x='{lx_}' y='{ly_}' width='14' height='14' fill='#BFC3C9'/>", text(lx_ + 20, ly_ + 12, xs[0], small, MUTED),
               f"<rect x='{lx_}' y='{ly_ + 22}' width='14' height='14' fill='{cols[-1]}'/>", text(lx_ + 20, ly_ + 34, xs[1], small, MUTED)]
    else:
        out = [f"<rect x='{x0}' y='4' width='14' height='14' fill='#BFC3C9'/>", text(x0 + 20, 16, xs[0], small, MUTED),
               f"<rect x='{x0 + 34 + tw(xs[0], small)}' y='4' width='14' height='14' fill='{cols[0]}'/>",
               text(x0 + 54 + tw(xs[0], small), 16, xs[1], small, MUTED)]
    import vegalite
    for i, (k, a, b) in enumerate(rows):
        yc = leg_h + i * rh + rh / 2
        ya, yb = yc - bh, yc
        col = cols[i]
        # the row's name in a box of its colour (kept slides tie the label to the series this way)
        out.append(f"<rect x='0' y='{yc - 17:.1f}' width='{lab_w:.1f}' height='34' fill='{col}'/>"
                   + text(10, yc + 5.5, k, fs, vegalite._on(col), "start", "bold"))
        out.append(f"<rect x='{x0}' y='{ya:.1f}' width='{X(a) - x0:.1f}' height='{bh:.1f}' fill='#BFC3C9'/>"
                   + text((x0 + X(a)) / 2, ya + bh / 2 + 5.5, fmt(a), fs, INK, "middle"))
        out.append(f"<rect x='{x0}' y='{yb:.1f}' width='{X(b) - x0:.1f}' height='{bh:.1f}' fill='{col}'/>"
                   + text((x0 + X(b)) / 2, yb + bh / 2 + 5.5, fmt(b), fs, vegalite._on(col), "middle"))
        # change: printed chip (checked) or computed
        st = chips.get(k)
        if st is not None and not _chg_ok(st, a, b, dp):
            _drop(f"paired chip '{k}={st}' doesn't follow from {fmt(a)} -> {fmt(b)}; computed change shown")
            st = None
        if st is None:
            if a == 0:
                continue
            c = (b / a - 1) * 100
            st = f"{'+' if c >= 0 else '−'}{abs(c):.0f}%"
        ex = max(X(a), X(b)) + 18
        out.append(f"<polyline points='{X(a) + 4:.1f},{ya + bh * 0.35:.1f} {ex:.1f},{ya + bh * 0.35:.1f} {ex:.1f},{yb + bh * 0.65:.1f}' "
                   f"fill='none' stroke='{MUTED}' stroke-width='1.3'/>")
        from slidekit import arrow
        out.append(arrow(ex, yb + bh * 0.65, X(b) + 4, yb + bh * 0.65, MUTED, 1.3, 7))
        pw = max(pill_w - 6, tw(st, fs, True) + 18)
        px_ = min(ex + 8, w - pw)  # the pill sits just right of the elbow, clear of its line
        # pills=soft: only highlighted rows get a filled pill; the others a pale pill with dark text (as kept slides do)
        pc = col if not (str(meta.get("pills", "")).lower() == "soft" and not _is_hl(k, hl_)) else SOFT
        out.append(f"<rect x='{px_:.1f}' y='{yc - 13:.1f}' width='{pw:.1f}' height='26' rx='13' fill='{pc}'/>"
                   + text(px_ + pw / 2, yc + 5.5, st, fs, INK if pc == SOFT else vegalite._on(pc), "middle", "bold"))
    return svg(w, h, "".join(out))


def dumbbell(meta, data, w, h):
    """type=dumbbell; x=2023,2024; Item=61.6>66.9: one row per item, a hollow dot for the first value, a filled dot
    for the second, joined; the change printed at the right (points for a % unit). note.<Item>= adds a muted note."""
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    rows = []
    for k, v in data:
        if ">" not in v:
            raise SpecError(f"dumbbell row '{k}' needs 'before>after' (e.g. {k}=61.6>66.9)")
        a, b = v.split(">", 1)
        rows.append((k, num(a), num(b)))
    hl = _norm_hl(hl, [k for k, *_ in rows])
    xs = [x.strip() for x in split_list(meta.get("x", "Before,After"))] + ["Before", "After"]
    pct = "%" in unit
    notes = meta.get("note", {}) or {}
    fs, small = F_BODY, 14
    fmt = lambda v: fmt_num(v, unit)
    chg = lambda a, b: ("+" if b >= a else "") + fmt_num(b - a, "" if pct else unit) + (" pts" if pct else "")
    chg_w = max(tw(chg(a, b), fs, True) for _, a, b in rows) + 14
    note_w = max([tw(str(notes.get(k, "")), small) for k, *_ in rows] + [0])
    note_w = note_w + 14 if note_w else 0
    # label column: as wide as the longest name up to 30% of the width; longer names wrap to two lines
    lab_w = min(0.3 * w, max(tw(k, fs) for k, *_ in rows) + 12)
    wraps = {k: _wrap(k, max(8, int(lab_w / (fs * 0.5)))) for k, *_ in rows}
    val_w = max(tw(fmt(b), small, True) for _, _, b in rows) + 12  # room for the after value beside its dot
    if w - lab_w - chg_w - note_w - 2 * val_w < 0.38 * w and note_w:
        print("  NOTE: dumbbell too narrow for the note column; notes dropped", file=sys.stderr)
        notes, note_w = {}, 0  # a narrow chart keeps the dots and the change, not the notes
    x0, x1 = lab_w + 6 + val_w, w - chg_w - note_w - val_w
    vals = [x for _, a, b in rows for x in (a, b)]
    lo, hi = min(vals), max(vals)
    pad = (hi - lo) * 0.04 or 1
    lo, hi = lo - pad, hi + pad
    X = lambda v: x0 + (v - lo) / (hi - lo) * max(x1 - x0, 40)
    top, n = 30, len(rows)
    rh = max(40 if any(len(v) > 1 for v in wraps.values()) else 30, min(58, (h - top - 4) / max(n, 1)))
    lx = lab_w + 6
    out = [f"<circle cx='{lx + 6}' cy='11' r='6' fill='{PAPER}' stroke='{MUTED}' stroke-width='2'/>",
           text(lx + 17, 16, xs[0], small, MUTED),
           f"<circle cx='{lx + 34 + tw(xs[0], small)}' cy='11' r='6' fill='{ACCENT}'/>",
           text(lx + 45 + tw(xs[0], small), 16, xs[1], small, MUTED),
           text(w - note_w, 16, "Change", small, MUTED, "end")]
    for i, (k, a, b) in enumerate(rows):
        y = top + i * rh + rh / 2
        f = _is_hl(k, hl)
        col = ACCENT if (f or not hl) else MUTED
        if i:
            out.append(f"<line x1='0' x2='{w}' y1='{y - rh / 2:.1f}' y2='{y - rh / 2:.1f}' stroke='{LIGHT}' stroke-width='1'/>")
        out.append(f"<line x1='{X(a):.1f}' x2='{X(b):.1f}' y1='{y:.1f}' y2='{y:.1f}' stroke='{col}' stroke-width='4' stroke-opacity='.4'/>")
        out.append(f"<circle cx='{X(a):.1f}' cy='{y:.1f}' r='7' fill='{PAPER}' stroke='{MUTED}' stroke-width='2'/>")
        out.append(f"<circle cx='{X(b):.1f}' cy='{y:.1f}' r='8' fill='{col}'/>")
        up = b >= a
        out.append(text(X(b) + (13 if up else -13), y + 5, fmt(b), small, ACCENT_TEXT if col == ACCENT else INK,
                        "start" if up else "end", "bold"))
        bw = tw(fmt(a), small) + 12
        if (X(a) - bw >= lab_w + 6) if up else (X(a) + bw <= x1 + val_w):  # the before value only where it has room
            out.append(text(X(a) + (-12 if up else 12), y + 5, fmt(a), small, MUTED, "end" if up else "start"))
        ls = wraps[k][:2]
        for j, ln in enumerate(ls):
            out.append(text(0, y + 5 + (j - (len(ls) - 1) / 2) * 19, ln, fs, INK, "start", "bold" if f else "normal"))
        out.append(text(w - note_w, y + 5, chg(a, b), fs, ACCENT_TEXT if f else INK, "end", "bold"))
        if notes.get(k):
            out.append(text(w, y + 5, str(notes[k]), small, MUTED, "end"))
    return svg(w, top + n * rh + 4, "".join(out))  # taller than the box: the slide's auto-fit shrinks it, never clips


def _bracket(x1, y1, x2, y2, top, label, color=None):
    color = INK if color is None else color
    """Difference arrow: up from two bar tops to a common level, joined, with the label in an oval."""
    mid = (x1 + x2) / 2
    lw = tw(label, F_BODY, True) + 22
    return (f"<path d='M{x1:.1f},{y1 - 4:.1f} V{top:.1f} H{x2:.1f} V{y2 - 4:.1f}' fill='none' stroke='{color}' stroke-width='1.2'/>"
            f"<path d='M{x2 - 4:.1f},{y2 - 10:.1f} L{x2:.1f},{y2 - 3:.1f} L{x2 + 4:.1f},{y2 - 10:.1f}' fill='none' stroke='{color}' stroke-width='1.2'/>"
            f"<rect x='{mid - lw / 2:.1f}' y='{top - 13:.1f}' width='{lw:.1f}' height='26' rx='13' fill='{PAPER}' stroke='{color}'/>"
            + text(mid, top + 5.5, label, F_BODY, color, "middle", "bold"))


def _ref_line(name, v, y, w, unit, below=False, busy=()):
    """Target or mean line across the plot, labelled above its right end on a white tab
    (below it when the bars at the right end rise above the line, as on a zero line under positive bars).
    busy: the x spans that marks occupy where the label would sit (bars rising through the line, gap brackets);
    the label takes the right end if it is clear, else the widest clear gap, never a white hole through a bar."""
    lab = f"{name}: {fmt_num(v, unit)}"
    lw = tw(lab, F_BODY, True) + 10
    ty = y + 4 if below else y - 24
    x1 = w  # the label's right edge
    if busy:
        edges, free, at = sorted(busy), [], 0
        for a, b in edges:
            if a > at:
                free.append((at, a))
            at = max(at, b)
        if at < w:
            free.append((at, w))
        if not (free and free[-1][1] >= w - 1 and free[-1][1] - free[-1][0] >= lw):
            fits = [g for g in free if g[1] - g[0] >= lw + 8]
            if fits:
                g = max(fits, key=lambda g: g[1] - g[0])
                x1 = (g[0] + g[1] + lw) / 2
            else:  # nowhere on the line is clear: a key above the plot (dashes + label), as a chart legend would
                return (f"<line x1='0' x2='{w}' y1='{y:.1f}' y2='{y:.1f}' stroke='{INK}' stroke-dasharray='5,4'/>"
                        f"<line x1='0' x2='26' y1='10' y2='10' stroke='{INK}' stroke-dasharray='5,4'/>"
                        + text(34, 16, lab, F_BODY, INK, "start", "bold"))
    return (f"<line x1='0' x2='{w}' y1='{y:.1f}' y2='{y:.1f}' stroke='{INK}' stroke-dasharray='5,4'/>"
            f"<rect x='{x1 - lw:.1f}' y='{ty:.1f}' width='{lw:.1f}' height='20' fill='{PAPER}'/>"
            + text(x1 - 4, ty + 16, lab, F_BODY, INK, "end", "bold"))


def _wrap_lines(s, width, size):
    """Greedy word wrap to a pixel width (estimated)."""
    lines, cur = [], ""
    for wd in str(s).split():
        t = f"{cur} {wd}".strip()
        if cur and tw(t, size) > width:
            lines.append(cur); cur = wd
        else:
            cur = t
    return lines + ([cur] if cur else [])


CALLOUT_W, CALLOUT_FS = 170, 13


def _callout_h(meta):
    """Height a row of callout boxes needs above the plot (0 if none)."""
    cs = (meta.get("callout") or {})
    if not cs:
        return 0
    return max(len(_wrap_lines(t, CALLOUT_W - 16, CALLOUT_FS)) for t in cs.values()) * 16 + 14 + 14


def _spans_callouts(meta, labels, X, slot, mark_top, y_top, y_bottom, w):
    """Highlight spans and callouts on a chart over categories (columns, lines).
    span=A>B:Label shades the columns A..B behind the marks with the label at the top of the band.
    callout.<Category>=text draws a boxed note in the row above the plot, tied to the mark by a leader line.
    Returns (under, over) SVG lists; labels a span or callout can't find are dropped (stderr)."""
    under, over = [], []
    for sp in meta.get("span", []) or []:
        rng, _, lab = sp.partition(":")
        a, _, b = rng.partition(">")
        ka, kb = resolve(a.strip(), labels), resolve((b or a).strip(), labels)
        if not ka or not kb:
            _drop(f"span '{sp}' names no category")
            continue
        i0, i1 = sorted((labels.index(ka), labels.index(kb)))
        x0, x1 = X(i0) - slot / 2 + 2, X(i1) + slot / 2 - 2
        under.append(f"<rect x='{x0:.1f}' y='{y_top:.1f}' width='{x1 - x0:.1f}' height='{y_bottom - y_top:.1f}' fill='{SOFT}'/>")
        if lab.strip():
            under.append(text((x0 + x1) / 2, y_top + 15, lab.strip(), 13, ACCENT_TEXT, "middle", "bold"))
    cs = meta.get("callout") or {}
    placed = []
    for k, t in cs.items():
        kk = resolve(k, labels)
        if not kk:
            _drop(f"callout.{k} names no category")
            continue
        i = labels.index(kk)
        lines = _wrap_lines(t, CALLOUT_W - 16, CALLOUT_FS)
        bh = len(lines) * 16 + 12
        cw = min(CALLOUT_W, max(tw(ln, CALLOUT_FS) for ln in lines) + 18)  # as wide as its text, up to CALLOUT_W
        bx = min(max(X(i) - cw / 2, 0), w - cw)
        for px0, px1 in placed:  # keep callouts in the row from overlapping: push right
            if bx < px1 + 8 and bx + cw > px0 - 8:
                bx = min(px1 + 8, w - cw)
        placed.append((bx, bx + cw))
        by = 2
        over.append(f"<rect x='{bx:.1f}' y='{by:.1f}' width='{cw:.1f}' height='{bh}' fill='{PAPER}' stroke='{INK}' stroke-width='1'/>")
        over += [text(bx + 8, by + 18 + 16 * j, ln, CALLOUT_FS, INK) for j, ln in enumerate(lines)]
        lx = min(max(X(i), bx + 6), bx + cw - 6)
        over.append(f"<line x1='{lx:.1f}' y1='{by + bh:.1f}' x2='{X(i):.1f}' y2='{mark_top(i) - 4:.1f}' stroke='{INK}' stroke-width='1'/>"
                    f"<circle cx='{X(i):.1f}' cy='{mark_top(i) - 4:.1f}' r='2.5' fill='{INK}'/>")
    return under, over


def ann_columns(meta, data, w, h):
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    labels = [k for k, _ in data]
    n = len(data)
    fspec = meta.get("forecast", "").strip()  # 'forecast=2025F,2026F', or 'forecast=2025F+' for that column onwards
    fnames = [x.strip() for x in fspec.rstrip("+").split(",") if x.strip()]
    fidx = [i for i, k in enumerate(labels) if any(resolve(nm, labels) == k for nm in fnames)]
    if fspec.endswith("+") and fidx:
        fidx = list(range(fidx[0], n))
    if fspec and not fidx:
        _drop(f"forecast '{fspec}' names no column")
    fc = {labels[i] for i in fidx}
    ann_space = 46 * (len(meta["diff"]) + len(meta["cagr"]))
    slot = w / n
    xl, xrows = _xlabels(labels, slot)  # category labels wrap to the slot, or stagger on two rows when crowded
    top, bottom = 30 + ann_space + _bracket_room(meta, w, n) + _callout_h(meta), 8 + 19 * xrows
    lines = [(l.split(":")[0], num(l.split(":")[1])) for l in meta["line"]]
    hi = max([0] + [v for _, v in data] + [v for _, v in lines]) * 1.05
    lo = min([0] + [v for _, v in data] + [v for _, v in lines]) * 1.05
    if lo < 0:
        bottom += 24  # room for the value label under the lowest bar
    ph = h - top - bottom
    Y = lambda v: top + ph - (v - lo) / (hi - lo) * ph
    base = Y(lo) + (24 if lo < 0 else 0)  # category labels sit under the lowest bar, not on the zero line
    bw = min(slot * 0.58, 110)
    X = lambda i: i * slot + slot / 2
    out = []
    if fc:  # forecast panel
        idx = [i for i, k in enumerate(labels) if k in fc]
        x0, x1 = idx[0] * slot + 2, (idx[-1] + 1) * slot - 2
        out.append(f"<rect x='{x0:.1f}' y='{top - ann_space - 18:.1f}' width='{x1 - x0:.1f}' height='{h - top + ann_space + 18 - bottom + 22:.1f}' fill='#F3F4F6'/>")
        out.append(text((x0 + x1) / 2, top - ann_space - 4, "Forecast", F_BODY, MUTED, "middle", "bold"))
    for i, (k, v) in enumerate(data):
        x, y = X(i) - bw / 2, Y(v)
        focal = _is_hl(k, hl)
        col = ACCENT if focal else GREY
        ry, rh = min(y, Y(0)), abs(Y(0) - y)  # a negative bar hangs below the zero line
        if k in fc:
            out.append(f"<rect {ND} x='{x:.1f}' y='{ry:.1f}' width='{bw:.1f}' height='{rh:.1f}' fill='{PAPER}' stroke='{MUTED}' stroke-dasharray='4,3'/>")
        else:
            out.append(f"<rect {ND} x='{x:.1f}' y='{ry:.1f}' width='{bw:.1f}' height='{rh:.1f}' fill='{col}'/>")
        out.append(text(X(i), y - 7 if v >= 0 else y + 19, fmt_num(v, unit), F_BODY, ACCENT if focal else INK, "middle", "bold" if focal else "normal", ND))
        out += _xlabel_svg(xl[i], X(i), base, w, INK if focal else MUTED, focal)
    out.append(f"<line x1='0' x2='{w}' y1='{Y(0):.1f}' y2='{Y(0):.1f}' stroke='{MUTED}'/>")
    if meta.get("span") or meta.get("callout"):
        _u, _o = _spans_callouts(meta, labels, X, slot, lambda i: min(Y(data[i][1]), Y(0)) - 24,
                                 top - 30 - ann_space, Y(lo) + 4, w)
        out = _u + out + _o
    if meta.get("group"):  # group=Label:A>C: a bracket over a run of columns (a stated subtotal is checked)
        out += _col_brackets(_group_spans(meta, labels, [v for _, v in data]), X, bw,
                             [min(Y(v), Y(0)) - 23 for _, v in data], slot)
    if lo < 0 and not any(v == 0 for _, v in lines):  # bars both sides of zero: say where zero is, as the line chart does
        zl = fmt_num(0, unit)
        zw = tw(zl, F_BODY) + 10
        zy = Y(0) + 4 if data[-1][1] >= 0 else Y(0) - 24  # the side the right-hand bar leaves free
        out.append(f"<rect x='{w - zw:.1f}' y='{zy:.1f}' width='{zw:.1f}' height='20' fill='{PAPER}'/>"
                   + text(w - 4, zy + 16, zl, F_BODY, MUTED, "end"))
    # label under the line when the right-hand bars rise through it and nothing hangs below it there
    for name, v in lines:
        below = lo < 0 and all(x >= v for _, x in data[-2:])
        # marks in the label's band: bars that rise past the line (or fall past it, for a label below), plus room
        # for a gap bracket and its number beside any bar a diff= touches
        b0 = Y(v) + 4 if below else Y(v) - 24  # the label's band, 20px tall
        hits = lambda x: min(Y(x), Y(0)) < b0 + 20 and max(Y(x), Y(0)) > b0  # the bar overlaps that band
        # a gap marker sits 8px right of its bar with its number 8px beyond: reserve that much
        gap_w = 24 + max([tw(d.rpartition(":")[2].strip(), F_BODY, True) for d in meta["diff"]] or [0]) if meta["diff"] else 4
        busy = [(X(i) - bw / 2 - 4, X(i) + bw / 2 + gap_w) for i, (_, x) in enumerate(data) if hits(x)]
        out.append(_ref_line(name, v, Y(v), w, unit, below=below, busy=busy))
    vals = dict(data)

    refs = dict(lines)

    def find(lbl):  # one matcher for every annotation ('CB2' -> 'CB2 (2026–30)'); a reference line counts too
        k = resolve(lbl, labels) or resolve(lbl, list(refs))
        if not k:
            raise SpecError(f"annotation refers to a missing label: {lbl}")
        return k
    val = lambda k: vals[k] if k in vals else refs[k]
    level = top - 26
    for d in meta["diff"]:  # diff=2018>2024:+450%; a bracket that doesn't check is dropped, not the chart
        pair, _, lab = d.partition(":")
        try:
            a, b = [find(s.strip()) for s in pair.split(">")]
            try:
                check(lab, _diff_calc(lab, val(a), val(b)), f"diff {pair}")
            except SpecError:  # 'A>B:+36%' also reads as 'A is 36% above B': accept that reading when its sum checks
                check(lab, _diff_calc(lab, val(b), val(a)), f"diff {pair}")
                a, b = b, a
        except SpecError as e:
            print(f"  ANNOTATION DROPPED: {e}", file=sys.stderr)
            continue
        if a in refs or b in refs:  # a bar against a target line: a gap marker beside the bar, from the line to its top
            bar, ref = (b, a) if a in refs else (a, b)
            x = X(labels.index(bar)) + bw / 2 + 8
            y1, y2 = Y(refs[ref]), Y(vals[bar])
            out.append(f"<path d='M{x - 4:.1f},{y1:.1f} H{x + 4:.1f} M{x:.1f},{y1:.1f} V{y2:.1f} M{x - 4:.1f},{y2:.1f} H{x + 4:.1f}' "
                       f"fill='none' stroke='{INK}' stroke-width='1.4'/>")
            out.append(text(x + 8, (y1 + y2) / 2 + 6, lab.strip(), F_BODY, INK, "start", "bold"))
            continue
        out.append(_bracket(X(labels.index(a)), Y(vals[a]) - 24, X(labels.index(b)), Y(vals[b]) - 24, level, lab.strip()))
        level -= 46
    for c in meta["cagr"]:  # cagr=2018>2024:+33%  (labels must be years or the count of periods is the gap)
        pair, _, lab = c.partition(":")
        try:
            a, b = [find(s.strip()) for s in pair.split(">")]
            ia, ib = labels.index(a), labels.index(b)
            calc = ((vals[b] / vals[a]) ** (1 / (ib - ia)) - 1) * 100
            check(lab, calc, f"CAGR {pair}")
        except (SpecError, ValueError, ZeroDivisionError) as e:
            print(f"  ANNOTATION DROPPED: {e}", file=sys.stderr)
            continue
        out.append(_bracket(X(ia), Y(vals[a]) - 24, X(ib), Y(vals[b]) - 24, level, "CAGR " + lab.strip()))
    if any(v < 0 for _, v in data):
        return svg(w, h, "".join(out))
    return native(svg(w, h, "".join(out)), {
        # the frame reaches 30px above the plot (same scale), so a renderer never shrinks the plot to fit labels
        "kind": "column", "box": [0, top - min(30, top), w, ph + min(30, top)], "max": hi * (ph + min(30, top)) / ph, "gap": round((slot - bw) / bw * 100), "cats": labels,
        "series": [{"name": meta.get("metric") or "Value", "vals": [v for _, v in data],
                    "fill": [None if k in fc else (ACCENT if _is_hl(k, hl) else GREY) for k in labels],
                    "dash": [MUTED if k in fc else None for k in labels],
                    "labels": {"fmt": numfmt(unit, [v for _, v in data]), "pos": "out",
                               "color": [ACCENT if _is_hl(k, hl) else INK for k in labels],
                               "bold": [_is_hl(k, hl) for k in labels]}}]})


def ann_waterfall(meta, steps, w, h):
    """start=Approved budget:500; steps signed; end=Final cost; total=+150 (difference bracket, checked)."""
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    start = meta.get("start")
    s_lab, s_val = (start.split(":")[0], num(start.split(":")[1])) if start else ("", 0.0)
    e_lab = meta.get("end", "Total")
    run, bars = s_val, ([(s_lab, 0, s_val, "base")] if start else [])
    for k, v in steps:
        if isinstance(v, str):  # subtotal: a full bar at the running total, styled like the start and end totals
            if ":" in v:  # 'sub:36.86' states it; the drawn bar is always the running total
                try:
                    check(v.split(":", 1)[1], run, f"subtotal {k}")
                except SpecError as e:
                    print(f"  NOTE: {e}; the bar shows the running total", file=sys.stderr)
            bars.append((k, 0, run, "base"))
            continue
        bars.append((k, run, run + v, "step"))
        run += v
    end = run
    bars.append((e_lab, 0, end, "base"))
    n = len(bars)
    slot = w / n
    xl, xrows = _xlabels([k for k, _, _, _ in bars], slot)
    top = (62 if meta.get("total") else 30) + _bracket_room(meta, w, n)
    bottom = 8 + 19 * xrows
    hi = max(0, max(max(a, b) for _, a, b, _ in bars)) * 1.04
    lo = min(0, min(min(a, b) for _, a, b, _ in bars))
    neg_room = 26 if lo < 0 else 0  # a running total below zero: fixed room under the lowest bar for its value
    bottom += neg_room
    # big start/end, small steps: the scale starts at a break value so the steps get the height (break marks on totals)
    brk = _auto_break(meta, s_val, [b for _, _, b, _ in bars] + [a for _, a, _, k in bars if k == "step"],
                      [v for _, v in steps if not isinstance(v, str)]) if start and lo >= 0 else 0.0
    if brk:
        lo = brk
        hi = max(max(a, b) for _, a, b, _ in bars) + (max(max(a, b) for _, a, b, _ in bars) - brk) * 0.04
    ph = h - top - bottom
    Y = lambda v: top + ph - (v - lo) / (hi - lo) * ph
    bw = min(slot * 0.6, 110)
    X = lambda i: i * slot + slot / 2
    out, cols_ = [], []
    for i, (k, a, b, kind) in enumerate(bars):
        x = X(i) - bw / 2
        focal = _is_hl(k, hl)
        if kind == "base":
            col = INK if not focal else ACCENT
            label = fmt_num(b, unit) if b >= 0 else "\u2212" + fmt_num(-b, unit)
        else:  # three roles, the same in every waterfall: totals ink, increases light grey, decreases dark grey
            # (red only with decreases=bad, e.g. a margin bridge where every fall hurts); the named step accent
            down = RED if meta.get("decreases", "").strip().lower() == "bad" else MUTED
            col = ACCENT if focal else (down if b < a else GREY)
            label = signed(b - a, unit)
        y0, y1 = Y(max(a, b)), Y(max(min(a, b), lo) if brk else min(a, b))
        cols_.append(col)
        out.append(f"<rect {ND} x='{x:.1f}' y='{y0:.1f}' width='{bw:.1f}' height='{max(1.5, y1 - y0):.1f}' fill='{col}'/>")
        if brk and kind == "base":  # truncated total: break marks near its foot
            out.append(_break_marks(X(i), y1 - 18, False))
        below = max(a, b) <= 0 and lo < 0  # a bar wholly under zero carries its value underneath
        out.append(text(X(i), y1 + 19 if below else y0 - 7, label, F_BODY, ACCENT if focal else INK, "middle",
                        "bold" if focal or kind == "base" else "normal"))
        out += _xlabel_svg(xl[i], X(i), Y(lo) + neg_room, w, INK if focal or kind == "base" else MUTED, focal or kind == "base")
        if i < n - 1:
            nxt = b if kind == "step" else b
            out.append(f"<line x1='{x + bw:.1f}' x2='{X(i + 1) - bw / 2:.1f}' y1='{Y(nxt):.1f}' y2='{Y(nxt):.1f}' stroke='{MUTED}' stroke-dasharray='3,3'/>")
    out.append(f"<line x1='0' x2='{w}' y1='{Y(max(0, lo)):.1f}' y2='{Y(max(0, lo)):.1f}' stroke='{MUTED}'/>")
    if meta.get("group"):  # group=Label:A>C over a run of steps; a stated subtotal is checked against the steps
        keys = [k for k, _, _, _ in bars]
        out += _col_brackets(_group_spans(meta, keys, [b - a for _, a, b, _ in bars]), X, bw,
                             [Y(max(a, b)) - 23 for _, a, b, _ in bars], slot)
    if meta.get("total"):  # the change start -> end; a stated end total ('total=40.55') is accepted too
        try:
            if not start:
                raise SpecError("total= needs start=")
            try:
                check(meta["total"], end - s_val, "waterfall total change")
                out.append(_bracket(X(0), Y(s_val) - 22, X(n - 1), Y(end) - 22, 18, meta["total"]))
            except SpecError:
                check(meta["total"], end, "waterfall total")  # it is the end value, already labelled on its bar
        except SpecError as e:
            print(f"  ANNOTATION DROPPED: {e}", file=sys.stderr)
    if brk or any(min(a, b) < 0 for _, a, b, _ in bars):  # a hidden base can't carry a bar below zero (or a break): shapes only
        return svg(w, h, "".join(out))
    return native(svg(w, h, "".join(out)), {
        "kind": "stacked", "box": [0, top, w, ph], "max": hi, "gap": round((slot - bw) / bw * 100),
        "cats": [k for k, _, _, _ in bars],
        "series": [{"name": "Base", "vals": [min(a, b) for _, a, b, _ in bars], "hidden": True},
                   {"name": "Value", "vals": [abs(b - a) for _, a, b, _ in bars], "fill": cols_}]})


def _xlabels(labels, slot):
    """Category labels under columns/waterfall bars, all at 16px and horizontal (no rotated text, nothing smaller).
    Each label wraps to its slot, up to 3 lines. When a word is wider than the slot (10+ bars, "Volkswagen"),
    alternate labels drop to a second row, so each has two slots of width. Widths are estimated on the wide side
    (bold), so neighbours never touch. Returns ([(lines, first_row)], rows used)."""
    W = lambda x: tw(x, F_BODY, True) * 1.08
    fits = lambda ls, room: all(W(x) <= room for x in ls)

    def wrap_to(k, room):  # the widest wrap whose lines all fit, else the narrowest
        for chars in range(int(room / (F_BODY * 0.5)), 3, -1):
            ls = _wrap(k, chars)
            if fits(ls, room):
                return ls
        return _wrap(k, 4)
    one = [wrap_to(k, slot - 8) for k in labels]
    if all(fits(ls, slot - 8) and len(ls) <= 3 for ls in one):
        return [(ls, 0) for ls in one], max(len(ls) for ls in one)
    two = [wrap_to(k, 2 * slot - 16) for k in labels]
    depth = max(len(ls) for ls in two)  # every word is kept: a third line beats a dropped word
    return [(ls, depth * (i % 2)) for i, ls in enumerate(two)], 2 * depth


def _xlabel_svg(placed, x, y0, w, color, bold):
    """Draw one placed category label below the axis at y0; kept inside the chart so the first/last never clip."""
    lines, row = placed
    half = max(tw(ln, F_BODY, True) for ln in lines) / 2 + 2
    x = min(max(x, half), w - half)
    return [text(x, y0 + 20 + (row + j) * 19, ln, F_BODY, color, "middle", "bold" if bold else "normal")
            for j, ln in enumerate(lines)]


def _wrap(s, width):
    """Greedy word wrap; a slash is also a break point ('Value/vehicle' -> 'Value/' + 'vehicle')."""
    lines, cur = [], ""
    for wd in re.sub(r"/(?=\S)", "/ ", s).split():
        sep = "" if cur.endswith("/") else " "
        if len(cur) + len(sep) + len(wd) > width and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + sep + wd) if cur else wd
    return lines + [cur]


# ------------------------------------------------------------------ side panel
_KPI = re.compile(r"^((up to|over|under|about|almost|c\.|~|≈)\s*)?[<>+\-−]?\s*(A\$|US\$|\$|£|€)?[\d.,]+\s*(%|[KMB]|k|pp|pts?|x|×|bn|m|GW|MW|TWh|GWh|Mt|kt|t|h|hrs?|yrs?|days?|months?)?(\s*(→|->|to|–|-|in|of|out of)\s*[~+\-−]?(A\$|US\$|\$|£|€)?[\d.,]+\s*(%|[KMB]|k|pp|pts?|x|×|bn|m|GW|MW|TWh|GWh|Mt|kt|t|h|hrs?|yrs?|days?|months?)?)?$", re.I)


def _side_parts(slide):
    """side: lines -> (style, header, rows). Roles: 'header: Takeaways', 'style: tint|dark', 'kpi: 20% | caption',
    'point: head | text'. A point whose head is one short number (or 'a → b') is drawn as a KPI: big, then its caption."""
    style, head, rows = "", "", []
    for r, p, f in items(slide.get("side")):
        txt = " ".join(p).strip()
        if txt.lower() in ("none", "n/a", ""):
            continue
        if r == "style":
            style = p[0].strip().lower()
        elif r in ("header", "head", "title"):
            head = p[0].strip()
        else:
            h0 = p[0].strip()
            kpi = r == "kpi" or (len(h0) <= 16 and bool(_KPI.match(h0)) and not re.fullmatch(r"(19|20)\d\d", h0))  # a year is a label
            rows.append(("kpi" if kpi else "point", p, f))
    return style, head, rows


def side(slide, w=SIDE_W):
    style, head, rows = _side_parts(slide)
    dark = style.startswith("dark")
    ink, mute, rule = (PAPER, "#D1D5DB", "#4B5563") if dark else (INK, "#4B5563" if style.startswith("tint") else MUTED, GREY)  # 4.5:1+ on the tint
    out = []
    if head:
        out.append(f"<div style='font-size:{F_BODY}px;font-weight:700;color:{ink};padding-bottom:6px;"
                   f"border-bottom:2px solid {PAPER if dark else ACCENT};margin-bottom:12px'>{esc(head)}</div>")
    for i, (kind, p, f) in enumerate(rows):
        mb = 16 if i < len(rows) - 1 else 0
        top = "" if (head and i == 0) else f"border-top:{2 if f else 1}px solid {(PAPER if dark else ACCENT) if f else rule};padding-top:8px;"
        rest = p[1] if len(p) > 1 else ""
        if kind == "kpi":
            col = (PAPER if dark else (ACCENT_TEXT if f else INK))  # accent only when marked focal: the chart owns the slide's one focal
            out.append(f"<div style='{top}margin-bottom:{mb}px'>"
                       f"<div class='fitw' data-maxw='{int(w - 4)}' style='font-size:{F_KEY + 4}px;font-weight:700;line-height:1.05;"
                       f"letter-spacing:-.01em;white-space:nowrap;width:max-content;color:{col}'>{hl(esc(p[0]), f and not dark)}</div>"
                       + (para(rest, 15, mute, 400, "margin-top:4px;line-height:1.3") if rest else "") + "</div>")
        else:
            out.append(f"<div style='{top}margin-bottom:{mb}px'>"
                       f"<div style='font-size:{F_BODY}px;font-weight:700;color:{ink};line-height:1.3'>{rich(p[0])}</div>"
                       + (para(rest, F_BODY, mute, 400, "margin-top:3px;line-height:1.3") if rest else "") + "</div>")
    box = (f"background:{INK};padding:16px 16px;border-radius:{RADIUS}px;" if dark else
           f"background:#F3F4F6;padding:16px 16px;border-radius:{RADIUS}px;" if style.startswith("tint") else "")
    return f"<div style='width:{w}px;box-sizing:border-box;{box}'>{''.join(out)}</div>"


def side_height(slide, w=SIDE_W):
    """Estimated height of the side panel at width w, to pick a width it fits in."""
    style, head, rows = _side_parts(slide)
    if style:
        w -= 32
    lines = lambda s, size=F_BODY: max(1, math.ceil(tw(s, size) * 1.08 / max(w - 4, 1)))  # wrapping wastes ~8%
    hgt = (32 if head else 0) + (32 if style else 0)
    for kind, p, _ in rows:
        hgt += 10 + (36 if kind == "kpi" else 21 * lines(p[0])) + (3 + 20 * lines(p[1], 15) if len(p) > 1 else 0)
    return hgt + 16 * (len(rows) - 1)


def _bar_diffs(meta, data):
    """diff=A>B:+n on horizontal bars: [(a, b, label)] for the pairs whose sum checks; the rest are dropped with a note."""
    keys, vals, out = [k for k, _ in data], dict(data), []
    for d in meta.get("diff", []):
        pair, _, lab = d.partition(":")
        try:
            a, b = [resolve(x.strip(), keys) for x in pair.split(">")]
            if not a or not b:
                raise SpecError(f"diff {pair}: names no bar")
            calc = lambda p, q: _diff_calc(lab, vals[p], vals[q])
            try:
                check(lab, calc(a, b), f"diff {pair}")
            except SpecError:  # 'A>B:+4' also reads as 'A is 4 above B'
                check(lab, calc(b, a), f"diff {pair}")
            out.append((a, b, lab.strip()))
        except (SpecError, ZeroDivisionError) as e:
            print(f"  ANNOTATION DROPPED: {e}", file=sys.stderr)
    return out


def ann_bars(meta, data, w, h):
    """Sorted horizontal bars; line=Target:15.8 draws a vertical reference line."""
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    n = len(data)
    # a fixed, generous plot: at least 55% of the content height however few bars; bars stay a readable
    # thickness (capped) and the extra height goes to even gaps, so 2 bars don't turn into slabs
    plot_h = max(0.55 * h, min(h, 96 * n + 40))
    if any(v < 0 for _, v in data):  # variance bars: zero line in the middle, negatives in red
        rows = [(k, v, _is_hl(k, hl) or v < 0) for k, v in data]
        return stage(hbar(rows, w, plot_h, lambda v: signed(v, unit if unit in ("%", "pp") else ""), zero_line=True), w, h)
    lines = [(l.split(":")[0], num(l.split(":")[1])) for l in meta["line"]]
    top = 30 if lines else 4
    row = (plot_h - top) / n
    lfs = F_BODY
    if row >= 2 * 19 + 2:  # room for two-line names (three if the row is tall enough); every word kept
        max_l = 3 if row >= 3 * 19 + 2 else 2

        def fit(k):
            if tw(k) <= 0.3 * w:
                return [k]
            for c in range(18, 60):
                ls = _wrap(k, c)
                if len(ls) <= max_l:
                    return ls
            return [k]
        labs = [(k, fit(k)) for k, _ in data]
        widest = max(tw(x, F_BODY, True) for _, ls in labs for x in ls) + 6
        lab_w = min(0.34 * w, widest)
        lfs = max(12, int(F_BODY * min(1, lab_w / widest)))  # a long name shrinks a little rather than losing words
    else:  # many short rows: one line each, a little smaller if needed, so names never run into the next row
        labs = [(k, [k]) for k, _ in data]
        widest = max(tw(k, F_BODY, True) for k, _ in data) + 6
        lab_w = min(0.42 * w, widest)
        lfs = max(12, int(F_BODY * min(1, lab_w / widest)))
    bh = min(row * 0.62, 46)
    vals_w = max(tw(fmt_num(v, unit), F_BODY, True) for _, v in data) + 12
    hi = max([v for _, v in data] + [v for _, v in lines]) * 1.02
    marks = _bar_diffs(meta, data)  # many bars with diff=: a gap marker at the right, between the two named rows
    mark_w = (24 + max(tw(lab, F_BODY, True) for _, _, lab in marks)) if marks else 0
    pw = w - lab_w - 12 - vals_w - mark_w
    X = lambda v: lab_w + 12 + v / hi * pw
    out = []
    for i, ((k, v), (_, ls)) in enumerate(zip(data, labs)):
        yc = top + i * row + row / 2
        focal = _is_hl(k, hl)
        col = ACCENT if focal else GREY
        out.append(f"<rect {ND} x='{X(0):.1f}' y='{yc - bh / 2:.1f}' width='{X(v) - X(0):.1f}' height='{bh:.1f}' fill='{col}'/>")
        for j, ln in enumerate(ls):  # category outside the bar, left; value outside the bar, right
            out.append(text(lab_w, yc + 6 + (j - (len(ls) - 1) / 2) * 19, ln, lfs, INK, "end", "bold" if focal else "normal"))
        out.append(text(X(v) + 8, yc + 6, fmt_num(v, unit), F_BODY, ACCENT if focal else INK, "start", "bold" if focal else "normal", ND))
    keys = [k for k, _ in data]
    for j, (a, b, lab) in enumerate(marks):
        ia, ib = keys.index(a), keys.index(b)
        ya, yb = top + ia * row + row / 2, top + ib * row + row / 2
        x = lab_w + 12 + pw + vals_w + 4 + j * 6
        out.append(f"<path d='M{x - 6:.1f},{ya:.1f} H{x:.1f} V{yb:.1f} H{x - 6:.1f}' fill='none' stroke='{INK}' stroke-width='1.4'/>")
        out.append(text(x + 6, (ya + yb) / 2 + 6, lab, F_BODY, INK, "start", "bold"))
    for name, v in lines:
        x = X(v)
        lab = f"{name}: {fmt_num(v, unit)}"
        lx = min(max(x, tw(lab, F_BODY, True) / 2), w - tw(lab, F_BODY, True) / 2)  # keep the label on the slide
        out.append(f"<line x1='{x:.1f}' x2='{x:.1f}' y1='{top - 8}' y2='{top + n * row:.1f}' stroke='{INK}' stroke-dasharray='5,4'/>")
        out.append(text(lx, top - 14, lab, F_BODY, INK, "middle", "bold"))
    rev = data[::-1]  # a native bar chart draws its first category at the bottom
    body = "".join(out)
    short = vals_w <= 110  # a long label ('€46,960 estimated value per vehicle') would wrap inside a native chart
    if not short:
        body = body.replace(f" {ND}>", ">")  # untag the value texts (only <text> ends with the tag): they stay shapes
    return stage(native(svg(w, top + n * row + 4, body), {
        "kind": "bar", "box": [lab_w + 12, top, pw + vals_w, n * row], "max": hi * (pw + vals_w) / pw,  # label room, same scale
        "gap": round((row - bh) / bh * 100),
        "cats": [k for k, _ in rev],
        "series": [{"name": meta.get("metric") or "Value", "vals": [v for _, v in rev],
                    "fill": [ACCENT if _is_hl(k, hl) else GREY for k, _ in rev],
                    "labels": {"fmt": numfmt(unit, [v for _, v in rev]), "pos": "out",
                               "color": [ACCENT if _is_hl(k, hl) else INK for k, _ in rev],
                               "bold": [_is_hl(k, hl) for k, _ in rev]} if short else None}]}), w, h)


# ------------------------------------------------------------------ opt-in extras: groups (brackets), bands, notes
F_SMALL = 14  # secondary text in a chart (notes, callouts, column headers, chips); never under 12px


def _drop(msg):
    print(f"  ANNOTATION DROPPED: {msg}", file=sys.stderr)


def _rows_named(spec, keys):
    """'Item A>Item C' (a run), 'A,B,C' (a list) or 'A' -> sorted row indices, or None if any name is unknown."""
    if ">" in spec:
        ends = [resolve(p.strip(), keys) for p in spec.split(">", 1)]
        if not all(ends):
            return None
        a, b = sorted(keys.index(e) for e in ends)
        return list(range(a, b + 1))
    names = [resolve(p, keys) for p in split_list(spec)]
    return sorted({keys.index(r) for r in names}) if names and all(names) else None


def _group_spans(meta, keys, vals):
    """group=Label:First>Last (repeatable) -> [(i0, i1, label)]. A subtotal written in the label ('Core: 24%')
    is checked against the sum of the run's values, and the bracket is dropped if it doesn't hold."""
    out = []
    for g in meta.get("group", []):
        lab, _, rng = g.rpartition(":")
        idx = _rows_named(rng, keys) if lab.strip() else None
        if not idx:
            _drop(f"group '{g[:50]}' names no run of bars (write group=Label:First item>Last item)")
            continue
        i0, i1 = idx[0], idx[-1]
        m = re.search(r":\s*([-+−]?[$€£]?[\d.,]+)\s*(%|pp)?\s*$", lab)
        if m and vals is not None:
            calc = sum(vals[i0:i1 + 1])
            try:
                try:
                    check(m.group(1).replace("$", "").replace("€", "").replace("£", ""), calc, f"group '{lab.strip()}'")
                except SpecError:
                    check(m.group(1).replace("$", "").replace("€", "").replace("£", ""), abs(calc), f"group '{lab.strip()}'")
            except SpecError as e:
                _drop(e)
                continue
        out.append((i0, i1, lab.strip()))
    return out


def _col_brackets(spans, X, bw, tops, slot):
    """A thin bracket over a run of columns, its label above; tops[i] = the y of column i's value label top."""
    out = []
    for i0, i1, lab in spans:
        x0, x1 = X(i0) - bw / 2, X(i1) + bw / 2
        y = min(tops[i0:i1 + 1]) - 8
        mid = (x0 + x1) / 2
        out.append(f"<path d='M{x0:.1f},{y + 6:.1f} V{y:.1f} H{x1:.1f} V{y + 6:.1f} M{mid:.1f},{y:.1f} V{y - 5:.1f}' "
                   f"fill='none' stroke='{MUTED}' stroke-width='1.2'/>")
        lines = _wrap(lab, max(6, int((x1 - x0 + slot * 0.7) / (F_BODY * 0.55))))
        for j, ln in enumerate(lines):
            out.append(text(mid, y - 11 - (len(lines) - 1 - j) * 19, ln, F_BODY, INK, "middle", "bold"))
    return out


def _bracket_room(meta, w, n):
    """Height the group labels need above the columns (0 when there are none)."""
    if not meta.get("group"):
        return 0
    slot = w / max(n, 1)
    lines = max(len(_wrap(g.rpartition(":")[0], max(6, int(slot * 2 / (F_BODY * 0.55))))) for g in meta["group"])
    return 22 + 19 * min(lines, 3)


def _break_marks(x, y, horizontal):
    """Two short diagonal strokes across a truncated bar: the axis does not start at zero."""
    if horizontal:  # a bar along x, cut by a near-vertical slash pair
        return (f"<path d='M{x - 5:.1f},{y + 13:.1f} L{x + 1:.1f},{y - 13:.1f} M{x + 1:.1f},{y + 13:.1f} L{x + 7:.1f},{y - 13:.1f}' "
                f"stroke='{PAPER}' stroke-width='3' fill='none'/>")
    return (f"<path d='M{x - 13:.1f},{y + 5:.1f} L{x + 13:.1f},{y - 1:.1f} M{x - 13:.1f},{y - 1:.1f} L{x + 13:.1f},{y - 7:.1f}' "
            f"stroke='{PAPER}' stroke-width='3' fill='none'/>")


def _auto_break(meta, start, run_vals, steps):
    """The value the scale starts at when a waterfall's start/end dwarf its steps, else 0. 'break=<v>' sets it;
    'break=none' turns it off. Auto: the biggest step is under 20% of the start and every total stays above."""
    b = str(meta.get("break", "")).strip().lower()
    lo_run = min(run_vals)
    if b in ("none", "no", "off", "0"):
        return 0.0
    if b:
        try:
            v = num(b)
        except SpecError:
            return 0.0
        return v if 0 < v < lo_run else 0.0
    big = max([abs(s) for s in steps] or [0])
    if not start or start <= 0 or lo_run <= 0 or big >= 0.2 * start:
        return 0.0
    spread_ = max(run_vals) - lo_run
    raw = lo_run - max(spread_ * 0.9, big)
    mag = 10 ** math.floor(math.log10(max(spread_, big, 1e-9)))  # round to the steps' own scale, not the total's
    v = math.floor(raw / mag) * mag
    return v if 0 < v < lo_run else 0.0


def hrows(rows, w, h, meta, lo=None, hi=None, connect=False, totals=None):
    """Horizontal rows on one grid, used by bars with extras and by the horizontal waterfall.
    Columns, left to right: group brackets | labels | % chips | plot (bar + value) | col2 | notes or callouts.
    rows: dicts with k (label), a, b (bar from a to b), v (value for group sums), lab (value text),
    col (fill), focal, base (a total bar), left (value label left of the bar)."""
    unit = meta.get("unit", "")
    keys = [r["k"] for r in rows]
    n = len(rows)
    vals = [r["v"] for r in rows]

    def named(d, what):
        out = {}
        for k, v in (d or {}).items():
            r = resolve(k, keys)
            if r:
                out[r] = v
            else:
                _drop(f"{what}.{k} names no row")
        return out
    notes, chips = named(meta.get("note"), "note"), named(meta.get("chip"), "chip")
    groups = _group_spans(meta, keys, vals)
    col2 = None
    if meta.get("col2"):
        head, _, cells = meta["col2"].rpartition(":")
        cells = split_list(cells)
        if len(cells) == n:
            col2 = (head.strip(), cells)
        else:
            _drop(f"col2 has {len(cells)} values for {n} rows")
    bands = []
    for b in meta.get("band", []):
        names, _, txt = b.partition(":")
        idx = _rows_named(names, keys)
        if idx:
            bands.append((idx, txt.strip()))
        else:
            _drop(f"band '{b[:40]}' names no row")
    lines_ = [(l.split(":")[0], num(l.split(":")[1])) for l in meta.get("line", [])]
    top = 26 if (col2 and col2[0]) or lines_ else 2
    row = (h - top) / n
    lfs = F_BODY if row >= 24 else max(12, int(row * 0.68))
    sfs = min(F_SMALL, lfs)
    # column widths
    gl = {g: _wrap(g[2], 16) for g in groups}
    gw = min(0.2 * w, max(tw(x, lfs, True) for ls in gl.values() for x in ls) + 26) if groups else 0
    lab_w = min(0.3 * w, max(tw(k, lfs, any(r["focal"] or r.get("base") for r in rows if r["k"] == k)) for k in keys) + 6)
    lfs_k = max(12, int(lfs * min(1, lab_w / max(tw(k, lfs, True) + 6 for k in keys))))
    chip_w = (max(tw(c, sfs, True) for c in chips.values()) + 22) if chips else 0
    c2w = (max([tw(col2[0], sfs, True)] + [tw(c, lfs) for c in col2[1]]) + 24) if col2 else 0
    side_w, nfs = (max(150, 0.24 * w) if any(t for _, t in bands) else 0), F_SMALL
    if notes:  # one size for every note, the largest that keeps each note whole within its row (never cut)
        fit = lambda fs, sw: max(len(_wrap(t, max(10, int((sw - 10) / (fs * 0.5))))) for t in notes.values()) * fs * 1.1 <= row - 4
        nfs, side_w = next(((fs, sw * w) for fs in (F_SMALL, 13, 12) for sw in (0.3, 0.35, 0.4) if fit(fs, sw * w)), (12, 0.4 * w))
    vals_w = max(tw(r["lab"], lfs, True) for r in rows) + 12
    x0 = gw + lab_w + 10 + chip_w
    pw = w - x0 - vals_w - c2w - side_w - (8 if side_w else 0)
    data_lo = min([0] + [min(r["a"], r["b"]) for r in rows]) if lo is None else lo
    data_hi = max([max(r["a"], r["b"]) for r in rows] + [v for _, v in lines_]) if hi is None else hi
    left_room = vals_w if any(r.get("left") and min(r["a"], r["b"]) - data_lo < (data_hi - data_lo) * 0.25 for r in rows) else 0
    X = lambda v: x0 + left_room + (v - data_lo) / ((data_hi - data_lo) or 1) * (pw - left_room)
    Yc = lambda i: top + i * row + row / 2
    bh = min(row * 0.62, 30)
    out = []
    band_r = x0 + pw + vals_w + c2w  # bands run from the labels to the end of the value columns
    for idx, _ in bands:
        for i in idx:
            out.append(f"<rect x='{gw:.1f}' y='{top + i * row + 1:.1f}' width='{band_r - gw:.1f}' height='{row - 2:.1f}' fill='{SOFT}'/>")
    if notes or chips:  # a thin rule between rows ties each note to its bar
        for i in range(1, n):
            y = top + i * row
            out.append(f"<line x1='{gw:.1f}' x2='{w:.1f}' y1='{y:.1f}' y2='{y:.1f}' stroke='{LIGHT}'/>")
    for g0, g1 in zip(groups, groups[1:]):  # a divider between adjacent groups
        if g1[0] == g0[1] + 1:
            y = top + g1[0] * row
            out.append(f"<line x1='{gw - 14:.1f}' x2='{w if notes else band_r:.1f}' y1='{y:.1f}' y2='{y:.1f}' stroke='{GREY}'/>")
    for name, v in lines_:  # reference lines sit under the bars; value labels carry a paper halo over them
        x = X(v)
        lab = f"{name}: {fmt_num(v, unit)}"
        lx = min(max(x, x0 + tw(lab, sfs, True) / 2), x0 + pw + vals_w - tw(lab, sfs, True) / 2)
        out.append(f"<line x1='{x:.1f}' x2='{x:.1f}' y1='{top - 4}' y2='{top + n * row:.1f}' stroke='{INK}' stroke-dasharray='5,4'/>")
        out.append(text(lx, 16, lab, sfs, INK, "middle", "bold"))
    halo = f"stroke='{PAPER}' stroke-width='4' paint-order='stroke'" if lines_ else ""
    ax = X(max(data_lo, 0.0))  # the axis: at zero, or at the plot's left edge when the scale is broken
    out.append(f"<line x1='{ax:.1f}' x2='{ax:.1f}' y1='{top:.1f}' y2='{top + n * row:.1f}' stroke='{MUTED}'/>")
    for i, r in enumerate(rows):
        yc = Yc(i)
        xa, xb = X(min(r["a"], r["b"])), X(max(r["a"], r["b"]))
        out.append(f"<rect x='{xa:.1f}' y='{yc - bh / 2:.1f}' width='{max(1.5, xb - xa):.1f}' height='{bh:.1f}' fill='{r['col']}'/>")
        if r.get("base") and data_lo > 0:
            out.append(_break_marks(xa + 16, yc, True))
        bold = "bold" if r["focal"] or r.get("base") else "normal"
        out.append(text(gw + lab_w, yc + lfs_k * 0.36, r["k"], lfs_k, INK, "end", bold))
        vcol = ACCENT if r["focal"] else INK
        if r.get("left"):
            out.append(text(xa - 6, yc + lfs * 0.36, r["lab"], lfs, vcol, "end", bold, halo))
        else:
            out.append(text(xb + 6, yc + lfs * 0.36, r["lab"], lfs, vcol, "start", bold, halo))
        if connect and i < n - 1:  # waterfall: the running total carries down to the next bar
            xr = X(r["b"])
            out.append(f"<line x1='{xr:.1f}' x2='{xr:.1f}' y1='{yc + bh / 2:.1f}' y2='{Yc(i + 1) - bh / 2:.1f}' stroke='{MUTED}' stroke-dasharray='3,3'/>")
        if r["k"] in chips:
            c = chips[r["k"]]
            neg = c.strip().startswith(("-", "−"))
            red = neg and meta.get("decreases", "").strip().lower() == "bad"
            cx = gw + lab_w + 10
            out.append(f"<rect x='{cx:.1f}' y='{yc - 11:.1f}' width='{chip_w - 10:.1f}' height='22' rx='{min(RADIUS, 4)}' fill='{LIGHT}'/>")
            out.append(text(cx + (chip_w - 10) / 2, yc + 5, c.replace("-", "−"), sfs, RED if red else INK, "middle", "bold"))
        if col2:
            out.append(text(x0 + pw + vals_w + c2w - 10, yc + lfs * 0.36, col2[1][i], lfs, INK, "end",
                            "bold" if r["focal"] else "normal"))
        if r["k"] in notes:
            nx = w - side_w + 8
            nl = _wrap(notes[r["k"]], max(10, int((side_w - 10) / (nfs * 0.5))))
            for j, ln in enumerate(nl):
                out.append(text(nx, yc + nfs * 0.36 + (j - (len(nl) - 1) / 2) * nfs * 1.1, ln, nfs, INK, "start"))
    if col2 and col2[0]:
        out.append(text(x0 + pw + vals_w + c2w - 10, 16, col2[0], sfs, MUTED, "end", "bold"))
    for (i0, i1, lab) in groups:  # bracket at the left, its label beside it
        y0_, y1_ = top + i0 * row + 4, top + (i1 + 1) * row - 4
        bx = gw - 8
        out.append(f"<path d='M{bx + 5:.1f},{y0_:.1f} H{bx:.1f} V{y1_:.1f} H{bx + 5:.1f}' fill='none' stroke='{MUTED}' stroke-width='1.2'/>")
        ls = gl[(i0, i1, lab)]
        for j, ln in enumerate(ls):
            out.append(text(bx - 8, (y0_ + y1_) / 2 + lfs * 0.36 + (j - (len(ls) - 1) / 2) * lfs * 1.2, ln, lfs, INK, "end", "bold"))
    if totals:  # (label, row_index): the checked net change, beside the end bar's value
        lab, i = totals
        r = rows[i]
        out.append(text(X(max(r["a"], r["b"])) + 12 + tw(r["lab"], lfs, True), Yc(i) + lfs * 0.36,
                        f"({lab.strip()} net)", lfs, MUTED, "start", "bold"))
    # callouts: boxes in the right column, each tied to its banded rows by a connector
    calls = [(idx, t) for idx, t in bands if t]
    if calls:
        bx0 = w - side_w + 16
        cpl = max(10, int((side_w - 16 - 20) / (F_SMALL * 0.52)))
        boxes = []
        for idx, t in calls:
            ls = _wrap(t, cpl)
            bh_ = len(ls) * 18 + 14
            boxes.append([sum(Yc(i) for i in idx) / len(idx) - bh_ / 2, bh_, ls, idx])
        boxes.sort(key=lambda b: b[0])
        for j in range(len(boxes)):  # push apart, keep on the chart
            if j:
                boxes[j][0] = max(boxes[j][0], boxes[j - 1][0] + boxes[j - 1][1] + 10)
            boxes[j][0] = max(top, min(boxes[j][0], h - boxes[j][1]))
        for by, bh_, ls, idx in boxes:
            xm = band_r + 8
            ys = [Yc(i) for i in idx] + [by + bh_ / 2]
            out.append("".join(f"<line x1='{band_r:.1f}' x2='{xm:.1f}' y1='{Yc(i):.1f}' y2='{Yc(i):.1f}' stroke='{MUTED}'/>" for i in idx))
            out.append(f"<line x1='{xm:.1f}' x2='{xm:.1f}' y1='{min(ys):.1f}' y2='{max(ys):.1f}' stroke='{MUTED}'/>"
                       f"<line x1='{xm:.1f}' x2='{bx0:.1f}' y1='{by + bh_ / 2:.1f}' y2='{by + bh_ / 2:.1f}' stroke='{MUTED}'/>")
            out.append(f"<rect x='{bx0:.1f}' y='{by:.1f}' width='{w - bx0 - 1:.1f}' height='{bh_:.1f}' fill='{PAPER}' stroke='{GREY}'/>")
            for j, ln in enumerate(ls):
                out.append(text(bx0 + 10, by + 7 + 14 + j * 18, ln, F_SMALL, INK, "start"))
    return svg(w, h, "".join(out))


def bars_plus(meta, data, w, h):
    """type=bar with any of group=, band=, col2=, note.<Item>=: the same bars on the shared row grid."""
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    rows = [{"k": k, "a": 0.0, "b": v, "v": v, "lab": fmt_num(v, unit) if v >= 0 else signed(v, unit),
             "col": ACCENT if _is_hl(k, hl) else GREY, "focal": _is_hl(k, hl), "left": v < 0} for k, v in data]
    return hrows(rows, w, h, meta)


def waterfall_h(meta, steps, w, h):
    """type=waterfall; orient=h: start bar on top, one row per step, end bar at the bottom. A start whose steps
    are all decreases that end at zero is a decomposition (no end bar; parts shown as positive values)."""
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    start = meta.get("start")
    s_lab, s_val = (start.split(":")[0], num(start.split(":")[1])) if start else ("", 0.0)
    nums = [v for _, v in steps if not isinstance(v, str)]
    decomp = bool(start) and nums and all(v < 0 for v in nums) and abs(s_val + sum(nums)) < 1e-6 * max(1, abs(s_val))
    down = RED if meta.get("decreases", "").strip().lower() == "bad" else MUTED
    rows, run = [], s_val
    if start:
        rows.append({"k": s_lab, "a": 0.0, "b": s_val, "v": s_val, "lab": fmt_num(s_val, unit), "col": ACCENT if _is_hl(s_lab, hl) else INK,
                     "focal": _is_hl(s_lab, hl), "base": True})
    for k, v in steps:
        f = _is_hl(k, hl)
        if isinstance(v, str):  # subtotal
            rows.append({"k": k, "a": 0.0, "b": run, "v": run, "lab": fmt_num(run, unit), "col": ACCENT if f else INK, "focal": f, "base": True})
            continue
        if decomp:
            rows.append({"k": k, "a": run + v, "b": run, "v": -v, "lab": fmt_num(-v, unit), "col": ACCENT if f else GREY, "focal": f})
        else:
            rows.append({"k": k, "a": run, "b": run + v, "v": v, "lab": signed(v, unit),
                         "col": ACCENT if f else (down if v < 0 else GREY), "focal": f, "left": v < 0})
        run += v
    tot = None
    if not decomp:
        e_lab = meta.get("end", "Total")
        rows.append({"k": e_lab, "a": 0.0, "b": run, "v": run, "lab": fmt_num(run, unit), "col": ACCENT if _is_hl(e_lab, hl) else INK,
                     "focal": _is_hl(e_lab, hl), "base": True})
        if meta.get("total") and start:
            try:
                check(meta["total"], run - s_val, "waterfall total change")
                tot = (meta["total"], len(rows) - 1)
            except SpecError as e:
                _drop(e)
    runs = [r["b"] for r in rows if r.get("base")] + [max(r["a"], r["b"]) for r in rows] + [min(r["a"], r["b"]) for r in rows]
    brk = _auto_break(meta, s_val, [x for x in runs if x != 0] or [0], nums) if start and not decomp else 0.0
    if brk:
        for r in rows:
            if r.get("base"):
                r["a"] = brk
    return hrows(rows, w, h, meta, lo=brk if brk else None, connect=True, totals=tot)


def mekko(meta, data, w, h):
    """type=mekko; x=Product 1:89,Product 2:83 (widths); then Segment=s1,s2 (% of each column, summing to 100).
    With one series of plain values (Average price=22727,24103) it is a variable-width bar: width x height = total."""
    cols = [(c.split(":")[0].strip(), num(c.split(":")[1])) for c in meta["x"].split(",")]
    segs = [(k, [num(x) for x in v.split(",")]) for k, v in data]
    if len(segs) == 1 and len(segs[0][1]) == len(cols) and any(abs(v - 100) > 1 for v in segs[0][1]):
        return varwidth(meta, cols, segs[0], w, h)
    hl = meta.get("highlight", "")
    for j, (c, _) in enumerate(cols):
        tot = sum(sv[j] for _, sv in segs)
        if abs(tot - 100) > 1:
            raise SpecError(f"mekko column '{c}' sums to {tot:g}%, not 100%")
    from labels import rows_1d
    lab_w, top = max(tw(k) for k, _ in segs) + 14, 28
    pw = w - lab_w
    total = sum(v for _, v in cols)
    spans, x = [], lab_w
    for _, cw in cols:
        spans.append((x + cw / total * pw / 2, 0))
        x += cw / total * pw
    names = [(cx, tw(c, F_BODY) * 1.08) for (cx, _), (c, _) in zip(spans, cols)]
    placed = rows_1d(names, lab_w, w, max_rows=3)  # a name wider than its column drops a row, with a leader
    if not placed:
        raise SpecError("mekko: too many narrow columns to label; group the smallest")
    pos, nrows = placed
    bottom = 8 + 20 * nrows + 2
    ph = h - top - bottom
    out, x = [], lab_w
    shades = [GREY, LIGHT, "#AEB4BE", "#DADDE2", "#9CA3AF"]
    for j, (c, cw) in enumerate(cols):
        ww = cw / total * pw
        y = top
        for i, (k, sv) in enumerate(segs):
            hh = sv[j] / 100 * ph
            focal = _is_hl(k, hl)
            out.append(f"<rect x='{x:.1f}' y='{y:.1f}' width='{ww:.1f}' height='{hh:.1f}' fill='{ACCENT if focal else shades[i % 5]}' stroke='{PAPER}' stroke-width='2'/>")
            if hh > 22 and ww > tw(f"{sv[j]:g}%") + 6:
                out.append(text(x + ww / 2, y + hh / 2 + 6, f"{sv[j]:g}%", F_BODY, ON_ACCENT if focal else INK, "middle", "bold" if focal else "normal"))
            if j == 0:
                out.append(text(lab_w - 8, y + hh / 2 + 6, k, F_BODY, ACCENT if focal else INK, "end", "bold" if focal else "normal"))
            y += hh
        out.append(text(x + ww / 2, top - 8, fmt_num(cw, meta.get("unit", "")), F_BODY, INK, "middle", "bold"))
        r, lx = pos[j]
        ly = top + ph + 20 + r * 20
        if r:  # leader from the column's foot to its name
            out.append(f"<line x1='{x + ww / 2:.1f}' x2='{x + ww / 2:.1f}' y1='{top + ph + 3:.1f}' y2='{ly - 14:.1f}' stroke='{MUTED}' stroke-width='1'/>")
        out.append(text(lx, ly, c, F_BODY, MUTED, "middle"))
        x += ww
    return svg(w, h, "".join(out))


def varwidth(meta, cols, seg, w, h):
    """Variable-width bars (a 'bar Mekko'): width = the x share (e.g. units), height = the value (e.g. price).
    Names sit under each column; one too wide for its column drops to a lower row with a leader line."""
    from labels import rows_1d
    name, vals = seg
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    total = sum(v for _, v in cols)
    fmt = lambda v: fmt_num(v, unit)
    names = [(c, tw(c, F_BODY, True) * 1.08) for c, _ in cols]
    xs, x = [], 0.0
    for _, cw in cols:
        xs.append((x, cw / total * w))
        x += cw / total * w
    placed = rows_1d([(x0 + ww / 2, nw) for (x0, ww), (_, nw) in zip(xs, names)], 0, w, max_rows=3) \
        or rows_1d([(x0 + ww / 2, nw) for (x0, ww), (_, nw) in zip(xs, names)], 0, w, max_rows=6, gap=2)
    if not placed:
        raise SpecError("varwidth: too many narrow columns to label; group the smallest")
    pos, nrows = placed
    vlab = [(x0 + ww / 2, tw(fmt(v), F_BODY, True) * 1.08) for (x0, ww), v in zip(xs, vals)]
    focal_i = [i for i, (c, _) in enumerate(cols) if _is_hl(c, hl)]
    vplaced = rows_1d(vlab, 0, w, max_rows=1, gap=6, partial=True, first=focal_i)  # values that don't fit are left off
    vrows = 1
    top, bottom = 10 + 20 * max(1, vrows), 10 + 20 * nrows + 6
    hi = max(vals) * 1.02
    ph = h - top - bottom
    Y = lambda v: top + ph - v / hi * ph
    out = []
    for i, ((x0, ww), v, (c, _)) in enumerate(zip(xs, vals, cols)):
        focal = _is_hl(c, hl)
        out.append(f"<rect x='{x0:.1f}' y='{Y(v):.1f}' width='{ww:.1f}' height='{Y(0) - Y(v):.1f}' "
                   f"fill='{ACCENT if focal else GREY}' stroke='{PAPER}' stroke-width='2'/>")
        r, lx = pos[i]
        ly = Y(0) + 20 + r * 20
        if r:  # leader from the column's foot to its name
            out.append(f"<line x1='{x0 + ww / 2:.1f}' x2='{x0 + ww / 2:.1f}' y1='{Y(0) + 3:.1f}' y2='{ly - 14:.1f}' stroke='{MUTED}' stroke-width='1'/>")
        out.append(text(lx, ly, c, F_BODY, ACCENT if focal else INK, "middle", "bold" if focal else "normal"))
        vr, vx = vplaced[0][i]
        if vr is not None:
            out.append(text(vx, Y(v) - 6, fmt(v), F_BODY, ACCENT if focal else INK, "middle", "bold" if focal else "normal"))
    out.append(f"<line x1='0' x2='{w}' y1='{Y(0):.1f}' y2='{Y(0):.1f}' stroke='{MUTED}'/>")
    return svg(w, h, "".join(out))


# ------------------------------------------------------------------ before -> after
def before_after(slide, w=CW, h=CH):
    it = items(slide.get("visual"))
    get = lambda role: next((p for r, p, _ in it if r == role), None)
    b, a, d = get("before"), get("after"), get("change")
    if not b or not a:
        raise SpecError("before-after needs 'before:' and 'after:' lines (label | value | note)")
    aw = 170 if d and len(" ".join(d)) > 14 else 130
    vlen = max(len(b[1]) if len(b) > 1 else 0, len(a[1]) if len(a) > 1 else 0)
    vsize = 64 if vlen <= 9 else F_STAT if vlen <= 28 else F_KEY  # both values at one size, sized to the longer

    def block(p, focal):
        col = ACCENT_TEXT if focal else MUTED
        return (f"<div style='flex:1;border-top:4px solid {ACCENT if focal else GREY};padding-top:14px'>"
                f"<div style='font-size:{F_HEAD}px;font-weight:700;color:{INK}'>{esc(p[0])}</div>"
                + ((f"<div style='margin-top:10px'>{gap_cell(p[1])}</div>" if is_gap(p[1]) else
                    f"<div style='font-size:{vsize}px;font-weight:700;color:{col};line-height:1.1;margin-top:10px'>{hl(esc(p[1]), focal)}</div>") if len(p) > 1 else "")
                + (para(p[2], F_BODY, MUTED, 400, "margin-top:10px") if len(p) > 2 else "") + "</div>")
    arrow = (f"<div style='width:{aw}px;text-align:center;padding:52px 14px 0'>{svg(100, 30, f'<path d=\'M4,15 H86 M76,5 L90,15 L76,25\' stroke=\'{INK}\' stroke-width=\'2.5\' fill=\'none\'/>')}"
             + (f"<div style='font-size:{F_HEAD if len(d[0]) <= 14 else F_BODY}px;font-weight:700;color:{INK};margin-top:6px'>{esc(d[0])}</div>" if d else "")
             + (para(d[1], F_BODY, MUTED, 400, "margin-top:4px") if d and len(d) > 1 else "") + "</div>")
    return stage(f"<div style='width:{w}px;display:flex'>{block(b, False)}{arrow}{block(a, True)}</div>", w, h)


# ------------------------------------------------------------------ progress vs target
def progress(slide, w=CW, h=CH):
    """bar: label | actual | target | unit   (one or more rows; the gap is drawn, not described)."""
    rows = [(p, f) for r, p, f in items(slide.get("visual")) if r == "bar"]
    if not rows:
        raise SpecError("progress needs 'bar: label | actual | target' lines")
    hi = max(max(num(p[1]), num(p[2])) for p, _ in rows) * 1.1
    lab_w = min(0.3 * w, max(tw(p[0], F_BODY, True) for p, _ in rows) + 12)
    pw = w - lab_w - 110
    step = max(76, min(110, (0.7 * h - 30) / len(rows)))
    out = []
    for i, (p, f) in enumerate(rows):
        unit = p[3] if len(p) > 3 else ""
        a, t = num(p[1]), num(p[2])
        y = 34 + i * step
        X = lambda v: lab_w + v / hi * pw
        out.append(f"<rect x='{lab_w}' y='{y}' width='{pw}' height='30' fill='{LIGHT}'/>")
        out.append(f"<rect x='{lab_w}' y='{y}' width='{X(a) - lab_w:.1f}' height='30' fill='{ACCENT if f or len(rows) == 1 else GREY}'/>")
        out.append(f"<line x1='{X(t):.1f}' x2='{X(t):.1f}' y1='{y - 8}' y2='{y + 38}' stroke='{INK}' stroke-width='2.5'/>")
        out.append(text(X(t), y - 13, f"Target {fmt_num(t, unit)}", F_BODY, INK, "middle", "bold"))
        out.append(text(lab_w - 12, y + 21, p[0], F_BODY, INK, "end", "bold"))
        inside = a > t * 0.85
        out.append(text(min(X(a), X(t)) - 8 if inside else X(a) + 6, y + 21, fmt_num(a, unit), F_BODY,
                        (ON_ACCENT if (f or len(rows) == 1) else INK) if inside else INK, "end" if inside else "start", "bold"))
        gap_unit = " pp" if unit == "%" else unit  # a gap between two percentages is in points
        out.append(text(lab_w + pw + 10, y + 21, f"gap {signed(a - t, '')}{gap_unit}", F_BODY, RED if a < t else INK, "start", "bold"))
    return stage(svg(w, 34 + (len(rows) - 1) * step + 46, "".join(out)), w, h)


# ------------------------------------------------------------------ pillars
def pillars(slide, w=CW, h=CH):
    it = items(slide.get("visual"))
    top = next((p for r, p, _ in it if r == "top"), None)
    cols = [(p, f) for r, p, f in it if r == "pillar"]
    if 6 <= len(cols) <= 10:
        return pillar_grid(top, cols, w, h)
    if not 2 <= len(cols) <= 5:
        raise SpecError("pillars needs 2-10 'pillar: label | proof | detail' lines")
    head = (f"<div style='background:{INK};color:{PAPER};font-size:{F_BODY}px;font-weight:700;padding:13px 18px'>"
            f"{esc(' — '.join(top))}</div>") if top else ""
    cols = [(_split_img(p), f) for p, f in cols]

    def heading(lab, f):
        """The pillar's name is its heading, set large. An ordinal the spec wrote ('1 Achievable') becomes a number."""
        m = re.match(r"^(\d{1,2})[.)]?\s+(.+)$", lab)
        num_ = (f"<div style='font-size:{F_STAT}px;font-weight:700;line-height:1;color:{ACCENT_TEXT if f else MUTED};"
                f"margin-bottom:10px'>{esc(m.group(1))}</div>") if m else ""
        return num_ + (f"<div style='font-size:{F_KEY if len(lab) <= 24 else F_HEAD}px;font-weight:700;line-height:1.15;"
                       f"color:{INK}'>{esc(m.group(2) if m else lab)}</div>")
    body = "".join(
        f"<div style='flex:1;border-top:4px solid {ACCENT if f else GREY};padding-top:16px'>"
        + (img_tag(im, "100%", 96, p[0], "margin-bottom:10px") if im else "")
        + heading(p[0], f)
        + (_proof(p[1], f) if len(p) > 1 else "")
        + (para(p[2], F_BODY, MUTED, 400, "margin-top:6px") if len(p) > 2 else "") + "</div>" for (p, im), f in cols)
    return stage(f"{head}<div style='display:flex;gap:28px'>{body}</div>", w, h, gap=30)


def pillar_grid(top, cols, w, h):
    """6-10 pillars (a numbered agenda, a list of trends): two rows of up to five, each a big index number over
    a short phrase. An ordinal the spec wrote ('3 Pricing') is kept; otherwise they are numbered 01, 02, ..."""
    n = len(cols)
    per = math.ceil(n / 2)
    gap = 24
    cw = (w - gap * (per - 1)) / per
    head = (f"<div style='background:{INK};color:{PAPER};font-size:{F_BODY}px;font-weight:700;padding:11px 18px'>"
            f"{esc(' — '.join(top))}</div>") if top else ""
    cells = []
    for i, (p, f) in enumerate(cols):
        m = re.match(r"^(\d{1,2})[.)]?\s+(.+)$", p[0])
        idx, lab = (m.group(1).zfill(2), m.group(2)) if m else (f"{i + 1:02d}", p[0])
        cells.append(f"<div style='border-top:{3 if f else 1}px solid {ACCENT if f else GREY};padding-top:10px'>"
                     f"<div style='font-size:{F_KEY}px;font-weight:700;line-height:1;color:{ACCENT_TEXT if f else MUTED}'>{esc(idx)}</div>"
                     f"<div style='font-size:{F_HEAD if len(lab) <= 30 else F_BODY}px;font-weight:700;line-height:1.2;color:{INK};margin-top:8px'>{esc(lab)}</div>"
                     + "".join(para(x, F_BODY, MUTED, 400, "margin-top:4px;line-height:1.3") for x in p[1:3]) + "</div>")
    grid = (f"<div style='display:grid;grid-template-columns:repeat({per}, {cw:.0f}px);column-gap:{gap}px;row-gap:28px'>"
            f"{''.join(cells)}</div>")
    return stage(head + grid, w, h, gap=26)


# ------------------------------------------------------------------ 2x2 matrix
def _place_point_labels(pts, boxes, area, fs):
    """Label each point (x, y, name, r) without touching another label, a dot or a reserved box. Tries the four
    sides first, then further out with a leader line. area = (x0, y0, x1, y1) the labels must stay inside.
    Returns [(x, y_baseline, anchor, leader or None)] in input order."""
    hit = lambda a, b: not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])
    dots = [(x - r - 2, y - r - 2, x + r + 2, y + r + 2) for x, y, _, r in pts]
    taken, out = list(boxes), [None] * len(pts)
    order = sorted(range(len(pts)), key=lambda i: pts[i][1])
    for i in order:
        x, y, name, r = pts[i]
        lw, lh = tw(name, fs) + 4, fs * 1.25
        cands = []
        for d in (0, 22, 44):  # d > 0: the label sits further out, tied to its dot by a leader
            g = r + 5 + d
            cands += [("start", x + g, y, x + g, y - lh / 2), ("end", x - g, y, x - g - lw, y - lh / 2),
                      ("middle", x, y - g - lh / 2, x - lw / 2, y - g - lh), ("middle", x, y + g + lh / 2, x - lw / 2, y + g)]
            if d:
                cands += [("start", x + g * 0.7, y - g * 0.7, x + g * 0.7, y - g * 0.7 - lh / 2),
                          ("start", x + g * 0.7, y + g * 0.7, x + g * 0.7, y + g * 0.7 - lh / 2),
                          ("end", x - g * 0.7, y - g * 0.7, x - g * 0.7 - lw, y - g * 0.7 - lh / 2),
                          ("end", x - g * 0.7, y + g * 0.7, x - g * 0.7 - lw, y + g * 0.7 - lh / 2)]
        pick = None
        for k, (anc, ax, ay, bx, by) in enumerate(cands):
            b = (bx, by, bx + lw, by + lh)
            if b[0] < area[0] or b[2] > area[2] or b[1] < area[1] or b[3] > area[3]:
                continue
            if not any(hit(b, o) for o in taken + [d for j, d in enumerate(dots) if j != i]):
                pick = (anc, ax, ay, b, k >= 4)
                break
        if pick is None:  # nowhere is clear: the right side, inside the area
            anc, ax, ay, bx, by = cands[0]
            pick = (anc, min(ax, area[2] - lw), ay, (bx, by, bx + lw, by + lh), False)
        anc, ax, ay, b, far = pick
        taken.append(b)
        lead = None
        if far:  # leader from the dot's edge to the label's near edge
            ex = b[0] if anc == "start" else b[2] if anc == "end" else (b[0] + b[2]) / 2
            ey = (b[1] + b[3]) / 2 if anc != "middle" else (b[3] if b[3] <= y else b[1])
            dx, dy = ex - x, ey - y
            dist = max(1e-6, (dx * dx + dy * dy) ** 0.5)
            lead = (x + dx / dist * (r + 1), y + dy / dist * (r + 1), ex, ey)
        out[i] = (ax, ay + fs * 0.36, anc, lead)
    return out


def matrix(slide, w=CW, h=CH):
    """axes: x label | y label; quadrant: top-left | top-right | bottom-left | bottom-right;
    item: name | x | y  (x, y in 0-10 from printed scores, or low/mid/high when the source only ranks).
    The plot fills the content area; quadrant names sit in the outer corners, outside the band points use;
    item labels avoid each other, the dots and the quadrant names (with a leader when moved out)."""
    it = items(slide.get("visual"))
    axes = next((p for r, p, _ in it if r == "axes"), ["", ""])
    quad = next((p for r, p, _ in it if r == "quadrant"), ["", "", "", ""])
    pts = [(p, f) for r, p, f in it if r == "item"]
    pos = {"low": 2, "mid": 5, "high": 8}
    L, T = 2, 26
    R, B = w - 2, h - 32
    fs = F_BODY if len(pts) <= 8 else F_SMALL
    strip = 30  # the quadrant names' band at the top and bottom of the plot; points stay out of it
    out = [f"<rect x='{L}' y='{T}' width='{R - L}' height='{B - T}' fill='{PAPER}' stroke='{GREY}'/>",
           f"<line x1='{(L + R) / 2}' x2='{(L + R) / 2}' y1='{T}' y2='{B}' stroke='{GREY}'/>",
           f"<line x1='{L}' x2='{R}' y1='{(T + B) / 2}' y2='{(T + B) / 2}' stroke='{GREY}'/>"]
    boxes = []
    for i, (qx, qy) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]):
        if i < len(quad) and quad[i]:
            x = L + 10 if qx == 0 else R - 10
            y = T + 21 if qy == 0 else B - 10
            out.append(text(x, y, quad[i], F_BODY, MUTED, "start" if qx == 0 else "end", "bold"))
            qw = tw(quad[i], F_BODY, True)
            boxes.append((x if qx == 0 else x - qw, y - 16, x + qw if qx == 0 else x, y + 4))
    out.append(text((L + R) / 2, B + 24, axes[0] + " →", F_BODY, INK, "middle", "bold"))
    if len(axes) > 1 and axes[1]:  # y-axis name stays horizontal (no rotated text): top-left, pointing up
        out.append(text(L, T - 9, "↑ " + axes[1], F_BODY, INK, "start", "bold"))
    placed = []
    for p, f in pts:
        xv = pos.get(p[1].lower(), None) if not p[1].replace(".", "").isdigit() else num(p[1])
        yv = pos.get(p[2].lower(), None) if not p[2].replace(".", "").isdigit() else num(p[2])
        if xv is None or yv is None:
            raise SpecError(f"matrix item '{p[0]}' needs x and y as 0-10 or low/mid/high")
        cx = L + 14 + xv / 10 * (R - L - 28)
        cy = B - strip - yv / 10 * (B - T - 2 * strip)
        placed.append((cx, cy, p[0], 8 if f else 6, f))
    labs = _place_point_labels([(x, y, n, r) for x, y, n, r, _ in placed], boxes, (L + 2, T + 2, R - 2, B - 2), fs)
    for (cx, cy, name, r, f), (lx, ly, anc, lead) in zip(placed, labs):
        out.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r}' fill='{ACCENT if f else MUTED}'/>")
        if lead:
            out.append(f"<line x1='{lead[0]:.1f}' y1='{lead[1]:.1f}' x2='{lead[2]:.1f}' y2='{lead[3]:.1f}' stroke='{MUTED}' stroke-width='1'/>")
        out.append(text(lx, ly, name, fs, ACCENT if f else INK, anc, "bold" if f else "normal",
                        f"stroke='{PAPER}' stroke-width='4' paint-order='stroke'"))  # clear of the quadrant lines
    return svg(w, h, "".join(out))


# ------------------------------------------------------------------ timeline / roadmap
def timeline(slide, w=CW, h=CH):
    """milestone: date | label | note ; mark the one that matters with 'focal'; 'today: date' optional."""
    it = items(slide.get("visual"))
    ms = [(p, f) for r, p, f in it if r == "milestone"]
    if not 2 <= len(ms) <= 7:
        raise SpecError("timeline needs 2-7 'milestone:' lines")
    n = len(ms)
    slot = w / n                       # each milestone owns an equal slot; its text wraps inside it
    X = lambda i: slot / 2 + i * slot
    for fs in range(F_BODY, 12, -1):  # whole labels, never cut mid-phrase: shrink the type (to 13px) before wrapping past 4 lines
        cpl = max(8, int((slot - 14) / (fs * 0.52)))
        labs = [_wrap(p[1], cpl) if len(p) > 1 else [] for p, _ in ms]
        notes = [_wrap(p[2], cpl) if len(p) > 2 else [] for p, _ in ms]
        if max(len(x) for x in labs) <= 4 and max([len(x) for x in notes] + [0]) <= 4:
            break
    lh = round(21 * fs / F_BODY)
    y = 44                             # the line; dates above it, label and note below
    ly = y + 42
    ny = ly + lh * max(len(l) for l in labs) + 12
    tall = ny + lh * max([len(x) for x in notes] + [0])
    out = [f"<line x1='0' x2='{w}' y1='{y}' y2='{y}' stroke='{GREY}' stroke-width='3'/>"]
    for i, (p, f) in enumerate(ms):
        col = ACCENT if f else INK
        out.append(f"<circle cx='{X(i):.1f}' cy='{y}' r='{10 if f else 7}' fill='{col if f else PAPER}' stroke='{col}' stroke-width='2.5'/>")
        out.append(text(X(i), y - 22, p[0], F_HEAD, col, "middle", "bold"))
        for j, ln in enumerate(labs[i]):
            out.append(text(X(i), ly + j * lh, ln, fs, col, "middle", "bold"))
        for j, ln in enumerate(notes[i]):
            out.append(text(X(i), ny + j * lh, ln, fs, MUTED, "middle"))
    return stage(svg(w, tall, "".join(out)), w, h)


# ------------------------------------------------------------------ evidence card
def evidence(slide, w=CW, h=CH):
    """quote: text with the key phrase in *asterisks* ; by: who, where ; line: the figure that backs it (optional)."""
    it = items(slide.get("visual"))
    qs_all = [p for r, p, _ in it if r == "quote"]
    if 2 <= len(qs_all) <= 3:
        return quotes(qs_all, [p for r, p, _ in it if r == "by"], w, h)
    q = next((p for r, p, _ in it if r == "quote"), None)
    by = next((p for r, p, _ in it if r == "by"), None)
    if not q:
        raise SpecError("evidence needs a 'quote:' line")
    parts = esc(" | ".join(q)).split("*")
    html = "".join(f"<span style='color:{ACCENT_TEXT};font-weight:700'>{x}</span>" if i % 2 else x for i, x in enumerate(parts))
    qs = F_KEY if len(" ".join(q)) <= 220 else F_HEAD + 2
    line = next((p for r, p, _ in it if r == "line"), None)  # a quote is backed by a number where the source has one
    foot = para(" · ".join(line), F_BODY, INK, 400, f"border-top:1px solid {LIGHT};padding-top:12px") if line else ""
    return stage(f"<div style='width:{w}px;border-left:5px solid {ACCENT};padding:14px 0 14px 28px'>"
                 f"<div style='font-size:{qs}px;line-height:1.4;color:{INK}'>“{html}”</div>"
                 + (para("— " + " · ".join(by), F_BODY, MUTED, 400, "margin-top:20px") if by else "") + "</div>" + foot, w, h, gap=34)


def quotes(qs, bys, w, h):
    """2-3 'quote:' lines, each paired in order with its 'by:' line: a column of quotes, one rule each."""
    total = sum(len(" | ".join(q)) for q in qs)
    fs = F_HEAD if total <= 120 * len(qs) else F_BODY
    blocks = []
    for i, q in enumerate(qs):
        parts = esc(" | ".join(q)).split("*")
        html = "".join(f"<span style='color:{ACCENT_TEXT};font-weight:700'>{x}</span>" if k % 2 else x for k, x in enumerate(parts))
        by = bys[i] if i < len(bys) else None
        key = "*" in " ".join(q)  # a quote with a *key phrase* carries the accent rule; the others stay grey
        blocks.append(f"<div style='border-left:4px solid {ACCENT if key else GREY};padding:6px 0 6px 22px'>"
                      f"<div style='font-size:{fs}px;line-height:1.4;color:{INK}'>“{html}”</div>"
                      + (para("— " + " · ".join(by), F_BODY, MUTED, 400, "margin-top:10px") if by else "") + "</div>")
    return stage("".join(blocks), w, h, gap=26)


# ------------------------------------------------------------------ highlight table / text rows
def table(slide, w=CW, h=CH):
    """header: a | b | c ; row: x | y | z  (add 'focal' to the row that proves the title)."""
    it = items(slide.get("visual"))
    head = next((p for r, p, _ in it if r == "header"), None)
    rows = [(p, f) for r, p, f in it if r == "row"]
    if not rows:  # '- What | Fraud controls | Recommended': rows written as plain pipe lines, label first
        for ln in (slide.get("visual") or "").splitlines():
            ln = ln.strip().lstrip("-").strip()
            if "|" in ln and not re.match(r"(header|focal)\s*:", ln, re.I):
                cells = [c.strip() for c in re.sub(r"^row\s*:", "", ln, flags=re.I).split("|")]
                focal = cells[-1].lower() == "focal"
                rows.append((cells[:-1] if focal else cells, focal))
    al = lambda i: "right" if i > 0 and _numeric_col(rows, i) else "left"   # numbers right, text left (board-style)
    ncol = max([len(head or [])] + [len(p) for p, _ in rows])
    fs = F_BODY
    while True:  # row padding absorbs the fit first; only a long table (12+ rows) shrinks its type, never below 10px
        lh = 21 * fs / F_BODY  # 21px a line at body size, as before
        est = sum(lh * max(max(1, -(-int(tw(c, fs)) // int(w / ncol - 24))) for c in p) for p, _ in rows)
        hl_ = max([max(1, -(-int(tw(c, fs, True)) // max(20, int(w / max(ncol, 1) - 24)))) for c in (head or [""])])  # header lines
        head_h = (20 + lh * hl_) * fs / F_BODY
        pad = int((h - head_h - est) / max(len(rows), 1) / 2)
        # a short table tightens its padding, then its type to 13px, before the whole slide is zoomed
        if pad >= 4 or fs <= 10 or (len(rows) < 12 and fs <= 13):
            break
        fs -= 1
    pad = max(4 if fs == F_BODY else 2, min(13, pad))
    # column modes from the header: 'Score (heat)' shades each number by its size, 'Share (bar)' draws an in-cell bar
    modes = {}
    for i, c in enumerate(head or []):
        m = re.search(r"\((heat|bar)\)\s*$", c, re.I)
        if m:
            modes[i] = m.group(1).lower()
    if head:
        head = [re.sub(r"\s*\((heat|bar)\)\s*$", "", c, flags=re.I) for c in head]
    rng = {}
    for i in modes:
        vs = []
        for p, _ in rows:
            try:
                vs.append(num(p[i])) if i < len(p) and not is_gap(p[i]) else None
            except (SpecError, ValueError):
                pass
        rng[i] = (min(vs), max(vs)) if vs else None
    bars = [rng[i] for i in modes if modes[i] == "bar" and rng.get(i)]
    if len(bars) > 1:  # in-cell bars share one scale, so 25 is never drawn as long as 52 in the next column
        shared = (min(r[0] for r in bars), max(r[1] for r in bars))
        for i in modes:
            if modes[i] == "bar" and rng.get(i):
                rng[i] = shared

    th = "".join(f"<th style='text-align:{al(i)};font-size:{fs}px;color:{MUTED};padding:{6 if fs == F_BODY else 3}px 10px'>{esc(c)}</th>"
                 for i, c in enumerate(head or []))
    # a lone 'A', 'R' or 'G' is a status only in a column where every filled cell is one (else 'A' stays the letter A)
    ncols_ = max([len(p) for p, _ in rows] + [len(head or [])] + [0]) if rows else 0
    def _ragc(i):
        cs = [p[i] for p, _ in rows if i < len(p) and p[i].strip()]
        hd = (head[i] if head and i < len(head) else "").lower()
        return bool(cs) and all(_status(c) for c in cs) and (len(cs) >= 2 or re.search(r"rag|status|rating", hd))
    rag_col = {i: _ragc(i) for i in range(ncols_)}

    def cell(c, i, f):
        st = _status(c) if (len(c.strip()) > 1 or rag_col.get(i)) else None
        if st:  # RAG / status word: a coloured dot, then the word
            col, word = st
            return (f"<span style='white-space:nowrap'><span style='display:inline-block;width:12px;height:12px;border-radius:50%;"
                    f"background:{col};vertical-align:-1px;margin-right:7px'></span>{esc(word)}</span>")
        hv = _harvey_score(c)
        if hv is not None:
            return harvey(hv, 20, ACCENT if f else INK)
        if modes.get(i) == "bar" and rng.get(i):
            try:
                v = num(c)
                lo_, hi_ = min(0, rng[i][0]), rng[i][1] or 1
                bw = max(2, (v - lo_) / ((hi_ - lo_) or 1) * 70)
                return (f"<span style='display:inline-flex;align-items:center;gap:8px;justify-content:flex-end'>{esc(c)}"
                        f"<span style='display:inline-block;width:70px;height:12px;background:{LIGHT}'>"
                        f"<span style='display:block;width:{bw:.0f}px;height:12px;background:{ACCENT if f else GREY}'></span></span></span>")
            except (SpecError, ValueError):
                pass
        return esc(c)

    def bg(c, i, f):
        if modes.get(i) == "heat" and rng.get(i):
            try:
                lo_, hi_ = rng[i]
                t = (num(c) - lo_) / ((hi_ - lo_) or 1)
                return f"background:{_tint(ACCENT, 0.08 + 0.45 * t)};"
            except (SpecError, ValueError):
                pass
        return ""
    tr = "".join(f"<tr style='border-top:1px solid {LIGHT};{'background:' + SOFT if f else ''}'>"
                 + "".join(f"<td style='text-align:{al(i)};padding:{pad}px 10px;font-size:{fs}px;line-height:1.3;{bg(c, i, f)}"
                           + (f"color:{MUTED};font-style:italic;font-weight:400'>" if is_gap(c) else  # a gap reads as a gap, never as data
                              f"color:{ACCENT_TEXT if f else INK};font-weight:{700 if f or i == 0 else 400}'>") + f"{cell(c, i, f)}</td>" for i, c in enumerate(p))
                 + "</tr>" for p, f in rows)
    return stage(f"<table style='border-collapse:collapse;width:{w}px'><tr>{th}</tr>{tr}</table>", w, h)


_STATUS = {"green": "#15803D", "on track": "#15803D", "complete": "#15803D", "completed": "#15803D", "done": "#15803D",
           "amber": "#B45309", "yellow": "#B45309", "at risk": "#B45309", "delayed": "#B45309", "partial": "#B45309",
           "red": RED, "off track": RED, "blocked": RED, "missed": RED}


def _status(c):
    """'Green', 'At risk', 'R' / 'A' / 'G' (alone in a cell) -> (colour, word); anything else None."""
    t = c.strip().lower().rstrip(".")
    t = {"g": "green", "a": "amber", "r": "red"}.get(t, t)
    return (_STATUS[t], c.strip() if len(c.strip()) > 1 else t.capitalize()) if t in _STATUS else None


def _harvey_score(c):
    """A Harvey ball written as a glyph (○ ◔ ◑ ◕ ●) or 'harvey 3/4' / '3/4 ball'; else None."""
    t = c.strip()
    g = {"○": 0, "◔": 1, "◑": 2, "◕": 3, "●": 4}
    if t in g:
        return g[t]
    m = re.fullmatch(r"(?:harvey\s*)?([0-4])\s*/\s*4(?:\s*ball)?", t, re.I)
    return int(m.group(1)) if m and ("harvey" in t.lower() or "ball" in t.lower()) else None


def _tint(hexcol, t):
    """hexcol mixed with white: t=0 white, t=1 the colour."""
    hexcol = hexcol.lstrip("#")
    r, g, b = (int(hexcol[i:i + 2], 16) for i in (0, 2, 4))
    mix = lambda v: round(255 + (v - 255) * t)
    return f"#{mix(r):02X}{mix(g):02X}{mix(b):02X}"


def _note(role, p, w):
    """A full-width line under (or, for 'top:', over) a table: 'Risk: …', in body type."""
    lab = "" if role in ("top", "text") else f"<b style='color:{INK}'>{esc(role.capitalize())}:</b> "
    return (f"<div style='width:{w}px;font-size:{F_BODY}px;line-height:1.35;color:{INK};padding:10px 10px 2px'>"
            f"{lab}{esc(' · '.join(p))}</div>")


def text_rows(slide, w=CW, h=CH):
    """Honest fallback: row: label | short text. Used for appendix slides and stated exceptions.
    A 'header:' line, or rows with 3+ parts, are a table (drawn as one, never joined with dots); any other
    role ('top:', 'risk:') is a full-width line, labelled with its role."""
    it = items(slide.get("visual")) if slide.get("visual") else []
    grid = [x for x in it if x[0] in ("header", "row")]
    if any(r == "header" for r, _, _ in it) or sum(len(p) >= 3 for r, p, _ in grid) >= 2:
        notes = [(r, p) for r, p, _ in it if r not in ("header", "row", "label")]
        nh = sum(21 * max(1, -(-int(tw(" · ".join(p))) // (w - 80))) + 12 for _, p in notes)
        sub = dict(slide, visual="\n".join(f"- {r}: " + " | ".join(p) + (" | focal" if f else "") for r, p, f in grid))
        tbl = table(sub, w, h - nh)
        top = "".join(_note(r, p, w) for r, p in notes if r == "top")
        rest = "".join(_note(r, p, w) for r, p in notes if r != "top")
        return stage(f"<div style='width:{w}px'>{top}{tbl}{rest}</div>", w, h) if notes else tbl
    if slide.get("visual"):
        rows = items(slide["visual"])
    else:
        rows = [("text", [ln.strip().lstrip("-").strip()], False) for ln in slide.get("body", "").splitlines() if ln.strip()]
    rows = [x for x in rows if x[0] != "label"]
    split = lambda role, p: ((p[0], " · ".join(p[1:])) if role == "row" else ("", " · ".join(p)) if role in ("text", "top")
                             else (role.capitalize(), " · ".join(p)))  # 'risk: x' reads "Risk | x", never "x | (empty)"
    # row padding grows to spread the rows over the area (even whitespace), within limits; type stays at body size
    labs = [split(r, p)[0] for r, p, _ in rows]
    lw = int(max(90, min(170, max([tw(x, F_BODY, True) for x in labs if x] + [0]) + 12)))  # label column fits its labels
    est = sum(21 * max(1, -(-int(tw(split(r, p)[1])) // (w - (lw + 18 if split(r, p)[0] else 0))),
                       -(-int(tw(split(r, p)[0], F_BODY, True)) // (lw - 4)))  # a long label wraps too
              for r, p, _ in rows)
    pad = max(4, min(16, int((0.86 * h - est) / max(len(rows), 1) / 2)))
    out = []
    for role, p, f in rows:
        label, rest = split(role, p)
        out.append(f"<div style='display:flex;gap:18px;border-top:1px solid {LIGHT};padding:{pad}px 0'>"
                   + (f"<div style='width:{lw}px;flex:none;font-weight:700;font-size:{F_BODY}px;line-height:1.3;color:{ACCENT_TEXT if f else INK}'>{esc(label)}</div>" if label else "")
                   + f"<div style='flex:1'>{para(rest, F_BODY, extra='line-height:1.3')}</div></div>")
    return stage(f"<div style='width:{w}px'>{''.join(out)}</div>", w, h)


# ------------------------------------------------------------------ images (source screenshots, mock-ups)
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif",
        ".svg": "image/svg+xml"}


def _split_img(parts):
    """Pull an 'image=path' part out of a role's parts -> (other parts, path or None)."""
    rest = [x for x in parts if not x.lower().startswith("image=")]
    im = next((x.split("=", 1)[1].strip() for x in parts if x.lower().startswith("image=")), None)
    return rest, im


def img_tag(path, w, h, alt, extra=""):
    """A local image embedded as a data URI, cropped to fill w x h. Words after the file name ('slide-4.png (upper
    right)') are a note, not part of the path. A missing or unreadable image draws a labelled placeholder, never a
    blank box, and is reported on stderr so the polish gate sees it."""
    m = re.match(r"\s*(.+?\.(?:png|jpe?g|webp|gif|svg))\b\s*[(\[,;:–-]?\s*(.*?)[)\]]?\s*$", path, re.I)
    note = ""
    if m:
        path, note = m.group(1), m.group(2)
    f = Path(path).expanduser()
    f = f if f.is_absolute() else IMG_BASE[0] / f
    if not m or not f.is_file():
        why = "not found" if m else "no image file named"
        print(f"  IMAGE MISSING ({why}): {path}", file=sys.stderr)
        ww = w if isinstance(w, str) else f"{w}px"
        return (f"<div style='width:{ww};height:{h}px;display:flex;align-items:center;justify-content:center;text-align:center;"
                f"padding:8px;box-sizing:border-box;border:1px dashed {MUTED};border-radius:{max(RADIUS - 2, 0)}px;"
                f"color:{MUTED};font-size:{F_BODY - 2}px;line-height:1.3;{extra}'>Source image: {esc(note or alt if m else path)}"
                f"<br>[image not available]</div>")
    uri = f"data:{MIME[f.suffix.lower()]};base64," + base64.b64encode(f.read_bytes()).decode()
    ww = w if isinstance(w, str) else f"{w}px"
    return (f"<img src='{uri}' alt='{esc(alt)}' style='display:block;width:{ww};height:{h}px;object-fit:cover;"
            f"object-position:top;border:1px solid {LIGHT};border-radius:{max(RADIUS - 2, 0)}px;{extra}'>")


# ------------------------------------------------------------------ panels (2-3 linked points, one mini-visual each)
def gap_cell(val):
    """A [DATA NEEDED: …] placeholder in a figure slot: drawn small and muted, never as a headline number."""
    return (f"<div style='font-size:{F_BODY}px;font-style:italic;line-height:1.35;color:{MUTED};border:1px dashed {GREY};"
            f"padding:6px 10px;border-radius:4px;width:max-content;max-width:100%'>{esc(val)}</div>")


def is_gap(val):
    return "DATA NEEDED" in (val or "").upper()


def _stat(p, f, w):
    """stat: value | caption | lo-hi. A % value gets a 0-100% bar ('a of b' a bar of b); a range draws as a whisker and must contain the value."""
    val = p[0]
    if is_gap(val):
        return gap_cell(val) + (f"<div style='font-size:{F_BODY}px;line-height:1.35;color:{INK};margin:10px 0 12px'>{esc(p[1])}</div>" if len(p) > 1 else "")
    vs = int(max(F_KEY, min(F_STAT, (w - 4) / (0.58 * max(len(val), 1)))))
    out = (f"<div class='fitw' data-maxw='{int(w - 4)}' style='font-size:{vs}px;white-space:nowrap;width:max-content;font-weight:700;line-height:1;letter-spacing:-.02em;color:{ACCENT_TEXT if f else INK}'>{hl(esc(val), f)}</div>"
           + (f"<div style='font-size:{F_BODY}px;line-height:1.35;color:{INK};margin:10px 0 12px'>{esc(p[1])}"
              + (f" <span style='color:{MUTED}'>(range {esc(p[2].strip())})</span>" if len(p) > 2 and p[2].strip() else "")
              + "</div>" if len(p) > 1 else ""))
    frac = re.fullmatch(r"\s*([\d.,]+)\s+of\s+([\d.,]+)\s*", val)
    if frac:  # "22 of 54": a bar of the stated whole
        a, b = num(frac.group(1)), num(frac.group(2))
        if not 0 <= a <= b:
            raise SpecError(f"stat {val}: the part must be between 0 and the whole")
        bar = (f"<rect x='0' y='6' width='{w}' height='14' rx='{min(RADIUS, 7)}' fill='{LIGHT}'/>"
               f"<rect x='0' y='6' width='{a / b * w:.1f}' height='14' rx='{min(RADIUS, 7)}' fill='{ACCENT if f else MUTED}'/>"
               + text(0, 38, "0", F_BODY, MUTED) + text(w, 38, frac.group(2), F_BODY, MUTED, "end"))
        return out + svg(w, 42, bar)
    if len(re.findall(r"\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?", val)) > 1:
        return out  # '5–7% → +32–35%', '19% → 33%': a change or range, drawn as written; no share bar for two values
    if "%" in val:
        try:
            v = num(val.lstrip("~≈<>").replace("−", "-"))
        except SpecError:
            return out  # 'Low (<1%)': words around the figure, drawn as written; no share bar
        if not 0 <= v <= 100 or val.lstrip("~≈<> ").startswith(("+", "-", "−")):
            return out  # a change ('-1.4%', '+120%') is a number, not a share: no 0-100% bar
        x = lambda t: t / 100 * w
        bar = (f"<rect x='0' y='6' width='{w}' height='14' rx='{min(RADIUS, 7)}' fill='{LIGHT}'/>"
               f"<rect x='0' y='6' width='{x(v):.1f}' height='14' rx='{min(RADIUS, 7)}' fill='{ACCENT if f else MUTED}'/>")
        if len(p) > 2 and p[2]:
            lo, hi = [num(t) for t in re.split(r"\s*[-–]\s*", p[2].replace("%", ""), maxsplit=1)]
            if not lo <= v <= hi:
                raise SpecError(f"stat {val}: outside its stated range {p[2]}")
            for a, b, c, d in ((x(lo), 13, x(hi), 13), (x(lo), 7, x(lo), 19), (x(hi), 7, x(hi), 19)):
                bar += f"<line x1='{a:.1f}' y1='{b}' x2='{c:.1f}' y2='{d}' stroke='{INK}' stroke-width='1.5'/>"
        bar += text(0, 38, "0%", F_BODY, MUTED) + text(w, 38, "100%", F_BODY, MUTED, "end")
        out += svg(w, 42, bar)
    return out


def _tiers(ts, w):
    """tier: label | note | focal. Widths only show order (smallest tier on top); they are not to scale."""
    n = len(ts)
    rows = []
    base = 0.45 if w > 300 else 0.72  # a narrow panel keeps tiers wide enough that 16px text doesn't stack up
    for i, (p, f) in enumerate(ts):
        frac = base + (1 - base) * (i / (n - 1) if n > 1 else 1)
        bg, fg = (ACCENT, ON_ACCENT) if f else ((GREY, INK) if i % 2 == 0 else (LIGHT, INK))
        rows.append(f"<div style='width:{int(w * frac)}px;margin:0 auto 4px;padding:{9 if w > 300 else 6}px 8px;background:{bg};color:{fg};"
                    f"border-radius:{RADIUS}px;text-align:center;line-height:1.3'>"
                    f"<div style='font-size:{F_HEAD if len(p[0]) <= 12 else F_BODY}px;font-weight:700'>{esc(p[0])}</div>"
                    + (f"<div style='font-size:{F_BODY}px'>{esc(p[1])}</div>" if len(p) > 1 else "") + "</div>")
    return "".join(rows) + para("Widths show order, not size", F_BODY, MUTED, 400, "text-align:center;margin-top:4px")


def _rows(rs, w):
    """row: count | label | detail | image=path. The count is the evidence; the thumbnail shows the real thing."""
    out = []
    for p, f in rs:
        p, im = _split_img(p)
        cnt, lab, det = (p + ["", "", ""])[:3]
        out.append(f"<div style='display:flex;gap:10px;align-items:center;margin-bottom:14px'>"
                   + (img_tag(im, 72, 46, lab or cnt, "flex:none" + (f";outline:2px solid {ACCENT};outline-offset:2px" if f else "")) if im else "")
                   + f"<div style='min-width:0'><div style='font-size:{F_BODY}px;color:{INK};line-height:1.3'>"
                   f"<b style='font-size:{F_KEY if any(c.isdigit() for c in cnt) else F_BODY}px;color:{ACCENT_TEXT if f else INK}'>"
                   f"{hl(esc(cnt), f)}</b> <b>{esc(lab)}</b></div>"
                   + (para(det, F_BODY, MUTED, 400, "line-height:1.3;margin-top:2px") if det else "") + "</div></div>")
    return "".join(out)


def panels(slide, w=CW, h=CH):
    """panel: n | heading, then ONE mini-visual: stat (one line), tier (2-4 lines), row (1-4 lines) or image (path | caption).
    Optional 'how: line' runs under the panels. One focal across the whole slide."""
    it = items(slide.get("visual"))
    groups, how = [], None
    for r, p, f in it:
        if r == "panel":
            kind_at = next((i for i, x in enumerate(p) if re.match(r"\s*(stat|tier|row|image)\s*:", x)), None)
            if kind_at is None:
                groups.append({"head": p, "parts": []})
            else:  # 'panel: 1 | Heading | stat: 96% | caption' written on one line
                k, v = p[kind_at].split(":", 1)
                groups.append({"head": p[:kind_at], "parts": [(k.strip(), [v.strip()] + p[kind_at + 1:], f)]})
        elif r == "how":
            how = " | ".join(p)
        elif r in ("stat", "tier", "row", "image", "chart", "cells"):
            if not groups:
                raise SpecError(f"panels: '{r}:' comes before any 'panel:' line")
            groups[-1]["parts"].append((r, p, f))
    if not 2 <= len(groups) <= 4:
        raise SpecError("panels needs 2-4 'panel: n | heading' lines")
    if sum(f for g in groups for _, _, f in g["parts"]) > 1:
        raise SpecError("panels: mark at most one element focal across the slide")
    if any(r in ("chart", "cells") for g in groups for r, _, _ in g["parts"]) or len(groups) == 4:
        return chart_panels(groups, how, w, h)
    gap = 24
    pw = int((w - gap * (len(groups) - 1)) / len(groups))
    cols = []
    for g in groups:
        kinds = {r for r, _, _ in g["parts"]}
        if len(kinds) != 1:
            raise SpecError(f"panel '{' '.join(g['head'])}' needs exactly one kind of mini-visual (stat, tier, row or image)")
        kind = kinds.pop()
        parts = [(p, f) for _, p, f in g["parts"]]
        if kind == "stat":
            body = _stat(parts[0][0], parts[0][1], pw - 10)
        elif kind == "tier":
            body = _tiers(parts, pw)
        elif kind == "row":
            body = _rows(parts, pw)
        else:
            p, f = parts[0]
            body = (img_tag(p[0], "100%", 140, p[1] if len(p) > 1 else "image", f"outline:2px solid {ACCENT};outline-offset:2px" if f else "")
                    + (para(p[1], F_BODY, MUTED, 400, "margin-top:8px") if len(p) > 1 else ""))
        hd = g["head"]
        num_, txt = (hd[0], hd[1]) if len(hd) > 1 else ("", hd[0])
        bd = 32 if len(groups) == 2 else 24  # three columns: a smaller inline badge, so the heading wraps under it
        badge = (f"<span style='flex:none;display:inline-flex;width:{bd}px;height:{bd}px;align-items:center;justify-content:center;"
                 f"vertical-align:middle;margin-right:8px;"
                 f"border-radius:{min(RADIUS, 5) if PALE_ACCENT else bd // 2}px;font-size:{F_BODY}px;font-weight:700;"
                 + (f"background:{INK};color:{ACCENT}'>" if PALE_ACCENT else f"border:1.5px solid {ACCENT};color:{ACCENT_TEXT}'>")
                 + f"{esc(num_)}</span>") if num_ else ""
        sep = f"border-left:1px solid {LIGHT};padding-left:{gap // 2}px;margin-left:-{gap // 2}px;" if cols else ""
        if len(groups) == 2:
            hd_html = (f"<div style='display:flex;align-items:flex-start;margin-bottom:14px;font-size:{F_HEAD}px;font-weight:700;"
                       f"color:{INK};line-height:1.3'>{badge}<span style='padding-top:4px'>{esc(txt)}</span></div>")
        else:
            hd_html = (f"<div style='margin-bottom:12px;font-size:{F_BODY}px;font-weight:700;color:{INK};line-height:1.35'>"
                       f"{badge}{esc(txt)}</div>")
        cols.append(f"<div style='width:{pw}px;{sep}'>{hd_html}{body}</div>")
    foot = banner(how, "padding:7px 14px") if how else ""
    return stage(f"<div style='display:flex;gap:{gap}px'>{''.join(cols)}</div>{foot}", w, h, gap=26 if len(groups) == 2 else 16)


def _panel_opts(head):
    """Panel heading parts minus the layout options 'width=40%' and 'arrow' -> (parts, width fraction or None, arrow)."""
    width, arrow, rest = None, False, []
    for x in head:
        m = re.fullmatch(r"\s*width\s*=\s*([\d.]+)\s*%?\s*", x, re.I)
        if m:
            width = float(m.group(1)) / 100
        elif x.strip().lower() in ("arrow", "chevron"):
            arrow = True
        else:
            rest.append(x)
    return rest, width, arrow


def chart_panels(groups, how, w, h):
    """Panels where at least one holds a chart: 'panel: 1 | Chart title | units | width=55% | arrow' then
    'chart: type=...; ...' (the usual chart_data). Each panel gets its own chart header (bold title over a muted
    units line), panels are split by a thin rule, and 'arrow' puts a chevron on the rule before that panel."""
    heads = [_panel_opts(g["head"]) for g in groups]
    n = len(groups)
    gap = 36
    avail = w - gap * (n - 1)
    fixed = sum(wd for _, wd, _ in heads if wd)
    if fixed > 1:
        raise SpecError("panels: widths add up to more than 100%")
    free = [i for i, (_, wd, _) in enumerate(heads) if not wd]
    widths = [int(avail * (wd if wd else (1 - fixed) / max(len(free), 1))) for _, wd, _ in heads]
    foot_h = 52 if how else 0
    cols, seps, hdrs = [], [], []
    for i, (hd, _, _) in enumerate(heads):
        if hd and re.fullmatch(r"\s*\d{1,2}\s*", hd[0]) and len(hd) > 1:
            hd = hd[1:]  # a panel number is a list marker; a chart panel is headed by its chart title
        title, unit = (hd + ["", ""])[:2]
        tl = _wrap(title, max(8, int(widths[i] / (F_BODY * 0.55)))) if title else []
        ul = _wrap(unit, max(8, int(widths[i] / (F_SMALL * 0.52)))) if unit else []
        hdrs.append((title, tl, ul))
    head_h = max(len(tl) * 20 + len(ul) * 18 for _, tl, ul in hdrs) + 12  # one header height: the charts start level
    for i, (g, (_, _, arrow)) in enumerate(zip(groups, heads)):
        pw = widths[i]
        title, tl, ul = hdrs[i]
        head_html = ("".join(f"<div style='font-size:{F_BODY}px;font-weight:700;line-height:20px;color:{INK}'>{esc(x)}</div>" for x in tl)
                     + "".join(f"<div style='font-size:{F_SMALL}px;line-height:18px;color:{MUTED}'>{esc(x)}</div>" for x in ul))
        ch = h - foot_h - head_h
        kinds = {r for r, _, _ in g["parts"]}
        if len(kinds) != 1:
            raise SpecError(f"panel '{title}' needs exactly one kind of visual (chart, stat, tier, row or image)")
        kind = kinds.pop()
        parts = [(p, f) for _, p, f in g["parts"]]
        if kind == "chart":
            body = chart({"chart_data": " | ".join(parts[0][0])}, pw, ch)
        elif kind == "stat":
            body = _stat(parts[0][0], parts[0][1], pw - 10)
        elif kind == "tier":
            body = _tiers(parts, pw)
        elif kind == "row":
            body = _rows(parts, pw)
        elif kind == "cells":  # a table beside a chart: 'cells: H1 | H2' (the first line is the header), then rows
            lines_ = [" | ".join(p) + (" | focal" if f else "") for p, f in parts]
            vis = "\n".join([f"  - header: {lines_[0]}"] + [f"  - row: {x}" for x in lines_[1:]])
            body = table({"visual": vis}, pw, ch)
        else:
            p, f = parts[0]
            body = img_tag(p[0], "100%", min(ch - 30, 200), p[1] if len(p) > 1 else "image") + (
                para(p[1], F_BODY, MUTED, 400, "margin-top:8px") if len(p) > 1 else "")
        cols.append(f"<div style='width:{pw}px;flex:none;display:flex;flex-direction:column'>"
                    f"<div style='height:{head_h}px;flex:none'>{head_html}</div>"
                    f"<div style='height:{ch}px;display:flex;flex-direction:column;justify-content:{'flex-end' if kind == 'chart' else 'center'}'>{body}</div></div>")
        if i:  # the rule between panels, with a chevron on it when this panel follows from the last
            chev = (f"<svg width='16' height='34' style='position:absolute;left:{gap / 2 - 8:.0f}px;top:{(h - foot_h) / 2 - 17:.0f}px;"
                    f"background:{PAPER}'><path d='M3,2 L13,17 L3,32' fill='none' stroke='{MUTED}' stroke-width='1.5'/></svg>") if arrow else ""
            seps.append(f"<div style='width:{gap}px;flex:none;position:relative;height:{h - foot_h}px'>"
                        f"<div style='position:absolute;left:{gap / 2:.0f}px;top:0;bottom:0;border-left:1px dotted {GREY}'></div>{chev}</div>")
    row = "".join(c if not i else seps[i - 1] + c for i, c in enumerate(cols))
    foot = banner(how, "margin-top:14px;padding:7px 14px") if how else ""
    return f"<div style='width:{w}px;height:{h}px'><div style='display:flex;height:{h - foot_h}px'>{row}</div>{foot}</div>"


# ------------------------------------------------------------------ 3-circle Venn
def venn(slide, w=CW, h=CH):
    """set: name | callout (3 lines, in order: top, bottom-left, bottom-right); overlap: 1+2 | name | callout;
    center: name | callout. Names sit in their regions; a callout sits in a box at the left or right (the side
    its region is on) and is tied to the region by a leader. Mark one set, overlap or the centre 'focal'."""
    it = items(slide.get("visual"))
    sets = [(p, f) for r, p, f in it if r == "set"]
    if len(sets) != 3:
        raise SpecError("venn needs exactly 3 'set: name | callout' lines")
    ovs = [(p, f) for r, p, f in it if r == "overlap"]
    cen = next(((p, f) for r, p, f in it if r == "center" or r == "centre"), None)
    has_call = any(len(p) > 1 and p[-1] for p, _ in sets) or any(len(p) > 2 for p, _ in ovs) or (cen and len(cen[0]) > 1)
    cw = 0.27 * w if has_call else 0  # callout columns, left and right
    R = min(h / 2 / 1.02 * 0.62 * 1.6, (w - 2 * cw - 20) / 2 / 1.5)
    R = min(R, (h - 8) / (1 + 0.58 + 0.58 * 0.5 + 1) * 1.0)
    d = 0.58 * R
    cx, cy = w / 2, (h - (d * 1.5 + 2 * R)) / 2 + R + d  # the figure's bounding box, centred vertically
    ang = [-90, 150, 30]  # top, bottom-left, bottom-right
    C = [(cx + d * math.cos(math.radians(a)), cy + d * math.sin(math.radians(a))) for a in ang]
    out = []
    for i, ((x, y), (p, f)) in enumerate(zip(C, sets)):
        out.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{R:.1f}' fill='{GREY}' fill-opacity='0.28' "
                   f"stroke='{ACCENT if f else PAPER}' stroke-width='{2.5 if f else 1.5}'/>")

    def inner(i, j):  # the crossing of circles i and j nearest the figure's centre
        (ax, ay), (bx, by) = C[i], C[j]
        mx, my = (ax + bx) / 2, (ay + by) / 2
        a = math.hypot(bx - ax, by - ay) / 2
        hh = math.sqrt(max(R * R - a * a, 0))
        ux, uy = -(by - ay) / (2 * a), (bx - ax) / (2 * a)
        p1, p2 = (mx + ux * hh, my + uy * hh), (mx - ux * hh, my - uy * hh)
        return min((p1, p2), key=lambda q: math.hypot(q[0] - cx, q[1] - cy))
    P12, P13, P23 = inner(0, 1), inner(0, 2), inner(1, 2)
    focal_c = bool(cen and cen[1])
    if focal_c:  # the centre region: three arcs, one from each circle
        out.append(f"<path d='M{P12[0]:.1f},{P12[1]:.1f} A{R:.1f},{R:.1f} 0 0 0 {P23[0]:.1f},{P23[1]:.1f} "
                   f"A{R:.1f},{R:.1f} 0 0 0 {P13[0]:.1f},{P13[1]:.1f} A{R:.1f},{R:.1f} 0 0 0 {P12[0]:.1f},{P12[1]:.1f} Z' fill='{ACCENT}'/>")
    anchors = []  # (x, y, name, callout, focal, kind)
    for i, (p, f) in enumerate(sets):
        ox, oy = C[i][0] - cx, C[i][1] - cy
        k = (d + R * 0.5) / d
        anchors.append((cx + ox * k, cy + oy * k, p[0], p[1] if len(p) > 1 else "", f, "set"))
    for p, f in ovs:
        m = re.findall(r"[123]", p[0])
        if len(m) != 2 or m[0] == m[1]:
            raise SpecError(f"venn overlap '{p[0]}' must name two sets, e.g. 1+2")
        i, j = int(m[0]) - 1, int(m[1]) - 1
        third = 3 - i - j
        ox, oy = cx - C[third][0], cy - C[third][1]
        anchors.append((cx + ox * 1.22, cy + oy * 1.22, p[1] if len(p) > 1 else "", p[2] if len(p) > 2 else "", f, "pair"))
    if cen:
        anchors.append((cx, cy + 4, cen[0][0], cen[0][1] if len(cen[0]) > 1 else "", cen[1], "center"))
    half_w = {}
    for n_, (x, y, name, _, f, kind) in enumerate(anchors):
        room = R * (1.0 if kind == "set" else 0.8)
        fs = F_BODY if kind == "set" else F_SMALL
        ls = _wrap(name, max(6, int(room / (fs * 0.55))))
        half_w[n_] = max(tw(x_, fs, True) for x_ in ls) / 2 if ls else 0
        col = ON_ACCENT if kind == "center" and focal_c else (ACCENT if f else INK)
        for j, ln in enumerate(ls):
            out.append(text(x, y + fs * 0.36 + (j - (len(ls) - 1) / 2) * fs * 1.2, ln, fs, col, "middle", "bold"))
    calls = [(a, i) for i, a in enumerate(anchors) if a[3]]
    for side in ("left", "right"):
        mine = sorted([a + (half_w[i],) for a, i in calls if (a[0] < cx - 1 if side == "left" else a[0] >= cx - 1)], key=lambda a: a[1])
        if not mine:
            continue
        bx = 0 if side == "left" else w - cw
        slot = h / len(mine)
        for k, a in enumerate(mine):
            ls = _wrap(a[3], max(10, int((cw - 20) / (F_SMALL * 0.52))))
            bh = len(ls) * 18 + 14
            by = k * slot + (slot - bh) / 2
            out.append(f"<rect x='{bx + 0.5:.1f}' y='{by:.1f}' width='{cw - 1:.1f}' height='{bh:.1f}' fill='{PAPER}' "
                       f"stroke='{ACCENT if a[4] else GREY}'/>")
            for j, ln in enumerate(ls):
                out.append(text(bx + 10, by + 21 + j * 18, ln, F_SMALL, INK, "start"))
            ex = bx + cw if side == "left" else bx
            ey = by + bh / 2
            tx, ty = a[0] + (-1 if side == "left" else 1) * (a[6] + 6), a[1]  # beside the region's name, on its side
            out.append(f"<path d='M{ex:.1f},{ey:.1f} H{(ex + tx) / 2:.1f} L{tx:.1f},{ty:.1f}' fill='none' stroke='{MUTED}'/>"
                       f"<circle cx='{tx:.1f}' cy='{ty:.1f}' r='2.5' fill='{MUTED}'/>")
    return svg(w, h, "".join(out))


# ------------------------------------------------------------------ framework grid
def framework(slide, w=CW, h=CH):
    """column: Header A | Header B | Header C ; box: 1 | header | line (stacked under column 1) ;
    span: header | line (a full-width row under all columns). Mark a box or span 'focal'."""
    it = items(slide.get("visual"))
    heads = next((p for r, p, _ in it if r in ("column", "columns")), None)
    if not heads or not 2 <= len(heads) <= 5:
        raise SpecError("framework needs a 'column: A | B | C' line (2-5 columns)")
    n = len(heads)
    cols = [[] for _ in heads]
    for r, p, f in it:
        if r == "box":
            try:
                c = int(p[0]) - 1
            except ValueError:
                raise SpecError(f"framework box '{' | '.join(p)}' must start with its column number")
            if not 0 <= c < n:
                raise SpecError(f"framework box names column {p[0]}; there are {n}")
            cols[c].append((p[1:], f))
    spans = [(p, f) for r, p, f in it if r == "span"]
    if not any(cols) and not spans:
        raise SpecError("framework needs 'box:' or 'span:' lines")
    gap = 12

    def box(p, f, center=True):
        hd = p[0] if p else ""
        ln = p[1] if len(p) > 1 else ""
        return (f"<div style='flex:1 1 0;min-height:0;display:flex;flex-direction:column;justify-content:center;gap:4px;"
                f"background:{SOFT};border:{2 if f else 1}px solid {ACCENT if f else LIGHT};border-radius:{RADIUS}px;padding:7px 10px;"
                f"text-align:{'center' if center else 'left'}'>"
                f"<div style='font-size:{F_BODY}px;font-weight:700;line-height:1.25;color:{ACCENT_TEXT if f else INK}'>{esc(hd)}</div>"
                + (f"<div style='font-size:{F_SMALL}px;line-height:1.3;color:{INK};background:{PAPER};padding:4px 6px'>{esc(ln)}</div>" if ln else "")
                + "</div>")
    head_html = "".join(f"<div style='flex:1 1 0;text-align:center'><div style='font-size:{F_HEAD}px;font-weight:700;color:{INK};"
                        f"padding-bottom:6px'>{esc(x)}</div><div style='border-top:2px solid {GREY}'></div></div>" for x in heads)
    body = "".join(f"<div style='flex:1 1 0;display:flex;flex-direction:column;gap:{gap - 4}px'>{''.join(box(p, f) for p, f in c)}</div>"
                   for c in cols)
    span_h = 38
    rows = "".join(f"<div style='height:{span_h}px;display:flex'>{box(p, f)}</div>" for p, f in spans)
    return (f"<div style='width:{w}px;height:{h}px;display:flex;flex-direction:column;gap:{gap}px'>"
            f"<div style='display:flex;gap:{gap}px;flex:none'>{head_html}</div>"
            + (f"<div style='display:flex;gap:{gap}px;flex:1 1 0;min-height:0'>{body}</div>" if any(cols) else "")
            + (f"<div style='display:flex;flex-direction:column;gap:{gap - 4}px;flex:none'>{rows}</div>" if spans else "") + "</div>")


PATTERNS = {"big-number": big_number, "before-after": before_after, "progress": progress, "options": options,
            "matrix": matrix, "flow": flow, "timeline": timeline, "pillars": pillars, "panels": panels, "chart": chart,
            "evidence": evidence, "table": table, "text-rows": text_rows, "venn": venn, "framework": framework}


def _lazy(mod, fn):
    """Patterns kept in their own module (diagrams.py, canvas.py), loaded when a slide uses them."""
    def draw(slide, w=CW, h=CH):
        import importlib
        return getattr(importlib.import_module(mod), fn)(slide, w, h)
    draw.__name__ = fn
    return draw


# Vault devices (Dec 2026): process and structure diagrams, and the free-draw canvas of editable objects
PATTERNS.update({n: _lazy("diagrams", n.replace("-", "_")) for n in
                 ("process", "grid", "staircase", "pyramid", "tree", "hub", "cycle")})
PATTERNS["canvas"] = _lazy("canvas", "canvas")

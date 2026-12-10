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


def check(stated, calc, what):
    """Stated annotation must match the recomputed value to the precision it was written with."""
    s = str(stated).strip()
    dec = len(s.split(".")[1].rstrip("%pM").strip()) if "." in s else 0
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
    lab, sep, rest = txt.partition(":")
    body = f"<b>{esc(lab)}:</b>{esc(rest)}" if sep and rest.strip() and len(lab.split()) <= 5 else esc(txt)
    return (f"<div style='background:{SOFT};border-left:3px solid {ACCENT};border-radius:{RADIUS}px;padding:9px 14px;"
            f"font-size:{F_BODY}px;line-height:1.3;color:{INK};{extra}'>{body}</div>")


_NUM = re.compile(r"^[~≈<>+\-−]?\s*(A\$|US\$|\$|£|€)?[\d.,]+\s*(%|[KMB]|pp|x|×|bn)?(\s*[–-]\s*[\d.,]+\s*(%|[KMB])?)?$")


def _numeric_col(rows, i):
    """A column is numeric (right-aligned) only if every filled cell is a number; text columns stay left."""
    cells = [p[i].strip() for p, _ in rows if i < len(p) and p[i].strip() not in ("", "—", "-")]
    return bool(cells) and all(_NUM.match(c) for c in cells)


def para(s, size=F_BODY, color=None, weight=400, extra=""):
    color = INK if color is None else (ACCENT_TEXT if color == ACCENT else color)
    return f"<div style='font-size:{size}px;line-height:1.35;color:{color};font-weight:{weight};{extra}'>{esc(s)}</div>"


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
        f"<div style='font-size:{big}px;font-weight:700;color:{ACCENT_TEXT};line-height:1;white-space:nowrap;width:max-content'>"
        f"{hl(esc(n[0]))}</div>")  # box hugs the digits (the accent budget measures it)
    cap = lambda s, col, x="": para(s, F_BODY, col, 400, "margin-top:10px" + x)
    rule = f"border-left:3px solid {GREY};padding-left:20px"
    # Column 1 is sized by the number, never by its caption (a long caption would take the max-content width
    # and squeeze the comparisons to one word per line); the caption wraps under the number instead.
    col1 = max(tw(n[0], big, True), 0.42 * w) if cmps else w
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
    cval = lambda c: (f"<div style='font-size:{csize}px;font-weight:700;color:{MUTED};"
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
    cols = f"minmax({col1:.0f}px, max-content) minmax(0, 1fr)" if cmps else "1fr"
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
    return bool(hl) and k in [x.strip() for x in re.split(r",(?![^()]*\))", hl)]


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
            pct = lab.endswith("%")
            calc = lambda p, q: (q / p - 1) * 100 if pct else q - p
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
    t = next((n for n in ("waterfall", "mekko", "slope", "line", "column", "bar") if n in t), t)  # "horizontal bar" -> bar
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
        return ann_waterfall(meta, [(k, v.strip().lower().replace(" ", "") if is_sub(v) else num(v)) for k, v in data], w, h)
    if t == "bar":
        if meta["cagr"] or (meta["diff"] and len(data) <= 6):  # few bars: columns, where the bracket reads best
            print("  NOTE: type=bar with diff= or cagr= drawn as columns, so the bracket shows", file=sys.stderr)
            return ann_columns(meta, [(k, num(v)) for k, v in data], w, h)
        return ann_bars(meta, [(k, num(v)) for k, v in data], w, h)
    if t == "mekko":
        return mekko(meta, data, w, h)
    if t == "slope":
        rows = [(k, num(v.split(">")[0]), num(v.split(">")[1]), _is_hl(k, hl)) for k, v in data]
        vals = [x for _, a, b, _ in rows for x in (a, b)]
        lo, hi = min(vals), max(vals)
        pad = (hi - lo) * 0.1 or 1
        xs = [x.strip() for x in meta.get("x", "Before,After").split(",")]
        return slope(rows, xs[0], xs[-1], w, h, lo - pad, hi + pad, lambda v: fmt_num(v, unit))
    if t == "line":
        xs = split_list(meta["x"])
        for d in meta["diff"] + meta["cagr"]:  # a line chart draws no brackets: say so rather than fail
            print(f"  ANNOTATION DROPPED: '{d}' (a line chart draws no brackets; use a column chart)", file=sys.stderr)
        series = [(k, [num(x) for x in v.split(",")]) for k, v in data]
        vals = [x for _, s in series for x in s]
        lo, hi = min(0, min(vals)), max(vals) * 1.1
        ser = [(k, s, ACCENT if _is_hl(k, hl) else GREY, 3.5 if _is_hl(k, hl) else 2, _is_hl(k, hl)) for k, s in series]
        return line_chart(ser, xs, w, h, lo, hi, point_labels=len(series) == 1, fmt=lambda v: fmt_num(v, unit))[0]
    raise SpecError(f"chart type '{t}' not supported yet")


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


def ann_columns(meta, data, w, h):
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    fc = {x.strip() for x in meta.get("forecast", "").split(",") if x.strip()}
    labels = [k for k, _ in data]
    n = len(data)
    ann_space = 46 * (len(meta["diff"]) + len(meta["cagr"]))
    slot = w / n
    xl, xrows = _xlabels(labels, slot)  # category labels wrap to the slot, or stagger on two rows when crowded
    top, bottom = 30 + ann_space, 8 + 19 * xrows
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
            pct = lab.strip().endswith("%")
            calc = (val(b) / val(a) - 1) * 100 if pct else val(b) - val(a)
            try:
                check(lab, calc, f"diff {pair}")
            except SpecError:  # 'A>B:+36%' also reads as 'A is 36% above B': accept that reading when its sum checks
                rev = (val(a) / val(b) - 1) * 100 if pct else val(a) - val(b)
                check(lab, rev, f"diff {pair}")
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
    top = 62 if meta.get("total") else 30
    bottom = 8 + 19 * xrows
    hi = max(0, max(max(a, b) for _, a, b, _ in bars)) * 1.04
    lo = min(0, min(min(a, b) for _, a, b, _ in bars))
    if lo < 0:  # a running total below zero: the scale reaches down to it, with room for the value under that bar
        lo -= (hi - lo) * 0.12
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
        y0, y1 = Y(max(a, b)), Y(min(a, b))
        cols_.append(col)
        out.append(f"<rect {ND} x='{x:.1f}' y='{y0:.1f}' width='{bw:.1f}' height='{max(1.5, y1 - y0):.1f}' fill='{col}'/>")
        below = max(a, b) <= 0 and lo < 0  # a bar wholly under zero carries its value underneath
        out.append(text(X(i), y1 + 19 if below else y0 - 7, label, F_BODY, ACCENT if focal else INK, "middle",
                        "bold" if focal or kind == "base" else "normal"))
        out += _xlabel_svg(xl[i], X(i), Y(lo), w, INK if focal or kind == "base" else MUTED, focal or kind == "base")
        if i < n - 1:
            nxt = b if kind == "step" else b
            out.append(f"<line x1='{x + bw:.1f}' x2='{X(i + 1) - bw / 2:.1f}' y1='{Y(nxt):.1f}' y2='{Y(nxt):.1f}' stroke='{MUTED}' stroke-dasharray='3,3'/>")
    out.append(f"<line x1='0' x2='{w}' y1='{Y(0):.1f}' y2='{Y(0):.1f}' stroke='{MUTED}'/>")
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
    if any(min(a, b) < 0 for _, a, b, _ in bars):  # a hidden base can't carry a bar below zero: shapes only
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
def side(slide, w=SIDE_W):
    pts = [x for x in items(slide.get("side")) if " ".join(x[1]).strip().lower() not in ("none", "n/a", "")]
    rows = []
    for i, (_, p, f) in enumerate(pts):
        head, rest = p[0], p[1] if len(p) > 1 else ""
        mb = 16 if i < len(pts) - 1 else 0
        rows.append(f"<div style='border-top:2px solid {ACCENT if f else GREY};padding-top:8px;margin-bottom:{mb}px'>"
                    f"<div style='font-size:{F_BODY}px;font-weight:700;color:{INK};line-height:1.3'>{esc(head)}</div>"
                    + (para(rest, F_BODY, MUTED, 400, "margin-top:3px;line-height:1.3") if rest else "") + "</div>")
    return f"<div style='width:{w}px'>{''.join(rows)}</div>"


def side_height(slide, w=SIDE_W):
    """Estimated height of the side panel at width w (16px text, 1.3 line height), to pick a width it fits in."""
    lines = lambda s: max(1, math.ceil(tw(s, F_BODY) * 1.08 / max(w - 4, 1)))  # wrapping wastes ~8% of each line
    pts = [p for _, p, _ in items(slide.get("side")) if " ".join(p).strip().lower() not in ("none", "n/a", "")]
    return sum(10 + 21 * lines(p[0]) + (3 + 21 * lines(p[1]) if len(p) > 1 else 0) for p in pts) + 16 * (len(pts) - 1)




def _bar_diffs(meta, data):
    """diff=A>B:+n on horizontal bars: [(a, b, label)] for the pairs whose sum checks; the rest are dropped with a note."""
    keys, vals, out = [k for k, _ in data], dict(data), []
    for d in meta.get("diff", []):
        pair, _, lab = d.partition(":")
        try:
            a, b = [resolve(x.strip(), keys) for x in pair.split(">")]
            if not a or not b:
                raise SpecError(f"diff {pair}: names no bar")
            pct = lab.strip().endswith("%")
            calc = lambda p, q: (vals[q] / vals[p] - 1) * 100 if pct else vals[q] - vals[p]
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
    if not 2 <= len(cols) <= 5:
        raise SpecError("pillars needs 2-5 'pillar: label | proof | detail' lines")
    head = (f"<div style='background:{INK};color:{PAPER};font-size:{F_BODY}px;font-weight:700;padding:13px 18px'>"
            f"{esc(top[0])}</div>") if top else ""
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


# ------------------------------------------------------------------ 2x2 matrix
def matrix(slide, w=CW, h=CH):
    """axes: x label | y label; quadrant: top-left | top-right | bottom-left | bottom-right;
    item: name | x | y  (x, y in 0-10 from printed scores, or low/mid/high when the source only ranks)."""
    it = items(slide.get("visual"))
    axes = next((p for r, p, _ in it if r == "axes"), ["", ""])
    quad = next((p for r, p, _ in it if r == "quadrant"), ["", "", "", ""])
    pts = [(p, f) for r, p, f in it if r == "item"]
    pos = {"low": 2, "mid": 5, "high": 8}
    L, T, S = 60, 30, min(h - 62, w - 300)
    out = [f"<rect x='{L}' y='{T}' width='{S}' height='{S}' fill='{PAPER}' stroke='{GREY}'/>",
           f"<line x1='{L + S / 2}' x2='{L + S / 2}' y1='{T}' y2='{T + S}' stroke='{GREY}'/>",
           f"<line x1='{L}' x2='{L + S}' y1='{T + S / 2}' y2='{T + S / 2}' stroke='{GREY}'/>"]
    for i, (qx, qy) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]):
        if i < len(quad) and quad[i]:
            out.append(text(L + qx * S / 2 + 8, T + qy * S / 2 + 22, quad[i], F_BODY, MUTED, "start", "bold"))
    out.append(text(L + S / 2, T + S + 26, axes[0] + " →", F_BODY, INK, "middle", "bold"))
    if len(axes) > 1 and axes[1]:  # y-axis name stays horizontal (no rotated text): top-left, pointing up
        out.append(text(L, T - 10, "↑ " + axes[1], F_BODY, INK, "start", "bold"))
    for p, f in pts:
        xv = pos.get(p[1].lower(), None) if not p[1].replace(".", "").isdigit() else num(p[1])
        yv = pos.get(p[2].lower(), None) if not p[2].replace(".", "").isdigit() else num(p[2])
        if xv is None or yv is None:
            raise SpecError(f"matrix item '{p[0]}' needs x and y as 0-10 or low/mid/high")
        cx, cy = L + xv / 10 * S, T + S - yv / 10 * S
        out.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{8 if f else 6}' fill='{ACCENT if f else MUTED}'/>")
        out.append(text(cx + 12, cy + 6, p[0], F_BODY, ACCENT if f else INK, "start", "bold" if f else "normal"))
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
    """quote: text with the key phrase in *asterisks* ; by: who, where."""
    it = items(slide.get("visual"))
    q = next((p for r, p, _ in it if r == "quote"), None)
    by = next((p for r, p, _ in it if r == "by"), None)
    if not q:
        raise SpecError("evidence needs a 'quote:' line")
    parts = esc(" | ".join(q)).split("*")
    html = "".join(f"<span style='color:{ACCENT_TEXT};font-weight:700'>{x}</span>" if i % 2 else x for i, x in enumerate(parts))
    qs = F_KEY if len(" ".join(q)) <= 220 else F_HEAD + 2
    return stage(f"<div style='width:{w}px;border-left:5px solid {ACCENT};padding:14px 0 14px 28px'>"
                 f"<div style='font-size:{qs}px;line-height:1.4;color:{INK}'>“{html}”</div>"
                 + (para("— " + " · ".join(by), F_BODY, MUTED, 400, "margin-top:20px") if by else "") + "</div>", w, h)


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
        head_h = 44 * fs / F_BODY
        pad = int((h - head_h - est) / max(len(rows), 1) / 2)
        if pad >= 5 or fs <= 10 or len(rows) < 12:
            break
        fs -= 1
    pad = max(5 if fs == F_BODY else 2, min(13, pad))
    th = "".join(f"<th style='text-align:{al(i)};font-size:{fs}px;color:{MUTED};padding:{6 if fs == F_BODY else 3}px 10px'>{esc(c)}</th>"
                 for i, c in enumerate(head or []))
    tr = "".join(f"<tr style='border-top:1px solid {LIGHT};{'background:' + SOFT if f else ''}'>"
                 + "".join(f"<td style='text-align:{al(i)};padding:{pad}px 10px;font-size:{fs}px;line-height:1.3;"
                           + (f"color:{MUTED};font-style:italic;font-weight:400'>" if is_gap(c) else  # a gap reads as a gap, never as data
                              f"color:{ACCENT_TEXT if f else INK};font-weight:{700 if f or i == 0 else 400}'>") + f"{esc(c)}</td>" for i, c in enumerate(p))
                 + "</tr>" for p, f in rows)
    return stage(f"<table style='border-collapse:collapse;width:{w}px'><tr>{th}</tr>{tr}</table>", w, h)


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
    out = (f"<div style='font-size:{vs}px;white-space:nowrap;font-weight:700;line-height:1;letter-spacing:-.02em;color:{ACCENT_TEXT if f else INK}'>{hl(esc(val), f)}</div>"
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
        elif r in ("stat", "tier", "row", "image"):
            if not groups:
                raise SpecError(f"panels: '{r}:' comes before any 'panel:' line")
            groups[-1]["parts"].append((r, p, f))
    if not 2 <= len(groups) <= 3:
        raise SpecError("panels needs 2-3 'panel: n | heading' lines")
    if sum(f for g in groups for _, _, f in g["parts"]) > 1:
        raise SpecError("panels: mark at most one element focal across the slide")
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


PATTERNS = {"big-number": big_number, "before-after": before_after, "progress": progress, "options": options,
            "matrix": matrix, "flow": flow, "timeline": timeline, "pillars": pillars, "panels": panels, "chart": chart,
            "evidence": evidence, "table": table, "text-rows": text_rows}

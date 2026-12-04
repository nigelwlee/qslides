"""One renderer per visual pattern. Each takes the parsed slide and returns HTML for the content area.

The renderer draws only what the spec states. Annotations (diff, cagr, total) are recomputed from the
data and must match the stated label, or the slide fails to render (SpecError) instead of misleading.
"""
import base64
import math
import re
from pathlib import Path
from html import escape as esc

from slidekit import ACCENT, GREY, INK, LIGHT, MUTED, RED, hbar, line_chart, slope, svg, text  # noqa: F401
from slidekit import ACCENT_TEXT, BG, FONT, ON_ACCENT, PAPER, PALE_ACCENT, RADIUS  # noqa: F401  (theme.apply rebinds)
from spec import SpecError, chart_data, items, num

CW, CH = 728, 290      # content area of an 800x450 slide
SIDE_W, GAP = 232, 28  # optional side panel (chart left, short points right)
SOFT = "#EEF2FF"       # light tint of the accent, for focal fills (theme token)


IMG_BASE = [Path.cwd()]  # folder that relative image paths resolve from; render_deck sets it to the deck's folder
DP = {"n": None}  # decimals for the chart being drawn: one precision per chart (board-style rule)


def fmt_num(v, unit=""):
    if DP["n"] is not None:
        s = f"{v:,.{DP['n']}f}"
    else:
        s = f"{v:,.2f}".rstrip("0").rstrip(".") if abs(v) < 100 else f"{v:,.0f}"
    if unit in ("%", "pp"):
        return s + unit
    if unit.startswith(("$", "€", "£")):
        return unit[0] + s + unit[1:]
    return s


def signed(v, unit=""):
    return ("+" if v > 0 else "−" if v < 0 else "") + fmt_num(abs(v), unit)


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
    return (f"<div style='background:{SOFT};border-left:3px solid {ACCENT};border-radius:{RADIUS}px;padding:8px 12px;"
            f"font-size:14px;line-height:1.3;color:{INK};{extra}'>{body}</div>")


_NUM = re.compile(r"^[~≈<>+\-−]?\s*(A\$|US\$|\$|£|€)?[\d.,]+\s*(%|[KMB]|pp|x|×|bn)?(\s*[–-]\s*[\d.,]+\s*(%|[KMB])?)?$")


def _numeric_col(rows, i):
    """A column is numeric (right-aligned) only if every filled cell is a number; text columns stay left."""
    cells = [p[i].strip() for p, _ in rows if i < len(p) and p[i].strip() not in ("", "—", "-")]
    return bool(cells) and all(_NUM.match(c) for c in cells)


def para(s, size=13, color=None, weight=400, extra=""):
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
    big = 96 if len(n[0]) <= 8 else 64 if len(n[0]) <= 14 else 36
    left = (f"<div style='font-size:{big}px;font-weight:700;color:{ACCENT_TEXT};line-height:1'>{hl(esc(n[0]))}</div>"
            + (para(n[1], 18, INK, 400, "margin-top:10px;max-width:360px") if len(n) > 1 else ""))
    # each comparison keeps its own value and its own label: joining them risks pinning a label on the wrong number
    right = "".join(
        f"<div style='border-left:3px solid {GREY};padding-left:18px;{'margin-top:14px' if i else ''}'>"
        f"<div style='font-size:{(44 if len(c[0]) <= 12 else 22) if i == 0 else 22}px;font-weight:700;color:{MUTED};line-height:1.15'>{esc(c[0])}</div>"
        + (para(c[1], 14, MUTED, 400, "margin-top:6px") if len(c) > 1 else "") + "</div>" for i, c in enumerate(cmps[:3]))
    foot = para(line[0], 15, INK, 400, f"border-top:1px solid {LIGHT};padding-top:12px") if line else ""
    return (f"<div style='width:{w}px;height:{h}px;display:flex;flex-direction:column;justify-content:space-between'>"
            f"<div style='display:flex;align-items:center;gap:56px;margin-top:20px'><div>{left}</div><div>{right}</div></div>"
            f"{foot}</div>")


def _proof(s, focal):
    """A number is set large (it is evidence); words stay at body size (they are a label)."""
    if any(c.isdigit() for c in s) and len(s) <= 18:
        return f"<div style='font-size:26px;font-weight:700;color:{ACCENT_TEXT if focal else INK};margin-top:6px'>{esc(s)}</div>"
    return para(s, 13, MUTED, 400, "margin-top:4px")


# ------------------------------------------------------------------ flow (chevrons)
def flow(slide, w=CW, h=CH):
    it = items(slide.get("visual"))
    steps = [(p, f) for r, p, f in it if r == "step"]
    take = next((p for r, p, _ in it if r == "takeaway"), None)
    if not 2 <= len(steps) <= 6:
        raise SpecError("flow needs 2-6 'step:' lines")
    n, tip, ch = len(steps), 18, 64
    sw = (w + tip * (n - 1)) / n
    out = []
    for i, (p, f) in enumerate(steps):
        x = i * (sw - tip)
        pts = (f"{x},0 {x + sw - tip},0 {x + sw},{ch / 2} {x + sw - tip},{ch} {x},{ch}"
               + ("" if i == 0 else f" {x + tip},{ch / 2}"))
        out.append(f"<polygon points='{pts}' fill='{ACCENT if f else LIGHT}' stroke='{PAPER}' stroke-width='3'/>")
        cx = x + (sw + (tip if i else 0)) / 2 - tip / 2
        out.append(text(cx, ch / 2 + 5, p[0], 15, ON_ACCENT if f else INK, "middle", "bold"))
    chev = svg(w, ch, "".join(out))
    cols = "".join(
        f"<div style='width:{sw - tip - 8:.0f}px'>"
        + (_proof(p[1], f) if len(p) > 1 else "")
        + (para(p[2], 13, MUTED, 400, "margin-top:4px") if len(p) > 2 else "") + "</div>"
        for p, f in steps)
    foot = banner(" | ".join(take)) if take else ""
    return (f"<div style='width:{w}px;height:{h}px;display:flex;flex-direction:column;gap:18px'>"
            f"<div style='margin-top:8px'>{chev}</div><div style='display:flex;gap:{tip + 8}px;padding-left:6px'>{cols}</div>"
            f"<div style='flex:1'></div>{foot}</div>")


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
    head = "".join(f"<th style='font-size:12px;color:{MUTED};font-weight:700;padding:0 8px 8px;text-align:center'>{esc(c)}</th>"
                   for c in crit)
    rows = []
    for p, f in opts:
        col = ACCENT if f else INK
        cells = "".join(f"<td style='text-align:center;padding:10px 8px'>{harvey(num(s), 22, col)}</td>" for s in p[1:-1])
        rows.append(f"<tr style='border-top:1px solid {LIGHT};{'background:' + SOFT if f else ''}'>"
                    f"<td style='padding:10px 10px;font-size:15px;font-weight:700;color:{ACCENT_TEXT if f else INK};"
                    f"border-left:4px solid {ACCENT if f else 'transparent'}'>{esc(p[0])}</td>{cells}"
                    f"<td style='padding:10px 10px;font-size:13px;color:{ACCENT_TEXT if f else INK};font-weight:{700 if f else 400}'>{esc(p[-1])}</td></tr>")
    legend = (f"<div style='font-size:11px;color:{MUTED};margin-top:10px'>{harvey(0, 12, MUTED)} {esc(scale[0])} "
              f"&nbsp;→&nbsp; {harvey(4, 12, MUTED)} {esc(scale[1] if len(scale) > 1 else '')}</div>") if scale else ""
    return (f"<div style='width:{w}px'><table style='border-collapse:collapse;width:100%'>"
            f"<tr><th></th>{head}<th style='font-size:12px;color:{MUTED};text-align:left;padding:0 10px 8px'>Verdict</th></tr>"
            f"{''.join(rows)}</table>{legend}</div>")


# ------------------------------------------------------------------ annotated charts
def _is_hl(k, hl):
    """highlight=Army,Air Force marks both."""
    return bool(hl) and k in [x.strip() for x in re.split(r",(?![^()]*\))", hl)]


def chart(slide, w=CW, h=CH):
    if slide.get("vega"):  # escape hatch: a full Vega-Lite spec with inline data
        import vegalite
        return vegalite.to_svg(vegalite.from_json(slide["vega"], w, h))
    cd = chart_data(slide.get("chart_data"))
    if not cd or not cd[1]:
        note = (slide.get("chart_data") or "none").removeprefix("none").strip() or "[DATA NEEDED: chart values]"
        return (f"<div style='width:{w}px;height:{min(h, 200)}px;border:2px dashed {GREY};display:flex;align-items:center;"
                f"justify-content:center;text-align:center;padding:20px;color:{MUTED};font-size:14px'>Chart not drawn: no printed values.<br>{esc(note)}</div>")
    meta, data = cd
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
        xs = [x.strip() for x in meta["x"].split(",")]  # one series over x: 'x=Q1,Q2,Q3; Share=15.00,15.91,15.34'
        vs = [v.strip() for v in data[0][1].split(",")]
        if len(xs) != len(vs):
            raise SpecError("x labels and values differ in count")
        data = list(zip(xs, vs))
    if t == "column":
        return ann_columns(meta, [(k, num(v)) for k, v in data], w, h)
    if t == "waterfall":
        data = list(data)
        if not meta.get("start") and data and not data[0][1].lstrip().startswith(("+", "-", "−")):
            meta["start"] = f"{data[0][0]}:{data[0][1]}"  # v1: first unsigned value is the base
            data = data[1:]
        is_sub = lambda v: v.strip().lower() == "sub"  # 'Gross margin=sub': a subtotal bar at the running total
        if data and data[-1][0].lower() in ("total", "end", "final") and not data[-1][1].lstrip().startswith(("+", "-", "−")):
            e_lab, e_val = data.pop()  # v1: a closing 'Total=40.5' bar; check it against the steps
            calc = num(meta["start"].split(":")[1]) + sum(num(v) for _, v in data if not is_sub(v))
            check(e_val, calc, f"waterfall end '{e_lab}'")
            meta.setdefault("end", e_lab)
        return ann_waterfall(meta, [(k, "sub" if is_sub(v) else num(v)) for k, v in data], w, h)
    if t == "bar":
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
        xs = [x.strip() for x in meta["x"].split(",")]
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
    lw = 7.5 * len(label) + 16
    return (f"<path d='M{x1:.1f},{y1 - 4:.1f} V{top:.1f} H{x2:.1f} V{y2 - 4:.1f}' fill='none' stroke='{color}' stroke-width='1.2'/>"
            f"<path d='M{x2 - 4:.1f},{y2 - 10:.1f} L{x2:.1f},{y2 - 3:.1f} L{x2 + 4:.1f},{y2 - 10:.1f}' fill='none' stroke='{color}' stroke-width='1.2'/>"
            f"<rect x='{mid - lw / 2:.1f}' y='{top - 11:.1f}' width='{lw:.1f}' height='22' rx='11' fill='{PAPER}' stroke='{color}'/>"
            + text(mid, top + 4.5, label, 12, color, "middle", "bold"))


def _ref_line(name, v, y, w, unit):
    """Target or mean line across the plot, labelled above its right end on a white tab."""
    lab = f"{name}: {fmt_num(v, unit)}"
    lw = 6.6 * len(lab) + 10
    return (f"<line x1='0' x2='{w}' y1='{y:.1f}' y2='{y:.1f}' stroke='{INK}' stroke-dasharray='5,4'/>"
            f"<rect x='{w - lw:.1f}' y='{y - 20:.1f}' width='{lw:.1f}' height='16' fill='{PAPER}'/>"
            + text(w - 4, y - 7, lab, 11, INK, "end", "bold"))


def ann_columns(meta, data, w, h):
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    fc = {x.strip() for x in meta.get("forecast", "").split(",") if x.strip()}
    labels = [k for k, _ in data]
    n = len(data)
    ann_space = 44 * (bool(meta["diff"]) + bool(meta["cagr"]))
    top, bottom = 22 + ann_space, 26
    lines = [(l.split(":")[0], num(l.split(":")[1])) for l in meta["line"]]
    hi = max([v for _, v in data] + [v for _, v in lines]) * 1.05
    ph = h - top - bottom
    Y = lambda v: top + ph - v / hi * ph
    slot = w / n
    bw = slot * 0.58
    X = lambda i: i * slot + slot / 2
    out = []
    if fc:  # forecast panel
        idx = [i for i, k in enumerate(labels) if k in fc]
        x0, x1 = idx[0] * slot + 2, (idx[-1] + 1) * slot - 2
        out.append(f"<rect x='{x0:.1f}' y='{top - ann_space - 18:.1f}' width='{x1 - x0:.1f}' height='{h - top + ann_space + 18 - bottom + 22:.1f}' fill='#F3F4F6'/>")
        out.append(text((x0 + x1) / 2, top - ann_space - 4, "Forecast", 11, MUTED, "middle", "bold"))
    for i, (k, v) in enumerate(data):
        x, y = X(i) - bw / 2, Y(v)
        focal = _is_hl(k, hl)
        col = ACCENT if focal else GREY
        if k in fc:
            out.append(f"<rect x='{x:.1f}' y='{y:.1f}' width='{bw:.1f}' height='{Y(0) - y:.1f}' fill='{PAPER}' stroke='{MUTED}' stroke-dasharray='4,3'/>")
        else:
            out.append(f"<rect x='{x:.1f}' y='{y:.1f}' width='{bw:.1f}' height='{Y(0) - y:.1f}' fill='{col}'/>")
        out.append(text(X(i), y - 6, fmt_num(v, unit), 12, ACCENT if focal else INK, "middle", "bold" if focal else "normal"))
        out.append(text(X(i), h - 8, k, 11, INK if focal else MUTED, "middle", "bold" if focal else "normal"))
    out.append(f"<line x1='0' x2='{w}' y1='{Y(0):.1f}' y2='{Y(0):.1f}' stroke='{MUTED}'/>")
    out += [_ref_line(name, v, Y(v), w, unit) for name, v in lines]
    vals = dict(data)

    def find(lbl):  # "CB2" matches "CB2 (2026–30)"
        if lbl in vals:
            return lbl
        hits = [k for k in vals if k.split(" ")[0].split("(")[0] == lbl or k.startswith(lbl + " ")]
        if len(hits) != 1:
            raise SpecError(f"annotation refers to a missing label: {lbl}")
        return hits[0]
    level = top - 22
    for d in meta["diff"]:  # diff=2018>2024:+450%
        pair, _, lab = d.partition(":")
        a, b = [find(s.strip()) for s in pair.split(">")]
        calc = (vals[b] / vals[a] - 1) * 100 if lab.strip().endswith("%") else vals[b] - vals[a]
        check(lab, calc, f"diff {pair}")
        out.append(_bracket(X(labels.index(a)), Y(vals[a]) - 16, X(labels.index(b)), Y(vals[b]) - 16, level, lab.strip()))
        level -= 34
    for c in meta["cagr"]:  # cagr=2018>2024:+33%  (labels must be years or the count of periods is the gap)
        pair, _, lab = c.partition(":")
        a, b = [find(s.strip()) for s in pair.split(">")]
        ia, ib = labels.index(a), labels.index(b)
        calc = ((vals[b] / vals[a]) ** (1 / (ib - ia)) - 1) * 100
        check(lab, calc, f"CAGR {pair}")
        out.append(_bracket(X(ia), Y(vals[a]) - 16, X(ib), Y(vals[b]) - 16, level, "CAGR " + lab.strip()))
    return svg(w, h, "".join(out))


def ann_waterfall(meta, steps, w, h):
    """start=Approved budget:500; steps signed; end=Final cost; total=+150 (difference bracket, checked)."""
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    start = meta.get("start")
    s_lab, s_val = (start.split(":")[0], num(start.split(":")[1])) if start else ("", 0.0)
    e_lab = meta.get("end", "Total")
    run, bars = s_val, ([(s_lab, 0, s_val, "base")] if start else [])
    for k, v in steps:
        if v == "sub":  # subtotal: a full bar at the running total, styled like the start and end totals
            bars.append((k, 0, run, "base"))
            continue
        bars.append((k, run, run + v, "step"))
        run += v
    end = run
    bars.append((e_lab, 0, end, "base"))
    n = len(bars)
    top = 52 if meta.get("total") else 22
    bottom = 40
    hi = max(max(a, b) for _, a, b, _ in bars) * 1.04
    lo = 0
    ph = h - top - bottom
    Y = lambda v: top + ph - (v - lo) / (hi - lo) * ph
    slot = w / n
    bw = slot * 0.6
    X = lambda i: i * slot + slot / 2
    out = []
    for i, (k, a, b, kind) in enumerate(bars):
        x = X(i) - bw / 2
        focal = _is_hl(k, hl)
        if kind == "base":
            col = INK if not focal else ACCENT
            label = fmt_num(b, unit)
        else:  # three roles, the same in every waterfall: totals ink, increases light grey, decreases dark grey
            # (red only with decreases=bad, e.g. a margin bridge where every fall hurts); the named step accent
            down = RED if meta.get("decreases", "").strip().lower() == "bad" else MUTED
            col = ACCENT if focal else (down if b < a else GREY)
            label = signed(b - a, unit)
        y0, y1 = Y(max(a, b)), Y(min(a, b))
        out.append(f"<rect x='{x:.1f}' y='{y0:.1f}' width='{bw:.1f}' height='{max(1.5, y1 - y0):.1f}' fill='{col}'/>")
        out.append(text(X(i), y0 - 6, label, 12, ACCENT if focal else INK, "middle", "bold" if focal or kind == "base" else "normal"))
        for j, word_line in enumerate(_wrap(k, 14)[:2]):
            out.append(text(X(i), h - 24 + j * 13, word_line, 11, INK if focal or kind == "base" else MUTED, "middle",
                            "bold" if focal or kind == "base" else "normal"))
        if i < n - 1:
            nxt = b if kind == "step" else b
            out.append(f"<line x1='{x + bw:.1f}' x2='{X(i + 1) - bw / 2:.1f}' y1='{Y(nxt):.1f}' y2='{Y(nxt):.1f}' stroke='{MUTED}' stroke-dasharray='3,3'/>")
    out.append(f"<line x1='0' x2='{w}' y1='{Y(0):.1f}' y2='{Y(0):.1f}' stroke='{MUTED}'/>")
    if meta.get("total"):
        if not start:
            raise SpecError("total= needs start=")
        check(meta["total"], end - s_val, "waterfall total change")
        out.append(_bracket(X(0), Y(s_val) - 18, X(n - 1), Y(end) - 18, 16, meta["total"]))
    return svg(w, h, "".join(out))


def _wrap(s, width):
    lines, cur = [], ""
    for wd in s.split():
        if len(cur) + len(wd) + 1 > width and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = (cur + " " + wd).strip()
    return lines + [cur]


# ------------------------------------------------------------------ side panel
def side(slide, w=SIDE_W):
    pts = [x for x in items(slide.get("side")) if " ".join(x[1]).strip().lower() not in ("none", "n/a", "")]
    rows = []
    for _, p, f in pts:
        head, rest = p[0], p[1] if len(p) > 1 else ""
        rows.append(f"<div style='border-top:2px solid {ACCENT if f else GREY};padding-top:8px;margin-bottom:14px'>"
                    f"<div style='font-size:14px;font-weight:700;color:{INK}'>{esc(head)}</div>"
                    + (para(rest, 12.5, MUTED, 400, "margin-top:3px") if rest else "") + "</div>")
    return f"<div style='width:{w}px'>{''.join(rows)}</div>"




def ann_bars(meta, data, w, h):
    """Sorted horizontal bars; line=Target:15.8 draws a vertical reference line."""
    unit, hl = meta.get("unit", ""), meta.get("highlight", "")
    if any(v < 0 for _, v in data):  # variance bars: zero line in the middle, negatives in red
        rows = [(k, v, _is_hl(k, hl) or v < 0) for k, v in data]
        return hbar(rows, w, min(h, 46 * len(rows)), lambda v: signed(v, unit if unit in ("%", "pp") else ""), zero_line=True)
    lines = [(l.split(":")[0], num(l.split(":")[1])) for l in meta["line"]]
    n = len(data)
    lab_w, top = 140, 22 if lines else 4
    row = min(46, (h - top) / n)
    hi = max([v for _, v in data] + [v for _, v in lines]) * 1.08
    pw = w - lab_w - 60
    X = lambda v: lab_w + 10 + v / hi * pw
    out = []
    for i, (k, v) in enumerate(data):
        y, bh = top + i * row + row * 0.2, row * 0.6
        focal = _is_hl(k, hl)
        col = ACCENT if focal else GREY
        out.append(f"<rect x='{X(0):.1f}' y='{y:.1f}' width='{X(v) - X(0):.1f}' height='{bh:.1f}' fill='{col}'/>")
        out.append(text(lab_w, y + bh / 2 + 4, k, 13, INK, "end", "bold" if focal else "normal"))
        out.append(text(X(v) + 6, y + bh / 2 + 4, fmt_num(v, unit), 13, ACCENT if focal else INK, "start", "bold" if focal else "normal"))
    for name, v in lines:
        x = X(v)
        out.append(f"<line x1='{x:.1f}' x2='{x:.1f}' y1='{top - 6}' y2='{top + n * row:.1f}' stroke='{INK}' stroke-dasharray='5,4'/>")
        out.append(text(x, top - 10, f"{name}: {fmt_num(v, unit)}", 11, INK, "middle", "bold"))
    return svg(w, top + n * row + 4, "".join(out))


def mekko(meta, data, w, h):
    """type=mekko; x=Product 1:89,Product 2:83 (widths); then Segment=s1,s2 (% of each column, summing to 100)."""
    cols = [(c.split(":")[0].strip(), num(c.split(":")[1])) for c in meta["x"].split(",")]
    segs = [(k, [num(x) for x in v.split(",")]) for k, v in data]
    hl = meta.get("highlight", "")
    for j, (c, _) in enumerate(cols):
        tot = sum(sv[j] for _, sv in segs)
        if abs(tot - 100) > 1:
            raise SpecError(f"mekko column '{c}' sums to {tot:g}%, not 100%")
    lab_w, top, bottom = 90, 20, 22
    pw, ph = w - lab_w, h - top - bottom
    total = sum(v for _, v in cols)
    out, x = [], lab_w
    shades = [GREY, LIGHT, "#AEB4BE", "#DADDE2", "#9CA3AF"]
    for j, (c, cw) in enumerate(cols):
        ww = cw / total * pw
        y = top
        for i, (k, sv) in enumerate(segs):
            hh = sv[j] / 100 * ph
            focal = _is_hl(k, hl)
            out.append(f"<rect x='{x:.1f}' y='{y:.1f}' width='{ww:.1f}' height='{hh:.1f}' fill='{ACCENT if focal else shades[i % 5]}' stroke='{PAPER}' stroke-width='2'/>")
            if hh > 14:
                out.append(text(x + ww / 2, y + hh / 2 + 4, f"{sv[j]:g}%", 11, ON_ACCENT if focal else INK, "middle", "bold" if focal else "normal"))
            if j == 0:
                out.append(text(lab_w - 8, y + hh / 2 + 4, k, 11, ACCENT if focal else INK, "end", "bold" if focal else "normal"))
            y += hh
        out.append(text(x + ww / 2, top - 6, fmt_num(cw, meta.get("unit", "")), 11, INK, "middle", "bold"))
        out.append(text(x + ww / 2, h - 6, c, 11, MUTED, "middle"))
        x += ww
    return svg(w, h, "".join(out))


# ------------------------------------------------------------------ before -> after
def before_after(slide, w=CW, h=CH):
    it = items(slide.get("visual"))
    get = lambda role: next((p for r, p, _ in it if r == role), None)
    b, a, d = get("before"), get("after"), get("change")
    if not b or not a:
        raise SpecError("before-after needs 'before:' and 'after:' lines (label | value | note)")
    def block(p, focal):
        col = ACCENT_TEXT if focal else MUTED
        return (f"<div style='flex:1;border-top:4px solid {ACCENT if focal else GREY};padding-top:12px'>"
                f"<div style='font-size:14px;font-weight:700;color:{INK}'>{esc(p[0])}</div>"
                + (f"<div style='font-size:64px;font-weight:700;color:{col};line-height:1.1;margin-top:6px'>{hl(esc(p[1]), focal)}</div>" if len(p) > 1 else "")
                + (para(p[2], 14, MUTED, 400, "margin-top:6px") if len(p) > 2 else "") + "</div>")
    arrow = (f"<div style='width:120px;text-align:center;padding-top:40px'>{svg(100, 30, f'<path d=\'M4,15 H86 M76,5 L90,15 L76,25\' stroke=\'{INK}\' stroke-width=\'2.5\' fill=\'none\'/>')}"
             + (f"<div style='font-size:18px;font-weight:700;color:{INK};margin-top:4px'>{esc(d[0])}</div>" if d else "") + "</div>")
    return f"<div style='width:{w}px;display:flex;margin-top:24px'>{block(b, False)}{arrow}{block(a, True)}</div>"


# ------------------------------------------------------------------ progress vs target
def progress(slide, w=CW, h=CH):
    """bar: label | actual | target | unit   (one or more rows; the gap is drawn, not described)."""
    rows = [(p, f) for r, p, f in items(slide.get("visual")) if r == "bar"]
    if not rows:
        raise SpecError("progress needs 'bar: label | actual | target' lines")
    hi = max(max(num(p[1]), num(p[2])) for p, _ in rows) * 1.1
    lab_w, pw = 170, w - 170 - 90
    out = []
    for i, (p, f) in enumerate(rows):
        unit = p[3] if len(p) > 3 else ""
        a, t = num(p[1]), num(p[2])
        y = 30 + i * 70
        X = lambda v: lab_w + v / hi * pw
        out.append(f"<rect x='{lab_w}' y='{y}' width='{pw}' height='26' fill='{LIGHT}'/>")
        out.append(f"<rect x='{lab_w}' y='{y}' width='{X(a) - lab_w:.1f}' height='26' fill='{ACCENT if f or len(rows) == 1 else GREY}'/>")
        out.append(f"<line x1='{X(t):.1f}' x2='{X(t):.1f}' y1='{y - 8}' y2='{y + 34}' stroke='{INK}' stroke-width='2.5'/>")
        out.append(text(X(t), y - 12, f"Target {fmt_num(t, unit)}", 11, INK, "middle", "bold"))
        out.append(text(lab_w - 10, y + 18, p[0], 14, INK, "end", "bold"))
        inside = a > t * 0.85
        out.append(text(min(X(a), X(t)) - 8 if inside else X(a) + 6, y + 18, fmt_num(a, unit), 14,
                        (ON_ACCENT if (f or len(rows) == 1) else INK) if inside else INK, "end" if inside else "start", "bold"))
        gap_unit = " pp" if unit == "%" else unit  # a gap between two percentages is in points
        out.append(text(lab_w + pw + 10, y + 18, f"gap {signed(a - t, '')}{gap_unit}", 13, RED if a < t else INK, "start", "bold"))
    return svg(w, 30 + len(rows) * 70, "".join(out))


# ------------------------------------------------------------------ pillars
def pillars(slide, w=CW, h=CH):
    it = items(slide.get("visual"))
    top = next((p for r, p, _ in it if r == "top"), None)
    cols = [(p, f) for r, p, f in it if r == "pillar"]
    if not 2 <= len(cols) <= 5:
        raise SpecError("pillars needs 2-5 'pillar: label | proof | detail' lines")
    head = (f"<div style='background:{INK};color:{PAPER};font-size:16px;font-weight:700;padding:12px 16px;margin-bottom:16px'>"
            f"{esc(top[0])}</div>") if top else ""
    cols = [(_split_img(p), f) for p, f in cols]
    body = "".join(
        f"<div style='flex:1;border-top:4px solid {ACCENT if f else GREY};padding-top:10px'>"
        + (img_tag(im, "100%", 96, p[0], "margin-bottom:8px") if im else "")
        + f"<div style='font-size:15px;font-weight:700;color:{INK}'>{esc(p[0])}</div>"
        + (_proof(p[1], f) if len(p) > 1 else "")
        + (para(p[2], 13, MUTED, 400, "margin-top:4px") if len(p) > 2 else "") + "</div>" for (p, im), f in cols)
    return f"<div style='width:{w}px'>{head}<div style='display:flex;gap:20px'>{body}</div></div>"


# ------------------------------------------------------------------ 2x2 matrix
def matrix(slide, w=CW, h=CH):
    """axes: x label | y label; quadrant: top-left | top-right | bottom-left | bottom-right;
    item: name | x | y  (x, y in 0-10 from printed scores, or low/mid/high when the source only ranks)."""
    it = items(slide.get("visual"))
    axes = next((p for r, p, _ in it if r == "axes"), ["", ""])
    quad = next((p for r, p, _ in it if r == "quadrant"), ["", "", "", ""])
    pts = [(p, f) for r, p, f in it if r == "item"]
    pos = {"low": 2, "mid": 5, "high": 8}
    L, T, S = 60, 24, min(h - 50, w - 260)
    out = [f"<rect x='{L}' y='{T}' width='{S}' height='{S}' fill='{PAPER}' stroke='{GREY}'/>",
           f"<line x1='{L + S / 2}' x2='{L + S / 2}' y1='{T}' y2='{T + S}' stroke='{GREY}'/>",
           f"<line x1='{L}' x2='{L + S}' y1='{T + S / 2}' y2='{T + S / 2}' stroke='{GREY}'/>"]
    for i, (qx, qy) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]):
        if i < len(quad) and quad[i]:
            out.append(text(L + qx * S / 2 + 8, T + qy * S / 2 + 18, quad[i], 12, MUTED, "start", "bold"))
    out.append(text(L + S / 2, T + S + 22, axes[0] + " →", 12, INK, "middle", "bold"))
    if len(axes) > 1 and axes[1]:  # y-axis name stays horizontal (no rotated text): top-left, pointing up
        out.append(text(L, T - 8, "↑ " + axes[1], 12, INK, "start", "bold"))
    for p, f in pts:
        xv = pos.get(p[1].lower(), None) if not p[1].replace(".", "").isdigit() else num(p[1])
        yv = pos.get(p[2].lower(), None) if not p[2].replace(".", "").isdigit() else num(p[2])
        if xv is None or yv is None:
            raise SpecError(f"matrix item '{p[0]}' needs x and y as 0-10 or low/mid/high")
        cx, cy = L + xv / 10 * S, T + S - yv / 10 * S
        out.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{7 if f else 5}' fill='{ACCENT if f else MUTED}'/>")
        out.append(text(cx + 10, cy + 4, p[0], 12, ACCENT if f else INK, "start", "bold" if f else "normal"))
    return svg(w, h, "".join(out))


# ------------------------------------------------------------------ timeline / roadmap
def timeline(slide, w=CW, h=CH):
    """milestone: date | label | note ; mark the one that matters with 'focal'; 'today: date' optional."""
    it = items(slide.get("visual"))
    ms = [(p, f) for r, p, f in it if r == "milestone"]
    if not 2 <= len(ms) <= 7:
        raise SpecError("timeline needs 2-7 'milestone:' lines")
    n, y = len(ms), 70
    X = lambda i: 70 + i * (w - 140) / (n - 1)
    out = [f"<line x1='20' x2='{w - 20}' y1='{y}' y2='{y}' stroke='{GREY}' stroke-width='3'/>"]
    for i, (p, f) in enumerate(ms):
        col = ACCENT if f else INK
        out.append(f"<circle cx='{X(i):.1f}' cy='{y}' r='{9 if f else 6}' fill='{col if f else PAPER}' stroke='{col}' stroke-width='2.5'/>")
        out.append(text(X(i), y - 22, p[0], 13, col, "middle", "bold"))
        for j, ln in enumerate(_wrap(p[1], 18)[:3] if len(p) > 1 else []):
            out.append(text(X(i), y + 34 + j * 16, ln, 13, col, "middle", "bold" if f else "normal"))
        for j, ln in enumerate(_wrap(p[2], 22)[:3] if len(p) > 2 else []):
            out.append(text(X(i), y + 92 + j * 15, ln, 11.5, MUTED, "middle"))
    return svg(w, h, "".join(out))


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
    return (f"<div style='width:{w}px;border-left:5px solid {ACCENT};padding:10px 0 10px 24px;margin-top:20px'>"
            f"<div style='font-size:26px;line-height:1.35;color:{INK}'>“{html}”</div>"
            + (para("— " + " · ".join(by), 14, MUTED, 400, "margin-top:16px") if by else "") + "</div>")


# ------------------------------------------------------------------ highlight table / text rows
def table(slide, w=CW, h=CH):
    """header: a | b | c ; row: x | y | z  (add 'focal' to the row that proves the title)."""
    it = items(slide.get("visual"))
    head = next((p for r, p, _ in it if r == "header"), None)
    rows = [(p, f) for r, p, f in it if r == "row"]
    al = lambda i: "right" if i > 0 and _numeric_col(rows, i) else "left"   # numbers right, text left (board-style)
    th = "".join(f"<th style='text-align:{al(i)};font-size:12px;color:{MUTED};padding:6px 10px'>{esc(c)}</th>"
                 for i, c in enumerate(head or []))
    tr = "".join(f"<tr style='border-top:1px solid {LIGHT};{'background:' + SOFT if f else ''}'>"
                 + "".join(f"<td style='text-align:{al(i)};padding:8px 10px;font-size:14px;"
                           f"color:{ACCENT_TEXT if f else INK};font-weight:{700 if f or i == 0 else 400}'>{esc(c)}</td>" for i, c in enumerate(p))
                 + "</tr>" for p, f in rows)
    return f"<table style='border-collapse:collapse;width:{w}px'><tr>{th}</tr>{tr}</table>"


def text_rows(slide, w=CW, h=CH):
    """Honest fallback: row: label | short text. Used for appendix slides and stated exceptions."""
    if slide.get("visual"):
        rows = items(slide["visual"])
    else:
        rows = [("text", [ln.strip().lstrip("-").strip()], False) for ln in slide.get("body", "").splitlines() if ln.strip()]
    out = []
    for role, p, f in rows:
        if role in ("label",):
            continue
        label, rest = (p[0], " · ".join(p[1:])) if role in ("row",) else ("", " · ".join(p)) if role == "text" else (p[0], " · ".join(p[1:]))
        out.append(f"<div style='display:flex;gap:16px;border-top:1px solid {LIGHT};padding:10px 0'>"
                   + (f"<div style='width:170px;font-weight:700;font-size:14px;color:{ACCENT_TEXT if f else INK}'>{esc(label)}</div>" if label else "")
                   + f"<div style='flex:1'>{para(rest, 14)}</div></div>")
    return f"<div style='width:{w}px'>{''.join(out)}</div>"


# ------------------------------------------------------------------ images (source screenshots, mock-ups)
MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif",
        ".svg": "image/svg+xml"}


def _split_img(parts):
    """Pull an 'image=path' part out of a role's parts -> (other parts, path or None)."""
    rest = [x for x in parts if not x.lower().startswith("image=")]
    im = next((x.split("=", 1)[1].strip() for x in parts if x.lower().startswith("image=")), None)
    return rest, im


def img_tag(path, w, h, alt, extra=""):
    """A local image embedded as a data URI, cropped to fill w x h. A missing file fails the slide (never a blank box)."""
    f = Path(path).expanduser()
    f = f if f.is_absolute() else IMG_BASE[0] / f
    if f.suffix.lower() not in MIME:
        raise SpecError(f"image '{path}': use png, jpg, webp, gif or svg")
    if not f.is_file():
        raise SpecError(f"image not found: {path}")
    uri = f"data:{MIME[f.suffix.lower()]};base64," + base64.b64encode(f.read_bytes()).decode()
    ww = w if isinstance(w, str) else f"{w}px"
    return (f"<img src='{uri}' alt='{esc(alt)}' style='display:block;width:{ww};height:{h}px;object-fit:cover;"
            f"object-position:top;border:1px solid {LIGHT};border-radius:{max(RADIUS - 2, 0)}px;{extra}'>")


# ------------------------------------------------------------------ panels (2-3 linked points, one mini-visual each)
def _stat(p, f, w):
    """stat: value | caption | lo-hi. A % value gets a 0-100% bar ('a of b' a bar of b); a range draws as a whisker and must contain the value."""
    val = p[0]
    out = (f"<div style='font-size:44px;font-weight:700;line-height:1;letter-spacing:-.02em;color:{ACCENT_TEXT if f else INK}'>{hl(esc(val), f)}</div>"
           + (f"<div style='font-size:12px;line-height:1.35;color:{INK};margin:6px 0 10px'>{esc(p[1])}"
              + (f" <span style='color:{MUTED}'>(range {esc(p[2].strip())})</span>" if len(p) > 2 and p[2].strip() else "")
              + "</div>" if len(p) > 1 else ""))
    frac = re.fullmatch(r"\s*([\d.,]+)\s+of\s+([\d.,]+)\s*", val)
    if frac:  # "22 of 54": a bar of the stated whole
        a, b = num(frac.group(1)), num(frac.group(2))
        if not 0 <= a <= b:
            raise SpecError(f"stat {val}: the part must be between 0 and the whole")
        bar = (f"<rect x='0' y='6' width='{w}' height='14' rx='{min(RADIUS, 7)}' fill='{LIGHT}'/>"
               f"<rect x='0' y='6' width='{a / b * w:.1f}' height='14' rx='{min(RADIUS, 7)}' fill='{ACCENT if f else MUTED}'/>"
               + text(0, 32, "0", 10, MUTED) + text(w, 32, frac.group(2), 10, MUTED, "end"))
        return out + svg(w, 36, bar)
    if "%" in val:
        v = num(val.lstrip("~≈<>"))
        if not 0 <= v <= 100:
            raise SpecError(f"stat {val}: a share must be 0-100%")
        x = lambda t: t / 100 * w
        bar = (f"<rect x='0' y='6' width='{w}' height='14' rx='{min(RADIUS, 7)}' fill='{LIGHT}'/>"
               f"<rect x='0' y='6' width='{x(v):.1f}' height='14' rx='{min(RADIUS, 7)}' fill='{ACCENT if f else MUTED}'/>")
        if len(p) > 2 and p[2]:
            lo, hi = [num(t) for t in re.split(r"\s*[-–]\s*", p[2].replace("%", ""), maxsplit=1)]
            if not lo <= v <= hi:
                raise SpecError(f"stat {val}: outside its stated range {p[2]}")
            for a, b, c, d in ((x(lo), 13, x(hi), 13), (x(lo), 7, x(lo), 19), (x(hi), 7, x(hi), 19)):
                bar += f"<line x1='{a:.1f}' y1='{b}' x2='{c:.1f}' y2='{d}' stroke='{INK}' stroke-width='1.5'/>"
        bar += text(0, 32, "0%", 10, MUTED) + text(w, 32, "100%", 10, MUTED, "end")
        out += svg(w, 36, bar)
    return out


def _tiers(ts, w):
    """tier: label | note | focal. Widths only show order (smallest tier on top); they are not to scale."""
    n = len(ts)
    rows = []
    for i, (p, f) in enumerate(ts):
        frac = 0.45 + 0.55 * (i / (n - 1) if n > 1 else 1)
        bg, fg = (ACCENT, ON_ACCENT) if f else ((GREY, INK) if i % 2 == 0 else (LIGHT, INK))
        rows.append(f"<div style='width:{int(w * frac)}px;margin:0 auto 4px;padding:9px 6px;background:{bg};color:{fg};"
                    f"border-radius:{RADIUS}px;text-align:center'>"
                    f"<div style='font-size:14px;font-weight:700'>{esc(p[0])}</div>"
                    + (f"<div style='font-size:12px;opacity:.85'>{esc(p[1])}</div>" if len(p) > 1 else "") + "</div>")
    return "".join(rows) + para("Widths show order, not size", 10, MUTED, 400, "text-align:center;margin-top:2px")


def _rows(rs, w):
    """row: count | label | detail | image=path. The count is the evidence; the thumbnail shows the real thing."""
    out = []
    for p, f in rs:
        p, im = _split_img(p)
        cnt, lab, det = (p + ["", "", ""])[:3]
        out.append(f"<div style='display:flex;gap:8px;align-items:center;margin-bottom:8px'>"
                   + (img_tag(im, 72, 46, lab or cnt, "flex:none" + (f";outline:2px solid {ACCENT};outline-offset:2px" if f else "")) if im else "")
                   + f"<div style='min-width:0'><div style='font-size:14px;color:{INK}'>"
                   f"<b style='font-size:18px;color:{ACCENT_TEXT if f else INK}'>{hl(esc(cnt), f)}</b> <b>{esc(lab)}</b></div>"
                   + (para(det, 12, MUTED, 400, "line-height:1.3") if det else "") + "</div></div>")
    return "".join(out)


def panels(slide, w=CW, h=CH):
    """panel: n | heading, then ONE mini-visual: stat (one line), tier (2-4 lines), row (1-4 lines) or image (path | caption).
    Optional 'how: line' runs under the panels. One focal across the whole slide."""
    it = items(slide.get("visual"))
    groups, how = [], None
    for r, p, f in it:
        if r == "panel":
            groups.append({"head": p, "parts": []})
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
                    + (para(p[1], 12, MUTED, 400, "margin-top:6px") if len(p) > 1 else ""))
        hd = g["head"]
        num_, txt = (hd[0], hd[1]) if len(hd) > 1 else ("", hd[0])
        badge = (f"<span style='flex:none;display:inline-flex;width:20px;height:20px;align-items:center;justify-content:center;"
                 f"border-radius:{min(RADIUS, 5) if PALE_ACCENT else 10}px;font-size:12px;font-weight:700;"
                 + (f"background:{INK};color:{ACCENT}'>" if PALE_ACCENT else f"border:1.5px solid {ACCENT};color:{ACCENT_TEXT}'>")
                 + f"{esc(num_)}</span>") if num_ else ""
        sep = f"border-left:1px solid {LIGHT};padding-left:{gap // 2}px;margin-left:-{gap // 2}px;" if cols else ""
        cols.append(f"<div style='width:{pw}px;{sep}'><div style='display:flex;gap:8px;align-items:center;margin-bottom:10px;"
                    f"font-size:14px;font-weight:700;color:{INK};line-height:1.3'>{badge}<span>{esc(txt)}</span></div>{body}</div>")
    foot = banner(how, "margin-top:10px") if how else ""
    return (f"<div style='width:{w}px;height:{h}px;display:flex;flex-direction:column;justify-content:space-between'>"
            f"<div style='display:flex;gap:{gap}px'>{''.join(cols)}</div>{foot}</div>")


PATTERNS = {"big-number": big_number, "before-after": before_after, "progress": progress, "options": options,
            "matrix": matrix, "flow": flow, "timeline": timeline, "pillars": pillars, "panels": panels, "chart": chart,
            "evidence": evidence, "table": table, "text-rows": text_rows}

"""Any-chart fallback: translate a one-line `chart_data` (or a full `vega:` JSON spec) into Vega-Lite,
apply the house theme, check annotations, and pre-render to static SVG with headless Chrome.

Vega and Vega-Lite (BSD-3, University of Washington IDL) are vendored in render/vendor/, so this works
offline with no pip install. The output is plain SVG pasted into the slide: no JavaScript at view time.

chart_data types handled here (the built-in patterns keep column, bar, waterfall, slope, line, mekko):
  scatter    axes=Cost,Benefit; A=3,7; B=5,2                       (label per point)
  bubble     axes=Cost,Benefit,Revenue; A=3,7,120; B=5,2,40
  stacked    x=2024,2025; Retail=5,6; Online=2,4                     (totals on top)
  stacked100 x=2024,2025; Retail=5,6; Online=2,4                     (shares, each column = 100%)
  area       x=2022,2023,2024; Retail=5,6,7; Online=2,3,4
  gantt      Design=2026-01>2026-03; Build=2026-03>2026-08            (numbers or ISO dates)
  heatmap    x=Q1,Q2,Q3; North=3,5,4; South=1,2,6
  histogram  Values=1.2,3.4,...                                       (bins=10)
  boxplot    Plant A=1,2,3,...; Plant B=...
  pie/donut  A=40; B=35; C=25                                          (shares must sum to 100 if unit=%)
Annotations: highlight= (accent), line=Label:value (reference line), and on stacked/area columns
diff=A>B:+n% and cagr=A>B:+n% on column totals, each recomputed and refused if wrong.
"""
import hashlib
import math
import html
import json
import sys
import re
import subprocess
import tempfile
from pathlib import Path

from slidekit import ACCENT, GREY, INK, MUTED, find_chrome
from spec import SpecError, num

VENDOR = Path(__file__).resolve().parent / "vendor"
TYPES = ("stacked100", "stacked", "area", "scatter", "bubble", "gantt", "heatmap", "histogram", "boxplot", "donut", "pie")
SHADES = ["#9CA3AF", "#C7CCD4", "#6B7280", "#D9DDE3", "#4B5563", "#E5E7EB"]
FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"
ACCENT_TEXT, BG = ACCENT, "white"  # theme.apply rebinds these and refreshes THEME

THEME = {
    "background": "white", "font": FONT,
    "view": {"stroke": None},
    "axis": {"grid": False, "domainColor": "#9CA3AF", "tickColor": "#9CA3AF", "labelColor": MUTED,
             "labelFontSize": 16, "titleColor": MUTED, "titleFontSize": 16, "titleFontWeight": "normal"},
    "axisQuantitative": {"tickCount": 6},
    # no rotated text: the y-axis name sits horizontally above the axis
    "axisY": {"titleAngle": 0, "titleAnchor": "end", "titleAlign": "left", "titleBaseline": "bottom", "titleX": 0, "titleY": -8},
    "legend": {"orient": "top", "labelColor": INK, "labelFontSize": 16, "title": None, "symbolType": "square", "offset": 30, "labelLimit": 0},
    "text": {"font": FONT, "fontSize": 16, "color": INK},
    "mark": {"color": GREY},
    "bar": {"color": GREY},
}


def vega_type(t):
    t = t.lower()
    if "stack" in t and "100" in t:
        return "stacked100"
    return next((n for n in TYPES if n in t), None)


def _series(data):
    return [(k, [x.strip() for x in v.split(",")]) for k, v in data]


def _hl(meta):
    return [x.strip() for x in re.split(r",(?![^()]*\))", meta.get("highlight", "")) if x.strip()]  # commas inside () kept


def _ramp(n):
    """n shades of the accent, dark to light (series told apart by one hue, as kept slides do)."""
    dark = _mix(ACCENT, "#000000", 0.35)
    fs = [i / max(n - 1, 1) for i in range(n)]
    return [_mix(dark, ACCENT, f * 2) if f <= 0.5 else _mix(ACCENT, "#FFFFFF", (f - 0.5) * 1.3) for f in fs]


def _colors(names, meta):
    pal = str(meta.get("palette", "")).lower()
    if pal.startswith("ramp-rev"):  # the first series (the bottom of a stack) lightest
        return _ramp(len(names))[::-1]
    if pal.startswith("ramp"):
        return _ramp(len(names))
    hl = _hl(meta)
    if hl:
        return [ACCENT if n in hl else SHADES[i % len(SHADES)] for i, n in enumerate(names)]
    return [SHADES[i % len(SHADES)] for i in range(len(names))]


def _lum(hexc):
    r, g, b = (int(hexc.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def _on(fill):
    """Text colour for a label inside a fill: ink if it reads at 4.5:1, else white."""
    try:
        ink = (max(_lum(fill), _lum(INK)) + 0.05) / (min(_lum(fill), _lum(INK)) + 0.05)
    except ValueError:
        return INK
    return INK if ink >= 4.5 else "white"


def _mix(a, b, f):
    """Colour f of the way from hex a to hex b (linear in RGB)."""
    ca, cb = [[int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)] for c in (a, b)]
    return "#" + "".join(f"{round(x + (y - x) * f):02X}" for x, y in zip(ca, cb))


def _ratio(a, b):
    return (max(_lum(a), _lum(b)) + 0.05) / (min(_lum(a), _lum(b)) + 0.05)


def _best_text(fill):
    """Ink or white on a fill: the one with the higher contrast (the one that passes 4.5:1 when only one does)."""
    return max((INK, "#FFFFFF"), key=lambda c: _ratio(c, fill))


def _wrap_words(s, chars):
    lines, cur = [], ""
    for wd in s.split():
        if cur and len(cur) + 1 + len(wd) > chars:
            lines.append(cur); cur = wd
        else:
            cur = f"{cur} {wd}" if cur else wd
    return lines + [cur]


def _label_map(xs, chars):
    """Vega labelExpr that shows each category pre-wrapped to `chars` per line (whole words, nothing cut)."""
    return "(" + json.dumps({x: _wrap_words(x, chars) for x in xs}) + ")[datum.label]"


def _legend(names, w):
    """Legend in one row if it fits the chart width, else as many columns as fit (never cut off at the edge)."""
    item = lambda n: len(n) * 9 + 34  # 16px label + square + gap
    if sum(item(n) for n in names) <= w - 10:
        return {}
    return {"legend": {"columns": max(1, int((w - 10) // max(item(n) for n in names)))}}


def _fmt(v, unit=""):
    s = f"{v:,.2f}".rstrip("0").rstrip(".")
    return f"{s}%" if unit == "%" else s


def _check(stated, calc, what):
    s = stated.strip().replace("−", "-")
    dp = len(s.rstrip("%").split(".")[1]) if "." in s else 0
    if abs(num(s) - calc) > 0.5 * 10 ** -dp + 1e-9:
        raise SpecError(f"{what}: stated {stated}, data gives {calc:+.{dp}f}{'%' if s.endswith('%') else ''}")


def _ref_layers(meta, axis="y"):
    out = []
    for l in meta.get("line", []):
        name, v = l.split(":")[0].strip(), num(l.split(":")[1])
        out.append({"mark": {"type": "rule", "strokeDash": [5, 4], "color": INK},
                    "encoding": {axis: {"datum": v}}})
        out.append({"mark": {"type": "text", "align": "left", "dx": 4, "dy": -8, "fontWeight": "bold", "fontSize": 16},
                    "encoding": {axis: {"datum": v}, **({"x": {"value": 2}} if axis == "y" else {"y": {"value": 2}})},
                    "data": {"values": [{}]}, "transform": [{"calculate": json.dumps(f"{name}: {_fmt(v)}"), "as": "t"}]})
        out[-1]["encoding"]["text"] = {"field": "t"}
    return out


def build(meta, data, t, w, h):
    """Return a Vega-Lite spec dict for chart_data type t."""
    unit = meta.get("unit", "")
    base = {"$schema": "https://vega.github.io/schema/vega-lite/v5.json", "width": w, "height": h,
            "autosize": {"type": "fit", "contains": "padding"}, "padding": {"left": 4, "right": 28, "top": 10, "bottom": 4},
            "config": THEME}
    hl = _hl(meta)

    if t in ("scatter", "bubble"):
        axes = [a.strip() for a in meta.get("axes", "x,y,size").split(",")]
        rows = []
        for k, vs in _series(data):
            if len(vs) < 2:
                raise SpecError(f"{t}: '{k}' needs x,y values")
            r = {"name": k, "x": num(vs[0]), "y": num(vs[1]), "hl": k in hl}
            if t == "bubble":
                if len(vs) < 3:
                    raise SpecError(f"bubble: '{k}' needs x,y,size")
                r["s"] = num(vs[2])
            rows.append(r)
        pad = 1.25 if t == "bubble" else 1.12  # headroom so edge points and their labels are not clipped
        if meta.get("region"):
            pad += 0.2  # and room above the top points for a region's name
        def _nice(v):  # round an axis end up to a 1/2/2.5/5 step, as vega's nice would, so our pixel maths matches
            if v <= 0:
                return v
            e = 10 ** math.floor(math.log10(v / 5))
            step = next(m * e for m in (1, 2, 2.5, 5, 10) if v / (m * e) <= 7)
            return math.ceil(v / step) * step
        zb = {"x": [], "y": []}  # zones widen the axes so the whole tinted area shows
        for zv in meta.get("zone", []) or []:
            mz = re.match(r"^[^:]*:\s*([-\d.]+)\s*>\s*([-\d.]+)\s*,\s*([-\d.]+)\s*>\s*([-\d.]+)\s*$", zv)
            if mz:
                zb["x"] += [float(mz.group(1)), float(mz.group(2))]
                zb["y"] += [float(mz.group(3)), float(mz.group(4))]

        def dom(k):
            vals = [r[k] for r in rows] + zb[k]
            lo_, hi_ = min(vals), max(vals)
            span_ = (hi_ - lo_) or 1
            lo_ = 0 if lo_ >= 0 else -_nice(-(lo_ - span_ * (pad - 1)))  # negatives get the same headroom, rounded out
            return [lo_, _nice(max(hi_, max(r[k] for r in rows) * pad))]
        enc = {"x": {"field": "x", "type": "quantitative", "title": axes[0], "scale": {"domain": dom("x"), "nice": False}},
               "y": {"field": "y", "type": "quantitative", "title": axes[1] if len(axes) > 1 else "y",
                     "scale": {"domain": dom("y"), "nice": False}}}
        col = {"condition": {"test": "datum.hl", "value": ACCENT}, "value": "#9CA3AF"}
        # set=Group:A,B,C (repeatable): points coloured by their group (shades of the accent) with a legend, as kept
        # scatters colour segments; points in no set stay grey
        sets = []
        for sv in meta.get("set", []) or []:
            gname, _, members = sv.partition(":")
            sets.append((gname.strip(), [m.strip() for m in members.split(",") if m.strip()]))
        if sets:
            names_ = [g for g, _ in sets]
            for r in rows:
                r["g"] = next((g for g, ms in sets if r["name"] in ms), "Other")
            dom_ = names_ + (["Other"] if any(r["g"] == "Other" for r in rows) else [])
            col = {"field": "g", "type": "nominal", "sort": dom_, "scale": {"domain": dom_, "range": _ramp(len(names_) + 1)[:len(names_)] + ["#9CA3AF"]},
                   "legend": {"orient": "bottom", "title": None, "direction": "horizontal"}}
        pt = {"mark": {"type": "circle", "opacity": 0.85 if t == "bubble" else 1}, "encoding": {**enc, "color": col}}
        if t == "bubble":
            pt["encoding"]["size"] = {"field": "s", "type": "quantitative", "legend": None, "scale": {"range": [60, 2400]}}
        else:
            pt["encoding"]["size"] = {"value": 90}
        _place_labels(rows, dom("x"), dom("y"), w - 70, h - 60, t == "bubble",
                      [b for _, b in _region_names(meta, rows, dom("x"), dom("y"), w - 70, h - 60, t == "bubble")])
        regions = _regions(meta, rows, dom("x"), dom("y"), w - 70, h - 60, t == "bubble")
        offs = {"right": ("left", 9, 0), "left": ("right", -9, 0), "above": ("center", 0, -13), "below": ("center", 0, 14)}
        if t == "bubble":  # labels clear each bubble's own radius: placed at a data-space anchor beside it
            dxs, dys = dom("x"), dom("y")
            for r in rows:
                rad = r["rad"] + 6
                ox, oy = {"right": (rad, 0), "left": (-rad, 0), "above": (0, -rad - 4), "below": (0, rad + 4)}[r["pos"]]
                r["lx"] = r["x"] + ox / (w - 70) * (dxs[1] - dxs[0])
                r["ly"] = r["y"] - oy / (h - 60) * (dys[1] - dys[0])
            lenc = {"x": {**enc["x"], "field": "lx"}, "y": {**enc["y"], "field": "ly"}}
            offs = {k: (al, 0, 0) for k, (al, _, _) in offs.items()}
        else:
            lenc = enc
        labs = [{"transform": [{"filter": f"datum.pos == '{k}'"}],
                 "mark": {"type": "text", "align": al, "dx": dx, "dy": dy, "baseline": "middle", "fontSize": 16},
                 "encoding": {**lenc, "text": {"field": "name"},
                              "fontWeight": {"condition": {"test": "datum.hl", "value": "bold"}, "value": "normal"},
                              "color": {"condition": {"test": "datum.hl", "value": ACCENT_TEXT}, "value": INK}}}
                for k, (al, dx, dy) in offs.items()]
        extra_under, extra_over = [], []
        dx_, dy_ = dom("x"), dom("y")
        for zv in meta.get("zone", []) or []:  # zone=Label:x0>x1,y0>y1 : a tinted area (e.g. 'Leaders') behind the points
            m = re.match(r"^([^:]*):\s*([-\d.]+)\s*>\s*([-\d.]+)\s*,\s*([-\d.]+)\s*>\s*([-\d.]+)\s*$", zv)
            if not m:
                print(f"  DROPPED: zone '{zv}' should be Label:x0>x1,y0>y1", file=sys.stderr)
                continue
            lab, x0, x1, y0, y1 = m.group(1).strip(), *[float(m.group(i)) for i in range(2, 6)]
            zd = {"x0": x0, "x1": x1, "y0": y0, "y1": y1, "t": lab}
            extra_under.append({"data": {"values": [zd]}, "mark": {"type": "rect", "color": "#EEF2F7"},
                                "encoding": {"x": {**enc["x"], "field": "x0"}, "x2": {"field": "x1"},
                                             "y": {**enc["y"], "field": "y0"}, "y2": {"field": "y1"}}})
            if lab:
                extra_under.append({"data": {"values": [zd]}, "mark": {"type": "text", "align": "left", "baseline": "top", "dx": 6,
                                                                        "dy": 6, "fontSize": 14, "fontWeight": "bold", "color": MUTED},
                                    "encoding": {"x": {**enc["x"], "field": "x0"}, "y": {**enc["y"], "field": "y1"}, "text": {"field": "t"}}})
        if str(meta.get("trend", "")).lower() in ("on", "yes", "true", "linear"):  # least-squares line, computed from the points
            n_ = len(rows)
            mx, my = sum(r["x"] for r in rows) / n_, sum(r["y"] for r in rows) / n_
            sxx = sum((r["x"] - mx) ** 2 for r in rows)
            if n_ >= 3 and sxx > 0:
                b_ = sum((r["x"] - mx) * (r["y"] - my) for r in rows) / sxx
                a_ = my - b_ * mx
                xa, xb = min(r["x"] for r in rows), max(r["x"] for r in rows)
                ss = sum((r["y"] - my) ** 2 for r in rows)
                r2 = 1 - sum((r["y"] - (a_ + b_ * r["x"])) ** 2 for r in rows) / ss if ss else 0
                td = [{"x": xa, "y": a_ + b_ * xa}, {"x": xb, "y": a_ + b_ * xb, "t": f"Trend (R² {r2:.2f})"}]
                extra_under.append({"data": {"values": td}, "mark": {"type": "line", "color": MUTED, "strokeWidth": 1.5,
                                                                      "strokeDash": [6, 4]}, "encoding": {"x": enc["x"], "y": enc["y"]}})
                extra_over.append({"data": {"values": td[1:]}, "mark": {"type": "text", "align": "right", "dy": -10, "fontSize": 13,
                                                                          "color": MUTED},
                                   "encoding": {"x": enc["x"], "y": enc["y"], "text": {"field": "t"}}})
        return {**base, "data": {"values": rows}, "layer": regions + extra_under + [pt] + labs + extra_over + _ref_layers(meta, "y")}

    if t in ("stacked", "stacked100", "area", "heatmap"):
        xs = [x.strip() for x in re.split(r",(?![^()]*\))", meta.get("x", "")) if x.strip()]
        ser = _series(data)
        if not xs and all(len(vs) == 1 for _, vs in ser):  # 'Firewood=70; Clean=30': one stacked bar
            xs = [meta.get("unit", "") or "Share"]
        if not xs:
            raise SpecError(f"{t} needs x=<categories>")
        rows = []
        for k, vs in ser:
            if len(vs) != len(xs):
                raise SpecError(f"{t}: '{k}' has {len(vs)} values for {len(xs)} x labels")
            rows += [{"s": k, "x": x, "v": num(v)} for x, v in zip(xs, vs)]
        names = [k for k, _ in ser]
        ax = {"labelAngle": 0}
        horiz = False
        # direct series labels (stacked, <=6 series) need room right of the last column; the plot gives it up
        pills = {k: v for k, v in (meta.get("pill") or {}).items() if k in names}  # pill.<Series>=+25%: a chip beside the series name
        for k in (meta.get("pill") or {}):
            if k not in names:
                print(f"  DROPPED: pill.{k} names no series", file=sys.stderr)
        pill_w = max([len(v) * 9.5 + 22 for v in pills.values()] + [0])
        name_w = max(len(n) for n in names) * (9.2 if pills else 8.6) + 12 + (pill_w + 24 if pills else 0)
        direct = t in ("stacked", "stacked100") and len(names) <= 6 and (w - name_w - 50) / len(xs) >= 40
        w_eff = w - ((name_w + 8 if pills else name_w - 28) if direct else 0)
        col_chars = max(1, int((w_eff / len(xs) - 10) / 9.5))  # 16px labels, ~9.5px a character on the safe side
        if xs and max(len(x) for x in xs) > col_chars:  # names wider than their column: wrap whole words, up to 3 lines
            wrapped = [_wrap_words(x, col_chars) for x in xs]
            if (max(len(wd) for x in xs for wd in x.split()) > col_chars or max(len(l) for l in wrapped) > 3) \
                    and t in ("stacked", "stacked100") and not (meta.get("diff") or meta.get("cagr")):
                horiz = True  # too crowded to label under columns: lay the bars on their side, names at the left
            else:
                ax.update({"labelExpr": _label_map(xs, col_chars), "labelLineHeight": 18, "labelLimit": 0})
        xenc = {"field": "x", "type": "ordinal", "sort": xs, "title": None, "axis": ax}
        if horiz:
            row_px = (h - 40) / len(xs)  # one line per name, sized to the row so neighbours never touch
            xenc = {"field": "x", "type": "ordinal", "sort": xs, "title": None,
                    "axis": {"labelLimit": 0, "labelFontSize": int(max(12, min(16, row_px - 3))),
                             "labelColor": INK, "domain": False, "ticks": False}}
        if t == "heatmap":
            vals = [r["v"] for r in rows]
            lo_, hi_ = min(vals), max(vals)
            for r in rows:  # each cell's fill computed here (linear RGB, as the scale draws it), so its text can be
                f = (r["v"] - lo_) / ((hi_ - lo_) or 1)  # ink or white by real contrast, whichever passes 4.5:1
                while _ratio(_best_text(_mix("#F3F4F6", ACCENT, f)), _mix("#F3F4F6", ACCENT, f)) < 4.5 and f < 1:
                    f = min(1, f + 0.02)  # a mid-tone where neither passes: step darker (the order is kept)
                r["fill"] = _mix("#F3F4F6", ACCENT, f)
                r["fg"] = _best_text(r["fill"])
            return {**base, "data": {"values": rows}, "layer": [
                {"mark": "rect", "encoding": {"x": xenc, "y": {"field": "s", "type": "nominal", "sort": names, "title": None},
                                              "color": {"field": "fill", "type": "nominal", "legend": None, "scale": None}}},
                {"mark": {"type": "text", "fontSize": 16},
                 "encoding": {"x": xenc, "y": {"field": "s", "type": "nominal", "sort": names},
                              "text": {"field": "v", "type": "quantitative"},
                              "color": {"field": "fg", "type": "nominal", "scale": None}}}]}
        totals = {x: sum(r["v"] for r in rows if r["x"] == x) for x in xs}
        cols = _colors(names, meta)
        color = {"field": "s", "type": "nominal", "sort": names, "scale": {"domain": names, "range": cols}, **_legend(names, w)}
        order = {"field": "o", "type": "quantitative"}
        for r in rows:
            r["o"] = names.index(r["s"])
        if t == "area":
            layer = [{"mark": {"type": "area", "opacity": 1, "line": {"color": "white", "strokeWidth": 1}},
                      "encoding": {"x": {**xenc, "type": "ordinal"}, "y": {"field": "v", "type": "quantitative", "stack": "zero",
                                   "title": unit or None}, "color": color, "order": order}}]
        else:
            norm = t == "stacked100"
            rows = [r for r in rows if r["v"] != 0]  # a 0 is no slice: drawing it leaves a sliver and a stray '0%'
            for x in xs:  # stack positions computed here, so labels sit mid-segment
                run = 0.0
                for r in [r for r in rows if r["x"] == x]:
                    v = r["v"] / totals[x] if norm else r["v"]
                    r["y0"], r["y1"] = run, run + v
                    r["mid"], r["share"] = run + v / 2, r["v"] / totals[x]
                    run += v
            top = 1.0 if norm else max(totals.values())
            bar_w = (0.5 if meta.get("group") else 0.62) * 0.9 * (w_eff - 50) / len(xs)  # the bar's band of a step (10% padding), after the y-axis
            for r in rows:  # a label only where the slice is tall and wide enough to hold it; small slices stay unlabelled
                txt = f"{r['share']:.0%}" if norm else f"{r['v']:,.10g}"
                if horiz:  # bars on their side: the slice's length must hold the label, the bar's thickness its height
                    r["fits"] = ((r["y1"] - r["y0"]) / top * (0.62 * w) >= len(txt) * 9.5 + 8
                                 and 0.62 * (h - 50) / len(xs) >= 20)
                else:
                    r["fits"] = ((r["y1"] - r["y0"]) / top * (h - 60) >= 22  # (the legend names them; never merged into a made-up 'other')
                                 and len(txt) * 9.5 + 6 <= bar_w)
                r["fg"] = _on(cols[names.index(r["s"])])
            # one precision per chart: '1.0' beside '3.5', never '1'
            dp = max([len(v.strip().split(".")[1].rstrip("%")) if "." in v else 0 for _, vs in ser for v in vs] + [0])
            vfmt = f",.{dp}f"
            direct = direct and not horiz  # label each series beside its segment; no legend to decode
            yenc = {"field": "y1", "type": "quantitative", "title": None,
                    "axis": {"format": "%"} if norm else {"title": unit or None}}
            groups = [] if horiz else _series_groups(meta, names)
            if direct and not groups and all(r["fits"] for r in rows):
                yenc["axis"] = None  # every segment carries its value: the axis would only repeat them
            if groups:
                direct = False  # the right side holds the brackets: the series keep their legend
            if direct:
                color = {**color, "legend": None}
            band = 0.5 if groups else 0.62  # brackets need the gap beside each stack
            layer = [{"mark": {"type": "bar", "width": {"band": band}, "stroke": "white", "strokeWidth": 1},
                      "encoding": {"x": xenc, "y": yenc, "y2": {"field": "y0"}, "color": color}},
                     {"transform": [{"filter": "datum.fits"}], "mark": {"type": "text", "fontSize": 16},
                      "encoding": {"x": xenc, "y": {"field": "mid", "type": "quantitative"},
                                   "text": {"field": "share" if norm else "v", "type": "quantitative",
                                            "format": ".0%" if norm else vfmt},
                                   "color": {"field": "fg", "type": "nominal", "scale": None}}}]
            if meta.get("bridges") and not horiz:  # connector lines from each segment edge to the same edge of the next stack
                br = []
                for i in range(len(xs) - 1):
                    for nm in names[:-1] + ([names[-1]] if not norm else []):
                        ra = next((r for r in rows if r["x"] == xs[i] and r["s"] == nm), None)
                        rb = next((r for r in rows if r["x"] == xs[i + 1] and r["s"] == nm), None)
                        if ra and rb:
                            br.append({"x": xs[i], "xb": xs[i + 1], "ya": ra["y1"], "yb": rb["y1"]})
                half = bar_w / 2 / 0.9 * 0.9  # half the drawn bar width in px
                layer.append({"data": {"values": br}, "mark": {"type": "rule", "color": MUTED, "strokeWidth": 1,
                                                                "xOffset": half, "x2Offset": -half},
                              "encoding": {"x": {**xenc},
                                           "x2": {"field": "xb"},
                                           "y": {"field": "ya", "type": "quantitative"}, "y2": {"field": "yb"}}})
            if not norm:  # totals on top, think-cell style
                layer.append({"data": {"values": [{"x": x, "tot": v} for x, v in totals.items()]},
                              "mark": {"type": "text", "dy": -9, "fontWeight": "bold", "fontSize": 16},
                              "encoding": {"x": xenc, "y": {"field": "tot", "type": "quantitative"},
                                           "text": {"field": "tot", "type": "quantitative", "format": vfmt}}})
            for gname, gser in groups:  # group=Name:Series A>Series B: a bracket beside each stack with its subtotal
                gd = []
                for x in xs:
                    seg = [r for r in rows if r["x"] == x and r["s"] in gser]
                    if seg:
                        sub = sum(r["share"] if norm else r["v"] for r in seg)
                        gd.append({"x": x, "g0": min(r["y0"] for r in seg), "g1": max(r["y1"] for r in seg),
                                   "gm": (min(r["y0"] for r in seg) + max(r["y1"] for r in seg)) / 2,
                                   "t": (f"{sub:.0%}" if norm else f"{sub:,.{dp}f}") + (f" {gname}" if x == xs[-1] and gname else "")})
                bx = 0.5 + band / 2 + 0.04
                layer += [{"data": {"values": gd}, "mark": {"type": "rule", "color": MUTED, "strokeWidth": 1.2},
                           "encoding": {"x": {**xenc, "bandPosition": bx}, "y": {"field": "g0", "type": "quantitative"},
                                        "y2": {"field": "g1"}}},
                          {"data": {"values": gd}, "mark": {"type": "text", "align": "left", "dx": 4, "baseline": "middle",
                                                            "fontSize": 14, "fontWeight": "bold", "color": INK},
                           "encoding": {"x": {**xenc, "bandPosition": bx}, "y": {"field": "gm", "type": "quantitative"},
                                        "text": {"field": "t"}}}]
            if direct:  # series names beside the last column's segments, nudged apart so none touch
                from slidekit import spread
                last = xs[-1]
                segs = [r for r in rows if r["x"] == last]
                ph = h - 50
                ypx = [ph * (1 - r["mid"] / top) for r in segs]
                floor_ = 0 if norm else ph * (1 - totals[last] / top) + 16  # never up into the column's total
                ypx = spread([max(y, floor_) for y in ypx], 19, floor_, ph)
                labs = [{"x": last, "name": r["s"], "ly": top * (1 - y / ph)} for r, y in zip(segs, ypx)]
                layer.append({"data": {"values": labs}, "mark": {"type": "text", "align": "left", "dx": 6, "fontSize": 16,
                                                                  "baseline": "middle", "color": INK},
                              "encoding": {"x": {**xenc, "bandPosition": 0.81}, "y": {"field": "ly", "type": "quantitative"},
                                           "text": {"field": "name"}}})
                if pills:  # a coloured pill after each name, in its series' colour, holding the printed value (e.g. a CAGR)
                    off = 6 + max(len(n) for n in names) * 9.2 + 10 + pill_w / 2
                    pl = [{**l, "p": pills[l["name"]], "fill": cols[names.index(l["name"])],
                           "fg": _on(cols[names.index(l["name"])])} for l in labs if l["name"] in pills]
                    layer.append({"data": {"values": pl}, "mark": {"type": "rect", "width": pill_w, "height": 24,
                                                                    "cornerRadius": 12, "xOffset": off + pill_w / 2},  # a rect with a width is drawn ending at its x: shift it to centre on the text
                                  "encoding": {"x": {**xenc, "bandPosition": 0.81}, "y": {"field": "ly", "type": "quantitative"},
                                               "color": {"field": "fill", "type": "nominal", "scale": None}}})
                    layer.append({"data": {"values": pl}, "mark": {"type": "text", "align": "center", "xOffset": off, "fontSize": 15,
                                                                    "fontWeight": "bold", "baseline": "middle"},
                                  "encoding": {"x": {**xenc, "bandPosition": 0.81}, "y": {"field": "ly", "type": "quantitative"},
                                               "text": {"field": "p"},
                                               "color": {"field": "fg", "type": "nominal", "scale": None}}})
                    if meta.get("pills"):  # a header over the pills ('2008-2021 CAGR')
                        layer.append({"data": {"values": [{"x": last, "t": meta["pills"]}]},
                                      "mark": {"type": "text", "align": "center", "xOffset": off, "dy": -4, "fontSize": 14,
                                               "fontWeight": "bold", "color": INK, "baseline": "bottom"},
                                      "encoding": {"x": {**xenc, "bandPosition": 0.81}, "y": {"datum": top},
                                                   "text": {"field": "t"}}})
            if horiz:  # swap the axes: categories down the side, values along; totals sit right of each bar
                def flip(l):
                    e = l["encoding"]
                    ne = {k: v for k, v in e.items() if k not in ("x", "y", "y2")}
                    ne["y"] = e["x"]
                    yv = dict(e["y"]); yv.pop("axis", None)
                    if "y2" in e:
                        ne["x"], ne["x2"] = {**yv, "axis": None if not norm else {"format": "%"}}, e["y2"]
                    else:
                        ne["x"] = {**yv, "axis": None}
                    m = dict(l["mark"]) if isinstance(l["mark"], dict) else {"type": l["mark"]}
                    if "width" in m:
                        m["height"] = m.pop("width")
                    if m.get("dy") == -9:  # totals: same size as the names, so one row's total never meets the next
                        m.pop("dy"); m.update({"align": "left", "dx": 6, "fontSize": xenc["axis"]["labelFontSize"]})
                    return {**l, "mark": m, "encoding": ne}
                layer = [flip(l) for l in layer]
        layer += _total_annotations(meta, xs, totals, t)
        layer += _ref_layers(meta, "x" if horiz else "y")
        return {**base, "data": {"values": rows}, "layer": layer}

    if t == "gantt":
        rows = []
        for k, v in data:
            if ">" not in v:
                raise SpecError(f"gantt: '{k}' needs start>end")
            a, b = [x.strip() for x in v.split(">")]
            rows.append({"task": k, "a": a, "b": b, "hl": k in hl})
        is_date = all(re.match(r"^\d{4}-\d{2}(-\d{2})?$", r["a"]) for r in rows)
        typ = "temporal" if is_date else "quantitative"
        if not is_date:
            for r in rows:
                r["a"], r["b"] = num(r["a"]), num(r["b"])
        for r in rows:
            if r["b"] < r["a"]:
                raise SpecError(f"gantt: '{r['task']}' ends before it starts")
        y = {"field": "task", "type": "nominal", "sort": [r["task"] for r in rows], "title": None,
             "axis": {"labelFontSize": 16, "labelColor": INK, "domain": False, "ticks": False}}
        if is_date:
            yrs = {int(str(r[k])[:4]) for r in rows for k in ("a", "b")}
            fmt = "%Y" if max(yrs) - min(yrs) >= 3 else "%b %Y"
            span = max(yrs) - min(yrs)  # a long span ticks every 2 or 5 years, so year labels never touch
            tick = {"tickCount": {"interval": "year", "step": 5 if span > 12 else 2}} if span > 6 else {}
            x = {"field": "a", "type": typ, "title": None, "axis": {"orient": "top", "format": fmt, "labelOverlap": "greedy", **tick}}
        else:
            x = {"field": "a", "type": typ, "title": None, "axis": {"orient": "top", "format": "d"}}
        return {**base, "data": {"values": rows}, "layer": [
            {"mark": {"type": "bar", "cornerRadius": 2, "height": {"band": 0.55}},
             "encoding": {"y": y, "x": x, "x2": {"field": "b"},
                          "color": {"condition": {"test": "datum.hl", "value": ACCENT}, "value": "#9CA3AF"}}}]
            + _ref_layers(meta, "x")}

    if t in ("histogram", "boxplot"):
        ser = _series(data)
        rows = [{"s": k, "v": num(x)} for k, vs in ser for x in vs]
        if t == "histogram":
            bins = int(num(meta.get("bins", "10")))
            return {**base, "data": {"values": rows}, "layer": [
                {"mark": {"type": "bar", "binSpacing": 2},
                 "encoding": {"x": {"field": "v", "bin": {"maxbins": bins}, "title": unit or None},
                              "y": {"aggregate": "count", "title": "Count"}}}] + _ref_layers(meta, "x")}
        names = [k for k, _ in ser]
        return {**base, "data": {"values": rows}, "layer": [
            {"mark": {"type": "boxplot", "extent": 1.5, "size": 40, "median": {"color": "white"}},
             "encoding": {"x": {"field": "s", "type": "nominal", "sort": names, "title": None, "axis": {"labelAngle": 0}},
                          "y": {"field": "v", "type": "quantitative", "title": unit or None},
                          "color": {"field": "s", "legend": None, "scale": {"domain": names, "range": _colors(names, meta)}}}}]
            + _ref_layers(meta, "y")}

    if t in ("pie", "donut"):
        rows = [{"k": k, "v": num(v)} for k, v in data]
        if unit == "%":
            _check_sum(rows)
        names = [r["k"] for r in rows]
        tot = sum(r["v"] for r in rows)
        for r in rows:
            r["lab"] = f"{r['k']} {r['v'] / tot:.0%}"
        r_out = min(w, h) / 2 - 30
        arc = {"theta": {"field": "v", "type": "quantitative", "stack": True},
               "order": {"field": "o"},
               "color": {"field": "k", "legend": None, "scale": {"domain": names, "range": _colors(names, meta)}}}
        for i, r in enumerate(rows):
            r["o"] = i
        return {**base, "data": {"values": rows}, "layer": [
            {"mark": {"type": "arc", "outerRadius": r_out, "innerRadius": r_out * 0.55 if t == "donut" else 0,
                      "stroke": "white", "strokeWidth": 2}, "encoding": arc},
            {"mark": {"type": "text", "radius": r_out + 18, "fontSize": 16},
             "encoding": {**arc, "text": {"field": "lab"}, "color": {"value": INK}}}]}

    raise SpecError(f"chart type '{t}' not supported")


def _place_labels(rows, dx, dy, pw, ph, bubble=False, obstacles=()):
    """Greedy label placement: try right, left, above, below; keep the first spot that clears the boxes
    already placed and the other points. Approximate pixel geometry; good enough to stop overlaps."""
    X = lambda v: (v - dx[0]) / ((dx[1] - dx[0]) or 1) * pw
    Y = lambda v: ph - (v - dy[0]) / ((dy[1] - dy[0]) or 1) * ph
    pts = [(X(r["x"]), Y(r["y"])) for r in rows]
    boxes = list(obstacles)  # e.g. region names, placed first
    smax = max([r.get("s", 0) for r in rows] + [1e-9])
    for r in rows:  # a bubble's pixel radius under the size scale (range 60-2400 px², zero-based domain)
        r["rad"] = ((60 + 2340 * r.get("s", 0) / smax) / math.pi) ** 0.5 if bubble else 5

    def box(r, px, py, pos):
        if bubble:  # measured from the bubble's edge, at the 16px label size
            lw, lh, g = 8.6 * len(r["name"]) + 4, 18, r["rad"] + 6
            return {"right": (px + g, py - lh / 2, px + g + lw, py + lh / 2),
                    "left": (px - g - lw, py - lh / 2, px - g, py + lh / 2),
                    "above": (px - lw / 2, py - g - 4 - lh, px + lw / 2, py - g - 4),
                    "below": (px - lw / 2, py + g + 4, px + lw / 2, py + g + 4 + lh)}[pos]
        lw, lh = 7 * len(r["name"]) + 4, 14
        return {"right": (px + 9, py - lh / 2, px + 9 + lw, py + lh / 2),
                "left": (px - 9 - lw, py - lh / 2, px - 9, py + lh / 2),
                "above": (px - lw / 2, py - 20, px + lw / 2, py - 6),
                "below": (px - lw / 2, py + 7, px + lw / 2, py + 21)}[pos]

    hit = lambda a, b: not (a[2] < b[0] or b[2] < a[0] or a[3] < b[1] or b[3] < a[1])
    order = sorted(range(len(rows)), key=lambda i: not rows[i]["hl"])  # highlight gets first pick
    for i in order:
        r, (px, py) = rows[i], pts[i]
        for pos in ("right", "left", "above", "below"):
            b = box(r, px, py, pos)
            dots = [(qx - rows[j]["rad"], qy - rows[j]["rad"], qx + rows[j]["rad"], qy + rows[j]["rad"])
                    for j, (qx, qy) in enumerate(pts) if j != i]
            inside = b[0] >= 0 and b[2] <= pw + 20 and (not bubble or (b[1] >= 0 and b[3] <= ph - 30))
            if inside and not any(hit(b, o) for o in boxes + dots):
                break
        else:
            pos, b = "right", box(r, px, py, "right")
        r["pos"] = pos
        boxes.append(b)


def _series_groups(meta, names):
    """group=Name:Series A>Series C (or A,B) on stacked charts -> [(name, [series])]; the series must be
    neighbours in the stack, or the bracket would span a segment it doesn't count (dropped with a note)."""
    out = []
    find = lambda x: next((n for n in names if n.casefold() == x.strip().casefold()), None)
    for g in meta.get("group", []):
        lab, _, rng = g.rpartition(":")
        if ">" in rng:
            a, b = [find(x) for x in rng.split(">", 1)]
            idx = sorted([names.index(a), names.index(b)]) if a and b else None
            idx = list(range(idx[0], idx[1] + 1)) if idx else None
        else:
            got = [find(x) for x in re.split(r",(?![^()]*\))", rng) if x.strip()]
            idx = sorted(names.index(x) for x in got) if got and all(got) else None
        if not lab.strip() or not idx or idx != list(range(idx[0], idx[-1] + 1)):
            print(f"  ANNOTATION DROPPED: group '{g[:40]}' must name neighbouring series (Name:First>Last)", file=sys.stderr)
            continue
        out.append((lab.strip(), [names[i] for i in idx]))
    return out


def _region_names(meta, rows, dx, dy, pw, ph, bubble):
    """[(region, name box px)]: each region's name sits at the top-left of its points, decided before the point
    labels are placed, so the labels steer around it."""
    X = lambda v: (v - dx[0]) / ((dx[1] - dx[0]) or 1) * pw
    Y = lambda v: ph - (v - dy[0]) / ((dy[1] - dy[0]) or 1) * ph
    smax = max([r.get("s", 0) for r in rows] + [1e-9])
    rad = lambda r: ((60 + 2340 * r.get("s", 0) / smax) / math.pi) ** 0.5 if bubble else 5
    out = []
    for g in meta.get("region", []):
        lab, _, lst = g.partition(":")
        want = {x.strip() for x in re.split(r",(?![^()]*\))", lst) if x.strip()}
        pts = [r for r in rows if r["name"] in want]
        if not pts:
            continue
        x = max(0, min(X(r["x"]) - rad(r) for r in pts) - 10) + 10
        y = max(0, min(Y(r["y"]) - rad(r) for r in pts) - 32) + 8
        out.append((lab.strip(), (x, y, x + 8.8 * len(lab.strip()) + 6, y + 18)))
    return out


def _regions(meta, rows, dx, dy, pw, ph, bubble):
    """region=Name:A,B,C (repeatable): a soft ellipse around the named points with the region's name at its top.
    Drawn as a custom-path point at the points' centre (so it sits in data space); its radii come from the
    points' pixel spread. A region naming a point that isn't there is dropped with a note."""
    import slidekit
    out = []
    X = lambda v: (v - dx[0]) / ((dx[1] - dx[0]) or 1) * pw
    Y = lambda v: ph - (v - dy[0]) / ((dy[1] - dy[0]) or 1) * ph
    names = [r["name"] for r in rows]
    smax = max([r.get("s", 0) for r in rows] + [0])
    for g in meta.get("region", []):
        lab, _, lst = g.partition(":")
        want = [x.strip() for x in re.split(r",(?![^()]*\))", lst) if x.strip()]
        pts = [r for r in rows if r["name"] in want]
        if not lab.strip() or not want or len(pts) != len(want):
            print(f"  ANNOTATION DROPPED: region '{g[:40]}' names a point that isn't on the chart", file=sys.stderr)
            continue
        # a tight rounded box around the points and their labels (labels sit to the right of each point), with the
        # region's name in its top-left corner: tight enough that two regions don't swallow each other
        rr = lambda r: r.get("rad") or (((60 + 2340 * r.get("s", 0) / smax) / math.pi) ** 0.5 if bubble and smax else 6)
        lw = lambda r: 8.6 * len(r["name"]) + 10
        ext = lambda r, side: rr(r) + (lw(r) if r.get("pos", "right") == side else 0)
        x0 = max(0, min(X(r["x"]) - ext(r, "left") for r in pts) - 10)
        x1 = min(pw, max(X(r["x"]) + ext(r, "right") for r in pts) + 10)
        nb = dict(_region_names(meta, rows, dx, dy, pw, ph, bubble)).get(lab.strip())
        y0 = max(0, min([Y(r["y"]) - rr(r) - (24 if r.get("pos") == "above" else 0) for r in pts] + [nb[1] + 22 if nb else 1e9]) - 32)
        x0 = min(x0, nb[0] - 10) if nb else x0
        y1 = min(ph, max(Y(r["y"]) + rr(r) + (20 if r.get("pos") == "below" else 0) for r in pts) + 10)
        dv = lambda px, py: (dx[0] + px / pw * (dx[1] - dx[0]), dy[0] + (ph - py) / ph * (dy[1] - dy[0]))
        (ax, ay), (bx, by) = dv(x0, y0), dv(x1, y1)
        out.append({"data": {"values": [{"x": ax, "x2": bx, "y": ay, "y2": by}]},
                    "mark": {"type": "rect", "clip": True, "cornerRadius": 10, "color": slidekit.LIGHT, "opacity": 0.6},
                    "encoding": {"x": {"field": "x", "type": "quantitative"}, "x2": {"field": "x2"},
                                 "y": {"field": "y", "type": "quantitative"}, "y2": {"field": "y2"}}})
        nx, ny = dv(*nb[:2]) if nb else (ax, ay)
        out.append({"data": {"values": [{"x": nx, "y": ny, "t": lab.strip()}]},
                    "mark": {"type": "text", "align": "left", "baseline": "top", "fontSize": 15,
                             "fontWeight": "bold", "color": INK},
                    "encoding": {"x": {"field": "x", "type": "quantitative"}, "y": {"field": "y", "type": "quantitative"},
                                 "text": {"field": "t"}}})
    return out


def _check_sum(rows):
    s = sum(r["v"] for r in rows)
    if abs(s - 100) > 0.6:
        raise SpecError(f"shares sum to {s:g}, not 100")


def _total_annotations(meta, xs, totals, t):
    """diff=A>B:+n% / cagr=A>B:+n% on column totals; checked, then drawn as a label over B."""
    out = []
    if t == "stacked100" and (meta.get("diff") or meta.get("cagr")):  # same rule as every chart: drop the mark, keep the chart
        print("  ANNOTATION DROPPED: diff/cagr on a 100% chart compare totals that are hidden; use stacked", file=sys.stderr)
        return out
    for kind in ("diff", "cagr"):
        for d in meta.get(kind, []):
            pair, _, stated = d.rpartition(":")
            a, b = [x.strip() for x in pair.split(">")]
            try:
                if a not in totals or b not in totals:
                    raise SpecError(f"{kind} refers to a missing x label: {pair}")
                if kind == "diff":
                    calc = (totals[b] / totals[a] - 1) * 100 if stated.strip().endswith("%") else totals[b] - totals[a]
                else:
                    yrs = num(b) - num(a)
                    calc = ((totals[b] / totals[a]) ** (1 / yrs) - 1) * 100
                _check(stated, calc, f"{kind} {pair}")
            except (SpecError, ValueError, ZeroDivisionError) as e:
                print(f"  ANNOTATION DROPPED: {e}", file=sys.stderr)
                continue
            label = f"{'CAGR ' if kind == 'cagr' else ''}{a}–{b}: {stated.strip()}"
            # placed over the earlier column at the height of the tallest one: on a rising chart that corner is empty,
            # and a label centred over B ran into its neighbours' totals
            out.append({"data": {"values": [{"x": a, "tot": max(totals.values()), "t": label}]},
                        "mark": {"type": "text", "align": "left", "dx": -20, "dy": -9 - 22 * len(out), "fontWeight": "bold",
                                 "fontSize": 16, "color": ACCENT_TEXT},
                        "encoding": {"x": {"field": "x", "type": "ordinal", "sort": xs}, "y": {"field": "tot", "type": "quantitative"},
                                     "text": {"field": "t"}}})
    return out


def from_json(text, w, h):
    """The `vega:` escape hatch: a full Vega-Lite spec with inline data only; house theme merged under it."""
    try:
        spec = json.loads(text)
    except json.JSONDecodeError as e:
        if not text.lstrip().startswith("{"):
            raise SpecError("vega: write the spec as JSON (YAML is not read); a before/after per row is type=dumbbell")
        raise SpecError(f"vega: not valid JSON ({e.msg}, line {e.lineno})")
    if re.search(r'"url"\s*:', text):
        raise SpecError("vega: external data (url) is not allowed; put the printed values inline")
    if "values" not in text:
        raise SpecError("vega: needs inline data values")
    cfg = {**THEME, **spec.get("config", {})}
    spec.update({"config": cfg, "width": spec.get("width", w), "height": spec.get("height", h),
                 "autosize": spec.get("autosize", {"type": "fit", "contains": "padding"})})
    return spec


_CACHE = {}


def to_svg(spec):
    """Compile Vega-Lite and render it to SVG in headless Chrome; returns the SVG string."""
    key = hashlib.sha1(json.dumps(spec, sort_keys=True).encode()).hexdigest()
    if key in _CACHE:
        return _CACHE[key]
    page = f"""<!doctype html><html><head><meta charset='utf-8'>
<script src='{(VENDOR / "vega.min.js").as_uri()}'></script>
<script src='{(VENDOR / "vega-lite.min.js").as_uri()}'></script></head><body>
<pre id='out'></pre><pre id='err'></pre><script>
try {{
  const vg = vegaLite.compile({json.dumps(spec)}).spec;
  new vega.View(vega.parse(vg), {{renderer: 'none'}}).toSVG()
    .then(s => document.getElementById('out').textContent = s)
    .catch(e => document.getElementById('err').textContent = String(e));
}} catch (e) {{ document.getElementById('err').textContent = String(e); }}
</script></body></html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(page)
    dom = subprocess.run([find_chrome(), "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                          "--virtual-time-budget=10000", "--dump-dom", Path(f.name).as_uri()],
                         capture_output=True, text=True, timeout=60).stdout
    Path(f.name).unlink(missing_ok=True)
    err = re.search(r"<pre id=\"err\">(.*?)</pre>", dom, re.S)
    if err and err.group(1).strip():
        raise SpecError("vega: " + html.unescape(err.group(1).strip())[:200])
    out = re.search(r"<pre id=\"out\">(.*?)</pre>", dom, re.S)
    if not out or "<svg" not in html.unescape(out.group(1)):
        raise SpecError("vega: chart did not render (is Chrome available?)")
    svg = html.unescape(out.group(1))
    _CACHE[key] = svg
    return svg


def chart_svg(meta, data, t, w, h):
    return to_svg(build(meta, data, t, w, h))

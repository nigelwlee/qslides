#!/usr/bin/env python3
"""Render a slide spec (from an arm's output) next to the original slide.

    python3 maintainer/bench/render_spec.py <deck-id> <arm A|B> <spec-slide-n> <orig-slide-n> [out.png]

The "after" panel is a faithful wireframe of the spec: title, body, callout and source
are rendered as written. If the spec has a `chart_data:` line, the chart is drawn from
exactly those values; otherwise it is a labelled placeholder with the chart spec text
(we never fabricate chart data that the model did not supply).
"""
import base64
import re
import sys
from html import escape as esc
from pathlib import Path

BENCH = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCH.parent.parent / "render"))
from slidekit import ACCENT, INK, MUTED, ROOT, columns, good, hbar, line_chart, page, screenshot, slope, svg, text, waterfall  # noqa: E402

FIELDS = ("title", "so_what", "layout", "body", "chart_data", "chart", "callout", "numbers", "source", "notes")


def parse_specs(md):
    """Return {n: {field: text}} from '### Slide n' blocks with 'field:' lines (tolerant of bold/code)."""
    specs = {}
    for m in re.finditer(r"^#+\s*\**Slide\s+(\d+)\b.*?$(.*?)(?=^#+\s*\**Slide\s+\d+|\Z)", md, re.M | re.S):
        n, block = int(m.group(1)), m.group(2)
        cur, data = None, {}
        for line in block.splitlines():
            clean = line.strip().strip("`").replace("**", "")
            fm = re.match(r"^-?\s*(%s)\s*:\s*(.*)$" % "|".join(FIELDS), clean, re.I)
            if fm:
                cur = fm.group(1).lower()
                data[cur] = fm.group(2).strip()
            elif cur and cur != "title" and clean and not clean.startswith(("#", "---", "```")):
                data[cur] = (data[cur] + "\n" + clean).strip()
        if data.get("title"):
            specs[n] = data
    return specs


NUM = re.compile(r"^[+-]?\d[\d,]*\.?\d*$")


def num(v):
    v = v.strip().replace(",", "").replace("%", "").replace("€", "").replace("$", "").replace("£", "")
    return float(v)


def parse_chart_data(line):
    """'type=bar; unit=months; highlight=Army; Army=33; ...' -> dict or None."""
    line = (line or "").strip().strip("`")
    if not line or line.lower().startswith(("none", "n/a", "-")):
        return None
    meta, data = {}, []
    for part in [p.strip() for p in line.split(";") if p.strip()]:
        if "=" not in part:
            continue
        k, v = [x.strip() for x in part.split("=", 1)]
        if k.lower() in ("type", "unit", "highlight", "x", "ref"):
            meta[k.lower()] = v
        else:  # data labels may contain "=" (e.g. "α=5.4=0.84>5.40"), so split on the last one
            k, v = [x.strip() for x in part.rsplit("=", 1)]
            data.append((k, v))
    t = meta.get("type", "").lower()
    try:
        if t in ("bar", "column") and "x" in meta and len(data) == 1 and "," in data[0][1]:
            xs = [x.strip() for x in meta["x"].split(",")]  # one series over x labels
            vs = [num(x) for x in data[0][1].split(",")]
            assert len(xs) == len(vs)
            meta.setdefault("unit", data[0][0])
            data = list(zip(xs, [str(v) for v in vs]))
        if t in ("bar", "column", "waterfall"):
            data = [(k, num(v)) for k, v in data]
            if t == "waterfall" and data and re.match(r"(?i)^(total|sum|net|end)\b", data[-1][0]):
                meta["total_label"], stated = data[-1][0], data[-1][1]
                data = data[:-1]
                calc = sum(v for _, v in data)
                if abs(calc - stated) > max(0.051, abs(stated) * 0.005):  # stated total must reconcile
                    meta["total_label"] += f" (stated {stated:g} ≠ {calc:g})"
        elif t == "line":
            data = [(k, [num(x) for x in v.split(",")]) for k, v in data]
            meta["x"] = [x.strip() for x in meta.get("x", "").split(",")]
            assert all(len(vs) == len(meta["x"]) for _, vs in data)
        elif t == "slope":
            data = [(k, *[num(x) for x in v.split(">")]) for k, v in data]
            meta["x"] = [x.strip() for x in meta.get("x", "start,end").split(",")]
        else:
            return None
        if "ref" in meta:
            meta["ref"] = num(meta["ref"].split()[0])
    except (ValueError, AssertionError, TypeError):
        return None
    if not data:
        return None
    meta["type"], meta["data"] = t, data
    return meta


def fmt_for(unit):
    def f(v):
        d = 2 if abs(v) < 1 else 1 if abs(v) < 100 else 0  # keep the precision the source gives
        s = f"{v:,.{d}f}"
        s = s.rstrip("0").rstrip(".") if "." in s else s
        return s + ("%" if unit and unit.strip().startswith("%") else "")
    return f


def draw_chart(cd, w, h):
    t, data, hl = cd["type"], cd["data"], cd.get("highlight", "").lower()
    unit = cd.get("unit", "")
    f = fmt_for(unit)
    is_hl = lambda k: hl and (k.lower() == hl or hl in k.lower())
    cap = f"<div style='font-size:11px;color:{MUTED};margin-bottom:4px'>{esc(unit)}</div>" if unit and unit != "%" else ""
    h -= 18 if cap else 0
    if t == "bar":
        items = sorted(((k, v, is_hl(k)) for k, v in data), key=lambda x: -x[1])
        lw = min(200, 12 + 7.2 * max(len(k) for k, _, _ in items))
        chart = hbar(items, w, h, f, label_w=lw)
        if "ref" in cd:  # reference line overlay
            vals = [v for _, v, _ in items]
            lo, hi = min(0, min(vals)), max(0, max(vals), cd["ref"])
            if cd["ref"] <= max(vals):
                plot_w = w - lw - 70
                x = lw + 10 + (cd["ref"] - lo) * plot_w / (hi - lo)
                over = (f"<line x1='{x:.1f}' x2='{x:.1f}' y1='0' y2='{h}' stroke='{INK}' stroke-dasharray='4,3'/>"
                        + text(x + 4, h - 4, f"ref {f(cd['ref'])}", 11, INK))
                chart = chart.replace("</svg>", over + "</svg>")
        return cap + chart
    if t == "column":
        return cap + columns([(k, v, is_hl(k)) for k, v in data], w, h, f)
    if t == "waterfall":
        return cap + waterfall([(k, v, is_hl(k)) for k, v in data], cd.get("total_label", "Total"), w, h, f)
    if t == "line":
        allv = [v for _, vs in data for v in vs]
        lo, hi = min(allv), max(allv)
        pad = (hi - lo) * 0.15 or 1
        series = [(k, vs, ACCENT if (is_hl(k) or len(data) == 1) else "#C7CCD4", 3 if is_hl(k) else 2, is_hl(k))
                  for k, vs in data]
        n = len(cd["x"])
        chart, X, Y = line_chart(series, cd["x"], w, h, lo - pad, hi + pad, fmt=f, pad_r=110, markers=n <= 10,
                                 point_labels=n <= 10, axis_labels=str)  # axis_labels only widens the left margin
        if lo < 0 < hi:  # zero line: where the sign flips is usually the point
            z = (f"<line x1='46' x2='{w - 110}' y1='{Y(0):.1f}' y2='{Y(0):.1f}' stroke='{INK}' stroke-width='1'/>"
                 + text(40, Y(0) + 4, "0", 11, INK, "end"))
            chart = chart.replace("<polyline", z + "<polyline", 1)
        return cap + chart
    if t == "slope":
        allv = [v for _, a, b in data for v in (a, b)]
        lo, hi = min(allv), max(allv)
        pad = (hi - lo) * 0.1 or 1
        return cap + slope([(k, a, b, is_hl(k)) for k, a, b in data], cd["x"][0], cd["x"][-1], w, h, lo - pad, hi + pad, f)
    return ""


def bullets(text):
    items = [re.sub(r"^[-•*]\s*", "", ln).strip() for ln in text.splitlines() if ln.strip()]
    return [i for i in items if i]


def after_panel(spec, pg):
    parts = []
    body = bullets(spec.get("body", ""))
    cd = parse_chart_data(spec.get("chart_data", "").split("\n")[0])
    if cd:  # chart drawn from the model's own values: chart left, up to 3 bullets right
        chart = draw_chart(cd, 470, 250).replace("<svg ", "<svg style='overflow:visible' ")
        lis = "".join(f"<li style='margin-bottom:6px'>{esc(b)}</li>" for b in body[:3])
        callout = spec.get("callout", "").strip()
        co = (f"<div class='box hl' style='margin-top:10px'><div class='small'><b>{esc(callout[:160])}</b></div></div>"
              if callout and callout.lower() not in ("none", "n/a", "-") else "")
        content = (f"<div style='display:flex;gap:22px'><div style='flex:0 0 470px'>{chart}</div>"
                   f"<div style='flex:1;font-size:12.5px;line-height:1.35'><ul style='margin:0;padding-left:16px'>{lis}</ul>{co}</div></div>")
        return good(spec["title"], content, spec.get("source", "[DATA NEEDED: source]")[:120], pg)
    if body:
        lis = "".join(f"<li style='margin-bottom:6px'>{esc(b)}</li>" for b in body[:5])
        parts.append(f"<ul style='margin:0;padding-left:18px;font-size:14px;line-height:1.35'>{lis}</ul>")
    chart = spec.get("chart", "").strip()
    if chart and not chart.lower().startswith(("none", "n/a", "-")):
        parts.append(f"<div style='margin-top:12px;border:1.5px dashed {MUTED};padding:10px 12px;font-size:12px;"
                     f"color:{MUTED}'><b style='color:{ACCENT}'>Chart (spec):</b> {esc(chart[:420])}</div>")
    callout = spec.get("callout", "").strip()
    if callout and callout.lower() not in ("none", "n/a", "-"):
        parts.append(f"<div class='box hl' style='margin-top:12px'><div class='small'><b>{esc(callout[:200])}</b></div></div>")
    content = f"<div style='font-size:13px'>{''.join(parts)}</div>"
    return good(spec["title"], content, spec.get("source", "[DATA NEEDED: source]")[:120], pg)


def before_panel(png):
    b64 = base64.b64encode(png.read_bytes()).decode()
    return (f"<div class='panel' style='display:flex;align-items:center;justify-content:center;background:#fff'>"
            f"<img src='data:image/png;base64,{b64}' style='max-width:100%;max-height:100%'></div>")


def main():
    deck_id, arm, spec_n, orig_n = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    run = BENCH / "runs" / deck_id
    specs = parse_specs((run / f"{arm}.md").read_text(encoding="utf-8"))
    if spec_n not in specs:
        sys.exit(f"slide {spec_n} not found in {arm}.md (found: {sorted(specs)})")
    out = Path(sys.argv[5]) if len(sys.argv) > 5 else run / f"{arm}-slide-{spec_n}.png"
    screenshot(page(before_panel(run / f"slide-{orig_n}.png"), after_panel(specs[spec_n], spec_n)), out)
    print("rendered", out.relative_to(ROOT) if out.is_relative_to(ROOT) else out)


if __name__ == "__main__":
    main()

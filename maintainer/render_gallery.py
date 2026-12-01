#!/usr/bin/env python3
"""Render the before/after gallery images (maintainer-only).

Builds one HTML page per pair (BEFORE | AFTER side by side), then screenshots
it to PNG with headless Chrome. No pip dependencies.

    python3 maintainer/render_gallery.py            # render all
    python3 maintainer/render_gallery.py charts-01  # render one

Set CHROME=/path/to/chrome if it isn't found automatically.
The data here must match the numbers in gallery/**/*.md.
"""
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
RAINBOW = ["#e6194b", "#3cb44b", "#ffe119", "#4363d8", "#f58231", "#911eb4", "#42d4f4"]

W, H = 800, 450  # slide panel, 16:9

CSS = f"""
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: #F3F4F6; font-family: Arial, Helvetica, sans-serif; }}
.wrap {{ display: flex; gap: 40px; padding: 22px 40px 26px; }}
.lab {{ font: 700 13px Arial; letter-spacing: .08em; margin-bottom: 8px; }}
.lab.b {{ color: {MUTED}; }} .lab.a {{ color: {ACCENT}; }}
.panel {{ width: {W}px; height: {H}px; position: relative; background: #fff;
          overflow: hidden; border: 1px solid #D1D5DB; }}
.good {{ font-family: Arial, Helvetica, sans-serif; color: {INK}; }}
.good .t {{ position: absolute; left: 36px; right: 36px; top: 26px;
            font-size: 22px; font-weight: 700; line-height: 1.25; }}
.good .sub {{ display: block; font-size: 13px; font-weight: 400; color: {MUTED}; margin-top: 6px; }}
.good .c {{ position: absolute; left: 36px; right: 36px; top: 112px; bottom: 44px; }}
.good .src {{ position: absolute; left: 36px; bottom: 16px; font-size: 10px; color: {MUTED}; }}
.good .pg {{ position: absolute; right: 36px; bottom: 16px; font-size: 10px; color: {MUTED}; }}
.box {{ border-top: 3px solid {GREY}; padding-top: 10px; }}
.box.hl {{ border-top-color: {ACCENT}; }}
.big {{ font-size: 34px; font-weight: 700; line-height: 1.1; }}
.big.hl {{ color: {ACCENT}; }}
.small {{ font-size: 13px; line-height: 1.4; color: {INK}; margin-top: 6px; }}
"""


# ---------------------------------------------------------------- helpers
def page(before, after):
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
            f"<div class='wrap'><div><div class='lab b'>✗ BEFORE</div>{before}</div>"
            f"<div><div class='lab a'>✓ AFTER</div>{after}</div></div></body></html>")


def good(title, content, source, pg, sub=""):
    sub_html = f"<span class='sub'>{esc(sub)}</span>" if sub else ""
    return (f"<div class='panel good'><div class='t'>{esc(title)}{sub_html}</div>"
            f"<div class='c'>{content}</div><div class='src'>Source: {esc(source)}</div>"
            f"<div class='pg'>{pg}</div></div>")


def bad(inner, style=""):
    return f"<div class='panel' style='{style}'>{inner}</div>"


def svg(w, h, body):
    return f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' font-family='Arial'>{body}</svg>"


def text(x, y, s, size=12, fill=INK, anchor="start", weight="normal", extra=""):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' "
            f"text-anchor='{anchor}' font-weight='{weight}' {extra}>{esc(str(s))}</text>")


def hbar(items, w, h, fmt, label_w=130, colors=None, zero_line=False):
    """items: (label, value, highlight). Supports negatives (variance bars)."""
    n = len(items)
    vals = [v for _, v, _ in items]
    lo, hi = min(0, min(vals)), max(0, max(vals))
    plot_w = w - label_w - 70
    scale = plot_w / (hi - lo)
    x0 = label_w + (-lo) * scale + 10
    row = h / n
    bh = row * 0.6
    out = []
    for i, (lab, v, hl) in enumerate(items):
        y = i * row + (row - bh) / 2
        if colors:
            col = colors[i]
        else:
            col = (RED if v < 0 else ACCENT) if hl else GREY
        x = x0 if v >= 0 else x0 + v * scale
        out.append(f"<rect x='{x:.1f}' y='{y:.1f}' width='{abs(v) * scale:.1f}' height='{bh:.1f}' fill='{col}'/>")
        out.append(text(label_w, y + bh / 2 + 4, lab, 13, INK, "end", "bold" if hl else "normal"))
        if v >= 0:
            out.append(text(x0 + v * scale + 6, y + bh / 2 + 4, fmt(v), 13, col if hl else INK,
                            "start", "bold" if hl else "normal"))
        else:  # inside the bar, so it can't collide with the category label
            out.append(text(x + 8, y + bh / 2 + 5, fmt(v), 14, "#fff", "start", "bold"))
    if zero_line:
        out.append(f"<line x1='{x0:.1f}' x2='{x0:.1f}' y1='0' y2='{h}' stroke='{MUTED}' stroke-width='1'/>")
    return svg(w, h, "".join(out))


def line_chart(series, labels, w, h, lo, hi, end_labels=True, pad_r=150, grid=None, markers=False,
               point_labels=False, fmt=str, axis_labels=None):
    """series: (name, values, color, width, label_bold)."""
    left, bottom = 46 if axis_labels else 10, 24
    pw, ph = w - left - pad_r, h - bottom - 10
    n = len(labels)
    X = lambda i: left + i * pw / (n - 1)
    Y = lambda v: 10 + ph - (v - lo) / (hi - lo) * ph
    out = []
    if grid:
        for g in grid:
            out.append(f"<line x1='{left}' x2='{left + pw}' y1='{Y(g):.1f}' y2='{Y(g):.1f}' stroke='#9CA3AF' stroke-width='1'/>")
            out.append(text(left - 6, Y(g) + 4, axis_labels(g), 10, INK, "end"))
    out.append(f"<line x1='{left}' x2='{left + pw}' y1='{10 + ph}' y2='{10 + ph}' stroke='{MUTED}'/>")
    for i, lab in enumerate(labels):
        out.append(text(X(i), h - 6, lab, 11, MUTED, "middle"))
    ends = spread([Y(s[1][-1]) + 4 for s in series])
    for k, (name, vals, col, sw, bold) in enumerate(series):
        pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vals))
        out.append(f"<polyline points='{pts}' fill='none' stroke='{col}' stroke-width='{sw}' stroke-linejoin='round'/>")
        if markers:
            for i, v in enumerate(vals):
                out.append(f"<circle cx='{X(i):.1f}' cy='{Y(v):.1f}' r='4' fill='{col}' stroke='#fff'/>")
        if point_labels:
            for i, v in enumerate(vals):
                out.append(text(X(i), Y(v) - 9, fmt(v), 10, INK, "middle"))
        if end_labels:
            out.append(text(X(n - 1) + 8, ends[k], name, 13, col if bold else MUTED,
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
    x1, x2 = 150, w - 170
    Y = lambda v: 24 + (hi - v) / (hi - lo) * (h - 48)
    out = [text(x1, 12, left_lab, 12, MUTED, "middle", "bold"), text(x2, 12, right_lab, 12, MUTED, "middle", "bold")]
    ly = spread([Y(a) + 4 for _, a, _, _ in items], 17)
    ry = spread([Y(b) + 4 for _, _, b, _ in items], 17)
    for k, (lab, a, b, hl) in enumerate(items):
        col = ACCENT if hl else GREY
        sw = 4 if hl else 2.5
        out.append(f"<line x1='{x1}' x2='{x2}' y1='{Y(a):.1f}' y2='{Y(b):.1f}' stroke='{col}' stroke-width='{sw}'/>")
        for x, v in ((x1, a), (x2, b)):
            out.append(f"<circle cx='{x}' cy='{Y(v):.1f}' r='5' fill='{col}'/>")
        wt = "bold" if hl else "normal"
        out.append(text(x1 - 12, ly[k], f"{lab}  {fmt(a)}", 13, col if hl else INK, "end", wt))
        out.append(text(x2 + 12, ry[k], f"{fmt(b)}  {lab}", 13, col if hl else INK, "start", wt))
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
                   f"fill='{RAINBOW[i % len(RAINBOW)]}' stroke='#fff' stroke-width='2'/>")
        mid = (a0 + a1) / 2
        out.append(text(cx + r * 0.62 * math.cos(mid), cy + r * 0.62 * math.sin(mid) + 5, f"{v}%", 15, "#000", "middle", "bold"))
        a0 = a1
    out.append("</g>")
    for i, (lab, _) in enumerate(items):
        y = 70 + i * 26
        out.append(f"<rect x='{w * 0.74}' y='{y - 11}' width='14' height='14' fill='{RAINBOW[i % len(RAINBOW)]}'/>")
        out.append(text(w * 0.74 + 22, y + 1, lab, 13, "#000"))
    return svg(w, h, "".join(out))


def spread(ys, gap=15):
    """Nudge label y positions apart so none are closer than `gap`. Returns list in input order."""
    order = sorted(range(len(ys)), key=lambda i: ys[i])
    out = list(ys)
    for k in range(1, len(order)):
        a, b = order[k - 1], order[k]
        if out[b] - out[a] < gap:
            out[b] = out[a] + gap
    return out


M = lambda v: f"${v:.1f}M"
P = lambda v: f"{v:g}%"


# ---------------------------------------------------------------- chart pairs
def charts_01():
    data = [("Stores", 41), ("Online", 24), ("Wholesale", 15), ("Catalogue", 9), ("Marketplace", 7), ("Other", 4)]
    before = bad("<div style='font:bold 28px \"Times New Roman\";text-align:center;padding-top:18px;color:#000'>Revenue by Channel</div>"
                 + f"<div style='position:absolute;top:70px;left:20px'>{pie3d(data, 760, 340)}</div>",
                 "background:linear-gradient(#fff,#dde6f5)")
    bars = hbar([(l, v, l == "Online") for l, v in data], 728, 250, P, label_w=120)
    bars += "<div class='small' style='color:#6B7280;margin-top:6px'>Online share in FY2021: 9% (same source).</div>"
    after = good("Online is now our second-largest channel at 24% of revenue, up from 9% in 2021",
                 bars, "Finance revenue report, FY2024", 4, sub="Share of FY2024 revenue by channel, %")
    return before, after


def charts_02():
    months = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    smb = [2.0, 2.0, 2.1, 3.0, 3.6, 4.0, 4.0, 3.9, 4.0, 4.1, 4.0, 4.0]
    others = [("Mid-market", [1.2, 1.1, 1.2, 1.3, 1.2, 1.2, 1.1, 1.2, 1.3, 1.2, 1.2, 1.2]),
              ("Enterprise", [0.6, 0.7, 0.6, 0.6, 0.7, 0.6, 0.6, 0.7, 0.6, 0.6, 0.7, 0.6]),
              ("Public sector", [0.9, 1.0, 0.8, 1.0, 0.9, 1.1, 0.9, 1.0, 0.9, 1.0, 0.9, 1.0]),
              ("Partners", [1.5, 1.4, 1.6, 1.5, 1.7, 1.5, 1.6, 1.4, 1.6, 1.5, 1.6, 1.5]),
              ("Education", [1.0, 1.2, 1.1, 0.9, 1.1, 1.0, 1.2, 1.1, 1.0, 1.1, 1.0, 1.2])]
    bs = [("SMB", smb, RAINBOW[0], 3, False)] + [(n, v, RAINBOW[i + 1], 3, False) for i, (n, v) in enumerate(others)]
    chart, _, _ = line_chart(bs, months, 700, 300, 0, 4.5, end_labels=False, pad_r=10, markers=True,
                             grid=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5], axis_labels=lambda g: f"{g:.1f}")
    legend = "".join(f"<span style='margin-right:12px'><b style='color:{c}'>■</b> {n}</span>" for n, _, c, _, _ in bs)
    before = bad(f"<div style='font:bold 22px Arial;padding:18px 24px 6px'>Churn Trends by Segment 2024</div>"
                 f"<div style='padding-left:30px'>{chart}</div><div style='font:12px Arial;padding:4px 30px'>{legend}</div>")
    gs = [(n, v, GREY, 2, False) for n, v in others] + [("SMB", smb, ACCENT, 4, True)]
    chart2, X, Y = line_chart(gs, months, 728, 270, 0, 4.5, pad_r=120)
    extra = (f"<line x1='{X(2.5):.1f}' x2='{X(2.5):.1f}' y1='10' y2='246' stroke='{MUTED}' stroke-dasharray='4,4'/>"
             + text(X(2.5) + 6, 22, "Price change (Mar)", 11, MUTED)
             + text(X(0), Y(2.0) - 10, "2.0%", 12, ACCENT, "start", "bold")
             + text(X(11) - 4, Y(4.0) - 12, "4.0%", 12, ACCENT, "end", "bold"))
    chart2 = chart2.replace("</svg>", extra + "</svg>")
    after = good("Small-business churn doubled to 4.0% after the March price change; other segments held flat",
                 chart2, "CRM churn report, Jan–Dec 2024", 6, sub="Monthly customer churn by segment, %, 2024")
    return before, after


def charts_03():
    rows = [("Logistics", "12,400,000.00", "16,400,000.00", "4,000,000.00", "32.258%"),
            ("Labour", "18,250,000.00", "20,750,000.00", "2,500,000.00", "13.699%"),
            ("Rent", "9,100,000.00", "10,600,000.00", "1,500,000.00", "16.484%"),
            ("Marketing", "6,050,000.00", "7,250,000.00", "1,200,000.00", "19.835%"),
            ("Other", "4,200,000.00", "5,000,000.00", "800,000.00", "19.048%"),
            ("TOTAL", "50,000,000.00", "60,000,000.00", "10,000,000.00", "20.000%")]
    trs = "".join("<tr>" + "".join(f"<td style='border:1px solid #000;padding:6px 8px'>{c}</td>" for c in r) + "</tr>" for r in rows)
    before = bad("<div style='font:bold 24px Calibri,Arial;padding:20px 24px'>Cost Analysis FY23 vs FY24</div>"
                 "<table style='margin:0 24px;border-collapse:collapse;font:14px \"Times New Roman\";width:750px'>"
                 "<tr style='background:#4472C4;color:#fff'><td style='padding:6px 8px'>Cost Category</td><td>FY23 ($)</td><td>FY24 ($)</td><td>Change ($)</td><td>Change (%)</td></tr>"
                 f"{trs}</table><div style='font:13px Arial;padding:14px 24px'>• Costs increased in all categories<br>• Further analysis required</div>")
    wf = waterfall([("Logistics", 4.0, True), ("Labour", 2.5, False), ("Rent", 1.5, False),
                    ("Marketing", 1.2, False), ("Other", 0.8, False)], "Total increase", 600, 270, lambda v: f"+${v:.1f}M")
    callout = (f"<div style='position:absolute;right:0;top:20px;width:118px' class='box hl'>"
               f"<div class='big hl'>40%</div><div class='small'>of the cost increase came from logistics ($4.0M of $10.0M)</div></div>")
    after = good("Logistics drove 40% of the $10M cost increase, making it our biggest margin lever",
                 wf + callout, "General ledger, FY2023–FY2024", 7, sub="Drivers of operating cost increase, FY2023 → FY2024, $M")
    return before, after


def charts_04():
    years = ["FY20", "FY21", "FY22", "FY23", "FY24"]
    rev = [40.0, 43.5, 47.0, 50.5, 54.0]
    mar = [11, 10, 9, 8, 7]
    # Bad: bars on left axis (0-60), line on right axis (6-12%) so the line "crosses" the bars.
    w, h, left, right, top, bot = 700, 300, 50, 50, 20, 30
    pw, ph = w - left - right, h - top - bot
    out = []
    for i, v in enumerate(rev):
        x = left + i * pw / 5 + 20
        bh_ = v / 60 * ph
        out.append(f"<rect x='{x}' y='{top + ph - bh_:.1f}' width='{pw / 5 - 40:.1f}' height='{bh_:.1f}' fill='#4472C4'/>")
        out.append(text(x + (pw / 5 - 40) / 2, h - 10, years[i], 12, "#000", "middle"))
    pts = " ".join(f"{left + i * pw / 5 + pw / 10:.1f},{top + ph - (m - 6) / 6 * ph:.1f}" for i, m in enumerate(mar))
    out.append(f"<polyline points='{pts}' fill='none' stroke='#ED7D31' stroke-width='4'/>")
    for g in range(0, 61, 10):
        y = top + ph - g / 60 * ph
        out.append(f"<line x1='{left}' x2='{w - right}' y1='{y:.1f}' y2='{y:.1f}' stroke='#ccc'/>")
        out.append(text(left - 6, y + 4, g, 11, "#000", "end"))
        out.append(text(w - right + 6, y + 4, f"{6 + g / 10:.0f}%", 11, "#ED7D31"))
    chart = svg(w, h, "".join(out))
    before = bad("<div style='font:bold 22px Arial;padding:18px 24px'>Revenue and Margin Performance</div>"
                 f"<div style='padding-left:40px'>{chart}</div>"
                 "<div style='font:12px Arial;padding:2px 50px'><b style='color:#4472C4'>■</b> Revenue ($M) &nbsp; <b style='color:#ED7D31'>━</b> Operating margin (%)</div>")
    top_c = columns([(y, v, i == 4) for i, (y, v) in enumerate(zip(years, rev))], 340, 250, lambda v: f"${v:.1f}M")
    bot_c = columns([(y, v, i == 4) for i, (y, v) in enumerate(zip(years, mar))], 340, 250, lambda v: f"{v}%")
    bot_c = bot_c.replace(ACCENT, RED)
    content = ("<div style='display:flex;gap:48px'>"
               f"<div><div style='font-size:13px;font-weight:bold;margin-bottom:4px'>Revenue, $M</div>{top_c}</div>"
               f"<div><div style='font-size:13px;font-weight:bold;margin-bottom:4px'>Operating margin, %</div>{bot_c}</div></div>")
    after = good("Revenue grew 35% since FY20, but operating margin fell from 11% to 7%",
                 content, "Annual reports, FY2020–FY2024", 3)
    return before, after


def charts_05():
    regions = [("North America", 20.0, 21.0), ("Europe", 15.0, 15.6), ("APAC", 10.0, 8.5)]
    w, h = 700, 290
    out = []
    for g in range(0, 26, 5):
        y = 20 + (25 - g) / 25 * 230
        out.append(f"<line x1='40' x2='{w}' y1='{y:.1f}' y2='{y:.1f}' stroke='#bbb'/>")
        out.append(text(32, y + 4, g, 11, "#000", "end"))
    for i, (r, p, a) in enumerate(regions):
        x = 90 + i * 210
        for j, (v, col) in enumerate(((p, "#A5A5A5"), (a, "#5B9BD5"))):
            bh_ = v / 25 * 230
            out.append(f"<rect x='{x + j * 60}' y='{20 + 230 - bh_:.1f}' width='55' height='{bh_:.1f}' fill='{col}'/>")
        out.append(text(x + 57, 272, r, 12, "#000", "middle"))
    chart = svg(w, h, "".join(out))
    before = bad("<div style='font:bold 22px Arial;padding:18px 24px'>Regional Sales vs. Plan ($M)</div>"
                 f"<div style='padding-left:40px'>{chart}</div>"
                 "<div style='font:12px Arial;padding:4px 60px'><b style='color:#A5A5A5'>■</b> Plan &nbsp; <b style='color:#5B9BD5'>■</b> Actual</div>")
    var = [(f"{r}  (${a:.1f}M vs ${p:.1f}M plan)", round((a - p) / p * 100), r == "APAC") for r, p, a in regions]
    bars = hbar(var, 728, 210, lambda v: f"{v:+d}%", label_w=300, zero_line=True)
    note = ("<div class='small' style='margin-top:14px;color:#6B7280'>APAC: 6 of 14 planned sales hires started late "
            "(Q2 instead of Q1).</div>")
    after = good("Two of three regions beat plan; APAC missed by 15% on delayed hiring",
                 bars + note, "Sales plan and CRM bookings, FY2024", 5, sub="FY2024 sales vs plan, % variance")
    return before, after


def charts_06():
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    orders = [31.0, 32.5, 33.8, 35.2, 36.0, 38.1, 39.5, 41.0, 43.2, 45.0, 47.6, 50.2]
    grid = list(range(0, 61, 5))
    c, X, Y = line_chart([("", orders, "#7030A0", 3, False)], months, 720, 310, 0, 60, end_labels=False,
                         pad_r=10, grid=grid, markers=True, point_labels=True, fmt=lambda v: f"{v * 1000:,.0f}",
                         axis_labels=lambda g: f"{g * 1000:,}")
    before = bad("<div style='font:bold 22px Arial;padding:16px 24px;color:#7030A0'>ONLINE ORDERS - MONTHLY (2024)</div>"
                 f"<div style='padding-left:20px'>{c}</div>", "background:#F7F2FB")
    c2, X2, Y2 = line_chart([("", orders, ACCENT, 4, True)], months, 728, 270, 20, 55, end_labels=False, pad_r=150)
    extra = (text(X2(0), Y2(31.0) - 10, "31K", 13, INK, "start", "bold")
             + text(X2(11) + 10, Y2(50.2) + 5, "50K", 13, ACCENT, "start", "bold")
             + f"<line x1='{X2(0):.1f}' x2='{X2(11):.1f}' y1='{Y2(40):.1f}' y2='{Y2(40):.1f}' stroke='{MUTED}' stroke-dasharray='5,4'/>"
             + text(X2(11) + 10, Y2(40) + 4, "Target 40K", 12, MUTED))
    c2 = c2.replace("</svg>", extra + "</svg>")
    c2 = (f"<div style='position:relative'>{c2}<div class='box hl' style='position:absolute;left:10px;top:0;width:150px'>"
          f"<div class='big hl'>+62%</div><div class='small'>Jan → Dec 2024 (31K → 50K)</div></div></div>")
    after = good("Online orders grew 62% in 2024 to 50K a month, ahead of the 40K target",
                 c2, "E-commerce platform, Jan–Dec 2024", 8, sub="Online orders per month, thousands, 2024")
    return before, after


# ---------------------------------------------------------------- slide pairs
def bullets_bad(title, items, font="Calibri, Arial", size=13):
    lis = "".join(f"<li style='margin-bottom:3px'>{esc(i)}</li>" for i in items)
    return bad(f"<div style='font:bold 26px {font};padding:18px 28px 4px'>{esc(title)}</div>"
               f"<ul style='font:{size}px {font};line-height:1.25;margin:4px 28px 0 10px'>{lis}</ul>")


def three_boxes(boxes):
    cells = "".join(f"<div class='box{' hl' if hl else ''}' style='flex:1'><div class='big{' hl' if hl else ''}'>{esc(big)}</div>"
                    f"<div class='small'>{esc(txt)}</div></div>" for big, txt, hl in boxes)
    return f"<div style='display:flex;gap:28px;margin-top:20px'>{cells}</div>"


Q3_BOXES = [("+12%", "Revenue vs Q3 last year: $12.5M → $14.0M", False),
            ("80%", "of the $1.5M growth came from enterprise ($1.2M), on 3 new contracts", True),
            ("4.0%", "SMB monthly churn, double the 2.0% before the March price change: the main risk to full-year plan", False)]


def slides_01():
    before = bullets_bad("Q3 Update", [
        "Revenue was $14.0M in Q3 compared to $12.5M in Q3 last year which is an increase",
        "Enterprise segment performed well with several new contracts signed during the quarter",
        "Marketing launched a new campaign in August with positive early feedback",
        "SMB churn has increased since the pricing changes were introduced in March",
        "Headcount grew to 212 FTEs, with most hires in engineering and sales",
        "The new CRM system went live in September and adoption is progressing",
        "Gross margin was broadly in line with expectations at 61%",
        "Two key accounts are in renewal discussions for Q4",
        "Supply chain delays impacted some deliveries in July",
        "The team is working on the FY25 budget which will be presented next quarter",
        "Customer satisfaction scores remained stable at 8.1",
        "Next steps: continue to monitor performance and churn"], size=12)
    content = three_boxes(Q3_BOXES) + ("<div class='small' style='margin-top:34px;padding:10px 14px;background:#F3F4F6'>"
                                       "<b>Implication:</b> full-year plan holds if SMB churn returns to 2.0% by Q1; "
                                       "an onboarding fix is proposed on slide 5.</div>")
    after = good("Q3 revenue grew 12% on enterprise wins; SMB churn is now the main risk",
                 content, "Finance Q3 close; CRM churn report, Sep 2024", 2)
    return before, after


def slides_02():
    before = bullets_bad("Competitive Landscape", [
        "Market includes several established players and new entrants",
        "Incumbent B remains our largest competitor",
        "New low-cost entrants (ValueCo, BudgetBox) launched in 2023",
        "Entrants focus on price-sensitive customers",
        "We continue to differentiate on service and quality",
        "Market share data available in appendix"], size=16)
    sl = slope([("Us", 34, 31, False), ("Incumbent B", 28, 25, False), ("Low-cost entrants", 2, 8, True),
                ("All others", 36, 36, False)], "Jan 2023", "Jun 2024", 728, 280, 0, 40, lambda v: f"{v}%")
    after = good("Low-cost entrants took 6 share points in 18 months, all from us and Incumbent B",
                 sl, "Industry panel data, Jan 2023 and Jun 2024", 4, sub="Market share, % of category sales")
    return before, after


def slides_03():
    hdr = ["Region", "Orders (K)", "Revenue ($M)", "Cost ($M)", "Cost/order ($)", "Stores", "FTE", "NPS", "On-time %"]
    rows = [["North", "410", "12.3", "2.95", "7.20", "38", "520", "41", "94.1"],
            ["South", "380", "10.9", "2.51", "6.60", "35", "480", "44", "95.3"],
            ["East", "450", "13.8", "2.34", "5.20", "41", "510", "47", "96.0"],
            ["West", "300", "9.6", "2.94", "9.80", "29", "450", "33", "89.7"]]
    td = lambda c: f"<td style='padding:7px 6px;border-bottom:1px solid #999'>{c}</td>"
    tbl = ("<table style='margin:6px 24px;border-collapse:collapse;font:13px Arial;width:752px'>"
           "<tr style='background:#ddd;font-weight:bold'>" + "".join(td(c) for c in hdr) + "</tr>"
           + "".join("<tr>" + "".join(td(c) for c in r) + "</tr>" for r in rows) + "</table>")
    before = bad("<div style='font:bold 24px Arial;padding:18px 24px 8px'>Regional Operations Data FY2024</div>" + tbl
                 + "<div style='font:13px Arial;padding:16px 24px'>Data shows variation across regions. "
                   "See detailed breakdown in appendix for further analysis.</div>")
    bars = hbar([("West", 9.80, True), ("North", 7.20, False), ("South", 6.60, False), ("East", 5.20, False),
                 ("Average", 7.20, False)], 520, 250, lambda v: f"${v:.2f}", label_w=80,
                colors=[ACCENT, GREY, GREY, GREY, MUTED])
    side = ("<div class='box hl' style='width:180px'><div class='big hl'>+36%</div>"
            "<div class='small'>West cost per order vs company average. 62% of West orders use store-to-door delivery "
            "(company: 24%).</div></div>")
    after = good("West's cost per order is $9.80, 36% above average, driven by store-to-door delivery",
                 f"<div style='display:flex;gap:24px;align-items:flex-start'>{bars}{side}</div>",
                 "Operations dashboard, FY2024; average = simple average of 4 regions", 6,
                 sub="Fulfilment cost per order by region, $, FY2024")
    return before, after


def slides_04():
    before = bullets_bad("Executive Summary", [
        "We conducted 42 customer interviews and analysed 18 months of CRM data",
        "We reviewed churn across all customer segments",
        "Several themes emerged around onboarding, pricing and support",
        "Benchmarking against competitors was also performed",
        "A number of options were identified and assessed",
        "Recommendations and next steps are outlined in the following pages"], size=16)
    rows = [("Situation", "Small-business (SMB) customers are $25M of ARR and our fastest-growing segment."),
            ("Complication", "Since the March price change, SMB monthly churn has doubled from 2.0% to 4.0%, putting ~$6M of ARR a year at risk."),
            ("Finding 1", "70% of churned SMB accounts left within 90 days, before finishing setup."),
            ("Finding 2", "Exit surveys cite setup difficulty 3× more often than price."),
            ("Finding 3", "SMB accounts that received guided onboarding churn at 1.5% a month."),
            ("Recommendation", "Approve $1.2M for guided onboarding for all new SMB accounts from Q2.")]
    trs = "".join(f"<tr><td style='padding:6px 14px 6px 0;font-weight:bold;width:130px;vertical-align:top;"
                  f"color:{ACCENT if k == 'Recommendation' else INK}'>{k}</td>"
                  f"<td style='padding:6px 0;font-size:14px;line-height:1.35;border-bottom:1px solid {LIGHT}'>{esc(v)}</td></tr>"
                  for k, v in rows)
    after = good("Fixing small-business onboarding is the fastest way to protect ~$6M of ARR a year",
                 f"<table style='border-collapse:collapse;font-size:13px;margin-top:-14px'>{trs}</table>",
                 "CRM, Jan 2023–Jun 2024; exit survey (n=310); 42 customer interviews", 1)
    return before, after


def slides_05():
    before = bullets_bad("Next Steps", [
        "Explore improvements to the onboarding experience",
        "Consider a pilot with selected customers",
        "Align with key stakeholders",
        "Develop a business case",
        "Report back at a future meeting"], size=18)
    rows = [("Decision", "Approve guided onboarding for all new SMB accounts"),
            ("Investment", "$1.2M (6 onboarding specialists + setup tooling), FY2025"),
            ("Return", "Protects ~$6M of ARR a year; payback in 4.8 months even at half the expected impact"),
            ("Timing", "Hire in Q1, launch in Q2, first churn read-out in Q3"),
            ("Owner", "VP Customer Success"),
            ("Main risk", "Hiring delay. Mitigation: start with existing support staff in 2 regions")]
    trs = "".join(f"<tr><td style='padding:7px 16px 7px 0;font-weight:bold;width:120px;"
                  f"color:{ACCENT if k == 'Decision' else INK}'>{k}</td>"
                  f"<td style='padding:7px 0;font-size:14px;border-bottom:1px solid {LIGHT}'>{esc(v)}</td></tr>"
                  for k, v in rows)
    after = good("Approve $1.2M now to roll out guided onboarding in Q2 and protect ~$6M of ARR",
                 f"<table style='border-collapse:collapse;font-size:13px;width:100%'>{trs}</table>",
                 "Business case model v3, Nov 2024", 5)
    return before, after


def slides_06():
    reg_bad = [("North America", 22.5, False), ("Europe", 16.3, False), ("APAC", 8.5, False)]
    c = columns(reg_bad, 420, 230, lambda v: f"{v:.1f}")
    before = bad("<div style='font:bold 22px Arial;padding:18px 24px'>Revenue grew 18% to $48.2M in FY24</div>"
                 f"<div style='display:flex;gap:20px;padding:0 24px'><div>{c}</div>"
                 "<div style='font:14px Arial;line-height:1.6'>• FY23 revenue: $42.0M<br>• FY24 revenue: $46.9M<br>"
                 "• Total FY24: $48,200,000<br>• Growth led by North America</div></div>"
                 "<div style='position:absolute;bottom:14px;left:24px;font:11px Arial;color:#666'>Regional revenue ($M)</div>")
    reg = [("North America", 22.5, True), ("Europe", 16.3, False), ("APAC", 9.5, False)]
    c2 = columns(reg, 420, 250, lambda v: f"${v:.1f}M")
    side = ("<div class='box hl' style='width:230px'><div class='big hl'>$48.3M</div>"
            "<div class='small'>FY2024 revenue, up 15% from $42.0M in FY2023. North America contributed "
            "47% ($22.5M).</div></div>")
    after = good("FY2024 revenue grew 15% to $48.3M, led by North America",
                 f"<div style='display:flex;gap:40px;align-items:flex-start'>{c2}{side}</div>",
                 "ERP revenue ledger, closed Jan 2025", 2, sub="FY2024 revenue by region, $M (sums to $48.3M)")
    return before, after


def slides_07():
    boxes = "".join(
        f"<div style='flex:1;background:{bg};color:#fff;border-radius:14px;box-shadow:4px 4px 8px #888;"
        f"padding:14px;font-family:{f};text-align:center'><div style='font-size:{s}px;font-weight:bold'>{esc(b)}</div>"
        f"<div style='font-size:11px;margin-top:6px'>{esc(t)}</div></div>"
        for (b, t, _), bg, f, s in zip(Q3_BOXES, ["#e6194b", "#3cb44b", "#f58231"],
                                       ["Georgia", "Verdana", "\"Comic Sans MS\", cursive"], [40, 30, 36]))
    before = bad("<div style='font:italic bold 30px Georgia;text-align:center;padding:20px 30px 4px;color:#4b0082;"
                 "text-shadow:2px 2px #ccc'>Q3 Revenue Grew 12% On Enterprise Wins; SMB Churn Is Now The Main Risk.</div>"
                 f"<div style='display:flex;gap:14px;padding:18px 40px 0 22px'>{boxes}</div>"
                 "<div style='font:15px \"Times New Roman\";text-align:center;padding:22px 40px;color:#333'>"
                 "<u>Implication</u>: FY plan holds if SMB churn returns to 2% by Q1 - onboarding fix proposed on slide 5!!</div>",
                 "background:linear-gradient(135deg,#fffbe6,#e0f7ff)")
    content = three_boxes(Q3_BOXES) + ("<div class='small' style='margin-top:34px;padding:10px 14px;background:#F3F4F6'>"
                                       "<b>Implication:</b> full-year plan holds if SMB churn returns to 2.0% by Q1; "
                                       "an onboarding fix is proposed on slide 5.</div>")
    after = good("Q3 revenue grew 12% on enterprise wins; SMB churn is now the main risk",
                 content, "Finance Q3 close; CRM churn report, Sep 2024", 2)
    return before, after


PAIRS = {
    "charts/01-pie-to-sorted-bar": charts_01,
    "charts/02-spaghetti-to-highlight": charts_02,
    "charts/03-table-to-waterfall": charts_03,
    "charts/04-dual-axis-to-split": charts_04,
    "charts/05-legend-to-variance": charts_05,
    "charts/06-clutter-to-clean": charts_06,
    "slides/01-text-wall-to-insight": slides_01,
    "slides/02-topic-to-action-title": slides_02,
    "slides/03-data-dump-to-one-message": slides_03,
    "slides/04-process-summary-to-pyramid": slides_04,
    "slides/05-vague-next-steps-to-ask": slides_05,
    "slides/06-inconsistent-numbers-fixed": slides_06,
    "slides/07-messy-format-to-board-style": slides_07,
}


def find_chrome():
    for c in [os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chromium-browser")]:
        if c and Path(c).exists():
            return c
    sys.exit("Chrome/Chromium not found. Set CHROME=/path/to/chrome")


def main():
    chrome = find_chrome()
    only = sys.argv[1] if len(sys.argv) > 1 else None
    tmp = Path(tempfile.mkdtemp(prefix="sdq-gallery-"))
    for key, fn in PAIRS.items():
        if only and only.replace("-", "/", 1) not in key:
            continue
        html_path = tmp / (key.replace("/", "_") + ".html")
        html_path.write_text(page(*fn()), encoding="utf-8")
        out = GALLERY / f"{key}.png"
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", "--window-size=1720,530",
                        f"--screenshot={out}", html_path.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("rendered", out.relative_to(ROOT))


if __name__ == "__main__":
    main()

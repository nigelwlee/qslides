#!/usr/bin/env python3
"""Render a slide spec (from an arm's output) next to the original slide.

    python3 maintainer/bench/render_spec.py <deck-id> <arm A|B> <spec-slide-n> <orig-slide-n> [out.png]

The "after" panel is a faithful wireframe of the spec: title, body, callout and source
are rendered as written; the chart is drawn as a labelled placeholder with the
chart spec text (we never fabricate chart data that the model did not supply).
"""
import base64
import re
import sys
from html import escape as esc
from pathlib import Path

BENCH = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCH.parent))
from slidekit import ACCENT, MUTED, ROOT, good, page, screenshot  # noqa: E402

FIELDS = ("title", "so_what", "layout", "body", "chart", "callout", "numbers", "source", "notes")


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


def bullets(text):
    items = [re.sub(r"^[-•*]\s*", "", ln).strip() for ln in text.splitlines() if ln.strip()]
    return [i for i in items if i]


def after_panel(spec, pg):
    parts = []
    body = bullets(spec.get("body", ""))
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

#!/usr/bin/env python3
"""Render a deck of slide specs to one PNG per slide plus an HTML deck.

    python3 render/render_deck.py deck.md [out_dir] [--html-only] [--theme=theme.json]

A theme.json next to the deck (or --theme=) swaps colours, font and corner radius; see render/theme.py.

Stdlib + headless Chrome (set CHROME=/path if it isn't found). The spec is the source of truth:
any tool (PowerPoint, Google Slides, Canva, Copilot) can build the same slide from it by hand.
This renderer is one consumer of the format, used for previews, tests and the gallery.
"""
import sys
from html import escape as esc
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from patterns import CH, CW, GAP, IMG_BASE, PATTERNS, SIDE_W, side, text_rows  # noqa: E402
from slidekit import CSS, INK, MUTED, RED, good, screenshot  # noqa: E402
from spec import SpecError, items, parse_specs, words  # noqa: E402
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


def content(slide):
    slide = v1_upgrade(slide)
    name = ((slide.get("pattern") or "").strip().lower().split() or [""])[0].strip(",;()")  # "chart (column)" -> chart
    fn = PATTERNS.get(name, text_rows)
    if slide.get("side") and slide["side"].strip().lower() not in ("none", "n/a", "-"):
        return (f"<div style='display:flex;gap:{GAP}px'>{fn(slide, CW - SIDE_W - GAP, CH)}"
                f"<div style='border-left:1px solid #E5E7EB;padding-left:{GAP - 8}px'>{side(slide)}</div></div>")
    return fn(slide)


def budget(slide):
    """Live word budget: 30 words of running text, 60 for panels (2-3 linked points, each with its own visual)."""
    return 60 if (slide.get("pattern") or "").strip().lower().startswith("panels") else 30


def sub_line(slide):
    """Subtitle under the title: the chart/visual label + unit, taken from the `visual` 'label:' line if any."""
    lab = next((p[0] for r, p, _ in items(slide.get("visual")) if r == "label"), "")
    return lab


def slide_html(slide, page_no):
    try:
        body = content(slide)
    except (SpecError, ValueError, KeyError, IndexError) as e:
        body = (f"<div style='border:2px dashed {RED};padding:16px;color:{RED};font-size:14px'>"
                f"Not rendered: {esc(str(e))}</div>")
        print(f"  slide {slide['id']}: NOT RENDERED: {e}", file=sys.stderr)
    src = (slide.get("source") or "").removeprefix("Source:").strip()
    return good(slide["title"], body, src, page_no, sub=sub_line(slide))

FIT = """<script>
// Auto-fit, like PowerPoint's 'shrink text on overflow': scale the content area down until it fits.
document.querySelectorAll('.good .c').forEach(c => {
  let s = 1;
  while ((c.scrollHeight > c.clientHeight + 1 || c.scrollWidth > c.clientWidth + 1) && s > 0.6) {
    s -= 0.05; c.style.zoom = s;
  }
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
    slides = parse_specs(src.read_text(encoding="utf-8"))
    IMG_BASE[0] = src.resolve().parent  # image paths in the spec are relative to the deck file
    panels = []
    for i, s in enumerate(slides, 1):
        panel = slide_html(s, s["id"])
        panels.append(panel)
        wc = words(s)
        cap = budget(s)
        flag = f"  ⚠ over the {cap}-word live budget" if wc > cap and not str(s["id"]).startswith("A") else ""
        print(f"slide {s['id']:>3}  pattern={s.get('pattern', '-'):12}  words={wc}{flag}")
        if "--html-only" not in sys.argv:
            screenshot(page_html(panel), str(out / f"slide-{s['id']}.png"), width=800, height=450)
    deck = (f"<!doctype html><html><head><meta charset='utf-8'><title>{esc(src.stem)}</title><style>{slidekit.CSS}"
            " body{background:#E5E7EB} .panel{margin:24px auto} </style></head><body>"
            + "".join(panels) + FIT + "</body></html>")
    (out / "deck.html").write_text(deck, encoding="utf-8")
    print(f"wrote {len(slides)} slides to {out}")


if __name__ == "__main__":
    main()

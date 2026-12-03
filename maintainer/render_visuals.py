#!/usr/bin/env python3
"""Render gallery/visuals/*.md (a '## Before' and an '## After' slide spec each) to one before/after PNG.

    python3 maintainer/render_visuals.py [name-filter]

Both panels are drawn by render/render_deck.py from the specs in the .md, so the gallery doubles as
the renderer's regression set: if a spec stops rendering (or an annotation stops reconciling), it shows.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "render"))
from render_deck import FIT, slide_html  # noqa: E402
from slidekit import page, screenshot  # noqa: E402
from spec import parse_specs, words  # noqa: E402


def block(md, heading):
    part = md.split(f"## {heading}", 1)[1]
    m = re.search(r"```\n(.*?)```", part, re.S)
    return parse_specs(m.group(1))[0]


def main():
    flt = sys.argv[1] if len(sys.argv) > 1 else ""
    for p in sorted((ROOT / "gallery" / "visuals").glob("[0-9]*.md")):
        if flt not in p.name:
            continue
        md = p.read_text(encoding="utf-8")
        before, after = block(md, "Before"), block(md, "After")
        screenshot(page(slide_html(before, ""), slide_html(after, "")).replace("</body>", FIT + "</body>"), str(p.with_suffix(".png")))
        print(f"{p.name:28} before {words(before):3} words → after {words(after):3} words ({after.get('pattern')})")


if __name__ == "__main__":
    main()

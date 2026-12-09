#!/usr/bin/env python3
"""Renderer robustness on real builder output: python3 maintainer/bench/corpus.py <deck.md or dir> ...

Runs every slide of every deck through the renderer's layout code (no screenshots, so it is fast) and counts:
  refused   the slide shows a 'Not rendered' box instead of its picture
  dropped   the renderer drew the slide but ignored part of the spec (a highlight, an annotation, a key)
Prints totals and the failures grouped by cause. Use it before and after any renderer change: the corpus is
what cheap models actually write, which a hand-made test never covers.
"""
import collections
import contextlib
import io
import re
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[2] / "render"
sys.path.insert(0, str(R))
from render_deck import content, layout  # noqa: E402
from spec import SpecError, parse_specs  # noqa: E402


def cause(msg):
    """Group messages that differ only in labels or numbers."""
    m = re.sub(r"'[^']*'", "'…'", msg)
    m = re.sub(r"\([^)]*\)", "(…)", m)
    m = re.sub(r"-?\d[\d.,]*", "N", m)
    return m[:90]


def run(paths):
    files = [f for p in paths for f in (sorted(Path(p).rglob("*.md")) if Path(p).is_dir() else [Path(p)])]
    n_slides, refused, dropped = 0, collections.Counter(), collections.Counter()
    examples = {}
    for f in files:
        try:
            slides = parse_specs(f.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            refused[cause("deck unparsed: " + str(e))] += 1
            continue
        for s in slides:
            n_slides += 1
            err = io.StringIO()
            try:
                with contextlib.redirect_stderr(err):
                    content(s, layout(s)[1])
            except (SpecError, ValueError, KeyError, IndexError, TypeError, ZeroDivisionError) as e:
                c = f"{type(e).__name__}: {cause(str(e))}"
                refused[c] += 1
                examples.setdefault(c, f"{f.name} slide {s['id']}: {str(e)[:120]}")
            for ln in err.getvalue().splitlines():
                if ln.strip():
                    c = cause(ln.strip())
                    dropped[c] += 1
                    examples.setdefault(c, f"{f.name} slide {s['id']}: {ln.strip()[:120]}")
    print(f"{len(files)} decks, {n_slides} slides: {sum(refused.values())} refused, {sum(dropped.values())} with part dropped")
    for name, cnt in (("REFUSED", refused), ("DROPPED", dropped)):
        for c, k in cnt.most_common():
            print(f"  {name} {k:3}  {c}\n             e.g. {examples.get(c, '')}")
    return n_slides, refused, dropped


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    run(sys.argv[1:])

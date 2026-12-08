#!/usr/bin/env python3
"""Render a bench build for a blind judge, with the deck's source images where the spec expects them.

    python3 maintainer/bench/render_for_judge.py <deck-id> <spec.md> <out_dir>

Builders see images as `<deck-id>/slide-N.png` (see clean-run.sh), and specs that reuse a source image
point there. The renderer resolves image paths from the spec's folder, so this copies the deck's
`runs/<deck-id>/slide-*.png` into `<spec folder>/<deck-id>/` first. Without it, a correct image
reference renders as a placeholder and the judge marks the build down for our harness's mistake
(bench v7, GAO and PV decks). Prints any slide the renderer could not draw.
"""
import shutil
import subprocess
import sys
from pathlib import Path

BENCH = Path(__file__).resolve().parent
ROOT = BENCH.parent.parent


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    deck_id, spec, out = sys.argv[1], Path(sys.argv[2]).resolve(), Path(sys.argv[3])
    src = BENCH / "runs" / deck_id
    pngs = sorted(src.glob("slide-*.png"))
    if not pngs:
        sys.exit(f"no source images in {src}")
    dest = spec.parent / deck_id
    dest.mkdir(exist_ok=True)
    for p in pngs:
        shutil.copy(p, dest / p.name)
    r = subprocess.run([sys.executable, str(ROOT / "render" / "render_deck.py"), str(spec), str(out)],
                       capture_output=True, text=True)
    problems = [ln.strip() for ln in r.stderr.splitlines() if "NOT RENDERED" in ln or "IMAGE MISSING" in ln]
    print(f"{deck_id}: {r.stdout.strip().splitlines()[-1] if r.stdout.strip() else 'no output'}")
    for ln in problems:
        print("  " + ln)
    sys.exit(r.returncode or (1 if problems else 0))


if __name__ == "__main__":
    main()

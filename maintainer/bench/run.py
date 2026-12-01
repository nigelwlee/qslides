#!/usr/bin/env python3
"""Real-world before/after bench (maintainer-only). Needs poppler (pdftotext, pdftoppm).

    python3 maintainer/bench/run.py extract            # all decks in manifest.json
    python3 maintainer/bench/run.py extract <id>
    python3 maintainer/bench/run.py prompts <id>       # print the arm A / arm B prompts

Decks are downloaded by hand (see manifest.json `url`) into maintainer/bench/decks/
(gitignored). Outputs go to maintainer/bench/runs/<id>/:
    slide-<n>.txt / slide-<n>.png   original slide text and image ("before")
    input.md                        the deck as the model sees it
    A.md / B.md                     model outputs (written by the runner agent)
"""
import json
import subprocess
import sys
from pathlib import Path

BENCH = Path(__file__).resolve().parent
ROOT = BENCH.parent.parent
MANIFEST = json.loads((BENCH / "manifest.json").read_text(encoding="utf-8"))

TASK = ("Improve this deck so it is board-ready. Output one block per slide. "
        "Do not invent data: if something is missing, write [DATA NEEDED: ...].")


def deck(deck_id):
    for d in MANIFEST:
        if d["id"] == deck_id:
            return d
    sys.exit(f"unknown deck id: {deck_id}")


def extract(d):
    pdf = BENCH / "decks" / d["file"]
    if not pdf.exists():
        print(f"skip {d['id']}: {pdf.name} not downloaded ({d['url']})")
        return
    out = BENCH / "runs" / d["id"]
    out.mkdir(parents=True, exist_ok=True)
    parts = [f"# Deck: {d['title']}", f"Source: {d['source']}", ""]
    for i, p in enumerate(d["pages_used"], 1):
        txt = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", str(pdf), "-"],
                             capture_output=True, text=True, check=True).stdout
        txt = "\n".join(line.rstrip() for line in txt.splitlines() if line.strip())
        (out / f"slide-{i}.txt").write_text(txt, encoding="utf-8")
        subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-png", "-r", "60", "-singlefile",
                        str(pdf), str(out / f"slide-{i}")], check=True)
        parts += [f"## Slide {i} (original page {p})", "```", txt or "(no extractable text: see image)", "```",
                  f"Image: {(out / f'slide-{i}.png').relative_to(ROOT)}", ""]
    (out / "input.md").write_text("\n".join(parts), encoding="utf-8")
    print(f"extracted {d['id']}: {len(d['pages_used'])} slides → {out.relative_to(ROOT)}")


def prompts(d):
    inp = (BENCH / "runs" / d["id"] / "input.md").relative_to(ROOT)
    a = f"Read {inp} (and the slide images it lists). {TASK}"
    b = f"Read QUARTERMASTER.md and follow its process. Then read {inp} (and the slide images it lists). {TASK}"
    print("ARM A:", a, "\n\nARM B:", b)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "extract"
    ids = sys.argv[2:] or [d["id"] for d in MANIFEST]
    for i in ids:
        {"extract": extract, "prompts": prompts}[cmd](deck(i))

"""Vault ingest: split a deck PDF into page images and page text for screening.

    python3 maintainer/vault/ingest.py <deck.pdf> <out_dir> [--dpi=110] [--pages=53-76]

Writes <out_dir>/page-NN.png, page-NN.txt and pages.json [{page, png, txt, words, kind}].
kind (free pre-filter, so screening only pays for pages that could be strong):
  divider    cover, contents, agenda or section pages (few words, or a contents list)
  text-wall  over 250 words: prose, not an exhibit
  duplicate  the same text as an earlier page (repeated headers, build-up animations)
  slide      everything else; only these are screened
Source pages stay wherever <out_dir> is: keep it outside the repo for copyrighted decks.
"""
import json
import re
import subprocess
import sys
from pathlib import Path


def kind(text, page, first, seen):
    words = len(text.split())
    if page == first or words < 25 or re.match(r"\s*(contents|agenda)\b", text, re.I):
        return "divider"
    if words > 250:
        return "text-wall"
    key = " ".join(text.split())[:400]
    if key in seen:
        return "duplicate"
    seen.add(key)
    return "slide"


def main(pdf, out, dpi=110, rng=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    lo, hi = rng or (1, n)
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-f", str(lo), "-l", str(hi), pdf, str(out / "p")], check=True)
    pages, seen = [], set()
    for i in range(lo, hi + 1):
        src = next(out.glob(f"p-{i:0{len(str(n))}d}.png"))
        png = out / f"page-{i:02d}.png"
        src.rename(png)
        txt = subprocess.run(["pdftotext", "-layout", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout
        (out / f"page-{i:02d}.txt").write_text(txt, encoding="utf-8")
        pages.append({"page": i, "png": png.name, "txt": f"page-{i:02d}.txt", "words": len(txt.split()), "kind": kind(txt, i, lo, seen)})
    (out / "pages.json").write_text(json.dumps(pages, indent=1), encoding="utf-8")
    c = {k: sum(p["kind"] == k for p in pages) for k in ("slide", "divider", "text-wall", "duplicate")}
    print(f"{len(pages)} pages: " + ", ".join(f"{v} {k}" for k, v in c.items()))


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 2:
        sys.exit(__doc__)
    dpi = next((int(x.split("=")[1]) for x in sys.argv if x.startswith("--dpi=")), 110)
    rng = next((tuple(int(v) for v in x.split("=")[1].split("-")) for x in sys.argv if x.startswith("--pages=")), None)
    main(a[0], a[1], dpi, rng)

"""Vault ingest: split a deck PDF into page images and page text for screening.

    python3 maintainer/vault/ingest.py <deck.pdf> <out_dir> [--dpi=110]

Writes <out_dir>/page-NN.png, page-NN.txt and pages.json [{page, png, txt, words, kind}].
kind is 'divider' for cover/contents/section pages (few words, or a contents list), else 'slide'.
Source pages stay wherever <out_dir> is: keep it outside the repo for copyrighted decks.
"""
import json
import re
import subprocess
import sys
from pathlib import Path


def kind(text, page):
    words = len(text.split())
    if page == 1 or words < 25 or re.match(r"\s*(contents|agenda)\b", text, re.I):
        return "divider"
    return "slide"


def main(pdf, out, dpi=110):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    subprocess.run(["pdftoppm", "-png", "-r", str(dpi), pdf, str(out / "p")], check=True)
    pages = []
    for i in range(1, n + 1):
        src = next(out.glob(f"p-{i:0{len(str(n))}d}.png"))
        png = out / f"page-{i:02d}.png"
        src.rename(png)
        txt = subprocess.run(["pdftotext", "-layout", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout
        (out / f"page-{i:02d}.txt").write_text(txt, encoding="utf-8")
        pages.append({"page": i, "png": png.name, "txt": f"page-{i:02d}.txt", "words": len(txt.split()), "kind": kind(txt, i)})
    (out / "pages.json").write_text(json.dumps(pages, indent=1), encoding="utf-8")
    print(f"{n} pages: {sum(p['kind'] == 'slide' for p in pages)} slides, {sum(p['kind'] == 'divider' for p in pages)} dividers")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 2:
        sys.exit(__doc__)
    dpi = next((int(x.split("=")[1]) for x in sys.argv if x.startswith("--dpi=")), 110)
    main(a[0], a[1], dpi)

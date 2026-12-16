#!/usr/bin/env python3
"""One command for the build loop: render, lint, story check and (with a source) number trace, in one go.

    python3 render/check_slides.py deck.md [out_dir] [--source=source.md] [--theme=theme.json] [--full]

Prints only what still needs work: word-budget warnings, every `fix` and `blocking` row from lint_slides.py,
check_story.py and trace_numbers.py, and one last line, `ALL CLEAR` or `TO FIX: n rows`. Polish rows are
counted, not printed (run lint_slides.py on its own to see them).

The PNGs are previews at 1200x675 (`--scale=1.5`), enough to look at and cheaper for a model to read. A slide that
names a vault recipe gets a two-up preview (`slide-N.png`): the slide large on the left, the recipe's picture small
on the right, so one look shows whether the slide kept the recipe's look. `--full` renders the final 1600x900 PNGs,
single (and passes `--pptx` through if given).

Why: builders used to run render, lint and the story check as separate steps, round after round. Each step is
a model turn that re-reads the whole context, so one command per round is most of the cost saving.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(args):
    p = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    return p.returncode, p.stdout + p.stderr


def rows_of(out, keep=("fix", "blocking")):
    rows, polish = [], 0
    for ln in out.splitlines():
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) >= 7 and ln.lstrip().startswith("|") and cells[0] not in ("id", "----", "---"):
            if cells[3] in keep:
                rows.append(ln.strip())
            elif cells[3] == "polish":
                polish += 1
    return rows, polish


def group(rows):
    """Rows that share checker, slide, rule and fix (e.g. 40 labels under 10px after an auto-shrink) print once."""
    import re
    seen, order = {}, []
    for ln in rows:
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        k = (c[1], c[2], c[4], re.sub(r"[\d.]+", "#", c[6]))
        if k not in seen:
            seen[k] = [c, []]
            order.append(k)
        seen[k][1].append(c[5])
    out = []
    for k in order:
        c, quotes = seen[k]
        if len(quotes) > 1:
            c = c[:5] + [f"x{len(quotes)}: " + "; ".join(q[:30] for q in quotes[:4]) + ("; ..." if len(quotes) > 4 else "")] + c[6:]
        out.append("| " + " | ".join(c) + " |")
    return out


def two_up(png, recipe_png, rid):
    """Overwrite a preview with the slide (960x540) beside its recipe picture (480x270): one image, about the same
    size to read as the single preview, so the builder compares as it already looks. PIL if present, else Chrome."""
    try:
        from PIL import Image, ImageDraw
        sl = Image.open(png).convert("RGB").resize((960, 540))
        rc = Image.open(recipe_png).convert("RGB").resize((464, 261))
        im = Image.new("RGB", (1440, 540), "white")
        im.paste(sl, (0, 0))
        im.paste(rc, (968, 34))
        d = ImageDraw.Draw(im)
        try:
            from PIL import ImageFont
            f = ImageFont.load_default(size=16)
        except (TypeError, OSError):
            f = None
        d.rectangle([960, 0, 961, 540], fill=(200, 200, 200))
        d.text((968, 10), f"Recipe: {rid}"[:60], fill=(60, 60, 60), font=f)
        d.text((968, 304), "Keep its look; change only the content.", fill=(60, 60, 60), font=f)
        im.save(png)
        return True
    except ImportError:
        pass
    try:
        import slidekit
        html = (f"<body style='margin:0;display:flex;font:12px Arial;color:#444'><img src='{Path(png).resolve().as_uri()}' "
                f"style='width:960px;height:540px'><div style='padding:12px 8px;border-left:2px solid #ccc'>Recipe: {rid}"
                f"<br><img src='{Path(recipe_png).resolve().as_uri()}' style='width:464px;margin:8px 0'><br>Keep its look; "
                "change only the content.</div></body>")
        slidekit.screenshot(html, str(png) + ".tmp.png", width=1440, height=540, scale=1)
        Path(str(png) + ".tmp.png").replace(png)
        return True
    except Exception:
        return False


def recipe_previews(deck, out):
    """Two-up previews for the slides that name a vault recipe with a picture."""
    sys.path.insert(0, str(HERE))
    from spec import parse_specs
    recipes = HERE.parent / "vault" / "recipes"
    n = 0
    for s in parse_specs(deck.read_text(encoding="utf-8")):
        rid = ((s.get("recipe") or "").split() or [""])[0]
        png, rpng = out / f"slide-{s['id']}.png", recipes / f"{rid}.png"
        if rid and rid != "none" and png.exists() and rpng.exists() and two_up(png, rpng, rid):
            n += 1
    return n


def main(argv):
    pos = [a for a in argv[1:] if not a.startswith("--")]
    if not pos:
        print(__doc__)
        return 2
    deck = Path(pos[0])
    out = Path(pos[1]) if len(pos) > 1 else deck.with_suffix("")
    opts = [a for a in argv[1:] if a.startswith("--theme=")]
    source = next((a.split("=", 1)[1] for a in argv[1:] if a.startswith("--source=")), None)
    full = "--full" in argv
    stage = next((Path(a.split("=", 1)[1]) for a in argv[1:] if a.startswith("--stage=")), None)

    rflags = opts + ([] if full else ["--scale=1.5"]) + (["--pptx"] if "--pptx" in argv else [])
    code, rout = run([HERE / "render_deck.py", deck, out, *rflags])
    notes = [ln for ln in rout.splitlines() if any(k in ln for k in ("⚠", "Not rendered", "IMAGE MISSING", "HIGHLIGHT IGNORED",
                                                                         "Error", "Traceback", "theme:"))]
    if code:
        print(rout[-3000:])
        print("RENDER FAILED: fix the spec and run again")
        verdict(stage, "fail: the deck did not render", [])
        return 1
    todo, polish = [], 0
    for name, args in (("lint", [HERE / "lint_slides.py", deck, *opts]),
                       ("story", [HERE / "check_story.py", deck]),
                       ("trace", [HERE / "trace_numbers.py", source, deck] if source else None)):
        if not args:
            continue
        _, o = run(args)
        r, p = rows_of(o)
        todo += r
        polish += p
        if not r and "Traceback" in o:
            todo.append(f"| - | {name} | - | fix | checker crashed | {o.strip().splitlines()[-1][:120]} | report it; check by eye |")
    pngs = sorted(out.glob("slide-*.png"))
    paired = 0 if full else recipe_previews(deck, out)
    print(f"rendered {len(pngs)} slide(s) to {out}" + ("" if full else " (preview size)")
          + (f"; {paired} shown beside their recipe: open each once and keep the recipe's look" if paired else ""))
    for n in notes:
        print(n)
    shown = group(todo)
    if shown:
        print("| id | checker | slide | severity | rule | quote | fix |\n|---|---|---|---|---|---|---|")
        print("\n".join(shown))
    words = sum("⚠ over the" in n for n in notes)
    left = len(shown) + words
    print(f"{'ALL CLEAR' if not left else f'TO FIX: {left} issue(s)'}"
          f"  ({len(todo)} checker rows, word budget {words}; {polish} polish rows not shown)")
    verdict(stage, "pass" if not left else f"fail: {left} issue(s) left to fix", shown)
    return 1 if left else 0


def verdict(stage, first, rows):
    """--stage=DIR: write DIR/check.md, first line 'pass' or 'fail: <why>', then what is left (the run's state on disk)."""
    if not stage:
        return
    stage.mkdir(parents=True, exist_ok=True)
    body = ("\n| id | checker | slide | severity | rule | quote | fix |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows)
            if rows else "")
    (stage / "check.md").write_text(first + "\n\nWritten by render/check_slides.py. A reviewer step may add its "
                                    "verdict below; a fail stops the run.\n" + body + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main(sys.argv))

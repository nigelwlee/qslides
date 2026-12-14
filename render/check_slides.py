#!/usr/bin/env python3
"""One command for the build loop: render, lint, story check and (with a source) number trace, in one go.

    python3 render/check_slides.py deck.md [out_dir] [--source=source.md] [--theme=theme.json] [--full]

Prints only what still needs work: word-budget warnings, every `fix` and `blocking` row from lint_slides.py,
check_story.py and trace_numbers.py, and one last line, `ALL CLEAR` or `TO FIX: n rows`. Polish rows are
counted, not printed (run lint_slides.py on its own to see them).

The PNGs are previews at 1200x675 (`--scale=1.5`), enough to look at and cheaper for a model to read.
`--full` renders the final 1600x900 PNGs (and passes `--pptx` through if given).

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

    rflags = opts + ([] if full else ["--scale=1.5"]) + (["--pptx"] if "--pptx" in argv else [])
    code, rout = run([HERE / "render_deck.py", deck, out, *rflags])
    notes = [ln for ln in rout.splitlines() if any(k in ln for k in ("⚠", "Not rendered", "IMAGE MISSING", "HIGHLIGHT IGNORED",
                                                                         "Error", "Traceback", "theme:"))]
    if code:
        print(rout[-3000:])
        print("RENDER FAILED: fix the spec and run again")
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
    print(f"rendered {len(pngs)} slide(s) to {out}" + ("" if full else " (preview size)"))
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
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

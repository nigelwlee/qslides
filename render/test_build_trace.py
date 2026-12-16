#!/usr/bin/env python3
"""Tests for trace.py (build traces) and check_slides.py row grouping: python3 render/test_build_trace.py"""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import trace as T  # noqa: E402
import check_slides as C  # noqa: E402

fails = []


def ok(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


def ev(kind, block, t):
    return {"type": kind, "timestamp": f"2026-12-14T10:00:{t:02d}Z", "message": {"content": [block]}}


LINT = "CHECK lint: FAIL\n| L1 | lint | 1 | fix | L4 overflow | shrunk | cut words |\n| L2 | lint | 1 | polish | L12 | x | y |"
log = [
    {"type": "system", "subtype": "init", "model": "sonnet", "session_id": "s"},
    ev("assistant", {"type": "tool_use", "id": "a", "name": "Read", "input": {"file_path": "QUARTERMASTER.md"}}, 1),
    ev("user", {"type": "tool_result", "tool_use_id": "a", "content": "card"}, 2),
    ev("assistant", {"type": "tool_use", "id": "b", "name": "Read", "input": {"file_path": "vault/recipes/flow-chevrons.md"}}, 3),
    ev("user", {"type": "tool_result", "tool_use_id": "b", "content": "recipe"}, 4),
    ev("assistant", {"type": "tool_use", "id": "c", "name": "Write", "input": {"file_path": "out/deck.md", "content": "recipe: none (closest flow-chevrons): x\ntitle: A"}}, 5),
    ev("user", {"type": "tool_result", "tool_use_id": "c", "content": "ok"}, 6),
    ev("assistant", {"type": "tool_use", "id": "d", "name": "Edit", "input": {"file_path": "out/deck.md", "old_string": "title: A", "new_string": "title: B"}}, 7),
    ev("user", {"type": "tool_result", "tool_use_id": "d", "content": "ok"}, 8),
    ev("assistant", {"type": "tool_use", "id": "e", "name": "Bash", "input": {"command": "python3 render/render_deck.py out/deck.md out && python3 render/lint_slides.py out/deck.md"}}, 9),
    ev("user", {"type": "tool_result", "tool_use_id": "e", "content": LINT, "is_error": True}, 12),
    ev("assistant", {"type": "tool_use", "id": "f", "name": "Bash", "input": {"command": "sed -i '' s/a/b/ out/deck.md"}}, 13),
    {"type": "system", "subtype": "permission_denied", "tool_use_id": "f", "message": "sed command requires approval"},
    ev("user", {"type": "tool_result", "tool_use_id": "f", "content": "denied", "is_error": True}, 14),
    {"type": "result", "total_cost_usd": 0.2, "num_turns": 6, "duration_ms": 14000},
]
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "log.jsonl"
    p.write_text("\n".join(json.dumps(x) for x in log), encoding="utf-8")
    tr = T.parse(p)
    stages = [s["stage"] for s in tr["steps"]]
    ok(stages[:4] == ["read pack", "read recipe", "write spec", "write spec"], f"stages classified: {stages}")
    ok(tr["specs"][-1]["text"].endswith("title: B"), "spec versions rebuilt from Write + Edit")
    ok(tr["steps"][4]["dur"] == 3.0, "step duration from timestamps")
    an = T.analyse(tr)
    flags = [k for k, _ in an["flags"]]
    ok(an["lint_runs"] == [1] and an["renders"] == 1, "compound render+lint command counted as both")
    ok("permission denied" in flags and "open lint rows" in flags, f"flags: {flags}")
    ok("recipe rejected" in flags, "read recipe then 'none (closest …)' is flagged as rejected")
    data = T.write_trace(p, Path(d) / "t")
    ok((Path(d) / "t" / "trace.html").exists() and data["meta"]["cost"] == 0.2, "trace.html and trace.json written")

rows = [f"| L{i} | lint | 1 | fix | L2 type size | label {i} | {6 + i / 10}px is under 10px |" for i in range(5)]
g = C.group(rows + ["| S1 | story | 1 | fix | S6 | q | f |"])
ok(len(g) == 2 and "x5:" in g[0], "check_slides groups repeated rows")
ok(C.rows_of(LINT) == ([LINT.splitlines()[1]], 1), "check_slides keeps fix rows and counts polish")

# a build that names a recipe and runs check_slides must open a preview afterwards (it shows the recipe beside the slide)
def _run(after_read):
    lg = [{"type": "system", "subtype": "init", "model": "sonnet", "session_id": "s"},
          ev("assistant", {"type": "tool_use", "id": "a", "name": "Write", "input": {"file_path": "out/deck.md", "content": "recipe: flow-chevrons\ntitle: A"}}, 1),
          ev("user", {"type": "tool_result", "tool_use_id": "a", "content": "ok"}, 2),
          ev("assistant", {"type": "tool_use", "id": "b", "name": "Bash", "input": {"command": "python3 render/check_slides.py out/deck.md out/chk"}}, 3),
          ev("user", {"type": "tool_result", "tool_use_id": "b", "content": "ALL CLEAR"}, 4)]
    if after_read:
        lg += [ev("assistant", {"type": "tool_use", "id": "c", "name": "Read", "input": {"file_path": "out/chk/slide-1.png"}}, 5),
               ev("user", {"type": "tool_result", "tool_use_id": "c", "content": "img"}, 6)]
    with tempfile.TemporaryDirectory() as d:
        q = Path(d) / "log.jsonl"
        q.write_text("\n".join(json.dumps(x) for x in lg), encoding="utf-8")
        return [k for k, _ in T.analyse(T.parse(q))["flags"]]
ok("recipe previews never opened" in _run(False), "trace: named a recipe, never opened a preview after check_slides")
ok("recipe previews never opened" not in _run(True), "trace: opening a preview after check_slides clears the flag")

# check_slides: a recipe slide's preview becomes slide + recipe side by side; recipe: none stays single
import shutil, subprocess  # noqa: E401,E402
with tempfile.TemporaryDirectory() as d:
    shutil.copy(Path(__file__).resolve().parent.parent / "vault" / "recipes" / "flow-chevrons.png", Path(d) / "slide-1.png")
    shutil.copy(Path(__file__).resolve().parent.parent / "vault" / "recipes" / "flow-chevrons.png", Path(d) / "slide-2.png")
    (Path(d) / "deck.md").write_text("### Slide 1\ntitle: A\nrecipe: flow-chevrons\n\n### Slide 2\ntitle: B\nrecipe: none (closest flow-chevrons): x\n")
    n = C.recipe_previews(Path(d) / "deck.md", Path(d))
    try:
        from PIL import Image
        sizes = [Image.open(Path(d) / f"slide-{i}.png").size for i in (1, 2)]
        ok(n == 1 and sizes[0] == (1440, 540) and sizes[1] == (1600, 900), f"check_slides: recipe slide two-up, none single ({n}, {sizes})")
    except ImportError:
        ok(n in (0, 1), "check_slides: two-up preview (no PIL: Chrome path)")

print("ALL PASS" if not fails else f"{len(fails)} FAILED")
sys.exit(1 if fails else 0)

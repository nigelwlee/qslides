#!/usr/bin/env python3
"""Layout test: the step folders work as a map. python3 render/test_layout.py

- every path a step file, AGENTS.md, CONTEXT.md or _shared/rules.md names exists (links and `backticked` paths);
- each step's own reading (its CONTEXT.md + _shared/rules.md) stays under ~8,000 tokens;
- AGENTS.md stays a short map (under 60 lines);
- QUARTERMASTER.md is up to date with the step files (render/build_card.py --check).
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
fails = 0


def ok(cond, msg):
    global fails
    print(("PASS " if cond else "FAIL ") + msg)
    fails += not cond


MAPS = [ROOT / "AGENTS.md", ROOT / "CONTEXT.md", ROOT / "_shared" / "rules.md"] + sorted((ROOT / "stages").glob("*/CONTEXT.md"))
RUN = ("deck-run/", "source.md", "deck-lessons.md", "deck.md", "out/", "deck.pptx", "brief.md", "storyline.md",
       "findings.md", "notes.md", "check.md", "handoff.md")  # files a run makes in the user's project, not pack files


def named_paths(text):
    """Pack paths a map names: markdown links and `backticked` paths with a / or a known extension."""
    out = set(re.findall(r"\]\(([^)#\s]+)\)", text))
    for t in re.findall(r"`([^`\s]+)`", text):
        if "/" in t or re.search(r"\.(md|py|json)$", t):
            out.add(t)
    return {p for p in out if not p.startswith(("http", "deck-run")) and not any(p.startswith(r) or p == r for r in RUN)
            and not re.search(r"[<>*{}]|NN_|\.\.\.|…", p)}


for m in MAPS:
    ok(m.exists(), f"{m.relative_to(ROOT)} exists")
    if not m.exists():
        continue
    missing = [p for p in sorted(named_paths(m.read_text(encoding="utf-8")))
               if not any(c.exists() for c in (ROOT / p, m.parent / p, ROOT / "render" / p))]
    ok(not missing, f"{m.relative_to(ROOT)}: every named path exists" + (f" (missing: {', '.join(missing)})" if missing else ""))

rules = len((ROOT / "_shared" / "rules.md").read_text(encoding="utf-8").split())
for c in sorted((ROOT / "stages").glob("*/CONTEXT.md")):
    tok = int((len(c.read_text(encoding="utf-8").split()) + rules) * 1.4)
    ok(tok < 8000, f"{c.parent.name}: its own reading is ~{tok} tokens (under 8,000)")
    t = c.read_text(encoding="utf-8")
    ok(all(h in t for h in ("## Inputs", "Do NOT load", "## Outputs", "## Check", "## Process")),
       f"{c.parent.name}: the contract has Inputs, Do NOT load, Outputs, Check, Process")

steps = sorted((ROOT / "stages").glob("*/CONTEXT.md"))
for i, c in enumerate(steps):
    t = c.read_text(encoding="utf-8")
    ok(f"deck-run/{c.parent.name}/handoff.md" in t, f"{c.parent.name}: saves its own hand-off note")
    if i:
        ok(f"deck-run/{steps[i-1].parent.name}/handoff.md" in t, f"{c.parent.name}: starts from the previous step's hand-off note")
    ok("other steps' `CONTEXT.md`" in t, f"{c.parent.name}: says not to load other steps' instructions")

ok(len((ROOT / "AGENTS.md").read_text(encoding="utf-8").splitlines()) < 60, "AGENTS.md is a short map (under 60 lines)")
r = subprocess.run([sys.executable, str(ROOT / "render" / "build_card.py"), "--check"], capture_output=True, text=True)
ok(r.returncode == 0, "QUARTERMASTER.md is generated from the step files and up to date")

print("ALL PASS" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""Maintainer checks: token budgets, frontmatter, links, title length, llms.txt coverage.

    python3 maintainer/build_check.py

Tokens are estimated as characters / 4 (no tokenizer dependency).
Exits non-zero if any check fails.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE_BUDGET, FILE_BUDGET = 4500, 1500
errors, rows = [], []


def tokens(p):
    return len(p.read_text(encoding="utf-8")) // 4


def frontmatter(p):
    m = re.match(r"^---\n(.*?)\n---\n", p.read_text(encoding="utf-8"), re.S)
    if not m:
        return None
    return dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M))


# 1. Token budgets
core = ROOT / "QUARTERMASTER.md"
rows.append(("QUARTERMASTER.md", tokens(core), CORE_BUDGET))
for p in sorted(list((ROOT / "skills").glob("*/SKILL.md")) + list((ROOT / "agents").glob("*.md"))):
    rows.append((str(p.relative_to(ROOT)), tokens(p), FILE_BUDGET))
for name, t, b in rows:
    if t > b:
        errors.append(f"budget: {name} ~{t} tokens > {b}")

# 2. Frontmatter (Agent Skills: name ≤64 chars matching folder; description ≤1024 chars)
for p in (ROOT / "skills").glob("*/SKILL.md"):
    fm = frontmatter(p)
    if not fm or "name" not in fm or "description" not in fm:
        errors.append(f"frontmatter: {p.relative_to(ROOT)} missing name/description")
        continue
    if fm["name"] != p.parent.name:
        errors.append(f"frontmatter: {p.relative_to(ROOT)} name '{fm['name']}' != folder '{p.parent.name}'")
    if len(fm["name"]) > 64 or len(fm["description"]) > 1024:
        errors.append(f"frontmatter: {p.relative_to(ROOT)} name/description too long")
for p in (ROOT / "agents").glob("*.md"):
    fm = frontmatter(p)
    if not fm or "name" not in fm or "description" not in fm:
        errors.append(f"frontmatter: {p.relative_to(ROOT)} missing name/description")

# 3. Relative links and images resolve
md_files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
for p in md_files:
    for target in re.findall(r"\]\(([^)\s]+)\)", p.read_text(encoding="utf-8")):
        if target.startswith(("http", "#", "mailto:")):
            continue
        if not (p.parent / target.split("#")[0]).exists():
            errors.append(f"link: {p.relative_to(ROOT)} → {target} not found")

# 4. Gallery "after" titles and the core card examples obey the ≤15-word rule
for p in (ROOT / "gallery").glob("*/*.md"):
    text = p.read_text(encoding="utf-8")
    after = text.split("## After", 1)[-1]
    m = re.search(r"^title:\s+(.+)$", after, re.M)
    if m and len(m.group(1).split()) > 15:
        errors.append(f"title: {p.relative_to(ROOT)} after-title has {len(m.group(1).split())} words (>15)")
for line in (ROOT / "gallery" / "titles.md").read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.split("|")]
    if len(cells) > 5 and cells[1].isdigit() and len(cells[4].split()) > 15:
        errors.append(f"title: gallery/titles.md #{cells[1]} has {len(cells[4].split())} words (>15)")

# 5. Every gallery image exists for every pair, and llms.txt lists every Markdown file
for p in (ROOT / "gallery").glob("*/*.md"):
    if p.name != "README.md" and not p.with_suffix(".png").exists():
        errors.append(f"gallery: missing image for {p.relative_to(ROOT)}")
llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
for p in md_files:
    rel = str(p.relative_to(ROOT))
    if rel.startswith("maintainer/"):
        continue
    if rel not in llms:
        errors.append(f"llms.txt: {rel} not listed")

# Report
print(f"{'file':45} {'~tokens':>8} {'budget':>7}")
for name, t, b in rows:
    print(f"{name:45} {t:>8} {b:>7}{'  ✗' if t > b else ''}")
print()
if errors:
    print("FAIL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("PASS: all checks")

"""Vault screen: score every slide page of an ingested deck with an AI judge.

    python3 maintainer/vault/screen.py <ingest_dir> [--model=sonnet] [--jobs=6] [--taste=taste.md] [--pages=3,7,9]

Reads pages.json from ingest.py, judges each 'slide' page with screen-prompt.md, writes screen.json
(one record per page, plus cost) and prints a summary. Divider pages are skipped.
"""
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PROMPT = (Path(__file__).parent / "screen-prompt.md").read_text(encoding="utf-8")


TASTE = ""  # the owner's taste profile from the slide hunt (maintainer/vault/hunt.py), appended when given


def judge(d, p, model):
    pr = PROMPT.replace("{png}", p["png"]).replace("{txt}", p["txt"]) + TASTE + f"\n\nThis is page {p['page']}."
    r = subprocess.run(["claude", "-p", "--model", model, "--tools", "Read", "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}',
                        "--no-session-persistence", "--output-format", "json", pr], cwd=d, capture_output=True, text=True,
                       stdin=subprocess.DEVNULL)
    try:
        out = json.loads(r.stdout)
        m = re.search(r"\{.*\}", out["result"], re.S)
        rec = json.loads(m.group(0))
        rec["page"], rec["png"], rec["cost"] = p["page"], p["png"], out.get("total_cost_usd", 0)
        rec["total"] = sum(rec.get(k, 0) for k in ("proof", "focus", "labels", "clean", "reuse"))
        return rec
    except Exception as e:  # keep going; a failed page is marked, not guessed
        return {"page": p["page"], "png": p["png"], "verdict": "ERROR", "error": str(e)[:200]}


def main(d, model="sonnet", jobs=6, only=None):
    d = Path(d)
    pages = [p for p in json.loads((d / "pages.json").read_text()) if (p["page"] in only if only else p["kind"] == "slide")]
    with ThreadPoolExecutor(jobs) as ex:
        recs = list(ex.map(lambda p: judge(d, p, model), pages))
    if only and (d / "screen.json").exists():  # screening more pages of a deck adds to its record, never replaces it
        old = [r for r in json.loads((d / "screen.json").read_text()) if r["page"] not in only]
        recs = old + recs
    recs.sort(key=lambda r: r["page"])
    (d / "screen.json").write_text(json.dumps(recs, indent=1, ensure_ascii=False), encoding="utf-8")
    cost = sum(r.get("cost", 0) for r in recs)
    for v in ("STRONG", "OK", "WEAK", "ERROR"):
        ps = [r["page"] for r in recs if r["verdict"] == v]
        print(f"{v:6} {len(ps):2}  {ps}")
    print(f"cost ${cost:.2f}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 1:
        sys.exit(__doc__)
    kw = {k: v for k, v in (x[2:].split("=", 1) for x in sys.argv[1:] if x.startswith("--"))}
    if kw.get("taste"):
        TASTE = "\n\n## The owner's taste (from slides they kept and skipped; weigh it)\n" + Path(kw["taste"]).read_text(encoding="utf-8")
    only = {int(x) for x in kw["pages"].split(",")} if kw.get("pages") else None
    main(a[0], kw.get("model", "sonnet"), int(kw.get("jobs", 6)), only)

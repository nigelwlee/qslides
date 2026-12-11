"""Slide hunt: find strong slides in public decks, send ~30 a round to the owner's phone, keep what they pick.

    python3 maintainer/vault/hunt.py add <url> --query="<search terms>" --cat=<category>   # a PDF found by search
    python3 maintainer/vault/hunt.py fetch [--max=6]        # download new PDFs, split them into pages
    python3 maintainer/vault/hunt.py screen [--max=6] [--decks=4] # AI-score likely exhibit and diagram pages, with the taste profile
    python3 maintainer/vault/hunt.py rescreen [--max=50]    # backfill: diagram pages of decks screened before v2
    python3 maintainer/vault/hunt.py pick <round> [outdir] [--n=30]  # choose 30 under family quotas; images to rounds/r<round>/
    python3 maintainer/vault/hunt.py learn <round> <decisions.json>  # keep the picks, update stats and taste
    python3 maintainer/vault/hunt.py plan <round>          # search terms for a round (widening schedule + keep rates)
    python3 maintainer/vault/hunt.py status

Everything lives in the git-ignored vault/inbox/hunt/ (PDFs, pages, rounds, decisions, taste.md) and kept slides go
to the git-ignored vault/originals/. Downloaded PDFs are untrusted: they are only read by poppler (pdftoppm,
pdftotext) and PIL; nothing inside them is run.

Rounds get easier because learn() feeds back: sources and search terms are ranked by keep rate (dead ones retired),
the screen prompt gets the owner's taste (reason chips + kept/skipped examples), the pick bar moves with the keep
rate, and each pick aims at the emptiest slide families (render/vault.py FAMILIES): at least 3 from each family
behind target, at most a fifth of the round from any one family.
"""
import collections
import datetime
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
HUNT = REPO / "vault" / "inbox" / "hunt"
DECKS = HUNT / "decks"
SOURCES, QUERIES, STATE = HUNT / "sources.json", HUNT / "queries.json", HUNT / "state.json"
TASTE = HUNT / "taste.md"
MAX_MB, PER_DECK, PER_ROUND, PAGES_PER_DECK, STRUCT_PAGES = 40, 3, 30, 16, 6
sys.path.insert(0, str(REPO / "render"))


def jload(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def jsave(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")


def deck_id(url):
    stem = re.sub(r"[^a-z0-9]+", "-", url.lower().rsplit("/", 1)[-1].removesuffix(".pdf"))[:40].strip("-") or "deck"
    return f"{stem}-{hashlib.sha1(url.encode()).hexdigest()[:6]}"


# ---- search widening: a new group of terms joins every two rounds from round 4 (owner's ask: start with the
# current search, then widen to consulting templates, board decks, and so on). Kept slides add their own terms.
EXPAND = [
    (1, "investor-day", ["capital markets day presentation pdf", "investor day presentation slides pdf"]),
    (1, "consulting-report", ["consulting outlook report pdf", "industry report exhibits pdf"]),
    (1, "igo-slides", ["economic outlook presentation slides pdf", "regional economic outlook webinar slides pdf"]),
    (4, "consulting-templates", ["mck slides pdf", "MBB slide templates", "consulting slide examples pdf", "strategy consulting deck example pdf"]),
    (6, "board-decks", ["board presentation pdf strategy update", "board paper slides pdf", "board meeting pack presentation pdf"]),
    (8, "strategy-decks", ["strategy presentation pdf transformation programme", "operating model redesign presentation pdf"]),
    (10, "government-briefings", ["regulator presentation slides pdf market study", "government briefing slides pdf economic"]),
    (12, "ipo-roadshow", ["IPO roadshow presentation pdf", "capital markets day strategy targets slides pdf"]),
    (14, "industry-association", ["industry association annual report slides pdf", "market outlook presentation association pdf"]),
]


def plan_queries(rnd):
    """Search terms for a round: every live group whose start round has come, best keep rate first (new terms
    start at a neutral rate), retired terms dropped. The finder also adds 2-3 terms drawn from kept slides."""
    q = jload(QUERIES, {})
    live = []
    for start, cat, terms in EXPAND:
        if rnd >= start:
            for t in terms:
                v = q.get(t, {"shown": 0, "kept": 0, "retired": False})
                if not v.get("retired"):
                    live.append(((v["kept"] + 1) / (v["shown"] + 4), cat, t))
    for t, v in q.items():  # terms added from kept slides
        if not v.get("retired") and not any(t == x[2] for x in live) and v.get("cat") == "from-kept":
            live.append(((v["kept"] + 1) / (v["shown"] + 4), "from-kept", t))
    live.sort(key=lambda x: -x[0])
    return live


# ---- sources and search terms
def add(url, query="", cat=""):
    src = jload(SOURCES, [])
    if any(s["url"] == url for s in src):
        return None
    host = re.sub(r"^www\.", "", url.split("/")[2]) if "//" in url else ""
    src.append({"id": deck_id(url), "url": url, "host": host, "query": query, "cat": cat, "status": "new",
                "added": str(datetime.date.today())})
    jsave(SOURCES, src)
    q = jload(QUERIES, {})
    if query:
        q.setdefault(query, {"cat": cat, "decks": 0, "shown": 0, "kept": 0, "retired": False})["decks"] += 1
        jsave(QUERIES, q)
    return src[-1]["id"]


# ---- fetch: download (size-capped), check it is a PDF, split with ingest.py
def fetch(maxn=6):
    import ingest
    src = jload(SOURCES, [])
    done = 0
    for s in src:
        if s["status"] != "new" or done >= maxn:
            continue
        d = DECKS / s["id"]
        d.mkdir(parents=True, exist_ok=True)
        pdf = d / "deck.pdf"
        r = subprocess.run(["curl", "-sSL", "--fail", "--max-time", "120", "--http1.1", "--max-filesize", str(MAX_MB * 2 ** 20),
                            "-o", str(pdf), s["url"]],
                           capture_output=True, text=True)
        if r.returncode or not pdf.exists() or pdf.read_bytes()[:5] != b"%PDF-":
            s["status"], s["error"] = "failed", (r.stderr.strip() or "not a PDF")[:160]
            pdf.unlink(missing_ok=True)
            jsave(SOURCES, src)
            continue
        try:
            ingest.main(str(pdf), str(d / "pages"), dpi=100)
            pages = jload(d / "pages" / "pages.json", [])
            s["status"], s["pages"] = "ingested", len(pages)
            s["landscape"] = _landscape(d / "pages" / pages[0]["png"]) if pages else False
        except Exception as e:  # a broken PDF is marked, never retried blind
            s["status"], s["error"] = "failed", str(e)[:160]
        jsave(SOURCES, src)
        done += 1
        print(f"{s['status']:9} {s['id']}  {s.get('pages', '')} pages  {s.get('error', '')}")


def _landscape(png):
    from PIL import Image
    with Image.open(png) as im:
        return im.width > im.height


# ---- screen: pre-filter to likely exhibits (free), then AI-score with the taste profile
def exhibit_score(txt):
    """Free pre-filter: numbers, % and a source line suggest an exhibit; prose and bare titles don't."""
    w = len(txt.split())
    if not 6 <= w <= 260 or re.match(r"\s*(contents|agenda|thank you|q&a|disclaimer|forward-looking)", txt, re.I):
        return 0
    if w < 25:  # a picture-heavy page (chart text baked into an image): worth a look, behind text exhibits
        return 1
    nums = len(re.findall(r"\d[\d.,]*%?", txt))
    return min(nums, 40) + (8 if re.search(r"\bsources?\b|\bnote", txt, re.I) else 0) + (6 if "%" in txt else 0)


STRUCT_WORDS = re.compile(
    r"\b(steps?|phases?|stages?|waves?|roadmap|milestones?|q[1-4]|status|on track|at risk|delayed|completed?|"
    r"pillars?|levers?|framework|enablers?|value chain|workstreams?|journey|process|operating model|funnel|"
    r"timeline|gantt|horizons?|priorities|initiatives?|rag|kpis?|scorecard|progress)\b", re.I)


def structure_score(txt):
    """Free pre-filter for diagrams, which carry words but few numbers: structure words in a short page.
    Bullet-text walls and bare titles score 0."""
    w = len(txt.split())
    if not 12 <= w <= 220 or re.match(r"\s*(contents|agenda|thank you|q&a|disclaimer|forward-looking)", txt, re.I):
        return 0
    lines = [l for l in txt.splitlines() if l.strip()]
    if lines and sum(len(l.split()) > 14 for l in lines) > len(lines) * 0.5:  # mostly long sentences: a text page
        return 0
    return len(set(m.lower() for m in STRUCT_WORDS.findall(txt)))


def _pages_to_screen(pd, pages, exclude=()):
    """Up to 10 exhibit pages (numbers) plus up to STRUCT_PAGES structure pages (diagrams), never the excluded ones."""
    rd = lambda p: (pd / p["txt"]).read_text(encoding="utf-8", errors="ignore")
    pages = [p for p in pages if p["page"] not in exclude]
    ex = [p["page"] for p in sorted(pages, key=lambda p: -exhibit_score(rd(p))) if exhibit_score(rd(p)) > 0]
    ex = ex[:PAGES_PER_DECK - STRUCT_PAGES]
    st = [p["page"] for p in sorted(pages, key=lambda p: -structure_score(rd(p))) if structure_score(rd(p)) >= 2 and p["page"] not in ex]
    return ex + st[:STRUCT_PAGES]


def screen(maxn=6, model="sonnet", decks=4):
    """Screen up to maxn ingested decks, `decks` at a time (each with 4 pages at once). Only this process writes
    sources.json: workers return results and the main thread saves after each deck."""
    from concurrent.futures import ThreadPoolExecutor, as_completed
    src = jload(SOURCES, [])
    todo = []
    for s in src:
        if s["status"] != "ingested" or len(todo) >= maxn:
            continue
        pd = DECKS / s["id"] / "pages"
        pages = [p for p in jload(pd / "pages.json", []) if p["kind"] in ("slide", "divider") and p["page"] > 1]
        pick = _pages_to_screen(pd, pages)
        if not pick:
            s["status"], s["strong"] = "screened", 0
            continue
        todo.append((s, pd, pick))
    jsave(SOURCES, src)

    def run(item):
        s, pd, pick = item
        cmd = [sys.executable, str(HERE / "screen.py"), str(pd), f"--model={model}", "--jobs=4",
               "--pages=" + ",".join(map(str, pick))]
        if TASTE.exists():
            cmd.append(f"--taste={TASTE}")
        subprocess.run(cmd, check=False, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
        return item

    with ThreadPoolExecutor(max(1, decks)) as ex:
        for fut in as_completed([ex.submit(run, t) for t in todo]):
            s, pd, _ = fut.result()
            recs = jload(pd / "screen.json", [])
            s["status"], s["strong"] = "screened", sum(r.get("verdict") == "STRONG" for r in recs)
            s["cost"] = round(sum(r.get("cost", 0) for r in recs), 3)
            jsave(SOURCES, src)
            print(f"screened {s['id']}: {len(recs)} pages, {s['strong']} strong, ${s['cost']}", flush=True)


def rescreen(maxn=50, model="sonnet"):
    """Backfill: screen the structure pages (diagrams) of decks already screened under the old number-only pre-filter."""
    src = jload(SOURCES, [])
    done = 0
    for s in src:
        if s["status"] != "screened" or s.get("struct_screened") or done >= maxn:
            continue
        pd = DECKS / s["id"] / "pages"
        pages = [p for p in jload(pd / "pages.json", []) if p["kind"] in ("slide", "divider") and p["page"] > 1]
        seen = {r["page"] for r in jload(pd / "screen.json", [])}
        rd = lambda p: (pd / p["txt"]).read_text(encoding="utf-8", errors="ignore")
        extra = [p["page"] for p in sorted(pages, key=lambda p: -structure_score(rd(p)))
                 if structure_score(rd(p)) >= 2 and p["page"] not in seen][:STRUCT_PAGES]
        s["struct_screened"] = True
        if extra:
            cmd = [sys.executable, str(HERE / "screen.py"), str(pd), f"--model={model}", "--pages=" + ",".join(map(str, extra))]
            if TASTE.exists():
                cmd.append(f"--taste={TASTE}")
            subprocess.run(cmd, check=False, stdin=subprocess.DEVNULL)
            done += 1
            print(f"rescreened {s['id']}: {len(extra)} structure pages")
        jsave(SOURCES, src)


# ---- pick: 30 candidates, best first, spread across decks and the emptiest coverage rows
def _ahash(png):
    from PIL import Image
    with Image.open(png) as im:
        g = im.convert("L").resize((16, 9))
        px = list(g.getdata())
    m = sum(px) / len(px)
    return "".join("1" if v > m else "0" for v in px)


def _tkey(t):
    return " ".join(re.findall(r"[a-z0-9]+", t.lower()))[:60]


def _near(a, b):
    return sum(x != y for x, y in zip(a, b)) <= 10


def pick(rnd, outdir, n=PER_ROUND):
    """n candidates: at least 3 from each family behind target (when there are any), at most n/5 from any one family."""
    import vault
    from PIL import Image
    st = jload(STATE, {"bar": 15, "rounds": {}, "seen_hash": {}})
    rows, _, _, _ = vault.coverage()
    need = {f: max(0.0, 1 - h / t) for f, h, t in rows}  # 1 = empty family
    cap, floor = max(3, -(-n // 5)), 3
    kept_keys = set()
    for t in (REPO / "vault" / "originals").glob("*.json"):  # same job + same main device as a kept slide: a repeat
        d = json.loads(t.read_text(encoding="utf-8"))
        dv = d.get("devices", "")
        dv = (dv if isinstance(dv, list) else re.split(r"[;]", dv)) or [""]
        kept_keys.add((d.get("job", ""), " ".join(str(dv[0]).lower().split()[:4])))
    src = {s["id"]: s for s in jload(SOURCES, [])}
    qstats = jload(QUERIES, {})
    seen = set(st["seen_hash"].values())
    seen |= {_ahash(p) for p in (REPO / "vault" / "originals").glob("*.png")}
    cat_seen = collections.Counter()
    cat_kept = collections.Counter()
    for v in qstats.values():
        cat_seen[v.get("cat", "")] += v["shown"]
        cat_kept[v.get("cat", "")] += v["kept"]
    shown_titles, deck_stats = set(), collections.defaultdict(lambda: [0, 0])
    for e in jload(HUNT / "decisions.json", []):
        deck_stats[e["deck"]][0] += e["keep"]
        deck_stats[e["deck"]][1] += 1
    for rf in (HUNT / "rounds").glob("r*.json"):
        if rf.stem != f"r{rnd}":
            shown_titles |= {_tkey(c.get("title", "")) for c in jload(rf, [])}
    dead_decks = {d for d, (k, n) in deck_stats.items() if n >= 3 and k == 0}  # the owner passed on all of it
    dead_cats = {c for c in cat_seen if cat_seen[c] >= 5 and cat_kept[c] == 0}  # a whole kind of deck that never lands
    cands = []
    for sid, s in src.items():
        if s["status"] != "screened" or s.get("cat") in dead_cats or sid in dead_decks:
            continue
        q = qstats.get(s.get("query", ""), {})
        qrate = (q.get("kept", 0) + 1) / (q.get("shown", 0) + 4)  # smoothed keep rate of the search term
        for r in jload(DECKS / sid / "pages" / "screen.json", []):
            if r.get("verdict") not in ("STRONG", "OK") or r.get("total", 0) < st["bar"] - 3:
                continue
            key = f"{sid}:{r['page']}"
            if key in st["seen_hash"] or _tkey(r.get("title", "")) in shown_titles:
                continue
            dv = r.get("devices") or [""]
            if (r.get("job", ""), " ".join(str(dv[0]).lower().split()[:4])) in kept_keys:
                continue
            fam = vault.family(r.get("job"))
            score = r["total"] + (4 if r["total"] >= st["bar"] - 2 else 0) + 4 * need.get(fam, 0.5) + 6 * qrate + (5 if s.get("landscape") else -4)
            cands.append((score, sid, r, fam))
    cands.sort(key=lambda c: -c[0])
    chosen, per, fams = [], collections.Counter(), collections.Counter()

    def take(c):
        score, sid, r, fam = c
        if len(chosen) >= n or per[sid] >= PER_DECK or fams[fam] >= cap:
            return False
        png = DECKS / sid / "pages" / r["png"]
        h = _ahash(png)
        if any(_near(h, x) for x in seen) or _tkey(r.get("title", "")) in shown_titles:
            return False
        seen.add(h)
        shown_titles.add(_tkey(r.get("title", "")))
        per[sid] += 1
        fams[fam] += 1
        cid = f"r{rnd}-{len(chosen) + 1:02d}"
        chosen.append({"id": cid, "deck": sid, "page": r["page"], "png": str(png.relative_to(HUNT)), "job": r.get("job", ""), "family": fam,
                       "title": r.get("title", ""), "scores": {k: r.get(k) for k in ("proof", "focus", "labels", "clean", "reuse")},
                       "total": r.get("total"), "devices": r.get("devices", []), "anatomy": r.get("anatomy", []),
                       "flaws": r.get("flaws", []), "host": src[sid]["host"], "query": src[sid].get("query", ""),
                       "cat": src[sid].get("cat", ""), "hash": h})
        return True

    for f in sorted(need, key=lambda f: -need[f]):  # the floor: the emptiest families get their places first
        if need[f] > 0:
            got = 0
            for c in cands:
                if got >= floor:
                    break
                if c[3] == f and take(c):
                    got += 1
    for c in cands:  # then the best of the rest, under the family cap
        if len(chosen) >= n:
            break
        take(c)
    chosen.sort(key=lambda c: c["id"])
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    for c in chosen:
        with Image.open(HUNT / c["png"]) as im:
            im = im.convert("RGB")
            im.thumbnail((1400, 1400))
            im.save(out / f"{c['id']}.jpg", quality=82)
        st["seen_hash"][f"{c['deck']}:{c['page']}"] = c["hash"]
    st["rounds"][str(rnd)] = {"ids": [c["id"] for c in chosen], "picked": str(datetime.date.today())}
    jsave(HUNT / "rounds" / f"r{rnd}.json", chosen)
    jsave(STATE, st)
    print(f"round {rnd}: {len(chosen)} slides from {len(per)} decks ({len(cands)} candidates scoring {st['bar'] - 3}+)")
    print("  by family: " + ", ".join(f"{f} {k}" for f, k in fams.most_common()))
    return chosen


# ---- learn: keep the picks, update keep rates, rewrite the taste profile, move the bar
def learn(rnd, decisions):
    import vault
    chosen = {c["id"]: c for c in jload(HUNT / "rounds" / f"r{rnd}.json", [])}
    dec = jload(Path(decisions), {})
    st = jload(STATE, {"bar": 15, "rounds": {}, "seen_hash": {}})
    q, src = jload(QUERIES, {}), {s["id"]: s for s in jload(SOURCES, [])}
    log = jload(HUNT / "decisions.json", [])
    kept = 0
    for cid, c in chosen.items():
        d = dec.get(cid)
        if not d:
            continue
        keep = d.get("v") == "keep"
        log.append({"round": rnd, **{k: c[k] for k in ("id", "deck", "page", "job", "host", "query", "cat", "total", "devices")},
                    "keep": keep, "reasons": d.get("r", []), "note": d.get("n", "")})
        qq = q.setdefault(c["query"], {"cat": c["cat"], "decks": 0, "shown": 0, "kept": 0, "retired": False})
        qq["shown"] += 1
        qq["kept"] += keep
        s = src.get(c["deck"], {})
        s["shown"], s["kept"] = s.get("shown", 0) + 1, s.get("kept", 0) + keep
        if keep:
            kept += 1
            rid = f"hunt-{(c['job'] or 'other')}-r{rnd}-{cid.rsplit('-', 1)[1]}"
            try:
                _, tag = vault.keep(HUNT / c["png"], rid)
            except SystemExit:
                continue
            t = json.loads(Path(tag).read_text(encoding="utf-8"))
            t.update({"job": c["job"], "family": vault.family(c["job"]), "anatomy": "; ".join(c["anatomy"]), "devices": "; ".join(c["devices"]),
                      "scores": c["scores"], "source": src.get(c["deck"], {}).get("url", ""), "title": c["title"],
                      "reasons": d.get("r", []), "note": d.get("n", ""), "round": rnd})
            Path(tag).write_text(json.dumps(t, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for k, v in q.items():  # retire search terms that never land
        v["retired"] = v["shown"] >= 15 and v["kept"] == 0
    shown = sum(1 for c in chosen if c in dec)
    rate = kept / shown if shown else 0
    # the bar: a low keep rate means the screen is too lenient for this owner; a high one, too strict
    st["bar"] = max(12, min(16, st["bar"] + (1 if rate < 0.25 else -1 if rate > 0.6 else 0)))
    st["rounds"].setdefault(str(rnd), {}).update({"shown": shown, "kept": kept, "rate": round(rate, 2)})
    jsave(HUNT / "decisions.json", log)
    jsave(QUERIES, q)
    jsave(SOURCES, list(src.values()))
    jsave(STATE, st)
    write_taste(log)
    vault.write_coverage()
    print(f"round {rnd}: kept {kept} of {shown} ({rate:.0%}); screen bar now {st['bar']}")
    return kept, shown


def write_taste(log):
    """The owner's taste, in words the screen can use: reason chips, keep rates by job, examples."""
    if not log:
        return
    reasons = collections.Counter((r, e["keep"]) for e in log for r in e["reasons"])
    by_job = collections.defaultdict(lambda: [0, 0])
    for e in log:
        by_job[e["job"]][0] += e["keep"]
        by_job[e["job"]][1] += 1
    kept = [e for e in log if e["keep"]][-4:]
    skipped = [e for e in log if not e["keep"]][-4:]
    lines = [f"From {len(log)} slides the owner judged ({sum(e['keep'] for e in log)} kept)."]
    likes = [r for (r, k), n in reasons.most_common() if k][:6]
    dislikes = [r for (r, k), n in reasons.most_common() if not k][:6]
    if likes:
        lines.append("- Kept slides were marked: " + ", ".join(likes) + ".")
    if dislikes:
        lines.append("- Skipped slides were marked: " + ", ".join(dislikes) + ". Score these traits down.")
    notes = [e["note"] for e in log if e.get("note")][-6:]
    if notes:
        lines.append("- Owner's own notes: " + " | ".join(notes))
    lines.append("- Keep rate by job: " + ", ".join(f"{j} {k}/{n}" for j, (k, n) in sorted(by_job.items(), key=lambda x: -x[1][1])))
    lines.append("- Recently kept: " + "; ".join(f"{e['job']} ({', '.join(e['devices'][:2])})" for e in kept))
    lines.append("- Recently skipped: " + "; ".join(f"{e['job']} ({', '.join(e['devices'][:2])})" for e in skipped))
    rules = HUNT / "rules.md"  # the owner's standing rules, distilled from their notes after each round
    if rules.exists():
        lines = ["## The owner's rules (follow these first)", rules.read_text(encoding="utf-8").strip(), "", "## What the owner has picked"] + lines
    TASTE.write_text("\n".join(lines) + "\n", encoding="utf-8")


def status():
    src = jload(SOURCES, [])
    st = jload(STATE, {"bar": 15, "rounds": {}})
    c = collections.Counter(s["status"] for s in src)
    print("sources:", dict(c), "| bar:", st.get("bar"))
    for r, v in sorted(st.get("rounds", {}).items(), key=lambda x: int(x[0])):
        print(f"  round {r}: {len(v.get('ids', []))} shown" + (f", kept {v['kept']}/{v['shown']}" if "kept" in v else ", waiting"))
    q = jload(QUERIES, {})
    for k, v in sorted(q.items(), key=lambda x: -(x[1]["kept"] + 1) / (x[1]["shown"] + 4)):
        print(f"  {'x' if v['retired'] else ' '} {v['kept']:>3}/{v['shown']:<3} [{v['cat']}] {k}")


def main(argv):
    a = [x for x in argv[1:] if not x.startswith("--")]
    kw = {k: v for k, v in (x[2:].split("=", 1) for x in argv[1:] if x.startswith("--") and "=" in x)}
    sys.path.insert(0, str(HERE))
    if a[:1] == ["add"] and len(a) == 2:
        print(add(a[1], kw.get("query", ""), kw.get("cat", "")) or "already listed")
    elif a[:1] == ["fetch"]:
        fetch(int(kw.get("max", 6)))
    elif a[:1] == ["screen"]:
        screen(int(kw.get("max", 6)), kw.get("model", "sonnet"), int(kw.get("decks", 4)))
    elif a[:1] == ["pick"] and len(a) in (2, 3):
        pick(int(a[1]), a[2] if len(a) == 3 else HUNT / "rounds" / f"r{a[1]}", int(kw.get("n", PER_ROUND)))
    elif a[:1] == ["rescreen"]:
        rescreen(int(kw.get("max", 50)), kw.get("model", "sonnet"))
    elif a[:1] == ["learn"] and len(a) == 3:
        learn(int(a[1]), a[2])
    elif a[:1] == ["plan"] and len(a) == 2:
        for rate, cat, t in plan_queries(int(a[1])):
            print(f"{rate:.2f}  [{cat}] {t}")
    elif a[:1] == ["status"]:
        status()
    else:
        sys.exit(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

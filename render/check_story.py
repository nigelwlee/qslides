#!/usr/bin/env python3
"""Story check: python3 render/check_story.py deck.md   (stdlib only; exit 1 on any finding)

Experimental: not yet called by the pack. Tried at Gate B in bench v12/v13 (maintainer/bench/results.md).

Pack rules that cheap models skip when they are only written down, checked from the spec:
  S1 gap as big numbers  a main slide whose `show` compares two or more numbers ("2.18 vs 1.58") is drawn as
                         big-number or before-after: draw it as a column or bar chart with the gap marked.
  S2 gap not marked      a column or bar chart for such a `show` has no `diff=` bracket (a highlight colours a bar
                         but doesn't show the gap). A `line=` reference (a target or standard) already marks it.
  S3 no driver           a main slide whose `show` is a gain, gap or change has no `driver:` line. Write what drives
                         it, with printed values (drawn as "Why: …"), or `driver: [DATA NEEDED: …]`, or, when the
                         slide is itself the driver or the source gives none, `driver: n/a — <reason>` (not drawn).
  S4 quote-only proof    a main slide whose only proof is a quotation (pattern evidence, no number in the visual).
  S5 chart mark lost     a `highlight=` or `diff=` the renderer would drop or refuse (names no bar, or a sum that
                         doesn't check), so the chart shows no focal point or isn't drawn.
  S8 chart not drawn     the renderer refuses the chart_data outright (the slide would show an error box): rewrite it in
                         the syntax for its type (shown in the fix), or pick a type that fits the values.
  S9 gaps on the slide    a [DATA NEEDED] placeholder in a headline figure slot (number, stat, before/after value), or 3+
                         placeholder cells on one main slide: name what is missing once ("Still needed: …"), and show
                         only figures the source prints.
  S10 stray line         a text-rows line whose role the pattern doesn't draw as intended (only row, header, top and
                         risk/note): write it as a row, or fold it into one.
  S11 deck variety       (decks of 5+ main slides) S11a a look used on more than 2 main slides, or on two slides in a
                         row (big-number, pillars, panels and before-after count as one look: number columns; a chart
                         counts by its type); S11b the takeaway strip on more than 2 main slides; S11c two main slides
                         whose titles make the same point (half their key words shared).
                         S11d fewer than half of the main slides that have a ★ recipe for their relationship use one.
  S12 deck frame         (decks of 5+ main slides) S12a a main slide without a `tracker:` naming its section;
                         S12b the opening or the ask slide without `title-style: band` (a dark header marks the start
                         and the end); S12c the ask shows [DATA NEEDED] in its body: name the gaps in one plain row instead.
  S13 insight           every main slide but the ask: S13a fewer than 3 figures drawn (no real comparison), S13b no
                         `driver:` (no reason), S13d 2+ figures (with % or a unit) in `notes` the slide
                         doesn't show; S13c a `so_what` that starts with an action verb (an action, not a
                         consequence for the audience; the opener's so-what may be the recommendation).
  S14 foot              the slide foot shows only the source: `footnote:`, `footer:` and `page-number:` aren't drawn.
  S15 voice             AI-sounding words in titles, so-whats and reasons, and in the whole first and last main
                         slides (buzzwords, "not X but Y", em dashes, "!", "Label: claim" titles, "fact, so do X" titles, and
                         "X, so Y" on 3+ titles).
  S7 recipe first        (on only when QUARTERMASTER.md carries the generated layout menu) every slide names the
                         vault recipe it follows (`recipe: <id>`) or `recipe: none (closest <id>): <why>`:
                         S7a no layout choice, S7b unknown recipe, S7c off-recipe (pattern or chart type differs from
                         the recipe's spec), S7d skipped a match (none, no reason, though a recipe fits the
                         relationship), S7e placeholder leaked (a recipe's FORMAT EXAMPLE text or placeholder names
                         copied into the deck: blocking, it is made-up content), S7f excuse (none, but the reason is a
                         count, column, label or quote mismatch: a recipe is a look to adapt, not a content contract),
                         S7g no visual device (a canvas of only text, boxes, rules and dots: add a chart, flow,
                         chevrons, bracket, icons or plot, or adapt a recipe), S7h plain pick (a main slide uses our
                         own recipe, or none, where its relationship has a ★ owner-liked recipe; accepted with
                         `recipe: <id> (not ★ <★id>): <why>`), S7i named, not followed (a ★ recipe named, but under
                         half of its devices kept: visual line roles, chart marks, frame fields).
Findings print as checker rows (| id | checker | slide | severity | rule | quote | fix |). They are leads tied to
pack rules, so the builder fixes them in the same round; a reason to keep the slide as it is goes in `notes`.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import contextlib  # noqa: E402
import io  # noqa: E402

from patterns import chart  # noqa: E402
from spec import SpecError, chart_data, items, parse_specs  # noqa: E402

NUM = r"[-+−]?\d[\d,]*(?:\.\d+)?"
COMPARE = re.compile(r"\bvs\.?\b|\bversus\b|\bagainst\b|\bcompared (?:with|to)\b|\bthan\b|→|->|\bfrom\b.*\bto\b", re.I)
CHANGE = re.compile(r"\bgap\b|\bmore\b|\bless\b|\bfewer\b|\bhigher\b|\blower\b|\bup\b|\bdown\b|\brise|\bfell\b|\bfall|"
                    r"\bgrew\b|\bgrow|\bincrease|\bdecrease|\bcut\b|\bdrop|[×x]\b|%", re.I)


def is_gap(show):
    """A `show` that compares numbers: at least two figures and a comparison word. Two shares that add up to
    about 100% are parts of one whole (70% vs 30%), not a gap between two things."""
    nums = re.findall(NUM, show or "")
    if len(nums) < 2 or not COMPARE.search(show or ""):
        return False
    pcts = [float(x.replace(",", "").replace("−", "-")) for x in re.findall(r"(" + NUM + r")\s*%", show)]
    return not (len(pcts) == 2 and 98 <= sum(pcts) <= 102)


def has_driver(s):
    return bool((s.get("driver") or "").strip())  # 'n/a — reason' answers the check; it just isn't drawn


SYNTAX = {
    "bar": "type=bar; highlight=A; A=5; B=3", "column": "type=column; highlight=Jul; Jan=3.7; Jul=3.9",
    "line": "type=line; x=Jan,Feb,Mar; Series=1,2,3", "area": "type=area; x=2024,2025; Series=1,2",
    "stacked": "type=stacked; x=2024,2025,2026; Segment A=1,2,3; Segment B=4,5,6 (one value per x for every segment)",
    "stacked100": "type=stacked100; x=Before,After; Segment A=60,40; Segment B=40,60 (each x sums to 100)",
    "scatter": "type=scatter; axes=X name,Y name; Item=x,y; Item 2=x,y (two numbers per item)",
    "bubble": "type=bubble; axes=X,Y,Size; Item=x,y,size", "waterfall": "type=waterfall; start=Total:54; Step=-20; end=Result",
    "slope": "type=slope; x=2023,2024; Item=34>31", "gantt": "type=gantt; Task=2026-01>2026-06",
    "mekko": "type=mekko; x=Group A,Group B; widths=60,40; Item 1=50,30; Item 2=50,70 (each column sums to 100)",
}


def refused(s):
    """The renderer's error if it would refuse this chart outright (an error box on the slide), or ''."""
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            chart(s)
    except Exception as e:  # noqa: BLE001 - anything the renderer raises means no chart is drawn
        return str(e) or type(e).__name__
    return ""


def lost_mark(s):
    """Why the renderer would drop or refuse this chart's highlight or bracket, or ''."""
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            chart(s)
    except (SpecError, ValueError, KeyError, IndexError) as e:
        return str(e)
    return next((ln.strip() for ln in err.getvalue().splitlines()
                 if any(k in ln for k in ("HIGHLIGHT IGNORED", "ANNOTATION DROPPED", "KEY IGNORED"))), "")


def drawn_as(s):
    """Why the slide would not be drawn in the pattern it asks for (a silent fallback or switch), or ''."""
    import render_deck  # late: render_deck imports this module's neighbours
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            render_deck.content(s)
    except Exception:  # a refused chart is S5's job
        return ""
    return next((ln.strip() for ln in err.getvalue().splitlines() if "PATTERN FALLBACK" in ln or "drawn as columns" in ln), "")


ADAPTABLE = re.compile(r"(?<!only )\b(?:\d+|one|two|three|four|five|six|seven|eight)\b[^.;]*\b(?:items?|pillars?|rows?|columns?|"
                       r"tiers?|panels?|bars?|steps?|stages?|options?|supports?|limit|max(?:imum)?)\b|\b(?:column|quotes?|"
                       r"label|banner|limit|exceeds?|too many|too few|no room|cannot hold|can't hold|doesn't hold|"
                       r"needs? (?:a|an|its|both|their) (?:own )?(?:column|place|row|panel))", re.I)
VISUAL_KINDS = {"plot", "chart", "curve", "bracket", "chevron", "icon", "image", "bar", "bars", "flow", "dots"}


def no_visual(visual):
    """A canvas drawn only from text, boxes, rules and dots (at most one arrow) carries no visual device."""
    kinds = re.findall(r"^\s*-\s*([a-z]+)\s*:", visual or "", re.M)
    return bool(kinds) and not (set(kinds) & VISUAL_KINDS) and kinds.count("arrow") <= 1


PLACEHOLDER = re.compile(r"\b(?:Item|Segment|Group|Option|Phase) [A-J]\b")


def recipe_first():
    """S7 runs only once the pack adopts recipe-first building (the generated menu is in QUARTERMASTER.md)."""
    qm = Path(__file__).resolve().parent.parent / "QUARTERMASTER.md"
    try:
        import vault
        return qm.exists() and vault.MENU_START in qm.read_text(encoding="utf-8")
    except Exception:
        return False


FRAME = ("side", "title-style", "scale", "source-style", "footnote", "top", "callout", "label", "tracker-style", "stamp",
         "title-badge")


def devices(s):
    """What a slide is built from: its visual line roles, the chart marks it sets, and its frame fields (S7i)."""
    d = {"v:" + r for r, _, _ in items(s.get("visual"))}
    cd = chart_data(s.get("chart_data"))
    if cd:
        d |= {"c:" + k for k, v in cd[0].items() if v and not k.startswith("_") and k not in ("unit", "type", "title")}
    return d | {"f:" + f for f in FRAME if not _blank(s.get(f))}


def recipe_devices(r):
    with contextlib.suppress(SpecError, IndexError, OSError):
        t = (Path(__file__).resolve().parent.parent / r["path"]).read_text(encoding="utf-8")
        return devices(parse_specs(re.search(r"```\n(### Slide.*?)```", t, re.S).group(1))[0])
    return set()


ASK_RECIPES = ("the-ask-decision-table",)  # the ask's own layout: the ★ 'choices' recipes compare options, not decisions


def recipe_rows(slides):
    import vault
    recipes = {r["id"]: r for r in vault.load()}
    liked = {}
    for r in recipes.values():
        if r["liked"]:
            liked.setdefault(r["rel"], []).append(r["id"])
    rows = []
    for s in slides:
        rid0 = (s.get("recipe") or "").strip()
        rel0 = vault.canon(s.get("relationship") or "")
        if str(s.get("id", "")).isdigit() and rel0 in liked and "(not ★" not in rid0 and "(not *" not in rid0 \
                and not (recipes.get(rid0.split()[0] if rid0 else "") or {}).get("liked") \
                and not rid0.startswith(ASK_RECIPES):
            rows.append((str(s["id"]), "S7h plain pick", f"{rid0[:40] or '(no recipe)'} for {rel0}",
                         f"use a ★ recipe the owner picked ({', '.join(liked[rel0][:3])}): vault.py show <id>, then adapt it; "
                         f"or say why none fits: recipe: <id> (not ★ {liked[rel0][0]}): <why>"))
        sid = str(s.get("id", ""))
        blob = " ".join(str(v) for v in s.values() if isinstance(v, str))
        if "FORMAT EXAMPLE" in blob or "<from source>" in blob or len(set(PLACEHOLDER.findall(blob))) >= 2:
            rows.append((sid, "S7e placeholder leaked (blocking)", (PLACEHOLDER.findall(blob) or ["FORMAT EXAMPLE"])[0],
                         "a recipe's example values are not data: fill every slot from the source, or write [DATA NEEDED: ...]"))
        rid = (s.get("recipe") or "").strip()
        rel = s.get("relationship") or ""
        if not rid:
            hit = vault.suggest(f"{rel} {s.get('show', '')}", list(recipes.values()))
            near = f" (closest: {hit[0]['id']})" if hit else ""
            rows.append((sid, "S7a no layout choice", rel[:60] or "(no relationship)",
                         f"write recipe: <id> from the layout menu{near}, or recipe: none (closest <id>): <why no recipe fits>"))
            continue
        pat0 = ((s.get("pattern") or "").strip().lower().split() or [""])[0].strip(",;()")
        if pat0 == "canvas" and no_visual(s.get("visual")):
            rows.append((sid, "S7g no visual device", "canvas of text, boxes and rules only",
                         "give the slide a real visual (chart, flow, chevrons, bracket, icons, plot), or adapt a recipe"))
        if rid.lower().startswith("none"):
            m = re.search(r"none\s*\(closest\s*([\w-]+)\)\s*:?\s*(.*)", rid, re.I)
            if m and m.group(1) in recipes and ADAPTABLE.search(m.group(2)):
                rows.append((sid, "S7f excuse", rid[:60], f"adapt {m.group(1)}: a recipe is a look, not a content contract; "
                             "change its item count, columns, labels or quote, and write recipe: "
                             f"{m.group(1)} (adapted): <what changed>"))
                continue
            if not re.search(r"none\s*\(closest\s*[\w-]+\)\s*:?\s*\S", rid, re.I):
                hit = vault.suggest(f"{rel} {s.get('show', '')}", list(recipes.values()))
                if hit:
                    rows.append((sid, "S7d skipped a match", rid[:60], f"use recipe: {hit[0]['id']} (fits '{rel[:40]}'), "
                                 "or say why not: recipe: none (closest <id>): <why>"))
            continue
        r = recipes.get(rid.split()[0])
        if r and r["liked"] and str(s.get("id", "")).isdigit():
            want = recipe_devices(r)
            kept = want & devices(s)
            if len(want) >= 2 and len(kept) * 2 < len(want):
                rows.append((sid, "S7i named, not followed", f"{r['id']}: kept {len(kept)} of {len(want)} devices",
                             "keep the recipe's devices (" + ", ".join(x[2:] for x in sorted(want - kept)[:5]) + "): the look "
                             "is what the owner picked; change the content and counts, not the devices"))
        if r and "(adapted" in rid:
            continue  # an adapted recipe may change pattern details; the look is the recipe's
        if not r:
            rows.append((sid, "S7b unknown recipe", rid[:60], "name a recipe id from the layout menu, or recipe: none (closest <id>): <why>"))
            continue
        pat = ((s.get("pattern") or "").strip().lower().split() or [""])[0].strip(",;()")
        cd = chart_data(s.get("chart_data"))
        ctype = (cd[0].get("type", "") if cd else "").lower()
        if pat != r["pattern"] or (r["ctype"] and ctype != r["ctype"]):
            want = r["pattern"] + (f" with chart_data type={r['ctype']}" if r["ctype"] else "")
            rows.append((sid, "S7c off-recipe", f"{rid}: {pat}{' type=' + ctype if ctype else ''}",
                         f"follow the recipe ({want}), or switch to recipe: none (closest {rid}): <why it does not fit>"))
    return rows


def check(slides, recipes=None):
    rows = recipe_rows(slides) if (recipe_first() if recipes is None else recipes) else []
    main = [str(s.get("id", "")) for s in slides if str(s.get("id", "")).isdigit()]
    for s in slides:
        sid = str(s.get("id", ""))
        if not sid.isdigit():
            continue  # appendix slides carry detail, not the story
        ends = sid in (main[0], main[-1])  # the exec summary and the ask restate gaps proved elsewhere
        show = s.get("show") or ""
        pat = ((s.get("pattern") or "").strip().lower().split() or [""])[0].strip(",;()")
        cd = chart_data(s.get("chart_data"))
        meta = cd[0] if cd else {}
        ctype = meta.get("type", "").lower()
        gap = is_gap(show)
        if gap and not ends and pat in ("big-number", "before-after"):
            rows.append((sid, "S1 gap as big numbers", show, "draw it as a column or bar chart of the compared values, with "
                         "the gap marked (diff=A>B:+n, or highlight= the winner); keep big-number for one headline figure"))
        if gap and pat == "chart" and any(t in ctype for t in ("column", "bar")) and not meta.get("diff") and not meta.get("line"):
            rows.append((sid, "S2 gap not marked", s.get("chart_data", "")[:80], "add diff=From>To:+n (the gap, worked out from the two values) so a bracket shows it"))
        if gap and not ends and CHANGE.search(show + " " + (s.get("title") or "")) and not has_driver(s):
            rows.append((sid, "S3 no driver", show, "add driver: <what drives this gap, with printed values>, or driver: [DATA NEEDED: what drives it]"))
        if pat == "chart" and not s.get("vega") and not (chart_data(s.get("chart_data")) or [0, None])[1]:
            rows.append((sid, "S8 chart not drawn", (s.get("chart_data") or "no chart_data")[:70],
                         "the slide would show an empty 'Chart not drawn' box: give chart_data with the source's printed "
                         "values, or pick a pattern that shows the point without a chart (and put the gap in notes)"))
        elif pat == "chart" and s.get("chart_data") and (why := refused(s)):
            t = ctype.split()[0] if ctype else ""
            rows.append((sid, "S8 chart not drawn", why, f"the renderer refuses this chart_data, so the slide shows an error box; "
                         f"write it as: {SYNTAX.get(t, 'type=bar; A=5; B=3')}; or pick a chart type that fits the values"))
        elif pat == "chart" and s.get("chart_data") and (why := lost_mark(s)):
            rows.append((sid, "S5 chart mark lost", why, "use the bar's exact label (highlight=Army, not 'Army (33 months)'); make diff= the sum of the two values; "
                         "put words in the visual 'label:' line, not in chart_data"))
        if pat != "chart" and (s.get("visual") or "").strip() and (why := drawn_as(s)):
            rows.append((sid, "S6 not drawn as asked", why, "each mini-visual line holds what its pattern allows (a stat is one figure or a "
                         "'from → to'; panels need 2-3 'panel:' lines with one kind of mini-visual each); fix the lines, or pick the "
                         "pattern that fits them"))
        vis = items(s.get("visual")) if (s.get("visual") or "").strip() else []
        head = [p[0] if r in ("number", "stat") else p[1] for r, p, _ in vis
                if (r in ("number", "stat") and p) or (r in ("before", "after") and len(p) > 1)]
        ngap = sum(c.upper().count("DATA NEEDED") for _, p, _ in vis for c in p)
        if any("DATA NEEDED" in h.upper() for h in head):
            rows.append((sid, "S9 gap as headline", next(h for h in head if "DATA NEEDED" in h.upper())[:70],
                         "a headline figure slot holds a placeholder: use a figure the source prints, or drop that "
                         "panel and name the gap once in notes or a 'Still needed' line"))
        elif ngap >= 3:
            rows.append((sid, "S9 gaps spread over cells", f"{ngap} [DATA NEEDED] cells", "name what is missing once: "
                         "keep the rows the source can fill and add one line 'Still needed: cost, return, owner [DATA NEEDED]'"))
        if pat == "text-rows" and (odd := sorted({r for r, _, _ in vis} - {"row", "header", "top", "risk", "note", "text", "label"})):
            rows.append((sid, "S10 stray line", ", ".join(odd), "text-rows draws 'row: label | text' (plus header:, top:, risk:); "
                         "rewrite the other lines as rows, or fold them into one"))
        if pat == "evidence" and not re.search(r"\d", s.get("visual") or ""):
            rows.append((sid, "S4 quote-only proof", (s.get("title") or "")[:70], "prove the claim with a number or picture and let the quote support it; "
                         "with no figure, make it a risk with [DATA NEEDED] or move it to the appendix"))
    rows += deck_rows([s for s in slides if str(s.get("id", "")).isdigit()])
    rows += insight_rows([s for s in slides if str(s.get("id", "")).isdigit()])
    rows += foot_rows(slides) + voice_rows(slides)
    return rows


NUMCOLS = {"big-number", "pillars", "panels", "before-after"}
STOP = set("a an the and or of to in on for by with is are be our we it its this that as at from than more most "
           "now first then before after not no".split())


def look(s):
    """The look a reader sees: number columns are one look whatever the pattern name; a chart counts by its type."""
    pat = ((s.get("pattern") or "").strip().lower().split() or [""])[0].strip(",;()")
    if pat in NUMCOLS:
        return "number columns"
    if pat == "chart":
        cd = chart_data(s.get("chart_data"))
        return "chart " + ((cd[0] if cd else {}).get("type", "").split() or ["?"])[0].lower()
    return pat or "?"


def keywords(t):
    ws = [w for w in re.findall(r"[a-z0-9%]+", (t or "").lower()) if w not in STOP and (len(w) > 2 or w == "ai")]
    return {w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w for w in ws}  # tariffs = tariff


def deck_rows(main):
    """S11/S12: deck-level rules. A deck of the same look on every slide reads as a template, not a story."""
    rows = []
    if len(main) < 5:
        return rows
    looks = [look(s) for s in main]
    for lk in sorted(set(looks)):
        ids = [str(s["id"]) for s, x in zip(main, looks) if x == lk]
        if len(ids) > 2 and lk != "?":
            rows.append((ids[-1], "S11a same look", f"{lk} on slides {', '.join(ids)}", "use a different recipe for all but "
                         "two of these: a chart, flow, timeline, matrix, table or diagram that fits each slide's relationship"))
    for a_, b_, la, lb in zip(main, main[1:], looks, looks[1:]):
        if la == lb and la not in ("?",) and not la.startswith("chart"):
            rows.append((str(b_["id"]), "S11a same look", f"{la} on slides {a_['id']} and {b_['id']}", "change the look of one of them"))
    take = [str(s["id"]) for s in main if any(r in ("takeaway", "how") for r, _, _ in items(s.get("visual")))]
    if len(take) > 2:
        rows.append((take[-1], "S11b takeaway strip", f"on slides {', '.join(take)}", "keep the takeaway strip on at most 2 "
                     "slides; elsewhere the title already says it, or fold it into the visual"))
    kw = [keywords(s.get("title")) for s in main]
    for i in range(len(main)):
        for j in range(i + 1, len(main)):
            a_, b_ = kw[i], kw[j]
            if a_ and b_ and len(a_ & b_) / min(len(a_), len(b_)) >= 0.5:
                rows.append((str(main[j]["id"]), "S11c same point", f"slides {main[i]['id']} and {main[j]['id']}: "
                             f"{', '.join(sorted(a_ & b_))[:50]}", "each main slide makes its own point: merge them, or move "
                             "one on (the opener states the answer; later slides prove one part of it each)"))
    for s in main:
        if _blank(s.get("tracker")):
            rows.append((str(s["id"]), "S12a no section", (s.get("title") or "")[:60], "add tracker: <section name> "
                         "(e.g. Summary, Costs, Growth, The ask); tracker-style: tab gives a row of section tabs"))
    for s in (main[0], main[-1]):
        if "band" not in (s.get("title-style") or "").lower():
            rows.append((str(s["id"]), "S12b plain bookend", (s.get("title") or "")[:60], "add title-style: band to the "
                         "opening and the ask, so the deck has a clear start and end"))
    if recipe_first():
        import vault
        rs = vault.load()
        liked_rels = {r["rel"] for r in rs if r["liked"]}
        liked_ids = {r["id"] for r in rs if r["liked"]}
        could = [s for s in main if vault.canon(s.get("relationship") or "") in liked_rels
                 and not (s.get("recipe") or "").startswith(ASK_RECIPES)]
        used = [s for s in could if ((s.get("recipe") or "").split() or [""])[0] in liked_ids]
        if could and len(used) * 2 < len(could):
            rows.append((str(could[-1]["id"]), "S11d few owner-liked", f"{len(used)} of {len(could)} slides that have a ★ "
                         "recipe use one", "build at least half of these from ★ recipes (the layouts the owner picked)"))
    if "DATA NEEDED" in (main[-1].get("visual") or "").upper():
        rows.append((str(main[-1]["id"]), "S12c gap on the ask", "[DATA NEEDED] in the ask's body", "keep the ask's rows to "
                     "what is known; name the gaps in one plain row (\"Needs from us: budget, expected return\") and in the working notes"))
    return rows


ACTION = {"fund", "start", "approve", "put", "invest", "shift", "treat", "act", "do", "add", "keep", "make", "fix", "price",
          "model", "manage", "use", "build", "test", "pilot", "cap", "move", "focus", "prioritise", "prioritize", "stop",
          "cut", "negotiate", "track", "defend", "protect", "launch", "hire", "buy", "review", "adopt", "re-tender", "set",
          "spend", "sell", "drop", "scale", "limit", "plan", "prepare", "run", "go", "commit", "allocate", "approve,"}
FIG = re.compile(r"(?<![\w.])[$€£]?\d[\d,]*(?:\.\d+)?\s?(?:%|pp|bn|m|k|x|×)?", re.I)


def figures(s):
    """Distinct figures the slide draws (visual, chart, side, driver), years left out."""
    blob = " ".join(str(s.get(k) or "") for k in ("visual", "chart_data", "side", "driver", "top"))
    return {f.strip() for f in FIG.findall(blob) if not re.fullmatch(r"(?:19|20)\d\d", f.strip())
            and not re.fullmatch(r"\d", f.strip())}


def _figs(text):
    return {f.strip() for f in FIG.findall(text or "") if not re.fullmatch(r"(?:19|20)\d\d", f.strip())
            and not re.fullmatch(r"\d", f.strip())}


def notes_figures(s):
    """Figures in the speaker notes, with % or a unit so dates and counts of steps don't count."""
    return {f for f in _figs(str(s.get("notes") or "")) if re.search(r"[%$€£x×]|bn|pp|m$|k$", f)}


def title_figures(s):
    return _figs(" ".join(str(s.get(k) or "") for k in ("title", "body", "footnote", "source")))


def foot_rows(slides):
    """S14: the slide foot carries the source only (owner rule): footnotes, footers and page numbers aren't drawn."""
    rows = []
    for s in slides:
        for k in ("footnote", "footer", "page-number"):
            v = str(s.get(k) or "").strip()
            if v and not re.fullmatch(r"(none|n/?a|-|off|no)", v, re.I):
                rows.append((str(s.get("id")), "S14 foot is source only", f"{k}: {v[:50]}", "the slide foot shows only "
                             "the source. Put a caveat that changes how a number reads beside that number; put the "
                             "rest in notes or the appendix"))
        src = str(s.get("source") or "")
        key = re.sub(r"†\s*\(?[^;†()\[\]]{0,40}\)?\s*$", "", src) if re.search(r"†\s*\(?\s*(\S+\s*){1,4}\)?\s*$", src) else src
        hit = SOURCE_CAVEAT.search(key)
        if hit:
            rows.append((str(s.get("id")), "S14 foot is source only", f"source: …{src[max(0, hit.start() - 20):hit.end() + 20]}…",
                         "the source line names sources only (publisher, date, [n]) plus at most a short '† …' key. "
                         "Move the caveat beside the number it qualifies, or into the notes"))
    return rows


# Caveat wording that doesn't belong in a source line (owner rule, Dec 2026: the foot is the source only)
SOURCE_CAVEAT = re.compile(r"\b(propos\w*|assum\w*|judge?ment|estimat\w*|no cost|still\b|partly|finds\b|unverified|"
                           r"exclud\w*|illustrative|indicative|caveat|not (?:yet|seller|including|verified|audited)|"
                           r"should|may\b|might\b|note:)", re.I)


# Phrases that make a deck sound machine-written (owner rule, Dec 2026: titles and summary slides must sound human)
AI_PHRASES = [
    r"\bdelve", r"\bleverag", r"\bunlock", r"\bharness(?:es|ing)?\b", r"\bempower", r"\belevat", r"\bfoster",
    r"\bstreamlin", r"\bnavigat", r"\blandscape\b", r"\brobust\b", r"\bseamless", r"\bholistic", r"\bpivotal",
    r"\bcrucial\b", r"\bvital\b", r"\bcutting-edge", r"\btransformative", r"\bgame[- ]chang", r"\bsynerg",
    r"\bparadigm", r"\brealm\b", r"\btapestry", r"\bever-(?:evolving|changing)", r"\bin today's",
    r"\bit'?s important to note", r"\bnot (?:just|only|merely)\b.{0,40}\bbut\b", r"\bisn'?t just\b",
    r"\bmore than just\b", r"\bkey (?:takeaway|insight)s?\b", r"\bstrategic imperative", r"\bnorth star",
    r"\bmove the needle", r"\bdouble down", r"\bat the end of the day", r"\bmoreover\b", r"\bfurthermore\b",
    r"\bin conclusion\b", r"\bembrace\b", r"\bjourney\b", r"\becosystem\b", r"\bholds? the key",
    r"\bpoised to\b", r"\bwin-win", r"\bbest-in-class", r"\bworld-class", r"\bnext-generation",
    r"\bfuture-proof", r"\bactionable\b", r"\bimpactful\b", r"\bsignificant(?:ly)?\b", r"\bsubstantial(?:ly)?\b",
    r"\blevers?\b", r"\bAI-(?:readable|citable|ready|first)", r"\bgain(?:s|ing)? ground", r"\bbig bets?\b",
    r"\bheadwinds?\b", r"\btailwinds?\b", r"\bplaybook", r"\bmission-critical", r"\bguardrails?\b",
    r"\bwhite ?space\b", r"\btable stakes", r"\blow-hanging", r"\bquick wins?\b",
    r"—", r"!",
]
_AI = re.compile("|".join(AI_PHRASES), re.I)


def voice_rows(slides):
    """S15: AI-sounding wording in the lines people read first: titles, so-whats, reasons and the summary slides."""
    rows, main = [], [s for s in slides if str(s.get("id", "")).isdigit()]
    summary = {id(main[0]), id(main[-1])} if main else set()
    for s in slides:
        keys = ("title", "so_what", "driver") + (("visual", "side", "top", "body") if id(s) in summary else ())
        for k in keys:
            m = _AI.search(str(s.get(k) or ""))
            if m:
                rows.append((str(s.get("id")), "S15 sounds machine-written", f"{k}: …{m.group(0)}…", "say it the way "
                             "a sharp person would say it to the board: a plain verb, a concrete noun, the number; no "
                             "buzzwords, slogans, 'not X but Y', em dashes or exclamation marks"))
        t = str(s.get("title") or "")
        so = re.search(r",\s+so\s+([\w-]+)", t)
        if so and so.group(1).lower() in ACTION | {"re-cost", "reprice", "act", "fund", "treat", "give", "list", "write"}:
            rows.append((str(s.get("id")), "S15 sounds machine-written", f"title: …{so.group(0)}…", "'fact, so do X' "
                         "reads like a template: state the finding as the title, and put the action on the last slide "
                         "or in the so-what"))
        if re.search(r"^[^:]{3,90}:\s", t):
            rows.append((str(s.get("id")), "S15 sounds machine-written", f"title: {t[:50]}", "a 'Label: claim' title "
                         "reads like a template; write one plain sentence"))
    sos = [str(s.get("id")) for s in main if re.search(r",\s+so\s+", str(s.get("title") or ""))]
    if len(sos) >= 3:
        rows.append((sos[-1], "S15 sounds machine-written", f"slides {', '.join(sos)} all use 'X, so Y' titles",
                     "vary the titles: most should state one finding plainly; keep 'so' for at most two"))
    return rows


def insight_rows(main):
    """S13: a main slide (not the ask) that compares nothing, gives no reason, or whose so-what is an action."""
    rows = []
    for s in main[:-1] if len(main) > 1 else []:
        sid = str(s["id"])
        n = len(figures(s))
        if n < 3:
            rows.append((sid, "S13a thin slide", f"{n} figure(s) on the slide", "show the comparison with both sides "
                         "(e.g. 49% vs 10%), plus the fact behind the reason; take them from notes or the source. If the "
                         "source has nothing more, merge this slide into a stronger one or move it to the appendix"))
        if _blank(s.get("driver")) or re.match(r"\s*(n/?a|none)\b", str(s.get("driver") or ""), re.I):
            rows.append((sid, "S13b no reason", (s.get("show") or s.get("title") or "")[:60], "add driver: why it is "
                         "true or happening, with a printed fact (a cause, a mechanism, a benchmark); it shows on the slide"))
        hidden = sorted(notes_figures(s) - figures(s) - title_figures(s), key=str)
        if len(hidden) >= 2:
            rows.append((sid, "S13d proof only in notes", ", ".join(hidden[:4]), "the notes hold figures the slide "
                         "doesn't show: put the ones that prove the title or the reason on the slide (up to 100 words); "
                         "notes hold the presenter's words, not the proof"))
        w = ((s.get("so_what") or "").strip().split() or [""])[0].lower().strip(",:;")
        if w in ACTION and s is not main[0]:  # the opener's so-what is the recommendation itself
            rows.append((sid, "S13c so-what is an action", (s.get("so_what") or "")[:60], "write the consequence for "
                         "this audience (cost, risk, gain, timing), not what to do: actions belong to the ask"))
    return rows


def _blank(v):
    return not v or str(v).strip().lower().strip("`") in ("none", "n/a", "-", "")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    rows = check(parse_specs(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print(f"CHECK story: {'FAIL' if rows else 'PASS'}")
    for i, (sid, rule, quote, fix) in enumerate(rows, 1):
        q = quote.replace("|", "/").replace("\n", " ")[:90]
        sev = "blocking" if "(blocking)" in rule else "fix"
        print(f"| S{i} | story | {sid} | {sev} | {rule.replace(' (blocking)', '')} | {q} | {fix} |")
    sys.exit(1 if rows else 0)


if __name__ == "__main__":
    main()

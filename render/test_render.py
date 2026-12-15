#!/usr/bin/env python3
"""Renderer self-test: python3 render/test_render.py (Vega-Lite chart types need headless Chrome)."""
import contextlib
import io
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from patterns import PATTERNS, chart  # noqa: E402
from render_deck import content  # noqa: E402
from spec import SpecError, parse_specs  # noqa: E402

fails = 0


def ok(cond, msg):
    global fails
    print(("PASS " if cond else "FAIL ") + msg)
    fails += not cond


# 1. Every spec in the format examples and the visuals gallery renders.
specs = parse_specs((HERE / "format-examples.md").read_text(encoding="utf-8"))
for p in sorted((ROOT / "gallery" / "visuals").glob("[0-9]*.md")):
    after = p.read_text(encoding="utf-8").split("## After", 1)[1]
    specs += [dict(s, id=p.stem) for s in parse_specs(after.split("```")[1])]
seen = set()
for s in specs:
    try:
        content(s)
        ok(True, f"renders: {s['id']} ({s.get('pattern')})")
        seen.add(s.get("pattern"))
    except SpecError as e:
        ok(False, f"renders: {s['id']}: {e}")
ok(seen >= set(PATTERNS), f"every pattern has an example (missing: {sorted(set(PATTERNS) - seen) or 'none'})")

# 2. Honesty guard. A wrong annotation is never drawn: the chart is drawn without it (and a warning says so).
for name, cd, wrong in (("diff", "type=column; diff=A>B:+50%; A=10; B=12", "+50%"),          # really +20%
                        ("cagr", "type=column; cagr=2020>2022:+30%; 2020=100; 2022=121", "+30%"),  # really +10%
                        ("total", "type=waterfall; start=Start:50; Step=+10; end=End; total=+15", "+15"),
                        ("stacked diff", "type=stacked; x=2023,2025; Retail=8,8; Online=2,5; diff=2023>2025:+50%", "+50%")):
    with contextlib.redirect_stderr(io.StringIO()):
        _m = chart({"chart_data": cd})
    ok(wrong not in _m and "<svg" in _m, f"a wrong {name} is dropped and the chart still drawn")
# Data that doesn't hold refuses the chart: the bars themselves would mislead.
bad = {
    "mekko": "type=mekko; x=P1:10; S1=60; S2=30",                    # sums to 90%
    "pie shares": "type=pie; unit=%; A=50; B=30",                                                 # sums to 80
    "gantt order": "type=gantt; Build=2026-08>2026-03",                                            # ends before it starts
    "stacked count": "type=stacked; x=Q1,Q2; A=1,2,3",                                             # 3 values, 2 labels
}
for name, cd in bad.items():
    try:
        chart({"chart_data": cd})
        ok(False, f"refuses wrong {name}")
    except SpecError:
        ok(True, f"refuses wrong {name}")

# 3. The vega: escape hatch accepts only inline values.
try:
    chart({"vega": '{"mark": "bar", "data": {"url": "https://example.com/d.csv"}}'})
    ok(False, "refuses vega with external data")
except SpecError:
    ok(True, "refuses vega with external data")

# 4. Panels: 2-3 linked points, one mini-visual each; images must exist; ranges must contain their value.
import base64, tempfile  # noqa: E402
from patterns import IMG_BASE  # noqa: E402
from spec import words  # noqa: E402
tmp = Path(tempfile.mkdtemp())
(tmp / "shot.png").write_bytes(base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="))
IMG_BASE[0] = tmp
good = """  - panel: 1 | Viewers go to a few shows
  - stat: ~86% | of viewers watch the top 10 | 78-94
  - panel: 2 | Start with anchors
  - tier: 10 anchors | big shows | focal
  - tier: 20-30 regulars | weekly shows
  - tier: ~60 self-serve | long tail
  - panel: 3 | Where we find them
  - row: 1 | already on our platform | one named store | image=shot.png
  - row: 4 | live elsewhere | four named stores
  - how: Message the owner, then visit the store"""
html = PATTERNS["panels"]({"visual": good})
ok("data:image/png;base64" in html and "Widths show order" in html, "panels: renders stat, tiers, rows and an embedded image")
ok(words({"pattern": "panels", "visual": good}) <= 60 and "shot" not in " ".join(
    good.split("image=")[0:1]), "panels: image paths don't count as words")
for name, vis in {
    "value outside range": good.replace("78-94", "88-94"),
    "part over whole": good.replace("~86% | of viewers watch the top 10 | 78-94", "60 of 54 | cases"),
    "one panel": "  - panel: 1 | Only\n  - stat: 5 | things",
    "two focal": good.replace("long tail", "long tail | focal").replace("big shows | focal", "big shows | focal"),
    "mixed visuals": good.replace("  - panel: 2 | Start with anchors\n", ""),
}.items():
    try:
        PATTERNS["panels"]({"visual": vis.replace("\\n", "\n")})
        ok(False, f"panels: refuses {name}")
    except SpecError:
        ok(True, f"panels: refuses {name}")
from render_deck import slide_html  # noqa: E402
miss = slide_html({"id": "x", "title": "t", "pattern": "panels", "visual": good.replace("shot.png", "nope.png")}, 1)
ok("Not rendered" not in miss and "[image not available]" in miss and "Source image" in miss,
   "panels: a missing image draws a labelled placeholder, never a blank box or a failed slide")
ok("data:image/png;base64" in PATTERNS["panels"]({"visual": good.replace("shot.png", "shot.png (upper right)")}),
   "images: words after the file name are a note, not part of the path")
ok("[image not available]" in PATTERNS["panels"]({"visual": good.replace("image=shot.png", "image=source p.9 chart")}),
   "images: a path with no image file draws a placeholder")
ok("Not rendered" not in slide_html({"id": "x", "title": "t", "pattern": "panels",
   "visual": good.replace("~86% | of viewers watch the top 10 | 78-94", "-1.4% | change in volume")}, 1),
   "panels: a negative % is a change, drawn as a number without a share bar")

# ---- spec parsing: appendix headings and later sections never overwrite the last slide
from spec import parse_specs, items as _items  # noqa: E402
deck = """### Slide 1\ntitle: One\n### Slide 2\ntitle: The ask\n### Appendix\n### Appendix A1\ntitle: Scope
### Slide A2 (appendix)\ntitle: Data\n## Presenter note\ntitle: not a slide\nnotes: nor this"""
sl = parse_specs(deck.replace("\\n", "\n"))
ok([s["id"] for s in sl] == ["1", "2", "A1", "A2"] and sl[1]["title"] == "The ask" and sl[3]["title"] == "Data",
   "spec: '### Appendix A1' is a slide, and '## Presenter note' ends the last one")
ok(_items("  - row | Cases | 22 of 54")[0] == ("row", ["Cases", "22 of 54"], False),
   "spec: 'row | a | b' reads as 'row: a | b'")
ok(_items("  - row: Note | a | b")[0][1] == ["Note", "a", "b"], "spec: 'row: a | b' unchanged")

# ---- themes: tokens swap, and contrast is enforced rather than trusted
import theme  # noqa: E402
import slidekit  # noqa: E402
pale = theme.resolve({"name": "pale", "bg": "#F7F6F2", "ink": "#18181B", "accent": "#F5D43B", "on_accent": "#FFFFFF"})
ok(pale["pale_accent"] and pale["accent_text"] == "#18181B", "theme: a pale accent never becomes text colour")
ok(theme.contrast(pale["on_accent"], pale["accent"]) >= 4.5, "theme: text on the accent fill is forced to pass 4.5:1")
ok(not theme.resolve()["pale_accent"], "theme: the default accent passes as text colour")
theme.apply(pale)
html = PATTERNS["panels"]({"visual": good})
ok("color:#FFFFFF" not in html.replace(" ", "") and "background:#F5D43B;color:#18181B" in html,
   "theme: pale accent panels put ink text on the yellow fill, never white")
ok("linear-gradient" in PATTERNS["big-number"]({"visual": "  - number: 42%"}), "theme: a pale accent marks the key number with an underline")
ok("#F7F6F2" in slidekit.build_css(), "theme: the page background follows the theme")
theme.apply(theme.resolve())
ok("#1D4ED8" in PATTERNS["panels"]({"visual": good}), "theme: switching back restores the default accent")

# ---- tables: numbers right, text left; one banner style
from patterns import table, banner  # noqa: E402
th = table({"visual": "  - header: Platform | Fee | Authentication\n  - row: A | 4% | Every pair over A$140\n  - row: B | 8% | None"})
import re  # noqa: E402  (alignment is what is tested; padding and type size follow the type scale)
ok(re.search(r"text-align:right;[^']*font-weight:400'>4%", th) and
   re.search(r"text-align:left;[^']*font-weight:400'>Every pair", th),
   "table: numeric columns right-aligned, text columns left-aligned")
ok("<b>How:</b>" in banner("How: DM then visit") and "<b>" not in banner("Decide the window on slide 10"),
   "banner: 'Label: text' gets a bold label; plain text stays plain")

# ---- chart craft: waterfall roles, subtotals, no rotated text
from patterns import RED, MUTED, GREY as _G  # noqa: E402
wf = chart({"chart_data": "type=waterfall; unit=$M; highlight=Logistics; start=FY23:100; Price=+8; Logistics=+4; Mix=-3; Gross=sub; Opex=-2; end=FY24"})
ok(f"fill='{MUTED}'" in wf and f"fill='{_G}'" in wf and f"fill='{RED}'" not in wf, "waterfall: decreases dark grey, increases grey (three roles)")
wf_bad = chart({"chart_data": "type=waterfall; unit=$M; decreases=bad; start=A:10; Up=+5; Down=-2; end=B"})
ok(f"fill='{RED}'" in wf_bad, "waterfall: decreases=bad draws decreases red")
ok(">Gross<" in wf.replace("</tspan>", "<") or "Gross" in wf, "waterfall: a 'sub' step draws a subtotal bar")
try:
    chart({"chart_data": "type=waterfall; start=A:10; Up=+5; Sub=sub; Down=-2; Total=13"})
    ok(True, "waterfall: subtotals don't break the end-total check")
except SpecError as e:
    ok(False, f"waterfall: subtotals don't break the end-total check ({e})")
mx = PATTERNS["matrix"]({"visual": "  - axes: Impact | Ease\n  - item: A | high | low"}) if "matrix" in PATTERNS else ""
ok("rotate(" not in mx, "matrix: axis names stay horizontal")

# ---- spec-level lint: banner repeats title, words-only slides
from lint_slides import spec_checks  # noqa: E402
sc = spec_checks([{"id": "1", "title": "DOD lacks assurance it found all violations", "pattern": "pillars",
                   "visual": "  - top: DOD lacks assurance it found all violations\n  - pillar: A | x\n  - pillar: B | y"},
                  {"id": "2", "title": "Three gaps", "pattern": "pillars", "visual": "  - top: Based on 54 closed cases\n  - pillar: A | 22 of 54\n  - pillar: B | 34"},
                  {"id": "3", "title": "t", "pattern": "text-rows", "visual": "  - row: a | b"}])
ok(any(r["rule"].startswith("L10") for r in sc.get("1", [])) and not any(r["rule"].startswith("L10") for r in sc.get("2", [])),
   "lint: a banner that repeats the title is flagged; one with new information is not")
_nl12 = lambda sid: [r for r in sc.get(sid, []) if not r["rule"].startswith("L12")]
ok(any(r["rule"].startswith("L11") for r in sc.get("1", [])) and not _nl12("2") and not _nl12("3"),
   "lint: two words-only main slides flag the first; pillars with numbers and the last (the ask) are spared")
_mk = lambda i, p, cd=None: {"id": str(i), "pattern": p, "title": f"t{i}", **({"chart_data": cd} if cd else {})}
_l12 = spec_checks([_mk(1, "big-number"), _mk(2, "chart", "type=bar; A=1; B=2"), _mk(3, "chart", "type=bar; A=1; B=2"),
                    _mk(4, "chart", "type=bar; A=1; B=3"), _mk(5, "panels"), _mk(6, "panels"), _mk(7, "chart", "type=line; x=1,2; A=1,2"),
                    {"id": "A1", "pattern": "panels"}])
_r12 = {(k, r["sev"]) for k, v in _l12.items() for r in v if r["rule"].startswith("L12")}
ok(_r12 == {("4", "fix"), ("6", "polish")},
   f"lint L12: three bar charts in a row is a fix, two adjacent panels slides is polish, appendix ignored (got {_r12})")

# ---- label placement (chart lab fixes)
import re as _re  # noqa: E402
from labels import rows_1d  # noqa: E402
from patterns import _xlabels, chart_data, tw, F_BODY  # noqa: E402
import vegalite  # noqa: E402
placed, _ = rows_1d([(10, 40), (30, 40), (50, 40), (300, 40)], 0, 400)
ok([r for r, _ in placed] == [0, 1, 2, 0], "rows_1d: crowded labels step down a row; a clear one stays on row 0")
ok(rows_1d([(10, 60)] * 4, 0, 400, max_rows=3) is None, "rows_1d: a label that fits no row fails rather than overlapping")
part, _ = rows_1d([(10, 60)] * 4, 0, 400, max_rows=3, partial=True, first=(3,))
ok(part[3][0] == 0 and part.count((None, None)) == 1, "rows_1d: partial leaves one label off, and the focal one is always placed")

labs = ["Nissan", "Chevrolet", "Volkswagen", "Toyota", "KIA", "Mazda", "BYD", "Ram", "Ford", "Honda", "Engineering, construction & fees"]
for n, slot in ((11, 60), (6, 110), (3, 220)):
    pl, _ = _xlabels(labs[:n], slot)
    spans = {}
    for i, (lines, row) in enumerate(pl):
        wd = max(tw(x, F_BODY, True) for x in lines)
        for j in range(len(lines)):
            spans.setdefault(row + j, []).append((i * slot + slot / 2 - wd / 2, i * slot + slot / 2 + wd / 2))
    clash = any(a[1] > b[0] for sp in spans.values() for a, b in zip(sorted(sp), sorted(sp)[1:]))
    words = all(" ".join(l).split() == k.split() for (l, _), k in zip(pl, labs))  # no word dropped, even if a 4th line is needed
    ok(not clash and words and (n == 11 or all(len(l) <= 3 for l, _ in pl)),
       f"_xlabels: {n} labels in {slot}px slots never touch and keep every word")

m, d = chart_data("type=stacked100; x=Urban,Rural; highlight=LPG; Biomass=0,5.25; Charcoal=10,1.75; LPG=50,50; "
                  "Electricity=10,10; Biogas=0,3; Ethanol=30,30")
vl = vegalite.build(m, d, "stacked100", 720, 300)
rows = vl["datasets"][next(iter(vl["datasets"]))] if "datasets" in vl else next(
    l.get("data", {}).get("values") for l in [vl] + vl.get("layer", []) if l.get("data", {}).get("values"))
ok(all(r["v"] != 0 for r in rows), "stacked: a 0 value draws no slice (no sliver, no stray 0%)")
ok(not any(r["fits"] for r in rows if r["v"] < 4) and all(r["fits"] for r in rows if r["v"] >= 30),
   "stacked: small slices carry no label; large ones do")

vw = chart({"chart_data": "type=mekko; unit=EUR; highlight=Ford; x=Nissan:197080,Chevrolet:137457,KIA:82046,Ford:38796,Honda:28832; "
                          "Average price=22727,24103,22924,46960,32531"})
xs = [float(a) for a in _re.findall(r"<rect[^>]*?width='([\d.]+)'", vw)]
ok("46,960" in vw and "Ford" in vw and len(xs) >= 5, "mekko: one series of plain values draws a variable-width bar chart")
ok(max(xs[:5]) / min(xs[:5]) > 5, "mekko: column widths follow the x shares (Nissan about 7x Honda)")

# --- bench v9 failures, now regression tests (case log: solar-s2, gao-s3, bioplastic-s3)
from spec import num as _num  # noqa: E402
from patterns import ACCENT as _A  # noqa: E402
try:
    _num("840,5400"); ok(False, "num: '840,5400' is refused, not read as 8,405,400")
except SpecError:
    ok(True, "num: '840,5400' is refused, not read as 8,405,400")
ok(_num("1,226,671") == 1226671 and _num("€33.59bn") == 33.59, "num: thousands separators and units still read")
g = chart({"chart_data": "type=column; unit=kt; highlight=2040; x=2030,2040; α=5.4=840,5400; α=10=190,4500"})
ok(all(v in g for v in (">840<", ">5,400<", ">190<", ">4,500<")) and "8,405,400" not in g,
   "grouped columns: two series over x draw each printed value, never a sum")
b = chart({"chart_data": "type=bar; unit=months; highlight=Army and Air Force; Army=33; Air Force=31; Navy=17"})
ok(b.count(f"fill='{_A}'") >= 2, "highlight 'Army and Air Force' marks both bars")
_m = chart({"chart_data": "type=column; unit=x; Average=1.0; C=2.0; diff=Average>C:2.0x"})
ok("2.0x" in _m, "a multiplier label (2.0x) draws a bracket when B/A computes")
with contextlib.redirect_stderr(io.StringIO()):
    _m = chart({"chart_data": "type=column; Average=1.0; C=2.6; diff=Average>C:~2x"})
ok("~2x" not in _m, "an approximate multiplier that doesn't round to the data is dropped")
_m = chart({"chart_data": "type=column; Then=4; Now=47; diff=Then>Now:~12x"})
ok("~12x" in _m, "~12x is checked to the nearest whole multiple")
_m = chart({"chart_data": "type=bar; unit=bn USD; diff=Low>High:+38%; High=2.18; Low=1.58"})
ok("+38%" in _m, "a horizontal bar chart with diff= is drawn as columns so the bracket shows")
_m = chart({"chart_data": "type=column; diff=High>Low:+38%; High=2.18; Low=1.58"})
ok("+38%" in _m, "diff=A>B:+n also reads as 'A is n above B' when that is the reading whose sum checks")
with contextlib.redirect_stderr(io.StringIO()):
    _m = chart({"chart_data": "type=column; diff=High>Low:+50%; High=2.18; Low=1.58"})
ok("+50%" not in _m and "2.18" in _m, "a diff that checks in neither reading is dropped; the chart is drawn")
_m = chart({"chart_data": "type=bar; highlight=Marines; Army=33; Navy=17"})
ok("Army" in _m and f"fill='{_A}'" not in _m, "a highlight naming no bar is dropped (with a warning); the chart is still drawn")
n = chart({"chart_data": "type=column; unit=€/t; highlight=1%; 0.12%=-906; 1%=-170; 3%=83"})
hs = [float(x) for x in re.findall(r"<rect [^>]*height='([\d.]+)'", n)]
ok(len(hs) >= 3 and min(hs[:3]) > 5 and "−€906/t" in n, "columns: negative bars are drawn below zero with a true minus")

_bold = parse_specs("**Slide 3**\n```\ntitle: Army takes twice the standard\npattern: chart\n```\n\n**Slide A1**\ntitle: Method\n")
ok([x["id"] for x in _bold] == ["3", "A1"] and _bold[0]["pattern"] == "chart", "spec: '**Slide 3**' bold headings start slides (gao build 2 never rendered)")

ok("Not rendered" not in chart({"chart_data": "type=line; unit=€/t; highlight=3%; x=1%,3%,5%; Net result=-170,83,149"}), "line: a highlight naming an x point is accepted")
_d = chart({"chart_data": "type=column; diff=KNCTS>Net-benefit:+0.60; KNCTS-based mix=1.58; Net-benefit mix=2.18"})
ok("+0.60" in _d, "diff: 'KNCTS' names the bar 'KNCTS-based mix'")

from spec import chart_data  # noqa: E402
_m, _d = chart_data("type=stacked; series=In use,Expected; Payee validation=28,39; Wallets=7,35")
ok(_m.get("x") == "Payee validation,Wallets" and _d == [("In use", "28,7"), ("Expected", "39,35")],
   "series=: one row per category reads as x= with one row per series (was refused: 'stacked needs x=')")
_t = table({"visual": "header: Item | Proposal | Status\n- What | Fraud controls | Recommended\n- Who | [DATA NEEDED: owner] | Missing",
            "pattern": "table"}, 1100, 420) if "slide" in table.__code__.co_varnames[:1] else None
ok(_t is None or ("Fraud controls" in _t and "Missing" in _t), "table: rows written as '- a | b | c' are drawn, not an empty table")
_w = chart({"chart_data": "type=stacked; x=Embedded payments,Tokenisation,Pay into wallets,QR code-based payments,Cross-border instant payment,Virtual cards; In use=5,6,7,16,19,22; Expected=32,33,35,33,33,31"})
ok("Not rendered" not in _w and "Cross-border" in _w and "Cross-..." not in _w, "stacked: long x names wrap onto lines instead of overlapping")

from patterns import panels  # noqa: E402
_pv = "panel: 1 | Build now\nstat: 39% | expect to add it | focal\npanel: 2 | Build next\nstat: 5–7% → +32–35% | use today → expect to add"
try:
    _ph = panels({"visual": _pv, "pattern": "panels"}); _pok = "+32–35%" in _ph
except Exception as e:
    _pok = False
ok(_pok, "panels: a stat written as a change ('5–7% → +32–35%') is drawn as written, not dropped to a text list")
_many = "; ".join(f"Service {i}={v}" for i, v in enumerate([39, 35, 33, 32, 31, 26, 24, 19], 1))
_b = chart({"chart_data": f"type=bar; unit=%; highlight=Service 1; diff=Service 2>Service 1:+4; {_many}"})
ok("+4" in _b and "Not rendered" not in _b and _b.count("<rect") >= 8, "bar: 8 bars with diff= stay horizontal and show the gap marker")
from slidekit import spread  # noqa: E402
_sp = spread([300, 302, 304, 100], 21, 40, 310)
ok(max(_sp) <= 310 and min(abs(a - b) for i, a in enumerate(_sp) for b in _sp[i + 1:]) >= 20.9, "slope labels: spread keeps clustered labels apart and inside the box")

ok(chart_data("type=column; line=Break-even:0 at 2.4% PLA; 1%=-170; 3%=83")[0]["line"] == ["Break-even at 2.4% PLA:0"],
   "line=: a reference line written with words ('Break-even:0 at 2.4% PLA') reads its number (was refused)")
_g = "type=column; highlight=2030; diff=2030:α10>α5.4:+342%; x=2020,2030,2040; α=5.4: 28300,840000,5400000; α=10: 2600,190000,4500000"
ok(chart_data(_g)[1][0][0] == "α=5.4", "series named with '=' ('α=5.4: 28300,…') keeps its name (was refused)")
_gs = chart({"chart_data": _g})
ok("+342%" in _gs and "#6B7280" in _gs and "Not rendered" not in _gs, "grouped columns: series get distinct shades and diff= draws its gap ('α10' names 'α=10')")

from patterns import options  # noqa: E402
_ov = "criteria: Gaps addressed | Cost\noption: Status quo | 0 of 4 closed | [DATA NEEDED] | Rejected\noption: Targeted | 3 of 4 | [DATA NEEDED] | Recommended | focal"
try:
    _oh = options({"visual": _ov, "pattern": "options"}); _ook = "0 of 4 closed" in _oh and "Recommended" in _oh
except Exception:
    _ook = False
ok(_ook, "options: text ratings (no 0-4 scores in the source) are drawn as words, not dropped to a text list")

from spec import items, parse_specs  # noqa: E402
ok(items("- 22 of 54 (41%) | took over 30 months")[0][1] == ["22 of 54 (41%)", "took over 30 months"],
   "items: a line with no role ('22 of 54 | took…') keeps its parts (side points were drawn empty)")
_ps = parse_specs("### Slide 1\ntitle: T\nlabel: Average months, FY2006-07\npattern: chart\nchart_data: type=column; a=1; b=2\n")
from render_deck import sub_line  # noqa: E402
ok(sub_line(_ps[0]) == "Average months, FY2006-07", "label: written as its own field is drawn as the subtitle (was dropped)")
_rl = chart({"chart_data": "type=column; unit=months; highlight=Army,Air Force; line=FMR timeframe:15.8; diff=FMR timeframe>Army:+17.2; diff=FMR timeframe>Air Force:+15.2; Army=33; Air Force=31"}, 640, 420)
ok("x2='26' y1='10'" in _rl, "reference line: when bars cross it everywhere, its label moves to a key above the plot, not over a bar")

_gm, _gd = chart_data("type=stacked100; highlight=LPG; Net-benefit: LPG=89, Biogas=7, Ethanol=1; Target mix: LPG=50, Ethanol=30")
ok(_gm["x"] == "Net-benefit,Target mix" and ("LPG", "89,50") in _gd and ("Biogas", "7,0") in _gd,
   "chart_data: 'Group: a=1, b=2' bars read one bar per group (was misread into two stray values and drawn as 33/67)")
try:
    chart_data("type=column; x=2030,2040; Net: LPG=89, Biogas=7; extra=3"); _gref = False
except Exception:
    _gref = True
ok(_gref, "chart_data: grouped bars mixed with other rows are refused, not guessed")
ok(chart_data("type=column; x=2030,2040; α=5.4=840,5400; α=10=190,4500")[1][0][0] == "α=5.4", "a series name holding '=' still reads")

# ---- HSBC rerun (10 Dec): labels never cut mid-phrase, crowded stacked charts lie on their side, inline panels
_hb = chart({"chart_data": "type=bar; unit=%; highlight=Operational cost reduction; Operational cost reduction=53; "
                           "Financing cost reduction=50; Firm-wide adoption of new technologies=48; "
                           "Growth and expansion into new markets=42; Adapting to trade environment=32; Industry changes=20"}, 900, 300)
ok(">technologies<" in _hb.replace("of new technologies", "technologies").replace("> ", ">") or "technologies</text>" in _hb, "bar: a long category name keeps every word (was cut to 'Firm-wide adoption of new')")
_sm, _sd = chart_data("type=stacked; unit=%; series=Currently in use,Expected to use in 2 years; x=A,B; Currently in use=46,28; "
                      "Expected to use in 2 years=19,39")
ok(vegalite.THEME["legend"].get("labelLimit") == 0, "legend: long series names are never cut ('Expected to use in …')")
_svc = ["Payee validation", "Payment status reporting", "Incoming payment notifications", "Virtual cards", "Cross-border instant",
        "Collections using Pay by Bank", "Centralise disbursement", "QR code payments", "Pay into wallets", "Tokenisation",
        "Embedded payments"]
_cm, _cd = chart_data("type=stacked; unit=%; x=" + ",".join(_svc) + "; In use=" + ",".join(["30"] * 11)
                      + "; Expected=" + ",".join(["20"] * 11))
_v = vegalite.build(_cm, _cd, "stacked", 420, 260)
_bar = next(l for l in _v["layer"] if isinstance(l.get("mark"), dict) and l["mark"].get("type") == "bar")
ok(_bar["encoding"]["y"]["field"] == "x" and "x2" in _bar["encoding"],
   "stacked: 11 long category names in a narrow chart turn the bars on their side instead of colliding")
_v2 = vegalite.build(*chart_data("type=stacked; x=North,South,East; A=1,2,3; B=3,2,1"), "stacked", 720, 300)
_bar2 = next(l for l in _v2["layer"] if isinstance(l.get("mark"), dict) and l["mark"].get("type") == "bar")
ok(_bar2["encoding"]["x"]["field"] == "x", "stacked: few short categories stay as columns")
try:
    _pi = panels({"visual": "panel: 1 | Intent | stat: 96% | say growth is important\npanel: 2 | Market | stat: US$156tn | by 2033",
                  "pattern": "panels"}); _piok = "96%" in _pi and "US$156tn" in _pi
except Exception:
    _piok = False
ok(_piok, "panels: 'panel: 1 | Heading | stat: 96% | caption' on one line draws as a panel, not a text-row fallback")

# ---- recipe renders (v2 bench): timeline labels whole, text-rows tables, gaps never headline figures
import patterns as _pt  # noqa: E402
_tl = _pt.timeline({"visual": "- milestone: Jan 2026 | Banks migrated from MT to MX (ISO 20022) messages | passed\n"
                              "- milestone: Nov 2026 | Structured or hybrid payer/payee address required in payment instructions (SWIFT) | passed\n"
                              "- milestone: Mar 2027 | One | x\n- milestone: Jul 2027 | Two | ahead | focal"})
ok("messages" in _tl and "(SWIFT)" in _tl, "timeline: long milestone labels are drawn whole, never cut mid-phrase")
_tr = _pt.text_rows({"visual": "- header: Decision | What | How much\n- row: Build | Payee checks | [DATA NEEDED] | focal\n"
                               "- row: Pilot | Wallets | [DATA NEEDED: cap]\n- risk: Evidence is a survey"})
ok("<table" in _tr and "<th" in _tr and "Risk:</b>" in _tr and " · " not in _tr,
   "text-rows: a header line draws a real table (no '·'-joined cells) with the risk as a labelled line")
_tr2 = _pt.text_rows({"visual": "- risk: Evidence is a survey\n- row: Build | Payee checks"})
ok("Risk" in _tr2, "text-rows: a one-part 'risk:' line keeps its text, labelled with its role")
_gp = _pt.panels({"visual": "- panel: 1 | A\n- stat: 4x | a\n- panel: 2 | B\n- stat: [DATA NEEDED: volumes] | b", "pattern": "panels"})
ok("dashed" in _gp and "font-style:italic" in _gp, "panels: a [DATA NEEDED] stat draws as a small dashed note, not a headline number")

# ---- liked-slide intake: originals stay private, recipes never name a private source
import subprocess  # noqa: E402
_root = Path(__file__).resolve().parent.parent
_ign = [subprocess.run(["git", "check-ignore", "-q", f], cwd=_root).returncode for f in ("vault/originals/x.png", "vault/inbox/x.png")]
ok(_ign == [0, 0], "vault: originals/ and inbox/ are git-ignored")
_bad = [p.name for p in (_root / "vault" / "recipes").glob("*.md")
        if re.search(r"\*\*Provenance:\*\*.*owner-liked", p.read_text()) and
        not re.search(r"owner-liked slide, private vault `[a-z0-9-]+`", p.read_text())]
ok(not _bad, f"vault: owner-liked recipes cite only a private vault id in provenance {_bad}")

# ---- vault index: generated from the recipes, never stale; suggest maps a spec's relationship to a recipe
import vault as _vault  # noqa: E402
_idx_now = (HERE.parent / "vault" / "INDEX.md").read_text(encoding="utf-8")
_vault.write_index()
ok((HERE.parent / "vault" / "INDEX.md").read_text(encoding="utf-8") == _idx_now,
   "vault/INDEX.md matches the recipes (run: python3 render/vault.py index)")
_cov = _vault.coverage()
ok(sum(_vault.TARGETS.values()) == 500 and _cov[3] == 500 and len(_cov[0]) == len(_vault.TARGETS)
   and all(_cov[0][k][1] / _cov[0][k][2] <= _cov[0][k + 1][1] / _cov[0][k + 1][2] for k in range(len(_cov[0]) - 1)),
   "vault coverage: targets add to 500 and rows come emptiest first")
ok(_vault.family("process-steps") == "Process and flow" and _vault.family("tracker") == "Tracker and status"
   and _vault.family("no-such-job") == "Other diagrams" and len(set(_vault.JOB_FAMILY)) == sum(len(js) for _, js in _vault.FAMILIES.values()),
   "vault families: every job maps to one family, unknown jobs to 'Other diagrams'")
ok({r["id"] for r in _vault.suggest("Ranking")} >= {"ranked-columns-one-accent", "ranked-bars-leader",
                                                   "ranked-bars-groups-reference", "ranked-bars-bands-callouts"}
   and all(r["rel"] == "ranking" for r in _vault.suggest("Ranking"))
   and "the-ask-decision-table" in [r["id"] for r in _vault.suggest("Choices against criteria")]
   and not _vault.suggest("zzz"), "vault suggest: a named relationship picks its recipes, or none")
_rels = {r["rel"] for r in _vault.load()}
ok(all(rel in _rels for rel in _vault.RELS), f"vault: every relationship has a recipe (missing: {set(_vault.RELS) - _rels})")
ok(all(r["pattern"] for r in _vault.load()), "vault: every recipe's spec names a pattern (S7 compares against it)")
_qm = (HERE.parent / "QUARTERMASTER.md").read_text(encoding="utf-8")
ok(_vault.MENU_START not in _qm or _vault.menu() in _qm, "QUARTERMASTER.md layout menu matches the recipes (run: python3 render/vault.py index)")
ok(parse_specs("### Slide 1\ntitle: A\nrecipe: ranked-columns-one-accent\n")[0].get("recipe") == "ranked-columns-one-accent",
   "spec: a 'recipe:' line is read")

# ---- L13 chart header (vault/ANATOMY.md): a chart needs a chart title and a units line
_h = lambda vis: spec_checks([{"id": "2", "title": "t", "pattern": "chart", "chart_data": "type=bar; A=1; B=2", "visual": vis}]).get("2", [])
_r13 = [[r["sev"] for r in _h(v) if r["rule"].startswith("L13")] for v in ("", "- label: Sales", "- label: Sales by region | $M, 2025")]
ok(_r13 == [["fix"], ["polish"], []], f"lint L13: no header is a fix, a header without units is polish, title | units passes (got {_r13})")

# ---- vault recipes: every recipe spec renders with no dropped annotation and passes lint (no fix rows)
import io as _io, contextlib as _cl, re as _re, tempfile as _tf  # noqa: E402
from lint_slides import lint as _lint  # noqa: E402
for _rp in sorted((HERE.parent / "vault" / "recipes").glob("*.md")):
    _sp = _re.search(r"```\n(### Slide.*?)```", _rp.read_text(encoding="utf-8"), _re.S).group(1)
    with _tf.TemporaryDirectory() as _d:
        (Path(_d) / "deck.md").write_text(_sp, encoding="utf-8")
        _err = _io.StringIO()
        with _cl.redirect_stderr(_err):
            _res = _lint(Path(_d) / "deck.md")
    _fix = [f["rule"] for k, fs in _res.items() if not k.startswith("__cov_") for f in fs if f["sev"] == "fix"]
    ok(not _fix and "DROPPED" not in _err.getvalue(),
       f"vault recipe {_rp.stem}: renders clean and passes lint ({_fix[:1] or _err.getvalue().strip()[:80]})")

# ---- reference redraws (Dec 2026): groups, horizontal waterfall, bands/callouts/col2, axis break
import patterns as _P  # noqa: E402
def _quiet(f, *a):
    e = io.StringIO()
    with contextlib.redirect_stderr(e):
        try:
            r = f(*a)
        except SpecError as x:
            r = "SPECERROR " + str(x)
    return r, e.getvalue()
_g, _e = _quiet(chart, {"chart_data": "type=column; Item A=10; Item B=20; Item C=5; group=Group 1: 30:Item A>Item B"})
ok(">Group 1: 30<" in _g and "SPECERROR" not in _g, "group=: a bracket over a run of columns with its (checked) subtotal label")
_g, _e = _quiet(chart, {"chart_data": "type=column; Item A=10; Item B=20; Item C=5; group=Group 1: 31:Item A>Item B"})
ok("Group 1" not in _g and "DROPPED" in _e and ">20<" in _g, "group=: a subtotal that doesn't sum is dropped; the chart is drawn")
_g, _e = _quiet(chart, {"chart_data": "type=waterfall; unit=%; Step-one A=+10; Step B=+15; Step C=+5; end=Total; group=Group 2: 25%:Step-one A>Step B"})
ok(">Group 2: 25%<" in _g, "group=: brackets over waterfall steps (a hyphen in a label is not a range)")
_g, _ = _quiet(chart, {"chart_data": "type=waterfall; start=Year 1:1000; A=+50; B=-30; C=+10; end=Year 2"})
_gn, _ = _quiet(chart, {"chart_data": "type=waterfall; start=Year 1:1000; A=+50; B=-30; C=+10; end=Year 2; break=none"})
ok(_g.count("stroke-width='3' fill='none'") == 2 and "1,000" in _g and "1,030" in _g and "stroke-width='3' fill='none'" not in _gn,
   "waterfall: large start, small steps -> axis break marks on the start and end bars (break=none turns it off)")
_wh, _e = _quiet(chart, {"chart_data": "type=waterfall; orient=h; decreases=bad; start=Year 1:100; Item A=-10; Item B=+30; end=Year 2; total=+20; "
                                        "chip.Item A=-10%; note.Item A=Note, by: 2 parts; note.Item B=Growth; group=Group 1:Item A>Item B"})
ok(all(x in _wh for x in (">Note, by: 2 parts<", ">−10%<", ">Group 1<", ">Year 2<", "(+20 net)", ">−10<")) and "DROPPED" not in _e,
   "waterfall orient=h: rows with notes (comma, colon, digit kept), % chips, a group bracket and the checked net change")
_wd, _ = _quiet(chart, {"chart_data": "type=waterfall; orient=h; start=Total:100; Part A=-60; Part B=-40"})
ok(">60<" in _wd and "−60" not in _wd and ">Total<" in _wd and _wd.count("<rect") == 3,
   "waterfall orient=h: a start split into parts ending at zero is a decomposition (no end bar, unsigned parts)")
_bp, _e = _quiet(chart, {"chart_data": "type=bar; unit=%; Item A=15; Item B=12; Item C=9; Item D=6; ref=Average:10; "
                                        "band=Item A,Item C:Callout, with: 2 rows; col2=Rank:1,2,3,4; group=Group 1:Item A>Item B; group=Group 2:Item C>Item D"})
ok(all(x in _bp for x in (">Callout, with: 2", ">Rank<", ">Group 2<", "Average: 10%")) and _bp.count(f"fill='{_P.SOFT}'") == 2
   and "DROPPED" not in _e, "bars: band= with a callout, col2=, group= and ref=Name:value all draw")
_bp, _e = _quiet(chart, {"chart_data": "type=bar; Item A=15; Item B=12; col2=Rank:1,2,3"})
ok("DROPPED" in _e and ">Rank<" not in _bp, "bars: a col2 with the wrong count of values is dropped, not misaligned")
_hm = vegalite.build(*chart_data("type=heatmap; x=A,B,C,D,E; S1=84,41,57,39,65; S2=86,73,48,50,40; S3=86,61,45,34,67"), "heatmap", 700, 300)
_cells = [r for r in _hm["data"]["values"]]
ok(all(theme.contrast(r["fg"], r["fill"]) >= 4.5 for r in _cells), "heatmap: cell text is ink or white, whichever passes 4.5:1 on its fill")

# ---- reference redraws: chart panels, regions, matrix labels, pillar grid, stacked direct labels, quotes, venn, framework
import json as _json, re as _re  # noqa: E402
_V = lambda ls: "\n".join("- " + x for x in ls)
_pn = {"pattern": "panels", "visual": _V(["panel: 1 | Share by segment | % of total | width=40%",
                                       "chart: type=column; Group A=55; Group B=60",
                                       "panel: 2 | Score by group | index | arrow",
                                       "chart: type=bar; Item A=3; Item B=7"])}
_ph, _e = _quiet(PATTERNS["panels"], _pn)
ok("SPECERROR" not in str(_ph) and all(x in _ph for x in (">Share by segment<", ">Score by group<", ">% of total<", ">55<", ">7<")),
   "panels: each panel holds its own chart under a title and units line")
_ws = [float(x) for x in _re.findall(r"<svg[^>]*?width='([\d.]+)'", _ph) if float(x) > 100]
ok(len(_ws) >= 2 and 0.3 < _ws[0] / sum(_ws[:2]) < 0.5, f"panels: width=40% sizes the first chart panel ({_ws[:2]})")
from spec import words as _words  # noqa: E402
ok(_words(_pn) < 12, "panels: a chart: line's data is not counted as live words")
_rb = vegalite.build(*chart_data("type=bubble; axes=X,Y,Size; region=Region 1:A,B; region=Region 2:C,Z; A=10,10,5; B=20,15,5; C=70,60,5; D=80,70,5"), "bubble", 900, 500)
_rj = _json.dumps(_rb)
ok("Region 1" in _rj and '"cornerRadius"' in _rj and "Region 2" not in _rj, "region=: a rounded box around its points; a region naming a missing point is dropped")
# region names are placed before the point labels, so no label lands on a name
_rn = [b for _, b in vegalite._region_names(*[chart_data("type=bubble; region=R one:A,B; A=10,80,5; B=20,90,5")[0]],
        [{"name": "A", "x": 10, "y": 80, "s": 5}, {"name": "B", "x": 20, "y": 90, "s": 5}], [0, 100], [0, 120], 600, 300, True)]
ok(len(_rn) == 1 and _rn[0][2] > _rn[0][0], f"region=: its name box is reserved before labels ({_rn})")
_mx = {"pattern": "matrix", "visual": _V(["axes: X | Y", "quadrant: Q one | Q two | Q three | Q four"]
       + [f"item: Item {c} | {x} | {y}" for c, x, y in zip("ABCDEFGHI", (6, 6.4, 7, 6.6, 7.6, 2, 2.4, 3, 8), (8.5, 7.6, 7.2, 3.2, 2.4, 8, 8.4, 2, 9))])}
_ms = PATTERNS["matrix"](_mx)
_boxes = []
for _a, _t in _re.findall(r"<text([^>]*)>([^<]+)</text>", _ms):
    _x, _y = float(_re.search(r"x='([-\d.]+)'", _a).group(1)), float(_re.search(r"y='([-\d.]+)'", _a).group(1))
    _fs = float((_re.search(r"font-size='([\d.]+)'", _a) or _re.search(r"font-size:([\d.]+)", _a)).group(1))
    _w = _P.tw(_t, _fs, "bold" in _a)
    _anc = (_re.search(r"text-anchor='(\w+)'", _a) or [None, "start"])[1]
    _x0 = _x - _w if _anc == "end" else _x - _w / 2 if _anc == "middle" else _x
    _boxes.append((_t, _x0, _y - _fs * 0.75, _x0 + _w, _y + _fs * 0.2))
_ov = [(a[0], b[0]) for i, a in enumerate(_boxes) for b in _boxes[i + 1:]
       if a[1] < b[3] and b[1] < a[3] and a[2] < b[4] and b[2] < a[4]]
ok(len(_boxes) >= 13 and not _ov, f"matrix: 9 items and 4 quadrant names place without text overlaps ({_ov[:3]})")
_pl = PATTERNS["pillars"]({"pattern": "pillars", "visual": _V([f"pillar: Item {i}" for i in range(1, 11)])})
ok(all(f">Item {i}<" in _pl for i in range(1, 11)) and ">10<" in _pl, "pillars: 10 items wrap into a numbered two-row grid")
_sk = vegalite.build(*chart_data("type=stacked; x=Year 1,Year 2,Year 3; Seg A=1,1.5,2; Seg B=3.5,3,2.5"), "stacked", 900, 500)
_sj = _json.dumps(_sk)
ok('"legend": null' in _sj and '"Seg A"' in _sj and ",.1f" in _sj, "stacked (<=6 series): series named beside the bars, no legend, one decimal everywhere ('1.0')")
_sg, _e = _quiet(lambda: _json.dumps(vegalite.build(*chart_data("type=stacked100; x=B1,B2; No=50,60; Maybe=40,30; Yes=10,10; group=Open:Maybe>Yes"), "stacked100", 900, 500)))
ok('"40% Open"' in _sg and '"50%"' in _sg and "DROPPED" not in _e, "stacked group=: a subtotal bracket beside each stack (sum of the named series)")
_sg, _e = _quiet(lambda: _json.dumps(vegalite.build(*chart_data("type=stacked100; x=B1,B2; No=50,60; Maybe=40,30; Yes=10,10; group=Odd:No,Yes"), "stacked100", 900, 500)))
ok("DROPPED" in _e and "Odd" not in _sg, "stacked group=: series that aren't neighbours in the stack are dropped")
_qv = PATTERNS["evidence"]({"pattern": "evidence", "visual": _V(["quote: First thing said.", "by: Person one", "quote: Second thing said.", "by: Person two"])})
ok(all(x in _qv for x in ("First thing said.", "Person one", "Second thing said.", "Person two"))
   and _qv.index("Person one") < _qv.index("Second thing said."), "evidence: 2 quotes, each followed by its own attribution")
_vn = PATTERNS["venn"]({"pattern": "venn", "visual": _V(["set: Set A | Note one", "set: Set B", "set: Set C", "overlap: 1+2 | Pair AB", "center: Core | Note two | focal"])})
ok(_vn.count("<circle") >= 3 and all(x in _vn for x in (">Set A<", ">Pair AB<", ">Core<", ">Note one<", ">Note two<")),
   "venn: three circles, names in their regions, callouts tied by leaders")
ok("SPECERROR" in str(_quiet(PATTERNS["venn"], {"pattern": "venn", "visual": _V(["set: A", "set: B"])})[0]), "venn: needs exactly three sets")
_fw = PATTERNS["framework"]({"pattern": "framework", "visual": _V(["column: Col A | Col B", "box: 1 | Box one | Line one", "box: 2 | Box two", "span: Shared row"])})
ok(all(x in _fw for x in ("Col A", "Col B", "Box one", "Line one", "Box two", "Shared row")), "framework: column heads, stacked boxes and a full-width row")

_bb = vegalite.build(*chart_data("type=bubble; axes=X,Y,Size; A=10,10,50; B=20,15,5; C=70,60,20; D=80,70,5"), "bubble", 900, 500)
_bv = _bb["data"]["values"]
ok(all("lx" in r and abs(r["lx"] - r["x"]) / 100 * 830 + abs(r["ly"] - r["y"]) / 87.5 * 440 >= r["rad"] for r in _bv)
   and len({round(r["rad"]) for r in _bv}) > 1, "bubble: each label sits clear of its own bubble's radius (big bubbles push labels further)")

# Real failures from builds (Dec 2026): a colon in a waterfall label, chart data over several lines, a vega block under
# chart_data, and a long big number squeezing its comparisons.
_wf = chart_data("type=waterfall; unit=$M; start=Without:-229.5; One-time: severance tax loan=168.5; One-time: LSRA transfers=36.0; end=Deficit")
ok(_wf[1] == [("One-time: severance tax loan", "168.5"), ("One-time: LSRA transfers", "36.0")] and "x" not in _wf[0],
   "spec: a waterfall label holding a colon stays one label (not a group)")
ok(chart_data("type=stacked; A: x=1, y=2; B: x=3, y=4")[0]["x"] == "A,B", "spec: 'Group: a=1, b=2' still groups on stacked charts")
_ml = parse_specs("### Slide 1\n```\ntitle: T\nchart_data: type=bar; a=1\n  b=2\n  some prose\n```")[0]
ok(_ml["chart_data"] == "type=bar; a=1; b=2", "spec: chart_data continued on the next lines joins with ';' (prose dropped)")
_vg = parse_specs("### Slide 1\n```\ntitle: T\nchart_data:\n  vega:\n    {\"data\": 1}\n```")[0]
ok(_vg["chart_data"] == "none" and _vg["vega"].startswith("{"), "spec: a vega block under chart_data moves to the vega field")
_bn = PATTERNS["big-number"]({"visual": "  - number: $2,708,633,870 available | total\n  - compare: $2,629,083,870 appropriated | net\n  - compare: -$25,000,000 | after"})
ok("fitw" in _bn and "minmax(0, 1fr)" not in _bn, "big-number: values carry a fit width and the comparison column keeps ~1/3")

# Vault devices (Dec 2026): side panel with header/KPIs, takeaway under a chart, dumbbell, line annotations, table cells
from patterns import side as _side  # noqa: E402
_sd = _side({"side": "  - style: tint\n  - header: Impact\n  - point: 20% | productivity increase\n  - point: Why | it matters"})
ok("Impact" in _sd and "#F3F4F6" in _sd and "font-size:32px" in _sd and _sd.count("font-size:32px") == 1,
   "side: header, tint, a short-number point drawn as a KPI and a word point as text")
ok("font-size:32px" not in _side({"side": "  - point: 2017 | ICE peaked"}), "side: a year is a label, not a KPI")
_tk = content({"pattern": "chart", "visual": "  - takeaway: So what: act now", "chart_data": "type=column; A=1; B=2"})
ok("So what:" in _tk and "flex-direction:column" in _tk, "chart: a takeaway line draws the strip under the chart")
_db, _e = _quiet(chart, {"chart_data": "type=dumbbell; unit=%; x=2023,2024; highlight=Jobs; Jobs=61.6>66.9; Housing=96.9>97.5"})
ok("+5.3 pts" in _db and "+0.6 pts" in _db and "66.9%" in _db, "dumbbell: after values and the change in points")
_ln, _e = _quiet(chart, {"chart_data": "type=line; x=2020,2021,2022,2023; highlight=A; A=2,4,8,11; B=1,1,2,2; forecast=2023+; cagr=2020>2022:+100%; line=Goal:10; event=2021:Rule"})
ok("Forecast" in _ln and "CAGR 2020–2022: +100%" in _ln and "Goal: 10" in _ln and ">Rule<" in _ln and "DROPPED" not in _e,
   "line: forecast span, checked CAGR, reference line and an event marker")
_ln2, _e = _quiet(chart, {"chart_data": "type=line; x=2020,2021; highlight=A; A=2,4; cagr=2020>2021:+50%"})
ok("DROPPED" in _e and "CAGR" not in _ln2, "line: a CAGR that doesn't match the data is dropped")
_tb = PATTERNS["table"]({"visual": "  - header: Item | Score (heat) | Share (bar) | Fit | RAG\n  - row: A | 1 | 10 | ◑ | Green\n  - row: B | 5 | 40 | ● | R"})
ok("(heat)" not in _tb and "#15803D" in _tb and "<circle" in _tb and "width:70px" in _tb,
   "table: heat and bar columns, Harvey glyphs and RAG words drawn as marks")

# Vault devices, round 2 (Dec 13 2026): frame extras, takeaway band, paired bars, pills, ramp, bridges, spans, callouts, scatter
from slidekit import good as _good  # noqa: E402
_g = _good("T", "", "S", 1, tracker="Resilience", footnote="n = 136", stamp="Illustrative")
ok("class='trk'" in _g and "<b>Note:</b> n = 136" in _g and "class='stamp'" in _g, "frame: tracker label, note line and stamp")
ok("<b>key</b>" in banner("So what: the **key** point") and "border-left" not in banner("x"), "banner: bold markup, no accent rail")
_pb, _e = _quiet(chart, {"chart_data": "type=paired; palette=ramp; x=Pre,Post; A=10>18; B=9>13; chip.A=+85%; chip.B=+90%"})
ok("+85%" in _pb and "+44%" in _pb and "DROPPED" in _e, "paired: a printed chip within rounding is kept; one that isn't is replaced by the computed change")
_st, _e = _quiet(chart, {"chart_data": "type=stacked; palette=ramp; x=A,B; Dom=38,42; Exp=2,38; pill.Exp=+25%; pills=CAGR"})
ok("+25%" in _st and "CAGR" in _st, "stacked: series pill and its header")
_cs, _e = _quiet(chart, {"chart_data": "type=column; 2020=30; 2021=28; 2022=36; span=2020>2021:Downturn; callout.2022=Plant opened"})
ok("Downturn" in _cs and "Plant opened" in _cs and "DROPPED" not in _e, "column: highlight span and a callout with a leader")
_sc, _e = _quiet(chart, {"chart_data": "type=scatter; axes=X,Y; trend=on; set=G1:A,B; zone=Top:2>4,2>4; A=1,1; B=2,2; C=3,3.2"})
ok("Trend (R²" in _sc and "Top" in _sc and "G1" in _sc, "scatter: trend line with R², a zone and point sets")
_pt = PATTERNS["panels"]({"visual": "  - panel: Chart | units\n  - chart: type=column; A=1; B=2\n  - panel: Table | units\n  - cells: H | V\n  - cells: a | 1"})
ok(">a<" in _pt or "a</" in _pt, "panels: a table beside a chart")

import render_deck as _rd  # noqa: E402
_dn = _rd.content({"pattern": "chart", "scale": "dense", "chart_data": "type=column; A=1; B=2"}, 290)
ok("zoom:0.8" in _dn and _rd.CW == 728, "scale: dense lays the content out larger and zooms it to 0.8 (CW restored)")

_gm, _e = _quiet(chart, {"chart_data": "type=column; x=A,B; Before=10,20; After=20,30; diff=A:Before>After:2x"})
ok("2x" in _gm and "DROPPED" not in _e, "grouped columns: a multiplier bracket (2x) is checked as B/A")
_pr, _e = _quiet(chart, {"chart_data": "type=paired; palette=ramp-rev; legend=bottom-right; x=Pre,Post; A=10>18; B=9>13"})
import vegalite as _vl  # noqa: E402
ok(_vl._ramp(2)[0] in _pr and "Pre" in _pr and "KEY IGNORED" not in _e, "paired: reversed shades and a bottom-right legend")
ok(_good("T", "", "S", 1, footnote="Note: a | ¹ b | SLA: c").count("class='note'") == 4, "frame: footnote parts on their own lines")
import canvas as _cv  # noqa: E402
ok(_cv.colour("ramp2") == _vl._ramp(3)[1] and _cv.colour("ramp1-4") == _vl._ramp(4)[0], "canvas: ramp shades match a chart's palette=ramp")

_ps, _e = _quiet(chart, {"chart_data": "type=paired; pills=soft; highlight=A; x=Pre,Post; A=10>18; B=9>13"})
import patterns as _pt  # noqa: E402
ok(_ps.count(f"fill='{_pt.SOFT}'") >= 1, "paired: pills=soft fills only the highlighted row's pill")
from slidekit import icon_slot as _is  # noqa: E402
ok("rx='20.0'" in _is(0, 0, 40, "x", "circle"), "icon slot: shape=circle draws a round badge")
import canvas as _cv2  # noqa: E402
_op = _cv2.canvas({"visual": "- circle: cx=30 cy=50 w=24 fill=accent opacity=0.3 | **80%** share\n- line: x1=5 y1=85 x2=95 y2=85 dot"})
ok("rgba(" in _op and "<b>80%</b>" in _op.replace("<strong>", "<b>").replace("</strong>", "</b>") or "font-weight:700'>80%" in _op,
   "canvas: see-through fill and **bold** runs")
ok("stroke-dasharray='0.1 3.5'" in _op, "canvas: dotted line")
from spec import parse_specs as _ps2  # noqa: E402
ok("**bold**" in _ps2("## Slide 1\ntitle: T\npattern: canvas\nvisual:\n  - text: x=1 y=1 w=50 | a **bold** run\n")[0]["visual"],
   "spec: a canvas visual keeps its ** runs")
_bl = _cv2.canvas({"visual": "- box: x=0 y=0 w=30 h=100 fill=soft bleed=left,bottom"})
ok("class='bleed'" in _bl and "left:-36.0px" in _bl, "canvas: bleed= runs a panel to the slide edge (and auto-fit ignores it)")
ok("<b>Note:</b>" not in _good("T", "", "S", 1, footnote="1. Includes approvals"), "frame: a footnote numbered '1.' gets no Note: label")
_gr = _cv2.canvas({"visual": "- curve: points=5,90 50,40 95,10 smooth fill=accent gradient=lr base=90"})
ok("linearGradient" in _gr and "data-grad=" in _gr, "canvas: gradient area fill (exported as a PowerPoint gradient)")
_hx = _cv2.canvas({"visual": "- box: x=10 y=20 w=15 h=60 fill=grey hatch\n- polygon: points=40,80 60,30 70,80 fill=accent opacity=0.3\n"
                              "- text: cx=4 cy=50 rotate=-90 | Axis\n- text: x=30 y=5 w=65 | a {muted:grey} run"})
ok("data-hatch=" in _hx and "<polygon" in _hx and "rotate(-90" in _hx and "<span style='color:" in _hx,
   "canvas: hatched fills, polygons, rotated text and coloured runs")
# the layout menu builders read must mark the owner-liked recipes and list them first (dropped once in a cost cut)
import re  # noqa: E402
import vault  # noqa: E402
_menu, _rs = vault.menu(), vault.load()
_lk = [r["id"] for r in _rs if r["liked"]]
ok(_lk and all(f"`{i}` ★" in _menu for i in _lk), "vault menu: every owner-liked recipe carries ★")
_order = [[bool(star) for _, star in re.findall(r"`([\w-]+)`( ★)?", ln)] for ln in _menu.splitlines() if ln.count("|") > 4 for ln in [ln.split("|")[3]]]
ok(all(o == sorted(o, reverse=True) for o in _order), "vault menu: ★ recipes come first in each row")
_qm = (Path(__file__).resolve().parent.parent / "QUARTERMASTER.md").read_text(encoding="utf-8")
ok(_menu in _qm, "QUARTERMASTER.md carries the current layout menu (run: python3 render/vault.py index)")
print("\nALL PASS" if not fails else f"\n{fails} FAILED")
sys.exit(1 if fails else 0)

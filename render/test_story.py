#!/usr/bin/env python3
"""Tests for check_story.py and the driver strip: python3 render/test_story.py"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_story import check  # noqa: E402
from render_deck import slide_html  # noqa: E402
from spec import parse_specs, words  # noqa: E402

fails = 0


def ok(cond, what):
    global fails
    print(("PASS " if cond else "FAIL ") + what)
    fails += not cond


def rules(md):
    return [r[1].split()[0] for r in check(parse_specs(md), recipes=False) if not r[1].startswith(("S13", "S14", "S15"))]  # S13-S15: own tests


HEAD = "### Slide 1\ntitle: Summary\nshow: the answer\npattern: text-rows\n\n"
TAIL = "\n### Slide 9\ntitle: The ask\nshow: approve it\npattern: text-rows\n"
BIG = HEAD + "### Slide 2\ntitle: The mix avoids more\nshow: 2.18 vs 1.58 bn USD, 38% higher\npattern: big-number\n" + TAIL
ok(rules(BIG) == ["S1", "S3"], "two compared numbers drawn as big numbers, with no driver: S1 and S3")
COL = HEAD + "### Slide 2\ntitle: The mix avoids more\nshow: 2.18 vs 1.58 bn USD, 38% higher\npattern: chart\nchart_data: type=column; unit=bn USD; highlight=Mix; Mix=2.18; Target=1.58\n" + TAIL
ok(rules(COL) == ["S2", "S3"], "a gap chart with a highlight but no diff: S2 (and S3)")
GOOD = HEAD + ("### Slide 2\ntitle: The mix avoids more\nshow: 2.18 vs 1.58 bn USD, 38% higher\npattern: chart\n"
               "chart_data: type=column; unit=bn USD; highlight=Mix; diff=Target>Mix:+38%; Mix=2.18; Target=1.58\n"
               "driver: LPG is 89% of stoves in the mix vs 50% in the target\n") + TAIL
ok(rules(GOOD) == [], "a gap chart with a diff bracket and a driver passes")
ok(rules(GOOD.replace("driver: LPG", "driver: n/a — this slide is the driver; LPG")) == [], "driver: n/a with a reason answers S3")
ok(rules(HEAD + "### Slide 2\ntitle: Shares\nshow: 70% vs 30% of homes\npattern: big-number\n" + TAIL) == [], "two shares of one whole (70% vs 30%) are not a gap")
ok(rules(GOOD.replace("highlight=Mix", "highlight=Mix (LPG-led)").replace("Mix=2.18", "Mixed=2.18").replace("Target>Mix", "Target>Mixed")) == ["S5"],
   "a highlight naming no bar: S5")
ok(rules("### Slide 2\ntitle: X\nshow: 2.18 vs 1.58, 38% higher\npattern: big-number\n" + TAIL) == [], "the first and last main slides are not checked for S1/S3")
s = parse_specs(GOOD)[1]
html = slide_html(s, 2)
ok("<b>Why:</b> LPG is 89%" in html, "the driver is drawn on the slide as a 'Why:' strip")
ok(words(s) > words({k: v for k, v in s.items() if k != "driver"}), "driver words count toward the word budget")
ok("Why:" not in slide_html(parse_specs(GOOD.replace("driver: LPG", "driver: n/a — LPG"))[1], 2), "driver: n/a is not drawn")
REF = HEAD + "### Slide 2\ntitle: Two services miss\nshow: Army 33 and Air Force 31 months vs the 15.8-month standard\npattern: chart\nchart_data: type=bar; unit=months; highlight=Army,Air Force; line=Standard:15.8; Army=33; Air Force=31; Navy=17\ndriver: n/a — the standard is the comparison\n" + TAIL
ok(rules(REF) == [], "bars against a reference line (line=) need no diff bracket")
ok(rules(GOOD.replace("diff=Target>Mix:+38%", "diff=Target>Mix:+50%")) == ["S5"], "a bracket whose sum doesn't check (dropped by the renderer): S5")
ok(rules(GOOD.replace("highlight=Mix;", "highlight=Mix; marker=Break-even:2.4;")) == ["S5"], "an unknown chart key (ignored by the renderer): S5")
PAN = HEAD + "### Slide 2\ntitle: Two builds\nshow: the two builds\npattern: panels\nvisual:\n  - panel: 1 | Now\n  - stat: 3 to 4 to 5 | x\n  - stat: 9 | y\n" + TAIL
ok("S6" in rules(PAN), "a panels slide whose lines don't fit is flagged S6, not silently drawn as a list")
PANOK = HEAD + "### Slide 2\ntitle: Two builds\nshow: the two builds\npattern: panels\nvisual:\n  - panel: 1 | Now\n  - stat: 19% → 33% | x\n  - panel: 2 | Next\n  - stat: 9 | y\n" + TAIL
ok("S6" not in rules(PANOK), "a 'from → to' stat in panels draws as asked: no S6")

# ---- S7 recipe first (forced on here; in the pack it switches on with the layout menu in QUARTERMASTER.md)
def r7(md):
    # S7a-g only: S7h (★ first) has its own tests below
    return [r[1] for r in check(parse_specs(md), recipes=True) if r[1].startswith("S7") and r[1][:3] not in ("S7h", "S7i")]
_RK = "### Slide 1\ntitle: A leads\nrelationship: ranking\n{rec}pattern: chart\nfocal: A\nchart_data: type=bar; highlight=A; A=5; B=3; C=2\nsource: s\n"
ok(any(x.startswith("S7a") for x in r7(_RK.format(rec=""))), "S7a: a slide with no recipe line is flagged")
ok(not r7(_RK.format(rec="recipe: ranked-bars-leader\n")), "S7: a slide that follows its recipe passes")
ok(any(x.startswith("S7b") for x in r7(_RK.format(rec="recipe: no-such-recipe\n"))), "S7b: an unknown recipe id is flagged")
ok(any(x.startswith("S7c") for x in r7(_RK.format(rec="recipe: ranked-columns-one-accent\n"))),
   "S7c: a bar chart under the columns recipe is off-recipe")
ok(any(x.startswith("S7d") for x in r7(_RK.format(rec="recipe: none\n"))), "S7d: 'none' with no reason when a recipe fits is flagged")
ok(not r7(_RK.format(rec="recipe: none (closest ranked-bars-leader): the source ranks only two items\n")),
   "S7: 'none (closest X): why' is accepted")
ok(any(x.startswith("S7f") for x in r7(_RK.format(rec="recipe: none (closest pillars-claim-with-reasons): five supports exceed the 3-4 pillar limit\n"))),
   "S7f: 'none' because of an item-count mismatch is an excuse: adapt the recipe")
ok(not r7(_RK.format(rec="recipe: ranked-bars-leader (adapted): five bars, no quote\n")), "S7: an adapted recipe passes")
_CV = "### Slide 1\ntitle: A leads\nrelationship: one number\nrecipe: big-number-with-comparison (adapted): x\npattern: canvas\nfocal: A\nvisual:\n  - text: x=0 y=0 w=50 h=20 size=60 | 73%\n  - box: x=0 y=30 w=100 h=20 fill=soft\n  - text: x=2 y=32 w=90 h=10 | rest\nsource: s\n"
ok(any(x.startswith("S7g") for x in r7(_CV)), "S7g: a canvas of only text and boxes has no visual device")
ok(not any(x.startswith("S7g") for x in r7(_CV.replace("  - box:", "  - chevron:"))), "S7g: a chevron is a visual device")
_LEAK = _RK.format(rec="recipe: ranked-bars-leader\n").replace("title: A leads", "title: FORMAT EXAMPLE: Item A leads Item B")
ok(any(x.startswith("S7e") for x in r7(_LEAK)), "S7e: recipe placeholder text copied into a deck is flagged (blocking)")
ok(not [r for r in check(parse_specs(_RK.format(rec=""))) if r[1].startswith("S7")] or "layout-menu" in
   (Path(__file__).resolve().parent.parent / "QUARTERMASTER.md").read_text(encoding="utf-8"),
   "S7 stays off until the pack carries the layout menu")

# ---- S8 chart not drawn: a refused chart gets its own row with the syntax for its type
_BAD = "### Slide 2\ntitle: Usage by feature\nshow: usage\npattern: chart\nchart_data: type=stacked; x=A,B,C; In use=1,2,3; Expected=4,5\nsource: s\n"
_r8 = [r for r in check(parse_specs(HEAD + _BAD + TAIL), recipes=False) if r[1].startswith("S8")]
ok(_r8 and "x=2024,2025,2026" in _r8[0][3], "S8: a stacked chart the renderer refuses is flagged with the stacked syntax")

# ---- S9 gaps on the slide, S10 stray text-rows line
_G1 = "### Slide 2\ntitle: Kerf\nshow: kerf\npattern: panels\nvisual:\n  - panel: 1 | A\n  - stat: 4x | a\n  - panel: 2 | B\n  - stat: [DATA NEEDED: volumes] | b\n"
ok("S9" in rules(HEAD + _G1 + TAIL), "S9: a placeholder in a stat slot is flagged")
_G2 = "### Slide 2\ntitle: Ask\nshow: ask\npattern: text-rows\nvisual:\n  - row: How much | [DATA NEEDED]\n  - row: Return | [DATA NEEDED]\n  - row: Who | [DATA NEEDED]\n"
ok("S9" in rules(HEAD + _G2 + TAIL), "S9: three placeholder cells on one slide are flagged")
_G3 = "### Slide 2\ntitle: Ask\nshow: ask\npattern: text-rows\nvisual:\n  - tracker: Build | Pilot\n  - row: Build | x\n"
ok("S10" in rules(HEAD + _G3 + TAIL), "S10: a role text-rows doesn't draw is flagged")
_G4 = "### Slide 2\ntitle: Ask\nshow: ask\npattern: text-rows\nvisual:\n  - row: What | Scope A\n  - row: Still needed | [DATA NEEDED: cost, owner]\n  - risk: survey base\n"
ok("S9" not in rules(HEAD + _G4 + TAIL) and "S10" not in rules(HEAD + _G4 + TAIL), "S9/S10: one 'Still needed' line and a risk line pass")
_EMPTY = "### Slide 2\ntitle: Usage\nshow: usage\npattern: chart\nchart_data: vega:\nsource: s\n"
ok("S8" in rules(HEAD + _EMPTY + TAIL), "S8: a chart slide with no values to draw (empty box) is flagged")
# ---- S11/S12 deck variety and frame (decks of 5+ main slides only)
def _deck(slides):
    out = ""
    for i, (title, body) in enumerate(slides, 1):
        out += f"### Slide {i}\ntitle: {title}\nshow: x\n{body}\n"
    return out
_FR = "tracker: Part\n"
_B = "title-style: band\n"
_V = [("Online grows faster than stores", _FR + _B + "pattern: big-number\n"),
      ("Carrier rates jump in December", _FR + "pattern: chart\nchart_data: type=bar; A=5; B=3\n"),
      ("Duty-free parcels end in July", _FR + "pattern: timeline\n"),
      ("Marketplace growth beats own-site growth", _FR + "pattern: pillars\n"),
      ("Approve three workstreams this month", _FR + _B + "pattern: text-rows\n")]
def r11(md):
    return sorted({r[1].split()[0] for r in check(parse_specs(md), recipes=False) if r[1][:3] in ("S11", "S12")})
ok(r11(_deck(_V)) == [], "S11/S12: a varied, framed deck passes")
_V2 = list(_V); _V2[2] = ("Duty-free parcels end in July", _FR + "pattern: panels\n"); _V2[1] = ("Carrier rates jump in December", _FR + "pattern: big-number\n")
ok("S11a" in r11(_deck(_V2)), "S11a: number columns on 4 of 5 slides (and back to back) is flagged")
_V3 = list(_V); _V3[1] = ("Online grows faster than stores this year", _V[1][1])
ok("S11c" in r11(_deck(_V3)), "S11c: two titles making the same point are flagged")
ok("S12a" in r11(_deck([(t, b.replace(_FR, "")) for t, b in _V])), "S12a: main slides with no tracker are flagged")
ok("S12b" in r11(_deck([(t, b.replace(_B, "")) for t, b in _V])), "S12b: an opener and ask with no band are flagged")
_V4 = list(_V); _V4[4] = (_V[4][0], _V[4][1] + "visual:\n  - row: Cost | [DATA NEEDED: budget]\n")
ok("S12c" in r11(_deck(_V4)), "S12c: [DATA NEEDED] in the ask's body is flagged")
ok(r11(_deck(_V[:4])) == [], "S11/S12 are off for decks under 5 main slides")

# ---- S7h/S7i/S11d: build from the owner-liked (★) recipes, and keep their devices
import re as _re  # noqa: E402
_star = "ranked-bars-groups-reference"
_rspec = _re.search(r"```\n### Slide 1\n(.*?)```", (Path(__file__).resolve().parent.parent / "vault" / "recipes" /
                    f"{_star}.md").read_text(encoding="utf-8"), _re.S).group(1).replace("FORMAT EXAMPLE: ", "")
_rspec = _re.sub(r"Sector ([A-J])", r"Trade \1", _rspec).replace("Group 1", "Women")
def r7h(md):
    return sorted({r[1].split()[0] for r in check(parse_specs(md), recipes=True) if r[1].split()[0] in ("S7h", "S7i", "S11d")})
_plain = "relationship: ranking\nrecipe: ranked-bars-leader\npattern: chart\nchart_data: type=bar; A=5; B=3\n"
ok("S7h" in r7h("### Slide 1\ntitle: A leads\n" + _plain), "S7h: our own recipe where a ★ one fits is flagged")
ok("S7h" not in r7h("### Slide 1\ntitle: A leads\n" + _plain.replace("ranked-bars-leader", f"ranked-bars-leader (not ★ {_star}): two bars only")),
   "S7h: a stated reason the ★ recipe can't show it is accepted")
ok("S7h" not in r7h("### Slide A1\ntitle: A leads\n" + _plain), "S7h: appendix slides are exempt")
ok("S7h" not in r7h("### Slide 1\ntitle: Approve it\nrelationship: choices\nrecipe: the-ask-decision-table\npattern: text-rows\n"),
   "S7h: the ask's own decision table is exempt")
ok(r7h("### Slide 1\n" + _rspec) == [], "S7h/S7i: the ★ recipe's own spec, filled in, passes")
ok("S7i" in r7h(f"### Slide 1\ntitle: A leads\nrelationship: ranking\nrecipe: {_star}\npattern: chart\n"
                "chart_data: type=bar; A=5; B=3\n"), "S7i: a ★ recipe named with its devices dropped is flagged")
_d = [("Online grows faster than stores", _FR + _B + _plain), ("Carrier rates jump in December", _FR + _plain),
      ("Duty-free parcels end in July", _FR + _plain), ("Marketplace growth beats own-site growth", _FR + _plain),
      ("Approve three workstreams this month", _FR + _B + "pattern: text-rows\n")]
ok("S11d" in r7h(_deck(_d)), "S11d: a deck with no ★ slides where ★ recipes fit is flagged")
_d2 = [(t, _rspec.split("\n", 1)[1]) if i < 2 else (t, b) for i, (t, b) in enumerate(_d)]
_d2 = [(t, _FR + b) for t, b in _d2]
ok("S11d" not in r7h(_deck(_d2)), "S11d: two of three such slides on ★ recipes passes")

# ---- S13 insight: a comparison, a reason and a consequence on every main slide but the ask
def r13(md):
    return sorted({r[1].split()[0] for r in check(parse_specs(md), recipes=False) if r[1].startswith("S13")})
_good = ("so_what: Returns now cost more than shipping\ndriver: Fit is the top reason, 52% of returns\n"
         "chart_data: type=bar; unit=%; Online=19.3; Stores=15.8; Fraud=11; Other=12\n")
_ask = "### Slide 3\ntitle: Approve it\nso_what: Approve the plan\n"
ok(r13("### Slide 1\ntitle: A\nso_what: Fund returns first\n" + _good.split("\n", 1)[1] + "### Slide 2\ntitle: B\n" + _good + _ask) == [],
   "S13: slides with a comparison, a reason and a consequence pass (the opener may recommend, the ask is exempt)")
ok(r13("### Slide 1\ntitle: A\n" + _good + "### Slide 2\ntitle: B\nso_what: Prices rise\ndriver: x\nvisual:\n  - stat: 49% | growth\n" + _ask) == ["S13a"],
   "S13a: a slide drawing one figure is thin")
ok(r13("### Slide 1\ntitle: A\n" + _good + "### Slide 2\ntitle: B\n" + _good.replace("driver: Fit is the top reason, 52% of returns\n", "") + _ask) == ["S13b"],
   "S13b: a slide with no driver has no reason")
ok(r13("### Slide 1\ntitle: A\n" + _good + "### Slide 2\ntitle: B\n" + _good.replace("so_what: Returns now", "so_what: Shift budget: returns now") + _ask) == ["S13c"],
   "S13c: a so-what that is an action is flagged (not on the opener)")

ok(r13("### Slide 1\ntitle: A\n" + _good + "### Slide 2\ntitle: B\n" + _good.replace("driver: Fit is the top reason, 52% of returns", "driver: n/a, the source gives no cause") + _ask) == ["S13b"],
   "S13b: driver: n/a is no reason")

ok(r13("### Slide 1\ntitle: A\n" + _good + "### Slide 2\ntitle: B\n" + _good + "notes: Customs took $1bn on 246m parcels; Shein fell 8%. Online=19.3%\n" + _ask) == ["S13d"],
   "S13d: proof figures only in notes are flagged")
ok(r13("### Slide 1\ntitle: A\n" + _good + "### Slide 2\ntitle: B\n" + _good + "notes: Say 19.3 first, then pause for 2 minutes in 2027.\n" + _ask) == [],
   "S13d: figures already drawn, plain counts and years in notes pass")

_sw = parse_specs(GOOD.replace("driver: LPG", "so_what: Margins fall a point\ndriver: LPG"))[1]
ok("So what:</b> Margins fall a point" in slide_html(_sw, 2), "so_what is drawn on the slide as 'So what:'")
ok("So what:" not in slide_html(dict(_sw, so_what_drawn="yes"), 2), "so_what_drawn: yes leaves it to the slide's own takeaway")

# ---- S14 foot is source only; S15 human voice (eval case 12 runs through the code check too)
ok([r[1].split()[0] for r in check(parse_specs("### Slide 1\ntitle: A\nfootnote: † Search summary\npage-number: 3\n"), recipes=False)
    if r[1].startswith("S14")] == ["S14", "S14"], "S14: a footnote and a page number are flagged")
_ev = (ROOT / "maintainer/evals/12-human-voice.md").read_text().split("## Input")[1].split("## Answer key")[0]
_v = {r[0] for r in check(parse_specs(_ev), recipes=False) if r[1].startswith("S15")}
ok(_v == {"1", "3", "4", "5"}, f"S15: eval case 12 flags slides 1, 3, 4, 5 and passes slide 2 ({sorted(_v)})")

_t = lambda *ts: [r[2] for r in check(parse_specs("".join(f"### Slide {i}\ntitle: {t}\n" for i, t in enumerate(ts, 1))), recipes=False)
                  if r[1].startswith("S15")]
ok(len(_t("AI referrals converted 72% better, so fix product data", "Returns run at 19.3% of sales")) == 1,
   "S15: a 'fact, so do X' title is flagged")
ok(_t("Returns run at 19.3%, so they cost more than shipping", "Walmart grew 49%") == [],
   "S15: 'X, so <consequence>' on one title passes")
ok(any("all use 'X, so Y'" in q for q in _t("A rose 5%, so costs climb", "B fell, so margins shrink", "C grew, so share moves")),
   "S15: three 'X, so Y' titles in one deck are flagged as a habit")

_src = lambda v: [r for r in check(parse_specs(f"### Slide 1\ntitle: Returns run at 19.3% of sales\nsource: {v}\n"), recipes=False)
                  if r[1].startswith("S14")]
ok(len(_src("Logistics Management [36]; owners and dates proposed by this deck")) == 1, "S14: a caveat in the source line is flagged")
ok(_src("NRF and Happy Returns, 15 Oct 2025 [39]; Bloomberg † [53]; † search summary") == [], "S14: sources plus a short † key pass")

print("ALL PASS" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)

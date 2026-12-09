#!/usr/bin/env python3
"""Tests for check_story.py and the driver strip: python3 render/test_story.py"""
import sys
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
    return [r[1].split()[0] for r in check(parse_specs(md))]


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
print("ALL PASS" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""Coded pre-check for the number checker: trace every figure in a deck to the source, and recheck shown sums.

    python3 render/trace_numbers.py source.md deck.md [--json]

Prints checker rows: | id | trace | slide | severity | rule | quote | fix |. Every row is a lead for the number
checker (an agent) to confirm by hand, never a verdict, so severity is always `fix`. Exit code 1 if any row.

T1 untraced: a figure that is not in the source and is not a share, ratio or growth % of two source figures.
   Rounding and unit words are allowed (58% for 58.2%; 6.7M for 6,700,000). Years and small counts (<= 12) are skipped.
   Sums and differences are not auto-derived (with many source numbers, pairwise sums match almost anything),
   so a derived figure is flagged unless its sum is shown in the deck ("15.7 + 5.8 = 21.5"), which counts as traced.
T2 arithmetic: a sum shown on the slide ("15.7 + 5.8 = 21.5", "21.5 ÷ 302.7 = 7%") that does not compute.
T3 inconsistent: the same metric and period listed with different values on different slides, from each slide's
   `numbers:` field (value | unit | metric | period). One figure, one value everywhere in the deck.

Limits: values printed only inside a source chart image are not in source text, so they flag as untraced
(transcribe them into the source, or check against the image). Meaning (base, period, scope, overclaim) is the
agent's job: this script only knows numbers.
"""
import bisect
import itertools
import json
import re
import sys

NUM = re.compile(r'(?<![\w.])[$€£]?\s?(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s?(%|percent|bn|billion|b\b|m\b|million|mn|k\b|thousand|trillion|tn\b|trn\b)?', re.I)
SCALE = {'bn': 1e9, 'billion': 1e9, 'b': 1e9, 'm': 1e6, 'million': 1e6, 'mn': 1e6, 'k': 1e3, 'thousand': 1e3, 'trillion': 1e12, 'tn': 1e12, 'trn': 1e12}
YEAR_RANGE = re.compile(r'\b((?:19|20)\d\d)\s?[–-]\s?(?:\d{2}|(?:19|20)\d\d)\b')
SHOWN = re.compile(r'(\d[\d,]*(?:\.\d+)?)\s*([+\-−–×x*÷/])\s*(\d[\d,]*(?:\.\d+)?)\s*=\s*(\d[\d,]*(?:\.\d+)?)\s*(%?)')


def numbers(text):
    """[(raw, value, kind, tolerance)]; tolerance is half the last shown digit."""
    out = []
    for m in NUM.finditer(text):
        raw, unit = m.group(1), (m.group(2) or '').lower()
        try:
            v = float(raw.replace(',', ''))
        except ValueError:
            continue
        dec = len(raw.split('.')[1]) if '.' in raw else 0
        pct = unit in ('%', 'percent')
        sc = 1 if pct else SCALE.get(unit, 1)
        out.append((m.group(0).strip(), v * sc, 'pct' if pct else 'abs', 0.5 * 10 ** (-dec) * sc))
    return out


def _pool(source_text):
    sn = numbers(source_text)
    base = set()
    for _, v, _, _ in sn:
        if v:
            base |= {round(v * f, 6) for f in (1, 1e3, 1e6, 1e9, 1e12, 1e-3, 1e-6, 1e-9, 1e-12)}  # same figure without its unit word
    absn = sorted({round(v, 6) for _, v, k, _ in sn if k == 'abs' and v > 0})[:500]
    shares = set()
    for a, b in itertools.permutations(absn, 2):
        shares.add(a / b * 100)                      # a share (a < b) or a ratio as % (a > b)
        if a > b:
            shares.add((a / b - 1) * 100)            # growth from b to a
    return sorted(base), sorted(shares)


def _hit(v, tol, pool):
    i = bisect.bisect_left(pool, v - tol - 1e-9)
    return i < len(pool) and pool[i] <= v + tol + 1e-9


def slides(deck_text):
    """[(label, text)] split on '### Slide n', '### Slide A1 (appendix)' or '### Appendix A1' headings;
    text before the first heading is 'deck'."""
    parts = re.split(r'^#+\s*\**\s*(?:Slide|Appendix)\s+([A-Z]?\d+)\b.*$', deck_text, flags=re.M | re.I)
    out = [('deck', parts[0])] if parts[0].strip() else []
    out += [(parts[i], parts[i + 1]) for i in range(1, len(parts) - 1, 2)]
    return out


def _calc(a, op, b):
    if op == '+':
        return a + b
    if op in '-−–':
        return a - b
    if op in '×x*':
        return a * b
    return a / b if b else None


def _shown(text):
    """[(match, result_shown, computed)] for every 'a op b = c' on the text."""
    out = []
    for m in SHOWN.finditer(text):
        a, op, b = float(m.group(1).replace(',', '')), m.group(2), float(m.group(3).replace(',', ''))
        c, pct = float(m.group(4).replace(',', '')), m.group(5)
        if op in '-−–' and float(a).is_integer() and 1900 <= a <= 2100 and float(b).is_integer() and (b < 100 or 1900 <= b <= 2100):
            continue  # a year range such as 2021–22 or 2021–2024, not a subtraction
        got = _calc(a, op, b)
        if got is not None:
            out.append((m, c, got * 100 if pct and op in '÷/' else got))
    return out


def _ok(m, c, got):
    dec = len(m.group(4).split('.')[1]) if '.' in m.group(4) else 0
    return abs(got - c) <= 0.5 * 10 ** (-dec) + 1e-9, dec


def _drawn(text):
    """A canvas slide (pattern: canvas) lists coordinates, sizes and axis ticks as key=value: those are layout, not
    figures. Keep only what the canvas draws as text (and a chart object's data); see canvas.strip_geometry."""
    if not re.search(r'^\s*pattern:\s*canvas\b', text, re.M | re.I):
        return text
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from canvas import strip_geometry
    return strip_geometry(text)


def check(source_text, deck_text):
    base, shares = _pool(source_text)
    # results of correct sums shown anywhere in the deck count as traced (the working is on the slide)
    worked = sorted({round(c, 6) for m, c, got in _shown(deck_text) if _ok(m, c, got)[0]})
    base = sorted(set(base) | set(worked))
    rows, seen = [], set()
    for label, text in slides(deck_text):
        text = _drawn(text)
        plain = YEAR_RANGE.sub(r'\1', text)  # '2021–22' is one period, not the figure 22
        for raw, v, kind, tol in numbers(plain):
            if kind == 'abs' and float(v).is_integer() and (v <= 12 or 1900 <= v <= 2100):
                continue
            if _hit(v, tol, base) or (kind == 'pct' and _hit(v, tol, shares)) or (label, raw) in seen:
                continue
            seen.add((label, raw))
            rows.append({'rule': 'T1 untraced', 'slide': label, 'quote': raw,
                         'fix': 'Not found in the source text. Confirm it (chart image? derived? show the sum) or replace it'})
        for m, c, got in _shown(text):
            ok, dec = _ok(m, c, got)
            if not ok:
                rows.append({'rule': 'T2 arithmetic', 'slide': label, 'quote': m.group(0).strip(),
                             'fix': f'Computes to {got:.{max(dec, 1)}f}{m.group(5)}. Correct the figure or the sum'})
    rows += consistency(deck_text)
    for i, r in enumerate(rows, 1):
        r['id'] = f'TR{i}'
    return rows


NUMS_FIELD = re.compile(r'^numbers:[ \t]*(.*(?:\n[ \t]+(?![a-z_]+:\s).*)*)', re.M)


_STOP = {'printed', 'source', 'per', 'the', 'and', 'for', 'from', 'with', 'derived', 'calculated', 'total', 'count'}


def _norm(t):
    return re.sub(r'[^a-z0-9%]+', ' ', (t or '').lower()).strip()


def consistency(deck_text):
    """T3: the same (metric, unit, period) with different values on different slides. A metric that one slide
    itself lists with two values ('deaths avoided' for two scenarios) has several values by design: skipped."""
    entries = []
    for label, text in slides(deck_text):
        m = NUMS_FIELD.search(text)
        if not m:
            continue
        for entry in re.split(r';|\n', m.group(1)):
            parts = [p.strip() for p in entry.split('|')]
            if len(parts) < 3:
                continue
            vals = numbers(YEAR_RANGE.sub(r'\1', parts[0]))
            if len(vals) != 1 or re.search(r'[+×x÷/*=]|\d\s*[−-]\s*\d', parts[0]):
                continue  # 'Net 89+7+3+1' or '10,871 − 7,988' is working, not one figure
            raw, v, kind, tol = vals[0]
            # builders order the fields 'value | unit | metric' or 'value | metric | unit': key on the words of both
            words = frozenset(w for w in re.findall(r'[a-z]{3,}', (parts[1] + ' ' + parts[2]).lower()) if w not in _STOP)
            if len(words) < 2:
                continue  # 'gap', 'share': too generic to say two slides mean the same figure
            per = _norm(parts[3]) if len(parts) > 3 and re.search(r'\d', parts[3]) else ''  # 'printed' is a note, not a period
            entries.append((label, (words, kind), raw, v, tol, per, max(parts[1], parts[2], key=len)))
    multi = {k for k in {e[1] for e in entries}
             if any(len({round(e[3], 9) for e in entries if e[1] == k and e[0] == l}) > 1 for l in {e[0] for e in entries})}
    seen, rows = {}, []
    for label, key, raw, v, tol, per, name in entries:
        if key in multi:
            continue
        for (l0, raw0, v0, tol0, per0) in seen.get(key, []):
            if l0 != label and (per == per0 or not per or not per0) and abs(v - v0) > max(tol, tol0) + 1e-9:
                rows.append({'rule': 'T3 inconsistent', 'slide': label, 'quote': f"{name}: {raw} here, {raw0} on slide {l0}",
                             'fix': 'One figure, one value: use the source value on every slide, or name the metrics apart'})
                break
        seen.setdefault(key, []).append((label, raw, v, tol, per))
    return rows


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    rows = check(open(argv[1], encoding='utf-8').read(), open(argv[2], encoding='utf-8').read())
    if '--json' in argv:
        print(json.dumps(rows, ensure_ascii=False))
    else:
        print(f"CHECK trace: {'FLAGS' if rows else 'CLEAN'} ({len(rows)} to confirm by hand)")
        print('| id | checker | slide | severity | rule | quote | fix |')
        print('|----|---------|-------|----------|------|-------|-----|')
        for r in rows:
            print(f"| {r['id']} | trace | {r['slide']} | fix | {r['rule']} | \"{r['quote']}\" | {r['fix']} |")
    return 1 if rows else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))

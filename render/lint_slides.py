#!/usr/bin/env python3
"""Measure rendered slides against the board-style rules: the formatter's eyes, made repeatable.

    python3 render/lint_slides.py deck.md [--theme=theme.json] [--json] [--copy]   (--copy: a near-duplicate of a kept slide)

Renders every slide in headless Chrome (same theme logic as render_deck.py), measures the DOM, and prints
checker rows: | id | lint | slide | severity | rule | quote | fix |. Exit code 1 if any `fix` finding.

Checks (thresholds from board-style; contrast and tell detection adapted from the Hallmark lint, MIT):
  L1 contrast    text vs what is actually behind it: 4.5:1, or 3:1 for large text (>=24px, or >=18.7px bold)
  L2 type        <=5 font sizes per slide (title/source not counted); nothing under 10px (source/page >=9px); 10-11px is polish
  L3 accent      accent fills + large accent text <=8% of the slide (warn at 5%)
  L4 collisions  text boxes overlap, or content runs into the source line or off the slide; canvas text that won't fit its box
  L5 fill        the content area is mostly empty (<40% carries content = fix, 40-50% polish; for number columns and
                 text rows <55% fix, 55-65% polish, and an empty bottom fifth is a fix; cover exempt)
  L6 tells       small all-caps labels, a coloured word inside the title, em dashes, "A · B · C" chains
  L7 tokens      colours that are not in the theme (polish: list them); this also enforces one accent hue
  L8 rotated     rotated text in a chart (use horizontal bars or put the axis name horizontally; chart-craft.md)
  L9 thumbnail   an image cropped to <60% of itself, or a whole page shrunk below 45%: unreadable at slide size
  L10 banner     a `top:` banner that mostly repeats the title
  L11 text-only  more than one main slide whose only visual is words (polish)
  L13 chart header a chart slide with no `label: Chart title | units` (fix if no label at all; polish if the
                 label has no units line): readers need what is measured and in what units (vault/ANATOMY.md)
  L14 legend     a chart legend with 4 or fewer entries: label the series directly (polish)
  L12 layout run three main slides in a row with the same layout (fix), or two adjacent non-chart slides with the
                 same layout (polish): a deck that repeats one layout reads as a template, not an argument
"""
import json
import re
import subprocess
import sys
import tempfile
from html import unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import render_deck  # noqa: E402
import slidekit  # noqa: E402
import theme  # noqa: E402
from patterns import IMG_BASE  # noqa: E402
from spec import parse_specs  # noqa: E402

JS = r"""
<script>
(function(){
const T = __THEME__;
const out = {};
const rgb = s => { const m = (s||'').match(/rgba?\(([^)]+)\)/); if(!m) return null;
  const p = m[1].split(',').map(x=>parseFloat(x)); return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}; };
const hex = h => { h=h.replace('#',''); if(h.length===3) h=h.split('').map(c=>c+c).join('');
  return {r:parseInt(h.slice(0,2),16),g:parseInt(h.slice(2,4),16),b:parseInt(h.slice(4,6),16),a:1}; };
const lin = c => { c/=255; return c<=0.03928? c/12.92 : Math.pow((c+0.055)/1.055,2.4); };
const L = c => 0.2126*lin(c.r)+0.7152*lin(c.g)+0.0722*lin(c.b);
const ratio = (a,b) => { const x=L(a), y=L(b); return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05); };
const same = (a,b,t=6) => a && b && Math.abs(a.r-b.r)<=t && Math.abs(a.g-b.g)<=t && Math.abs(a.b-b.b)<=t;
const toHex = c => '#'+[c.r,c.g,c.b].map(v=>Math.round(v).toString(16).padStart(2,'0')).join('').toUpperCase();
const ACC = hex(T.accent), BG = hex(T.bg);
const tokens = ['bg','ink','muted','grey','light','accent','on_accent','red','soft','paper','accent_text'].map(k=>hex(T[k])).concat((T.ramps||[]).map(hex));
const SHAPES = 'rect,path,polygon,circle,ellipse,line,polyline';
function fillOf(el){
  if (el.matches && el.matches('line,polyline')) return null;
  if (el.matches && el.matches(SHAPES)) { const f = rgb(getComputedStyle(el).fill); return f && f.a>0.5 ? f : null; }
  const b = rgb(getComputedStyle(el).backgroundColor); return b && b.a>0.5 ? b : null;
}
function leaves(root){
  const res = [];
  root.querySelectorAll('*').forEach(el => {
    if (el.tagName==='SCRIPT' || el.tagName==='STYLE') return;
    const own = [...el.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim();
    if (own) res.push({el, text: own});
  });
  return res;
}
function behind(el, x, y){
  for (let a = el; a && a.nodeType === 1; a = a.parentElement) {   // own box first, then its ancestors
    if (a.tagName === 'text' || a.tagName === 'tspan') continue;
    if (a.tagName === 'svg') break;
    if (a.dataset && a.dataset.bg) return hex(a.dataset.bg);  // text drawn over a separate shape
    if (a.classList && a.classList.contains('canvas')) break;  // canvas text floats over separate shapes: look under it
    const f = fillOf(a); if (f) return f;
    if (a.classList && a.classList.contains('panel')) break;
  }
  for (const e of document.elementsFromPoint(x, y)) {
    if (e===el || el.contains(e)) continue;
    if (e.tagName==='text' || e.tagName==='tspan') continue;
    const f = fillOf(e); if (f) return f;
  }
  return BG;
}
document.querySelectorAll('[data-slide]').forEach(wrap => {
  const id = wrap.dataset.slide, F = [];
  // --copy (a near-duplicate of a kept vault slide): the original's own density, type steps, accent share and rotated
  // labels are what is being copied, so those house-style rules become polish notes, recorded as waived
  const COPY_WAIVE = ['L2 type sizes', 'L3 accent footprint', 'L6 all-caps label', 'L6 coloured title word', 'L8 rotated text'];
  const add = (sev, rule, quote, fix) => F.push({sev: (T.copy && sev === 'fix' && COPY_WAIVE.includes(rule)) ? 'polish' : sev,
    rule: (T.copy && sev === 'fix' && COPY_WAIVE.includes(rule)) ? rule + ' (waived: copy)' : rule, quote: (quote||'').slice(0,70), fix});
  const DENSE = !!wrap.querySelector('.dense');
  wrap.scrollIntoView(); window.scrollTo(0, wrap.offsetTop);
  const panel = wrap.querySelector('.panel'), P = panel.getBoundingClientRect();
  const c = panel.querySelector('.c'), C = c ? c.getBoundingClientRect() : P;
  const src = panel.querySelector('.src'), S = src ? src.getBoundingClientRect() : null;
  const zoom = parseFloat(c && c.style.zoom || 1);
  if (zoom < 0.99) add('fix','L4 overflow', 'content auto-shrunk to '+Math.round(zoom*100)+'%', 'the content does not fit: cut words or move detail to notes (shrinking hides it)');
  const lv = leaves(panel).filter(o => { const r=o.el.getBoundingClientRect(); return r.width>0 && r.height>0; });
  const sizes = new Set(); const rects = [];
  for (const o of lv) {
    const cs = getComputedStyle(o.el), r = o.el.getBoundingClientRect();
    const inMeta = o.el.closest('.src,.pg,.ftr,.fnotes');
    let px = parseFloat(cs.fontSize) * (o.el.closest('.c') ? zoom : 1);
    const svg = o.el.closest('svg');
    if (svg && svg.viewBox && svg.viewBox.baseVal && svg.viewBox.baseVal.width) px *= svg.getBoundingClientRect().width / svg.viewBox.baseVal.width;
    const bold = parseInt(cs.fontWeight)>=700;
    if (!inMeta && !o.el.closest('.t')) sizes.add(Math.round(px));
    // L1 contrast
    const fg = rgb(o.el.tagName==='text'||o.el.tagName==='tspan' ? cs.fill : cs.color);
    if (fg) {
      // sample behind the glyphs themselves (a text box can be wider than its words, and its edge can sit off the shape)
      let gx = r.left + Math.min(r.width/2, 6), gy = r.top + r.height/2;
      if (o.el.tagName !== 'text' && o.el.tagName !== 'tspan') { try { const rg = document.createRange(); rg.selectNodeContents(o.el);
        const rr = rg.getClientRects()[0]; if (rr && rr.width) { gx = rr.left + Math.min(rr.width/2, 12); gy = rr.top + rr.height/2; } } catch (e) {} }
      const bgc = behind(o.el, gx, gy);
      const need = (px>=24 || (px>=18.66 && bold)) ? 3 : 4.5, have = ratio(fg, bgc);
      if (have + 0.05 < need) add('fix','L1 contrast', o.text, `text ${toHex(fg)} on ${toHex(bgc)} is ${have.toFixed(1)}:1, needs ${need}:1: use ink, or the fill's on_* colour`);
    }
    // L2 type floor
    if (o.el.closest('.icon-slot')) continue;  // an icon placeholder's name is a label for whoever adds the icon, not slide text
    const floor = (T.copy && DENSE) ? 8.5 : inMeta ? 9 : 10;  // a dense copy sets type as small as its original
    if (px < floor - 0.2) add('fix','L2 type size', o.text, `${px.toFixed(1)}px is under ${floor}px`);
    else if (!inMeta && px < 11.8 && o.text.split(/\s+/).length > 5) add('polish','L2 type size', o.text, `${px.toFixed(1)}px running text; 12px+ reads better`);
    // L6 tells
    if (!o.el.closest('.trk, .stamp') && px <= 15 && /[A-Z]{2}/.test(o.text) && o.text === o.text.toUpperCase() && /[A-Z]{3,}/.test(o.text) && o.text.split(/\s+/).length >= 2 && !/\d/.test(o.text))
      add('fix','L6 all-caps label', o.text, 'sentence case; drop the label if the title already says it');
    if (o.text.includes('—')) add('polish','L6 em dash', o.text, 'use a colon, comma or full stop; en dash only in ranges');
    if (/\S\s·\s\S.*\s·\s\S/.test(o.text)) add('polish','L6 dot chain', o.text, 'write it as a phrase or a short list');
    // L4 overflow
    if (!inMeta && o.el.closest('.c') && S && r.bottom > S.top + 1) add('fix','L4 collision', o.text, 'content runs into the source line: cut words or move detail to notes');
    if (r.right > P.right + 1 || r.left < P.left - 1) add('fix','L4 collision', o.text, 'text runs off the slide');
    if (!inMeta) rects.push({o, r});
  }
  if (sizes.size > 5) add('fix','L2 type sizes', [...sizes].sort((a,b)=>a-b).join(', ')+'px', `${sizes.size} sizes; keep to 5 steps of the scale (title and source not counted)`);
  // L4 text overlaps
  const lines = el => [...el.getClientRects()];
  const rot = el => {  // an SVG <text> turned with rotate(a cx cy): its box centre (turned about the anchor) and size, in SVG units
    const tx = el.closest && el.closest('text'); if (!tx || !tx.getBBox) return null;
    const m = /rotate\(\s*(-?[\d.]+)(?:[\s,]+(-?[\d.]+)[\s,]+(-?[\d.]+))?/.exec(tx.getAttribute('transform') || '');
    if (!m || Math.abs(parseFloat(m[1])) % 360 <= 1) return null;
    const b = tx.getBBox(), ang = parseFloat(m[1]), ax = parseFloat(m[2] || 0), ay = parseFloat(m[3] || 0), t = ang * Math.PI / 180;
    const ox = b.x + b.width / 2 - ax, oy = b.y + b.height / 2 - ay;
    return {svg: tx.ownerSVGElement, ang, w: b.width, h: b.height, x: ax + ox * Math.cos(t) - oy * Math.sin(t), y: ay + ox * Math.sin(t) + oy * Math.cos(t)};
  };   // inline text that wraps has one box per line
  outer: for (let i=0;i<rects.length;i++) for (let j=i+1;j<rects.length;j++) {
    const a=rects[i], b=rects[j];
    if (a.o.el.contains(b.o.el) || b.o.el.contains(a.o.el)) continue;
    const qa = rot(a.o.el), qb = rot(b.o.el);
    if (qa && qb && qa.svg === qb.svg && Math.abs(qa.ang - qb.ang) < 1) {  // two labels tilted alike (axis labels): test in their own frame, not by their upright bounding boxes
      const t = qa.ang * Math.PI / 180, dx = qb.x - qa.x, dy = qb.y - qa.y;
      const along = Math.abs(dx * Math.cos(t) + dy * Math.sin(t)), across = Math.abs(-dx * Math.sin(t) + dy * Math.cos(t));
      if (along < (qa.w + qb.w) / 2 - 3 && across < (qa.h + qb.h) / 2 - 3) add('fix','L4 collision', a.o.text+' / '+b.o.text, 'two text boxes overlap');
      continue;
    }
    for (const ra of lines(a.o.el)) for (const rb of lines(b.o.el)) {
      const w = Math.min(ra.right,rb.right)-Math.max(ra.left,rb.left), h = Math.min(ra.bottom,rb.bottom)-Math.max(ra.top,rb.top);
      if (w>3 && h>3) { add('fix','L4 collision', a.o.text+' / '+b.o.text, 'two text boxes overlap'); continue outer; }
    }
  }
  // L6 coloured word in the title
  const t = panel.querySelector('.t');
  if (t) { const tc = getComputedStyle(t).color; t.querySelectorAll('span,b,em,strong,mark').forEach(s => {
    if (s.closest('.sub')) return;  // the subtitle / chart header has its own colours
    if (getComputedStyle(s).color !== tc) add('fix','L6 coloured title word', s.textContent, 'one colour for the whole title'); }); }
  // L8 rotated text (axis titles, labels): readers tilt their heads; chart-craft.md says keep text horizontal
  panel.querySelectorAll('svg text').forEach(tx => {
    for (let a = tx; a && a.tagName && a.tagName.toLowerCase() !== 'svg'; a = a.parentNode) {
      const m = /rotate\(\s*(-?[\d.]+)/.exec(a.getAttribute('transform') || '');
      if (m && Math.abs(parseFloat(m[1])) % 360 > 1) { add('fix','L8 rotated text', tx.textContent, 'keep text horizontal: horizontal bars, or the axis name above the axis'); break; }
    } });
  // L14 legend where direct labels would do: a chart legend with 4 or fewer entries makes the reader match colours
  panel.querySelectorAll('svg .role-legend').forEach(lg => {
    const n = lg.querySelectorAll('.role-legend-label').length;
    if (n && n <= 4) add('polish','L14 legend, not direct labels', n + ' legend entries', 'label each series on the chart (at its line end or beside its segment) and drop the legend');
  });
  // L3 accent footprint + L7 tokens
  let acc = 0; const counted = []; const off = new Set();
  panel.querySelectorAll('*').forEach(el => {
    const f = fillOf(el), r = el.getBoundingClientRect();
    if (f && !same(f, BG) && !tokens.some(k=>same(k,f))) off.add(toHex(f) + ' (' + el.tagName.toLowerCase() + ' fill)');
    const cs = getComputedStyle(el), col = rgb(cs.color);
    if (col && [...el.childNodes].some(n=>n.nodeType===3 && n.textContent.trim()) && !tokens.some(k=>same(k,col)) && !same(col,{r:255,g:255,b:255})) off.add(toHex(col) + ' (' + el.tagName.toLowerCase() + ' text)');
    const big = parseFloat(cs.fontSize) >= 32 && same(col, ACC);
    if ((f && same(f, ACC)) || big) {
      if (counted.some(p => p.contains(el))) return;
      counted.push(el); acc += Math.max(0, r.width) * Math.max(0, r.height);
    }
  });
  const share = acc / (P.width * P.height);
  if (share > 0.08) add('fix','L3 accent footprint', (share*100).toFixed(1)+'% of the slide', 'accent only on the one focal element: grey the rest');
  else if (share > 0.05) add('polish','L3 accent footprint', (share*100).toFixed(1)+'% of the slide', 'close to the 8% ceiling');
  if (off.size) add('polish','L7 off-theme colour', [...off].slice(0,6).join(' '), 'use a theme token');
  // L5 fill: share of 16px cells in the content area touched by content
  if (c) {
    const boxes = [];
    c.querySelectorAll('*').forEach(el => { const r = el.getBoundingClientRect(); if (!r.width || !r.height) return;
      const leaf = [...el.childNodes].some(n=>n.nodeType===3 && n.textContent.trim());
      if (leaf || el.tagName==='IMG' || el.matches(SHAPES) || fillOf(el)) boxes.push(r); });
    let hit = 0, all = 0;
    for (let y=C.top; y<C.bottom; y+=16) for (let x=C.left; x<C.right; x+=16) { all++;
      if (boxes.some(r => r.left < x+16 && r.right > x && r.top < y+16 && r.bottom > y)) hit++; }
    const cov = all ? hit/all : 1;
    out['__cov_'+id] = cov;
    const cover = wrap.dataset.cover === '1';
    // raised Dec 2026 (owner: slides read 'plain and incomplete' at 53-61%): under 55% is a fix on a main slide
    const thin = wrap.dataset.thin === '1', lo = thin ? 0.55 : 0.4, mid = thin ? 0.65 : 0.5;
    if (!cover && cov < lo) add(id.startsWith('A') ? 'polish' : 'fix','L5 fill', Math.round(cov*100)+'% of the content area used', 'carry every point the storyline gives this slide: a mini-chart or proof line under each number, a second visual, or tier-3 detail; or use a denser recipe');
    else if (!cover && cov < mid) add('polish','L5 fill', Math.round(cov*100)+'% of the content area used', 'room to carry more evidence or a larger visual');
    // an empty band along the foot of the content area reads as unfinished
    const low = boxes.length ? Math.max(...boxes.map(r => Math.min(r.bottom, C.bottom))) : C.top;
    const foot = (C.bottom - low) / (C.bottom - C.top);
    if (!cover && thin && !id.startsWith('A') && foot > 0.2) add('fix','L5 empty foot', Math.round(foot*100)+'% of the content area empty at the bottom', 'fill the frame: add the next tier of evidence (proof line, mini-chart, detail strip) or pick a recipe that uses the full height');
  }
  // L9 thumbnails: a source image shrunk or cropped until its contents can't be read
  panel.querySelectorAll('.c img').forEach(im => { const r = im.getBoundingClientRect(), nw = im.naturalWidth, nh = im.naturalHeight;
    if (!nw || !nh || !r.width) return;
    const sc = Math.max(r.width/nw, r.height/nh), shown = (r.width*r.height)/(nw*nh*sc*sc);
    if (shown < 0.6) add('fix','L9 thumbnail', im.alt||'image', `only ${Math.round(shown*100)}% of the image shows: crop the file to the part that proves the point, or redraw it from printed values`);
    else if (sc < 0.45 && nh*0.9 > nw) add('fix','L9 thumbnail', im.alt||'image', `a whole page at ${Math.round(sc*100)}% size can't be read: crop to the chart or photo, or quote the key line`); });
  out[id] = F;
});
const pre = document.createElement('pre'); pre.id = 'lint'; pre.textContent = JSON.stringify(out); document.body.appendChild(pre);
})();
</script>"""


# looks that go thin when their numbers have no proof under them: the stricter fill rule applies to these only
# (a chart or diagram's gaps between marks are part of the picture, so they keep the 40% floor)
THIN = {"big-number", "pillars", "panels", "before-after", "text-rows"}


def lint(deck, argv=()):
    deck = Path(deck)
    t = theme.apply(theme.find_for_deck(deck, list(argv)))
    IMG_BASE[0] = deck.resolve().parent
    slides = parse_specs(deck.read_text(encoding="utf-8"))
    from spec import words
    cover = lambda i, s: i == 0 and words(s) <= 8  # a title slide is meant to be sparse
    import contextlib, io
    warned, hs = {}, []
    for i, s in enumerate(slides):  # renderer warnings (canvas text that won't fit its box) become fix rows, not hidden stderr
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            hs.append(render_deck.slide_html(s, s['id']))
        warned[s['id']] = [ln.strip() for ln in err.getvalue().splitlines() if ln.strip().startswith(("CANVAS FIT", "CANVAS OFF-GRID"))]
    if "--no-fill" not in argv:  # lint what render_deck draws: the same fill pass grows short content into the frame
        with contextlib.redirect_stderr(io.StringIO()):
            hs = render_deck.grow_to_fill(slides, hs)
    from spec import items as _items

    def thin(s):  # panels that hold charts read as charts, not as number columns
        pat = ((s.get("pattern") or "").strip().lower().split() or [""])[0]
        return pat in THIN and not (pat == "panels" and any(r == "chart" for r, _, _ in _items(s.get("visual"))))
    parts = [f"<div data-slide='{s['id']}' data-cover='{int(cover(i, s))}' data-thin='{int(thin(s))}' style='width:800px;height:450px'>{h}</div>"
             for i, (s, h) in enumerate(zip(slides, hs))]
    body = "".join(parts)
    import vegalite
    tk = {k: v for k, v in t.items() if isinstance(v, str) and v.startswith("#")}
    # the accent shades palette=ramp / canvas rampK-N draw are theme colours too (one hue, stepped)
    tk["copy"] = "--copy" in argv
    tk["ramps"] = sorted({c for n in range(2, 7) for c in vegalite._ramp(n)})
    import canvas
    tk["ramps"] += [canvas.colour(c) for c in ("tint", "accent2", "tint2", "red-tint", "good", "good-tint", "warn", "warn-tint", "accent-bright")]
    tk["ramps"] += [canvas.scale_step(k, n, b) for b in [None] + [canvas.colour(r) for r in canvas.SCALE_ROLES]
                    for n in range(2, 8) for k in range(1, n + 1)]
    js = JS.replace("__THEME__", json.dumps(tk))
    html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{slidekit.CSS} body{{margin:0;background:{t['bg']}}}"
            f" .panel{{border:none}}</style></head><body>{body}{render_deck.FIT}{js}</body></html>")
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
    dom = subprocess.run([slidekit.find_chrome(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                          "--window-size=800,450", "--virtual-time-budget=4000", "--dump-dom", Path(f.name).as_uri()],
                         capture_output=True, text=True, check=True).stdout
    m = re.search(r"<pre id=\"lint\">(.*?)</pre>", dom, re.S)
    if not m:
        sys.exit("lint: Chrome returned no measurements")
    res = json.loads(unescape(m.group(1)))
    for sid, rows in spec_checks(slides).items():
        res.setdefault(sid, []).extend(rows)
    for sid, ws in warned.items():
        for w in ws:
            m = re.search(r"needs ~(\d+)px of text height, has (\d+)px", w)
            sev = "fix" if not m or int(m.group(1)) > 1.25 * int(m.group(2)) + 4 else "polish"  # a near miss still renders
            res.setdefault(sid, []).append({"sev": sev, "rule": "L4 fit", "quote": w.split(": ", 1)[-1][:120],
                                            "fix": "text does not fit its canvas box (it would spill or overlap): widen or heighten the box, or cut words"})
    return res


STOP = set("a an the of in on for to and or is are was were be by with at as that this it its from than".split())


def _words(s):
    return {w for w in re.findall(r"[a-z0-9%€$£.]+", (s or "").lower()) if w not in STOP}


def spec_checks(slides):
    """Checks read from the spec, not the drawing.
    L10 banner: a `top:` banner that mostly repeats the title adds a second headline, not information.
    L11 text-only: more than one main slide whose only visual is words (text-rows, evidence, or pillars
    with no number or image) makes the deck read as a document."""
    from spec import items
    out, text_only = {}, []
    for s in slides:
        sid = str(s["id"])
        it = items(s.get("visual"))
        top = next((p[0] for r, p, _ in it if r == "top" and p), "")
        tw, bw = _words(s.get("title")), _words(top)
        if bw and len(bw & tw) / len(bw) >= 0.6:
            out.setdefault(sid, []).append({"sev": "fix", "rule": "L10 banner repeats title", "quote": top[:70],
                                            "fix": "give the banner new information (scope, base, the so-what) or drop it"})
        pat = ((s.get("pattern") or "text-rows").strip().lower().split() or ["text-rows"])[0]
        vis = s.get("visual") or ""
        wordy = pat in ("text-rows", "evidence") or (pat == "pillars" and not re.search(r"\d|image=", vis))
        if wordy and not sid.startswith("A"):
            text_only.append(sid)
        if pat == "chart" and not sid.startswith("A"):  # L13 chart header (vault/ANATOMY.md)
            lab = next((p for r, p, _ in it if r == "label"), None) or (s["label"].split("|") if s.get("label") else None)
            if not lab:
                out.setdefault(sid, []).append({"sev": "fix", "rule": "L13 no chart header", "quote": (s.get("chart_data") or "")[:70],
                                                "fix": "add `label: Chart title | units` (what is measured, then units and period)"})
            elif len([x for x in lab if x.strip()]) < 2:
                out.setdefault(sid, []).append({"sev": "polish", "rule": "L13 chart header without units line", "quote": lab[0][:70],
                                                "fix": "write `label: Chart title | units, period` so the units sit on their own line"})
    out = _layout_runs(slides, out)
    if len(text_only) > 1:
        for sid in text_only[:-1]:  # the last is often the ask, which may be rows of text
            out.setdefault(sid, []).append({"sev": "polish", "rule": "L11 text-only slide", "quote": f"slides {', '.join(text_only)} show only words",
                                            "fix": "show the proof: a number, chart or image as the focal element; keep one words-only slide at most"})
    return out


def _layout(s):
    from spec import chart_data, SpecError
    pat = ((s.get("pattern") or "text-rows").strip().lower().split() or ["text-rows"])[0].strip(",;()")
    if pat == "chart":
        try:
            pat += ":" + ((chart_data(s.get("chart_data")) or ({},))[0].get("type") or "").lower()
        except SpecError:
            pass
    return pat


def _layout_runs(slides, out):
    """L12: the same layout three times in a row (fix); two adjacent non-chart slides alike (polish)."""
    main = [s for s in slides if str(s["id"]).isdigit()]
    ks = [_layout(s) for s in main]
    flagged = set()
    for i in range(len(ks) - 2):
        if ks[i] == ks[i + 1] == ks[i + 2]:
            sid = str(main[i + 2]["id"])
            flagged.update({i, i + 1, i + 2})
            out.setdefault(sid, []).append({"sev": "fix", "rule": "L12 layout run", "quote": f"slides {main[i]['id']}-{sid} are all {ks[i]}",
                                            "fix": "vary the picture: pick the layout that proves each title (chart, big number, before-after, panels, table)"})
    for i in range(len(ks) - 1):
        if ks[i] == ks[i + 1] and not ks[i].startswith("chart") and not {i, i + 1} <= flagged:
            sid = str(main[i + 1]["id"])
            out.setdefault(sid, []).append({"sev": "polish", "rule": "L12 layout repeat", "quote": f"slides {main[i]['id']} and {sid} are both {ks[i]}",
                                            "fix": "if the two proofs differ in kind, give the second its own layout"})
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    res = lint(args[0], sys.argv[1:])
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1, ensure_ascii=False))
        return
    rows, n_fix, k = [], 0, 0
    for sid, fs in res.items():
        if sid.startswith("__cov_"):
            continue
        for f in fs:
            k += 1
            n_fix += f["sev"] == "fix"
            rows.append(f"| L{k} | lint | {sid} | {f['sev']} | {f['rule']} | {f['quote']} | {f['fix']} |")
    cov = " ".join(f"{s[6:]}:{round(v * 100)}%" for s, v in res.items() if s.startswith("__cov_"))
    print(f"CHECK lint: {'FAIL' if n_fix else 'PASS'}  ({n_fix} fix, {k - n_fix} polish)")
    print("| id | checker | slide | severity | rule | quote | fix |\n|---|---|---|---|---|---|---|")
    print("\n".join(rows))
    print(f"content-area fill: {cov}")
    sys.exit(1 if n_fix else 0)


if __name__ == "__main__":
    main()

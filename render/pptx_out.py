"""Write a rendered deck to an editable PowerPoint file.

    python3 render/render_deck.py deck.md [out_dir] --pptx      (needs: pip install python-pptx)

How it works: the HTML deck the renderer already draws is opened once in headless Chrome, and every
visible piece of each slide is measured where it actually landed (text blocks with their styling, boxes,
borders, images, and each SVG mark). Those become native PowerPoint objects at the same place:

- charts tagged by patterns.native() (column, bar, waterfall) become native PowerPoint charts with the
  data in an embedded workbook, so the numbers can be edited in PowerPoint; the plot area and axis range
  are pinned so our checked annotations (arrows, brackets, reference lines, category labels) sit on the
  bars as ordinary shapes above the chart;
- every other mark becomes an editable shape or text box (other charts become grouped shapes, not
  pictures); images become pictures;
- the spec's notes become speaker notes.

Each slide prints what it became: native charts / shapes / pictures. Editing a native chart's data moves
its bars and value labels; the annotation shapes stay where they are and must be checked by hand.
"""
import base64
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlparse

PX = 15240            # EMU per CSS px: an 800 px slide is 12192000 EMU (13.333 in)
PT = 0.75 * 1.6       # pt per CSS px at that scale (800 px = 960 pt)

EXTRACT = r"""<script>
(() => {
const col = c => { const m = c && c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
  const p = m[1].split(',').map(parseFloat); if (p.length > 3 && p[3] === 0) return null;
  return '#' + p.slice(0, 3).map(x => Math.round(x).toString(16).padStart(2, '0')).join(''); };
const num = v => parseFloat(v) || 0;
const out = [];
document.querySelectorAll('.panel').forEach(panel => {
  const P = panel.getBoundingClientRect(), items = [];
  const rel = r => [r.left - P.left, r.top - P.top, r.width, r.height];
  const zoom = el => el.currentCSSZoom || 1;
  const isInline = el => getComputedStyle(el).display === 'inline';
  const runStyle = (el, s) => { const cs = getComputedStyle(el);
    return {s, size: num(cs.fontSize) * zoom(el), color: col(cs.color) || '#000000', bold: num(cs.fontWeight) >= 600,
            italic: cs.fontStyle === 'italic', font: cs.fontFamily.split(',')[0].replace(/["']/g, '').trim(),
            ls: cs.letterSpacing === 'normal' ? 0 : num(cs.letterSpacing) * zoom(el)}; };
  const textBlock = el => {
    const runs = [], rects = [];
    const visit = n => {
      if (n.nodeType === 3) {
        if (!n.textContent.replace(/\s+/g, '')) { if (runs.length) runs.push(runStyle(n.parentElement, ' ')); return; }
        const tt = getComputedStyle(n.parentElement).textTransform, tx = n.textContent.replace(/\s+/g, ' ');
        runs.push(runStyle(n.parentElement, tt === 'uppercase' ? tx.toUpperCase() : tx));  // CSS caps (a section label) kept as typed caps
        const r = document.createRange(); r.selectNodeContents(n); rects.push(...r.getClientRects());
      } else if (n.nodeType === 1) {
        if (n.tagName === 'BR') { runs.push(runStyle(n.parentElement, '\n')); return; }
        if (n === el || isInline(n)) n.childNodes.forEach(visit);
      }
    };
    visit(el);
    if (!rects.length) return;
    const L = Math.min(...rects.map(r => r.left)), T = Math.min(...rects.map(r => r.top)),
          R = Math.max(...rects.map(r => r.right)), B = Math.max(...rects.map(r => r.bottom));
    const tops = new Set(rects.map(r => Math.round(r.top / 3)));
    const cs = getComputedStyle(el);
    if (runs.length) { runs[0].s = runs[0].s.replace(/^\s+/, ''); runs[runs.length - 1].s = runs[runs.length - 1].s.replace(/\s+$/, ''); }
    items.push({t: 'text', box: rel({left: L, top: T, width: R - L, height: B - T}), runs: runs.filter(r => r.s),
                align: cs.textAlign, lines: tops.size, lh: (B - T) / Math.max(1, tops.size),
                indent: tops.size > 1 ? rects[0].left - L : 0});  // first line starts after an inline badge
  };
  const imgBox = el => { const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    return {t: 'img', box: rel(r), src: el.currentSrc || el.src, fit: cs.objectFit, pos: cs.objectPosition, nw: el.naturalWidth, nh: el.naturalHeight,
            bw: num(cs.borderTopWidth), bc: col(cs.borderTopColor)}; };
  const svgItems = svg => {
    const nat = svg.getAttribute('data-native');
    if (nat) { const r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal, s = vb && vb.width ? r.width / vb.width : 1;
      const spec = JSON.parse(nat), b = spec.box;
      items.push({t: 'native', spec, box: [r.left - P.left + b[0] * s, r.top - P.top + b[1] * s, b[2] * s, b[3] * s], scale: s}); }
    svg.querySelectorAll('rect,line,polyline,polygon,circle,ellipse,path,text').forEach(el => {
      if (el.closest('defs,marker,clipPath,mask,pattern')) return;
      if (nat && el.classList.contains('nd')) return;
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden' || num(cs.opacity) === 0) return;
      const m = el.getScreenCTM(); if (!m) return;
      const T = (x, y) => [m.a * x + m.c * y + m.e - P.left, m.b * x + m.d * y + m.f - P.top];
      const sc = Math.hypot(m.a, m.b);
      const fill = cs.fill === 'none' ? null : col(cs.fill), stroke = cs.stroke === 'none' ? null : col(cs.stroke);
      const st = {fill: num(cs.fillOpacity) === 0 && cs.fillOpacity !== '' ? null : fill,
                  stroke: (cs.strokeOpacity !== '' && num(cs.strokeOpacity) === 0) || num(cs.strokeWidth) === 0 ? null : stroke,
                  sw: num(cs.strokeWidth) * sc, dash: cs.strokeDasharray !== 'none',
                  fo: num(cs.fillOpacity || 1) * num(cs.opacity || 1), grad: el.dataset ? el.dataset.grad : null, hatch: el.dataset ? el.dataset.hatch : null};
      if (st.hatch) st.fill = st.hatch.split(',')[0];
      if (st.grad) st.fill = st.grad.split(',')[1];  // a gradient fill (data-grad: from,to,angle) has no flat colour
      const tag = el.tagName.toLowerCase();
      if (tag === 'text') {
        const r = el.getBoundingClientRect(); if (!r.width) return;
        const ang = Math.atan2(m.b, m.a) * 180 / Math.PI;
        const spans = [...el.querySelectorAll('tspan')].filter(t => t.textContent.trim());
        if (spans.length > 1) {  // a wrapped label ('Embedded / payments'): one text box per line, where each line is drawn
          for (const t of spans) {
            const q = t.getBoundingClientRect(); if (!q.width) continue;
            items.push({t: 'stext', cx: q.left + q.width / 2 - P.left, cy: q.top + q.height / 2 - P.top, w: q.width,
                        h: num(cs.fontSize) * sc * 1.25, rot: ang, anchor: 'middle',
                        run: runStyle(el, t.textContent.replace(/\s+/g, ' ').trim()), fill: fill});
          }
          return;
        }
        let w = r.width, h = r.height; try { w = el.getComputedTextLength() * sc; h = num(cs.fontSize) * sc * 1.25; } catch (e) {}
        items.push({t: 'stext', cx: r.left + r.width / 2 - P.left, cy: r.top + r.height / 2 - P.top, w, h, rot: ang,
                    anchor: cs.textAnchor, run: runStyle(el, el.textContent.replace(/\s+/g, ' ').trim()), fill: fill});
        return;
      }
      if (!st.fill && !st.stroke) return;
      if (tag === 'rect') {
        const x = el.x.baseVal.value, y = el.y.baseVal.value, w = el.width.baseVal.value, h = el.height.baseVal.value;
        if (w <= 0 || h <= 0) return;
        const a = T(x, y), b = T(x + w, y + h);
        if (Math.abs(m.b) < 1e-6 && Math.abs(m.c) < 1e-6)
          items.push({t: 'rect', box: [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1])],
                      radius: (el.rx.baseVal.value || 0) * sc, ...st});
        else items.push({t: 'poly', pts: [T(x, y), T(x + w, y), T(x + w, y + h), T(x, y + h)], closed: true, ...st});
      } else if (tag === 'line') {
        items.push({t: 'line', p1: T(el.x1.baseVal.value, el.y1.baseVal.value), p2: T(el.x2.baseVal.value, el.y2.baseVal.value), ...st});
      } else if (tag === 'polyline' || tag === 'polygon') {
        items.push({t: 'poly', pts: [...el.points].map(p => T(p.x, p.y)), closed: tag === 'polygon', ...st});
      } else if (tag === 'circle' || tag === 'ellipse') {
        const cx = el.cx.baseVal.value, cy = el.cy.baseVal.value;
        const rx = tag === 'circle' ? el.r.baseVal.value : el.rx.baseVal.value, ry = tag === 'circle' ? rx : el.ry.baseVal.value;
        const a = T(cx - rx, cy - ry), b = T(cx + rx, cy + ry);
        items.push({t: 'ellipse', box: [a[0], a[1], b[0] - a[0], b[1] - a[1]], ...st});
      } else if (tag === 'path') {
        const d = el.getAttribute('d') || '';
        const subs = [];
        if (/[CcSsQqTtAa]/.test(d)) {  // curves: sample along the path, one polygon per subpath
          const parts = d.split(/(?=[Mm])/).filter(x => x.trim());
          if (parts.length === 1) { const L = el.getTotalLength(), n = Math.max(16, Math.min(200, Math.ceil(L / 3)));
            const pts = []; for (let i = 0; i <= n; i++) { const p = el.getPointAtLength(L * i / n); pts.push(T(p.x, p.y)); }
            subs.push({pts, closed: /[Zz]\s*$/.test(d)}); }
          else return;  // multi-part curved paths are rare in our charts; skipped rather than drawn wrong
        } else {
          const tok = d.match(/[MmLlHhVvZz]|[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?/g) || [];
          let i = 0, cmd = '', x = 0, y = 0, sx = 0, sy = 0, cur = null;
          const nx = () => parseFloat(tok[i++]);
          while (i < tok.length) {
            if (/[A-Za-z]/.test(tok[i])) cmd = tok[i++];
            const rel_ = cmd === cmd.toLowerCase(), c = cmd.toUpperCase();
            if (c === 'Z') { if (cur) { cur.closed = true; } x = sx; y = sy; cur = null; continue; }
            if (c === 'M') { x = (rel_ ? x : 0) + nx(); y = (rel_ ? y : 0) + nx(); sx = x; sy = y;
              cur = {pts: [T(x, y)], closed: false}; subs.push(cur); cmd = rel_ ? 'l' : 'L'; continue; }
            if (c === 'L') { x = (rel_ ? x : 0) + nx(); y = (rel_ ? y : 0) + nx(); }
            else if (c === 'H') { x = (rel_ ? x : 0) + nx(); }
            else if (c === 'V') { y = (rel_ ? y : 0) + nx(); }
            else { i++; continue; }
            if (!cur) { cur = {pts: [T(sx, sy)], closed: false}; subs.push(cur); }
            cur.pts.push(T(x, y));
          }
        }
        subs.filter(s => s.pts.length > 1).forEach(s => items.push({t: 'poly', pts: s.pts, closed: s.closed, ...st}));
      }
    });
  };
  const walk = el => {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') return;
    const tag = el.tagName.toLowerCase();
    if (tag === 'svg') { svgItems(el); return; }
    if (tag === 'img') { items.push(imgBox(el)); return; }
    if (tag === 'script' || tag === 'style') return;
    if (el !== panel) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.height > 0) {
        const fill = col(cs.backgroundColor), am = (cs.backgroundColor || '').match(/rgba\([^)]*,\s*([\d.]+)\)/);
        const fo = am ? parseFloat(am[1]) : 1;
        const rr = cs.borderTopLeftRadius, radius = rr.endsWith('%') ? num(rr) / 100 * Math.min(r.width, r.height) : num(rr) * zoom(el);
        const sides = ['Top', 'Right', 'Bottom', 'Left'].map(s => ({w: num(cs['border' + s + 'Width']) * zoom(el),
          c: col(cs['border' + s + 'Color']), sty: cs['border' + s + 'Style']})).map(b => ({...b, on: b.w > 0 && b.c && b.sty !== 'none' && b.sty !== 'hidden'}));
        const same = sides.every(b => b.on && b.w === sides[0].w && b.c === sides[0].c && b.sty === sides[0].sty);
        if (same)  // a full border (badge, card, circle) is the shape's own outline, so it follows the rounding
          items.push({t: 'rect', box: rel(r), fill, fo, radius, stroke: sides[0].c, sw: sides[0].w, dash: sides[0].sty === 'dashed'});
        else {
          if (fill) items.push({t: 'rect', box: rel(r), fill, fo, radius});
          sides.forEach((b, i) => { if (b.on) items.push({t: 'border', side: i, box: rel(r), w: b.w, color: b.c, dash: b.sty === 'dashed'}); });
        }
      }
    }
    const hasText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (hasText) textBlock(el);
    [...el.children].forEach(c => { if (!(hasText && isInline(c))) walk(c); });
  };
  walk(panel);
  out.push(items);
});
const pre = document.createElement('pre'); pre.id = 'pptx'; pre.textContent = JSON.stringify(out); document.body.appendChild(pre);
})();
</script>"""


def _need_pptx():
    try:
        import pptx  # noqa: F401
    except ImportError:
        sys.exit("--pptx needs python-pptx:  pip install python-pptx")


def extract(deck_html, chrome):
    """Measure every slide panel of a rendered deck. Returns one item list per slide."""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(deck_html.replace("</body></html>", EXTRACT + "</body></html>"))
    dom = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                          "--window-size=900,900", "--virtual-time-budget=6000", "--dump-dom", Path(f.name).as_uri()],
                         capture_output=True, text=True, timeout=300).stdout
    m = re.search(r'<pre id="pptx">(.*?)</pre>', dom, re.S)
    if not m:
        raise RuntimeError("could not measure the slides in Chrome")
    import html
    return json.loads(html.unescape(m.group(1)))


# ------------------------------------------------------------------ writer
def _rgb(h):
    from pptx.dml.color import RGBColor
    return RGBColor.from_string(h.lstrip("#")[:6])


def E(v):
    from pptx.util import Emu
    return Emu(int(round(v * PX)))


def _line_style(ln, color, width, dash):
    from pptx.enum.dml import MSO_LINE_DASH_STYLE
    from pptx.util import Pt
    if not color:
        ln.fill.background()
        return
    ln.color.rgb = _rgb(color)
    ln.width = Pt(max(0.25, width * PT))
    if dash:
        ln.dash_style = MSO_LINE_DASH_STYLE.DASH


def _plain(shape):
    """Drop the theme style PowerPoint gives new shapes (accent line, shadow): only what we set shows."""
    st = shape._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if st is not None:
        shape._element.remove(st)
    return shape


def _fill(shape, color, opacity=1):
    if color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = _rgb(color)
        if opacity is not None and opacity < 0.999:  # a see-through fill (canvas opacity=): <a:alpha> on the colour
            from pptx.oxml.ns import qn
            clr = shape.fill._xPr.find(qn("a:solidFill"))[0]
            a = clr.makeelement(qn("a:alpha"), {"val": str(int(round(max(0, opacity) * 100000)))})
            clr.append(a)
    else:
        shape.fill.background()


def _font_name(name, default):
    """One font per deck: the theme's. Browser stacks name fonts PowerPoint may not have (Helvetica Neue,
    system-ui); only a monospace face is kept as such."""
    if name and "mono" in name.lower() or (name or "").lower() in ("courier", "courier new", "menlo", "consolas"):
        return "Courier New"
    return default


def _runs(p, runs, default_font):
    from pptx.util import Pt
    first = True
    for r in runs:
        for k, part in enumerate(r["s"].split("\n")):
            if k:
                p.add_line_break()
            if not part:
                continue
            run = p.add_run() if not (first and not p.runs and p.text == "") else p.add_run()
            run.text = part
            f = run.font
            f.size = Pt(round(r["size"] * PT * 2) / 2)
            f.bold = r["bold"]
            f.italic = r["italic"]
            f.name = _font_name(r["font"], default_font)
            f.color.rgb = _rgb(r["color"])
            if r.get("ls"):  # letter spacing (tracked caps), in hundredths of a point
                run._r.get_or_add_rPr().set("spc", str(int(round(r["ls"] * PT * 100))))
            first = False


def _textbox(sl, x, y, w, h, runs, align, wrap, default_font, rot=0):
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    tb = sl.shapes.add_textbox(E(x), E(y), E(max(w, 1)), E(max(h, 1)))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.word_wrap = wrap
    tf.vertical_anchor = MSO_ANCHOR.TOP
    from pptx.enum.text import MSO_AUTO_SIZE
    tf.auto_size = MSO_AUTO_SIZE.NONE
    p = tf.paragraphs[0]
    p.alignment = {"center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT, "end": PP_ALIGN.RIGHT}.get(align, PP_ALIGN.LEFT)
    _runs(p, runs, default_font)
    if rot:
        tb.rotation = rot
    return tb


def _no_fill_xml(parent):
    """<c:spPr><a:noFill/><a:ln><a:noFill/></a:ln></c:spPr> on a chart part (chart space or plot area)."""
    from lxml import etree
    from pptx.oxml.ns import qn
    old = parent.find(qn("c:spPr"))
    if old is not None:
        parent.remove(old)
    sp = etree.SubElement(parent, qn("c:spPr"))
    etree.SubElement(sp, qn("a:noFill"))
    ln = etree.SubElement(sp, qn("a:ln"))
    etree.SubElement(ln, qn("a:noFill"))
    return sp


def _manual_layout(chart):
    """Pin the inner plot area to the whole graphic frame, so data maps to the frame exactly."""
    from lxml import etree
    from pptx.oxml.ns import qn
    pa = chart._chartSpace.find(".//" + qn("c:plotArea"))
    lay = pa.find(qn("c:layout"))
    if lay is None:
        lay = etree.Element(qn("c:layout"))
        pa.insert(0, lay)
    for c in list(lay):
        lay.remove(c)
    ml = etree.SubElement(lay, qn("c:manualLayout"))
    for tag, val in (("layoutTarget", "inner"), ("xMode", "edge"), ("yMode", "edge"), ("x", 0), ("y", 0), ("w", 1), ("h", 1)):
        etree.SubElement(ml, qn("c:" + tag)).set("val", str(val))
    # plot-area spPr must come after the axes in schema order: append at the end
    _no_fill_xml(pa)
    cs = chart._chartSpace
    sp = _no_fill_xml(cs)
    cs.remove(sp)  # chartSpace: spPr goes right after c:chart
    cs.insert(list(cs).index(cs.find(qn("c:chart"))) + 1, sp)


def _native_chart(sl, it, default_font):
    from pptx.chart.data import CategoryChartData
    from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
    from pptx.util import Pt
    spec, (x, y, w, h) = it["spec"], it["box"]
    kind = {"column": XL_CHART_TYPE.COLUMN_CLUSTERED, "bar": XL_CHART_TYPE.BAR_CLUSTERED,
            "stacked": XL_CHART_TYPE.COLUMN_STACKED}[spec["kind"]]
    cd = CategoryChartData()
    cd.categories = spec["cats"]
    for s in spec["series"]:
        cd.add_series(s["name"], s["vals"])
    gf = sl.shapes.add_chart(kind, E(x), E(y), E(w), E(h), cd)
    ch = gf.chart
    ch.has_legend = False
    ch.has_title = False
    ch.font.name = default_font
    ch.font.size = Pt(16 * PT * it.get("scale", 1))
    va, ca = ch.value_axis, ch.category_axis
    va.minimum_scale, va.maximum_scale = 0, spec["max"]
    va.has_major_gridlines = va.has_minor_gridlines = False
    va.visible = False
    ca.visible = False
    ca.has_major_gridlines = False
    pl = ch.plots[0]
    pl.gap_width = max(0, min(500, int(spec["gap"])))
    if spec["kind"] == "stacked":
        pl.overlap = 100
    for sr, s in zip(ch.series, spec["series"]):
        if s.get("hidden"):
            sr.format.fill.background()
            sr.format.line.fill.background()
            continue
        for i, (fc, dc) in enumerate(zip(s.get("fill") or [None] * len(s["vals"]), s.get("dash") or [None] * len(s["vals"]))):
            pt = sr.points[i]
            _fill(pt.format, fc)
            if dc:
                _line_style(pt.format.line, dc, 1, True)
            else:
                pt.format.line.fill.background()
        lab = s.get("labels")
        if lab:
            dl = sr.data_labels
            dl.show_value = True
            dl.number_format = lab["fmt"]
            dl.number_format_is_linked = False
            dl.position = XL_LABEL_POSITION.OUTSIDE_END
            dl.font.size = Pt(16 * PT * it.get("scale", 1))
            dl.font.name = default_font
            for i, (c, b) in enumerate(zip(lab["color"], lab["bold"])):
                f = sr.points[i].data_label.font
                f.color.rgb = _rgb(c)
                f.bold = b
                f.size = Pt(16 * PT * it.get("scale", 1))
                _dlbl_show_value(sr.points[i].data_label, lab["fmt"])
    _manual_layout(ch)
    return gf


def _dlbl_show_value(dlabel, fmt):
    """A per-point dLbl that only sets the font would show nothing: give it the value and the number format."""
    from lxml import etree
    from pptx.oxml.ns import qn
    d = dlabel._get_or_add_dLbl()
    for tag in ("numFmt", "showLegendKey", "showVal", "showCatName", "showSerName", "showPercent", "showBubbleSize"):
        e = d.find(qn("c:" + tag))
        if e is not None:
            d.remove(e)
    nf = etree.Element(qn("c:numFmt"))
    nf.set("formatCode", fmt)
    nf.set("sourceLinked", "0")
    tx = d.find(qn("c:txPr"))
    (d.insert(list(d).index(tx), nf) if tx is not None else d.append(nf))
    pos = d.find(qn("c:dLblPos"))
    after = pos if pos is not None else (tx if tx is not None else nf)
    idx = list(d).index(after) + 1
    for k, tag in enumerate(("showLegendKey", "showVal", "showCatName", "showSerName", "showPercent", "showBubbleSize")):
        e = etree.Element(qn("c:" + tag))
        e.set("val", "1" if tag == "showVal" else "0")
        d.insert(idx + k, e)


def _image_source(src, base):
    if src.startswith("data:"):
        head, _, data = src.partition(",")
        import io
        return io.BytesIO(base64.b64decode(data)) if ";base64" in head else None
    u = urlparse(src)
    p = Path(unquote(u.path)) if u.scheme == "file" else (base / src)
    return str(p) if p.exists() else None


def _picture(sl, it, base):
    src = _image_source(it["src"], base)
    if src is None:
        return None
    x, y, w, h = it["box"]
    nw, nh = it.get("nw") or 0, it.get("nh") or 0
    if not (nw and nh) or it.get("fit") in ("fill", None, ""):
        return sl.shapes.add_picture(src, E(x), E(y), E(w), E(h))
    if it["fit"] == "contain":
        s = min(w / nw, h / nh)
        dw, dh = nw * s, nh * s
        return sl.shapes.add_picture(src, E(x + (w - dw) / 2), E(y + (h - dh) / 2), E(dw), E(dh))
    # cover: save the image already cropped, exactly as the slide shows it (a crop rectangle in the file is
    # drawn differently by different apps). Pillow comes with python-pptx.
    from PIL import Image
    im = Image.open(src)
    iw, ih = im.size
    k = max(w / iw, h / ih)                       # cover scale
    cw, ch = w / k, h / k                         # the visible part, in image pixels
    pos = (it.get("pos") or "50% 50%").replace("left", "0%").replace("top", "0%").replace("right", "100%") \
        .replace("bottom", "100%").replace("center", "50%").split()
    if len(pos) == 1:
        pos = [pos[0], "50%"] if it.get("pos", "").split()[0] in ("left", "right") else ["50%", pos[0]]
    fx, fy = (float(v.rstrip("%px")) / 100 if v.endswith("%") else 0.5 for v in pos[:2])
    x0, y0 = (iw - cw) * fx, (ih - ch) * fy
    out = Path(tempfile.mkdtemp()) / "crop.png"
    im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).save(out)
    return sl.shapes.add_picture(str(out), E(x), E(y), E(w), E(h))


def write(slides, measured, out_path, base, default_font="Arial"):
    """slides: parsed specs (for notes); measured: extract() output, one item list per slide."""
    _need_pptx()
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE
    prs = Presentation()
    prs.slide_width, prs.slide_height = E(800), E(450)
    blank = prs.slide_layouts[6]
    report = []
    for spec, items in zip(slides, measured):
        sl = prs.slides.add_slide(blank)
        n_native = n_shape = n_pic = 0
        for it in items:
            t = it["t"]
            if t == "native":
                _native_chart(sl, it, default_font)
                n_native += 1
            elif t == "text":
                x, y, w, h = it["box"]
                one = it["lines"] <= 1
                slack = 0.06 * w + 3 if one else 0.02 * w + 2
                al = it["align"]
                x0 = x - (slack / 2 if al == "center" else slack if al in ("right", "end") else 0)
                tb = _textbox(sl, x0, y, w + slack, h + 2, it["runs"], al, not one, default_font)
                if it.get("indent", 0) > 1:  # first line starts after an inline badge: a hanging first-line indent
                    tb.text_frame.paragraphs[0]._p.get_or_add_pPr().set("indent", str(int(it["indent"] * PX)))
                n_shape += 1
            elif t == "stext":
                r = dict(it["run"])
                if it.get("fill"):
                    r["color"] = it["fill"]
                w, h = it["w"], it["h"]
                slack = 0.08 * w + 3
                _textbox(sl, it["cx"] - (w + slack) / 2, it["cy"] - h / 2, w + slack, h, [r],
                         {"middle": "center", "end": "right"}.get(it["anchor"], "left") if not it["rot"] else "center",
                         False, default_font, rot=it["rot"])
                if not it["rot"] and it["anchor"] in ("start", "end"):  # keep the anchored edge where Chrome put it
                    tb = sl.shapes[-1]
                    tb.left = E(it["cx"] - w / 2) if it["anchor"] == "start" else E(it["cx"] + w / 2 - (w + slack))
                n_shape += 1
            elif t == "rect":
                x, y, w, h = it["box"]
                rad = it.get("radius") or 0
                kind = (MSO_SHAPE.OVAL if rad >= min(w, h) / 2 - 0.5 and abs(w - h) < 1.5 else
                        MSO_SHAPE.ROUNDED_RECTANGLE if rad else MSO_SHAPE.RECTANGLE)
                shp = sl.shapes.add_shape(kind, E(x), E(y), E(w), E(h))
                if kind == MSO_SHAPE.ROUNDED_RECTANGLE:
                    shp.adjustments[0] = min(0.5, it["radius"] / max(1, min(w, h)))
                if it.get("grad"):  # a gradient box stays a gradient fill PowerPoint can edit
                    c0, c1, ang = it["grad"].split(",")
                    shp.fill.gradient()
                    shp.fill.gradient_angle = float(ang)
                    st_ = shp.fill.gradient_stops
                    st_[0].color.rgb, st_[0].position = _rgb(c0), 0.0
                    st_[1].color.rgb, st_[1].position = _rgb(c1), 1.0
                else:
                    _fill(shp, it.get("fill"), it.get("fo", 1))
                _line_style(shp.line, it.get("stroke"), it.get("sw", 1), it.get("dash"))
                _plain(shp)
                n_shape += 1
            elif t == "border":
                x, y, w, h = it["box"]
                bw = it["w"]
                p = [(x, y + bw / 2, x + w, y + bw / 2), (x + w - bw / 2, y, x + w - bw / 2, y + h),
                     (x, y + h - bw / 2, x + w, y + h - bw / 2), (x + bw / 2, y, x + bw / 2, y + h)][it["side"]]
                c = _plain(sl.shapes.add_connector(1, E(p[0]), E(p[1]), E(p[2]), E(p[3])))
                _line_style(c.line, it["color"], bw, it.get("dash"))
                n_shape += 1
            elif t == "line":
                (x1, y1), (x2, y2) = it["p1"], it["p2"]
                c = _plain(sl.shapes.add_connector(1, E(x1), E(y1), E(x2), E(y2)))
                _line_style(c.line, it.get("stroke") or it.get("fill"), it.get("sw", 1), it.get("dash"))
                n_shape += 1
            elif t == "ellipse":
                x, y, w, h = it["box"]
                shp = sl.shapes.add_shape(MSO_SHAPE.OVAL, E(x), E(y), E(w), E(h))
                _fill(shp, it.get("fill"), it.get("fo", 1))
                _line_style(shp.line, it.get("stroke"), it.get("sw", 1), it.get("dash"))
                _plain(shp)
                n_shape += 1
            elif t == "poly":
                pts = it["pts"]
                fb = sl.shapes.build_freeform(E(pts[0][0]), E(pts[0][1]), scale=1.0)
                fb.add_line_segments([(E(px), E(py)) for px, py in pts[1:]], close=it.get("closed", False))
                shp = fb.convert_to_shape()
                if it.get("hatch"):  # diagonal stripes: a PowerPoint pattern fill (foreground stripes on the background)
                    from pptx.enum.dml import MSO_PATTERN
                    fg, bg, *fine = it["hatch"].split(",")
                    shp.fill.patterned()
                    shp.fill.pattern = MSO_PATTERN.LIGHT_UPWARD_DIAGONAL if fine else MSO_PATTERN.WIDE_UPWARD_DIAGONAL
                    shp.fill.fore_color.rgb, shp.fill.back_color.rgb = _rgb(fg), _rgb(bg)
                elif it.get("grad"):  # a linear gradient stays a gradient fill PowerPoint can edit
                    c0, c1, ang = it["grad"].split(",")
                    shp.fill.gradient()
                    shp.fill.gradient_angle = float(ang)
                    st_ = shp.fill.gradient_stops
                    st_[0].color.rgb, st_[0].position = _rgb(c0), 0.0
                    st_[1].color.rgb, st_[1].position = _rgb(c1), 1.0
                else:
                    _fill(shp, it.get("fill") if it.get("closed") or it.get("fill") else None, it.get("fo", 1))
                _line_style(shp.line, it.get("stroke"), it.get("sw", 1), it.get("dash"))
                _plain(shp)
                n_shape += 1
            elif t == "img":
                pic = _picture(sl, it, base)
                if pic:
                    n_pic += 1
                    if it.get("bw") and it.get("bc"):  # the thin frame drawn round source images
                        _line_style(pic.line, it["bc"], it["bw"], False)
        notes = (spec.get("notes") or "").strip()
        if notes:
            sl.notes_slide.notes_text_frame.text = notes
        report.append((spec["id"], n_native, n_shape, n_pic))
    prs.save(out_path)
    return report

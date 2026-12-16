"""Free-draw canvas: a slide drawn from a list of editable objects (boxes, text, lines, arrows, shapes, curves,
dots, icon slots, brackets, small plots and charts) placed on a grid over the content area.

Use it when the vault original has a device the fixed patterns don't draw (an S-curve with dots, chevrons
across columns, an unusual composition). Everything it emits stays an object after export: text is real HTML
text, shapes are plain SVG rect/line/polyline/polygon/ellipse/path (no markers, gradients, images of text or
foreignObject), and a chart object is drawn by patterns.chart, so it keeps its checks and native-chart tag.

Syntax (one object per `visual:` line). The FIRST part holds geometry and options (key=value and flags); every
later part is a line of text (or, for `chart:`, the chart_data). Coordinates are on a 0-100 grid of the content
area (x across, y down) unless a `grid: 12x8` line sets other units. `in=<plot id>` puts x/y in a plot's data units.

  - grid: 12x8
  - box: x=0 y=0 w=30 h=20 id=a fill=soft stroke=grey role=body align=left valign=top round | Head | line two | focal
  - text: x=0 y=80 w=60 role=key color=accent | 42% | *phrase* in accent, **bold**
  - line: x1=0 y1=50 x2=100 y2=50 color=grey dash width=1
  - arrow: x1=31 y1=10 x2=39 y2=10 | label        (or from=a to=b; flags: elbow, both, dash)
  - chevron: x=46 y=20 w=3 h=10 dir=right color=accent
  - ellipse: x=10 y=10 w=20 h=15 fill=soft | text  (circle: cx=50 cy=20 w=8 | 28%  - a circle's h is its w in px)
  - plot: id=p x=10 y=20 w=80 h=70 xrange=3,10 yrange=0,100 xticks=3,4,5 yticks=0,50,100 | x-axis label | y-axis label
  - curve: in=p points=3,0 5,12 7,75 10,100 smooth fill=soft color=accent dots
  - dots: in=p points=3.5,0 4.6,10 color=ink r=6 at=right | label a | label b
  - icon: x=2 y=5 w=8 | binoculars
  - chart: x=50 y=0 w=50 h=100 | type=column; A=1; B=2
  - bracket: x1=10 y1=5 x2=40 y2=5 side=above curly | label
  - polygon: points=0,0 10,0 5,8 fill=soft [opacity=0.5] [hatch]
  - image: x=60 y=0 w=40 h=30 | aerial photo of a coastline   (a labelled slot; a later step adds the picture)
  - callout: x=0 y=85 w=100 style=band|rule|bar | takeaway with *accent phrase*   (a quiet design-system callout,
    never a saturated filled box: band = light fill no border, rule = thin accent rule above, bar = accent bar at left)

More options: box/polygon `hatch` (striped forecast fill; `hatch=fine` thin pale stripes) and `opacity=`; box `bleed=left|right|top|page-top|bottom|page` (to the
slide edge; page runs to every edge, a full-bleed background; top stops under the title, page-top runs to the slide's top and the title stops beside it); text `rotate=-90`; arrow `bend=0.3` (a curved swoosh; sign picks the side); curve, box and polygon `gradient=lr|rl|tb|bt` (box/polygon also `:0.6`, the light end's strength, or `:warn,good`, two colours); box `open=top` (a bracket-like box, one side open); text `tracking=0.2` (letter-spaced caps), `bullet=accent` (coloured '• ' markers);
line `dot` (dotted); icon `circle`, `disc=good` (icon on a filled disc; a 1-2 character name such as a step number is drawn on the disc, not as an icon slot); text `serif` (display serif); text `plain` (no bold first line; a part starting '• ' hangs its wrap); colours `ramp3-2` (step 2 of a 3-step ramp); runs {muted:...} colour a phrase, {italic:...} italicises one, {sup:1} sets a superscript; polygon stroke= with dash or dot.

Colours are theme roles: ink, muted, grey, light, accent, accent-text, soft, paper, red, tint (accent mixed with
white, a second accent step), on-accent, none; accent2 / tint2 (an optional second brand hue, for a second category
family the original colours apart) and red-tint (a pale negative zone); good / good-tint / warn / warn-tint (status:
traffic-light states only, never a series colour); scale2-5 (step 2 of 5 evenly spaced shades, for impact keys); accent-bright (accent text that reads on ink panels); scale2-4-good (steps of accent2/good/warn/red/grey). Type roles: head 20 bold, body 16, small 14, key 32 bold.
`focal` marks the one focal element (accent outline / accent text). Text that won't fit its box, and objects
that leave the canvas, are reported on stderr. A malformed object raises SpecError.
"""
import itertools
import math
import re
import sys
from html import escape as esc

import slidekit as K
from spec import SpecError, items

ROLES = {"head": (20, 700), "body": (16, 400), "small": (14, 400), "key": (32, 700)}
LH = 1.25
OBJECTS = ("box", "text", "line", "arrow", "chevron", "ellipse", "circle", "curve", "dots", "icon", "chart",
           "bracket", "plot", "polygon", "callout", "image")
BLEED_TOP = []  # boxes bled to the slide's top edge (bleed=page-top): render_deck narrows the title beside them
BLEED_BOTTOM = []  # (x0, x1, canvas width) of boxes bled to the bottom edge on the slide being drawn; render_deck reads it
_IDS = itertools.count(1)  # gradient / hatch ids, unique across every slide drawn in one deck
FRAME = {"left": 36, "right": 36, "bottom": 44, "top": 0}  # px from the canvas area to the slide edges (render_deck sets it)
SKIP = ("label", "takeaway", "grid")  # label/takeaway are drawn by render_deck; grid is read first
KEYS = {"id", "x", "y", "w", "h", "cx", "cy", "x1", "y1", "x2", "y2", "in", "fill", "stroke", "color", "role", "align",
        "valign", "size", "r", "width", "pad", "points", "from", "to", "base", "xrange", "yrange", "xticks", "yticks",
        "side", "at", "dir", "radius", "head", "gap", "opacity", "bleed", "gradient", "rotate", "bend", "style", "tracking", "open", "disc", "bullet", "hatch"}
FLAGS = {"plain", "serif", "focal", "dash", "elbow", "smooth", "dots", "bold", "under", "round", "curly", "both", "nohead", "italic",
         "noaxis", "dot", "dotted", "circle", "hatch"}
PAIR = re.compile(r"^-?[\d.]+,-?[\d.]+$")


# ---------------------------------------------------------------- parsing
def _opts_part(part):
    """'x=1 y=2 dash' -> dict, or None if this part is text. Unknown keys in an all-options part are an error."""
    toks = part.split()
    if not toks:
        return None
    look = [t for t in toks if "=" in t or t.lower() in FLAGS or PAIR.match(t)]
    if len(look) != len(toks) or not any("=" in t for t in toks) and not all(t.lower() in FLAGS for t in toks):
        return None
    out, last = {}, None
    for t in toks:
        if "=" in t:
            k, v = t.split("=", 1)
            k = k.strip().lower()
            if k not in KEYS:
                raise SpecError(f"canvas: unknown option '{k}=' in '{part}' (options: {', '.join(sorted(KEYS))})")
            out[k], last = v.strip(), k
        elif PAIR.match(t):
            if last != "points":
                raise SpecError(f"canvas: '{t}' in '{part}' is a point outside points=")
            out["points"] += " " + t
        else:
            out[t.lower()] = True
    return out


def parse(slide):
    """visual: -> (grid, [(role, opts, texts, focal)])."""
    grid, objs = (100.0, 100.0), []
    for role, parts, focal in items(slide.get("visual")):
        if role == "grid":
            m = re.match(r"^\s*([\d.]+)\s*[x×]\s*([\d.]+)\s*$", " ".join(parts))
            if not m:
                raise SpecError(f"canvas: grid must read 'grid: 12x8', not '{' '.join(parts)}'")
            grid = (float(m.group(1)), float(m.group(2)))
            continue
        if role in SKIP or role == "":
            continue
        if role not in OBJECTS:
            raise SpecError(f"canvas: unknown object '{role}:' (objects: {', '.join(OBJECTS)})")
        if not parts or not parts[0].strip():
            raise SpecError(f"canvas: '{role}:' needs its geometry first, e.g. '{role}: x=0 y=0 w=30 h=20'")
        if role == "chart":
            o = _opts_part(parts[0])
            data = [p for p in parts[1:] if p.strip()]
            if o is None or not data:
                raise SpecError("canvas: chart needs 'chart: x=.. y=.. w=.. h=.. | type=column; A=1; B=2'")
            objs.append((role, o, ["; ".join(data)], focal))
            continue
        o = _opts_part(parts[0])
        if o is None:
            raise SpecError(f"canvas: '{role}: {parts[0]}' must start with its geometry (key=value), "
                            "and text goes after the first '|'")
        texts = []
        for p in parts[1:]:
            try:  # options written after the text are accepted; a part that only looks like options ('ROI=12') is text
                more = _opts_part(p)
            except SpecError:
                more = None
            if more is not None:  # options written after the text: accepted, but the first part is the place
                o.update(more)
            else:
                texts.append(p)
        if o.pop("focal", False):
            focal = True
        objs.append((role, o, texts, focal))
    return grid, objs


def _f(o, k, role, default=None):
    v = o.get(k, default)
    if v is None:
        raise SpecError(f"canvas: {role} needs {k}=")
    try:
        return float(v)
    except (TypeError, ValueError):
        raise SpecError(f"canvas: {role} {k}={v} is not a number")


def _list(v, what):
    try:
        return [float(x) for x in str(v).split(",") if x.strip()]
    except ValueError:
        raise SpecError(f"canvas: {what}={v} must be numbers separated by commas")


# ---------------------------------------------------------------- colours and type
def colour(name, default=None):
    if name is None or name is True:
        name = default
    if name is None:
        return None
    n = str(name).lower().replace("_", "-")
    m = re.fullmatch(r"ramp(\d)(?:-(\d))?", n)  # ramp2 = 2nd of 3 accent shades (dark to light); ramp2-4 = 2nd of 4
    if m:  # the same shades palette=ramp gives a chart with that many series, so canvas boxes match the chart
        import vegalite
        k, of = int(m.group(1)), int(m.group(2) or 3)
        if not 1 <= k <= of:
            raise SpecError(f"canvas: colour '{name}': shade {k} of {of} does not exist")
        return vegalite._ramp(of)[k - 1]
    m = re.fullmatch(r"scale(\d)-(\d)(?:-([a-z0-9]+))?", n)  # scale2-5 = 2nd of 5 evenly spaced steps, darkest to
    if m:  # palest (impact keys); scale2-4-good = the same steps of another hue (a second colour family's levels)
        k, of = int(m.group(1)), int(m.group(2))
        if not 1 <= k <= of or of < 2:
            raise SpecError(f"canvas: colour '{name}': step {k} of {of} does not exist")
        hue = m.group(3)
        if hue and hue not in SCALE_ROLES:
            raise SpecError(f"canvas: colour '{name}': a scale of {hue} ({', '.join(SCALE_ROLES)}, or none for the accent)")
        return scale_step(k, of, colour(hue) if hue else None)
    table = {"ink": K.INK, "muted": K.MUTED, "grey": K.GREY, "gray": K.GREY, "light": K.LIGHT, "accent": K.ACCENT,
             "accent-text": K.ACCENT_TEXT, "soft": K.SOFT, "paper": K.PAPER, "white": K.PAPER, "red": K.RED,
             "on-accent": K.ON_ACCENT, "tint": _tint(K.ACCENT, 0.55), "none": None,
             "accent2": K.ACCENT2, "tint2": _tint(K.ACCENT2, 0.55), "red-tint": _tint(K.RED, 0.2),
             "accent-bright": _tint_on_dark(), "good": K.GOOD, "good-tint": _tint(K.GOOD, 0.25), "warn": K.WARN, "warn-tint": _tint(K.WARN, 0.3)}
    if n not in table:
        raise SpecError(f"canvas: colour '{name}' is not a theme role ({', '.join(table)})")
    return table[n]




def _tint_on_dark():
    """The accent lightened until it reads on the ink panel (4.5:1): accent-coloured headings on dark fills."""
    import theme
    for t in [x / 20 for x in range(20, 0, -1)]:
        c = _tint(K.ACCENT, t)
        if theme.contrast(c, K.INK) >= 4.5:
            return c
    return K.PAPER

SCALE_ROLES = ("accent2", "good", "warn", "red", "grey")  # hues that take a scale of their own: scale2-4-good


def scale_step(k, of, base=None):
    """Step k of an evenly spaced scale of one hue (the accent unless base is given): from the hue darkened 45% to
    the hue at 18% on white, spaced by equal steps, so a five-step 'degree of impact' key keeps every step distinct
    (the chart ramp bunches its darks)."""
    base = base or K.ACCENT
    dark = _mix_hex(base, "#000000", 0.45)
    path = [dark, base, _tint(base, 0.18)]
    f = (k - 1) / (of - 1)  # 0 darkest .. 1 palest; the accent sits a third of the way
    return _mix_hex(path[0], path[1], f / 0.34) if f <= 0.34 else _mix_hex(path[1], path[2], (f - 0.34) / 0.66)


def _mix_hex(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(f"{round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t):02X}" for i in (0, 2, 4))

def _tint(hexcol, t):
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    mix = lambda v: round(255 + (v - 255) * t)
    return f"#{mix(r):02X}{mix(g):02X}{mix(b):02X}"


def on(fill, want=None):
    """Text colour on a fill: the asked colour if it passes 4.5:1, else on-accent / ink / white, whichever passes."""
    import theme
    if not fill:
        return want or K.INK
    for c in ([want] if want else []) + [K.ON_ACCENT, K.INK, "#FFFFFF"]:
        if theme.contrast(c, fill) >= 4.5:
            return c
    return max((K.INK, "#FFFFFF"), key=lambda c: theme.contrast(c, fill))


def _type(o, default="body"):
    role = str(o.get("role", default)).lower()
    if role not in ROLES:
        raise SpecError(f"canvas: role={role} is not a type role ({', '.join(ROLES)})")
    if "size" in o:  # an explicit size wins over the role's size (the role still sets the weight); fit checks agree
        return _f(o, "size", "text"), ROLES[role][1]
    return ROLES[role]


def _rich(s, emph):
    """*phrase* -> accent bold run, **phrase** -> bold run; the rest escaped. Runs stay inline (one text box)."""
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", rf"<b style='color:{emph}'>\1</b>", s)
    # {muted:phrase} / {accent:phrase} / {ramp2:phrase}: a run in a theme colour (two-tone lines, colour-coded words)
    # {italic:phrase} sets a run in italic (kept slides italicise a framing phrase inside a line)
    s = re.sub(r"\{italic:(.+?)\}", r"<i>\1</i>", s)
    s = re.sub(r"\{sup:(.+?)\}", r"<sup style='font-size:0.65em'>\1</sup>", s)  # footnote markers
    return re.sub(r"\{([a-z][a-z0-9-]*):(.+?)\}", lambda m: f"<span style='color:{colour(m.group(1))}'>{m.group(2)}</span>", s)


def _plain(s):
    return re.sub(r"\{[a-z][a-z0-9-]*:(.+?)\}", r"\1", re.sub(r"\*+", "", s))


def lines_needed(s, width, size, bold=False):
    """Wrapped line count at a pixel width (Arial estimate, as patterns.tw)."""
    cw = size * (0.5 + (0.05 if bold else 0))
    n, cur = 1, 0.0
    for wd in _plain(s).split():
        ww = len(wd) * cw
        if cur and cur + cw + ww > width:
            n, cur = n + 1, ww
        else:
            cur = cur + (cw if cur else 0) + ww
        while cur > width and width > 0:  # one word longer than the line: it breaks or overflows
            n, cur = n + 1, cur - width
    return n


# ---------------------------------------------------------------- the canvas
class Canvas:
    def __init__(self, w, h, grid):
        self.w, self.h, self.gx, self.gy = w, h, grid[0], grid[1]
        self.boxes, self.under, self.over, self.texts = [], [], [], []
        self.rects, self.plots, self.warn = {}, {}, []

    # coordinates
    def X(self, v, o=None):
        p = self._plot(o)
        if p:
            x0, x1 = p["xr"]
            return p["px"] + (v - x0) / (x1 - x0) * p["pw"]
        return v / self.gx * self.w

    def Y(self, v, o=None):
        p = self._plot(o)
        if p:
            y0, y1 = p["yr"]
            return p["py"] + p["ph"] - (v - y0) / (y1 - y0) * p["ph"]
        return v / self.gy * self.h

    def W(self, v):
        return v / self.gx * self.w

    def H(self, v):
        return v / self.gy * self.h

    def _plot(self, o):
        if not o or "in" not in o:
            return None
        if o["in"] not in self.plots:
            raise SpecError(f"canvas: in={o['in']} names no plot (give the plot: line id={o['in']}, above this line)")
        return self.plots[o["in"]]

    def rect(self, o, role, square=False):
        """(x, y, w, h) in px from x/y (top-left) or cx/cy (centre), w, h."""
        w = self.W(_f(o, "w", role))
        h = w if square else self.H(_f(o, "h", role))
        if "cx" in o:
            x = self.X(_f(o, "cx", role), o) - w / 2
        else:
            x = self.X(_f(o, "x", role), o)
        if "cy" in o:
            y = self.Y(_f(o, "cy", role), o) - h / 2
        else:
            y = self.Y(_f(o, "y", role), o)
        return x, y, w, h

    def check_in(self, what, x, y, w, h):
        if x < -2 or y < -2 or x + w > self.w + 2 or y + h > self.h + 2:
            self.warn.append(f"CANVAS OFF-GRID: {what} runs outside the canvas "
                             f"({x:.0f},{y:.0f} {w:.0f}x{h:.0f} on {self.w}x{self.h})")

    def fit(self, what, texts, width, height, size, weight, first_bold):
        need = 0
        for i, t in enumerate(texts):
            b = weight >= 600 or (first_bold and i == 0)
            need += lines_needed(t, width, size, b) * size * LH
        need += 4 * max(0, len(texts) - 1)
        if height is not None and need > height + 2:
            self.warn.append(f"CANVAS FIT: {what} '{_plain(texts[0])[:40]}' needs ~{need:.0f}px of text height, "
                             f"has {height:.0f}px: widen the box, cut words or use a smaller role")
        return need

    # html text block
    def text_div(self, x, y, w, h, texts, o, fill=None, focal=False, first_bold=None, z=None, valign="top"):
        size, weight = _type(o)
        align = o.get("align", "left")
        if align not in ("left", "center", "right"):
            raise SpecError(f"canvas: align={align} (left, center or right)")
        valign = o.get("valign", valign)
        jc = {"top": "flex-start", "middle": "center", "center": "center", "bottom": "flex-end"}.get(valign)
        if not jc:
            raise SpecError(f"canvas: valign={valign} (top, middle or bottom)")
        want = colour(o.get("color")) if o.get("color") else None
        col = on(fill, want) if fill else (want or K.INK)
        if focal and not fill and not o.get("color"):
            col = K.ACCENT_TEXT
        emph = K.ACCENT_TEXT if not fill or on(fill, K.ACCENT_TEXT) == K.ACCENT_TEXT else col
        if first_bold is None:
            first_bold = len(texts) > 1 and weight < 600 and not o.get("plain")  # 'plain': no bold first line
        bold_all = o.get("bold") or weight >= 600
        rows = []
        for i, t in enumerate(texts):
            b = bold_all or (first_bold and i == 0)
            c = K.ACCENT_TEXT if focal and i == 0 and not fill and len(texts) > 1 and not o.get("color") else col
            style = f"font-weight:{700 if b else 400};color:{c}" + (";font-style:italic" if o.get("italic") else "")
            if o.get("tracking"):  # tracking=0.2: letter-spaced caps tags, in em
                style += f";letter-spacing:{float(o['tracking']):g}em"
            if o.get("serif"):  # a display serif for big numbers and lead-ins, as kept slides set them
                style += f";font-family:{K.SERIF}"
            body = _rich(t, emph)
            if re.match(r"^[•–\-▪] ", t):  # a bullet line hangs its wrap under the text, not under the bullet
                style += ";padding-left:.62em;text-indent:-.62em"
                if o.get("bullet"):  # bullet=accent: the marker alone in a colour (kept slides' accent dots)
                    body = f"<span style='color:{colour(o['bullet'])}'>{body[0]}</span>{body[1:]}"
            rows.append(f"<div style='{style}'>{body}</div>")
        hcss = f"height:{h:.1f}px;" if h is not None else ""
        ai = {"left": "flex-start", "center": "center", "right": "flex-end"}[align]  # each line's box hugs its text
        bg = f" data-bg='{fill}'" if fill else ""  # the shape under this text, for the contrast lint (it is drawn separately)
        return (f"<div{bg} style='position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{w:.1f}px;{hcss}display:flex;"
                f"flex-direction:column;justify-content:{jc};align-items:{ai};gap:4px;font-size:{size:g}px;"
                f"line-height:{LH};text-align:{align};color:{col}'>{''.join(rows)}</div>")


def canvas(slide, w=728, h=290):
    grid, objs = parse(slide)
    if not objs:
        raise SpecError("canvas needs object lines in visual: (box:, text:, line:, arrow:, curve:, dots:, ...)")
    cv = Canvas(w, h, grid)
    for role, o, texts, focal in objs:
        DRAW[role](cv, o, texts, focal)
    for m in cv.warn:
        print("  " + m, file=sys.stderr)
    svg = lambda body: (f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg' "
                        f"style='position:absolute;left:0;top:0;overflow:visible' font-family=\"{K.FONT}\">{body}</svg>")
    return (f"<div class='canvas' style='position:relative;width:{w}px;height:{h}px'>"
            + (svg("".join(cv.under)) if cv.under else "") + "".join(cv.boxes)
            + (svg("".join(cv.over)) if cv.over else "") + "".join(cv.texts) + "</div>")


# ---------------------------------------------------------------- objects
def _bleed(o, x, y, w, h, cv):
    """bleed=left,bottom (any of left, right, top, bottom): the box runs past the canvas to that slide edge (top: up
    to just under the title), as kept slides run a side panel full height. Text inside keeps its own position."""
    for side in [s_.strip() for s_ in str(o.get("bleed", "")).split(",") if s_.strip()]:
        if side == "left":
            w, x = w + x + FRAME["left"], -FRAME["left"]
        elif side == "right":
            w = cv.w + FRAME["right"] - x
        elif side == "bottom":
            h = cv.h + FRAME["bottom"] - y
        elif side == "top":
            h, y = h + y + FRAME["top"], -FRAME["top"]
        elif side == "page":  # the whole slide, edge to edge: a full-bleed background picture or colour field
            pg = FRAME.get("page", FRAME["top"])
            x, y, w, h = -FRAME["left"], -pg, cv.w + FRAME["left"] + FRAME["right"], cv.h + pg + FRAME["bottom"]
        elif side == "page-top":  # up to the slide's top edge; the title then stops short of this panel
            h, y = h + y + FRAME.get("page", FRAME["top"]), -FRAME.get("page", FRAME["top"])
            BLEED_TOP.append((x, x + w, cv.w))
        else:
            raise SpecError(f"canvas: bleed={side} (left, right, top, page-top, bottom or page)")
    return x, y, w, h



def _grad(o, default_light):
    """gradient=lr|rl|tb|bt[:0.6]: the direction, and how strong the light end is (0 = white, 1 = the full fill)."""
    g = str(o["gradient"]).lower()
    d, _, k = g.partition(":")
    if d not in ("lr", "rl", "tb", "bt"):
        raise SpecError(f"canvas: gradient={g} (lr, rl, tb or bt, optionally :0.6 for the light end, or :warn,good)")
    if "," in k:  # two colours: gradient=lr:warn,good blends one role colour into another
        a, b = (c.strip() for c in k.split(",", 1))
        return d, (colour(a), colour(b))
    try:
        k = min(1.0, max(0.0, float(k))) if k else default_light
    except ValueError:
        raise SpecError(f"canvas: gradient={g}: after ':' a number from 0 to 1, or two colours (warn,good)")
    return d, k



def _hatch(cv, fill, fine=False):
    """A diagonal-stripe fill (forecasts, estimates): an SVG pattern on screen, a PowerPoint pattern fill on export.
    hatch=fine: thin pale stripes packed close (a texture behind text, as kept slides' header cells)."""
    gid = f"cvh{next(_IDS)}"
    n, sw, ink = (4, 0.8, _tint(fill, 0.45)) if fine else (6, 2.5, fill)
    return (f"<defs><pattern id='{gid}' width='{n}' height='{n}' patternUnits='userSpaceOnUse' patternTransform='rotate(45)'>"
            f"<rect width='{n}' height='{n}' fill='{K.PAPER}'/><line x1='0' y1='0' x2='0' y2='{n}' stroke='{ink}' stroke-width='{sw}'/>"
            f"</pattern></defs>", f"url(#{gid})", f" data-hatch='{ink},{K.PAPER}{',fine' if fine else ''}'")


def d_polygon(cv, o, texts, focal):
    """polygon: points=x,y x,y x,y ... fill= [stroke=] [opacity=] [hatch] [gradient=lr|rl|tb|bt]: any filled shape (wedge, funnel, banner)."""
    pts = _points(cv, o, "polygon")
    if len(pts) < 3:
        raise SpecError("canvas: a polygon needs at least three points")
    fill = colour(o.get("fill"), "soft")
    st = f" stroke='{colour(o['stroke'])}' stroke-width='{float(o.get('width', 1)):g}'" if o.get("stroke") else ""
    if st and (o.get("dash") or o.get("dot")):  # a dashed or dotted outline (ghost layers, 'to be' shapes)
        st += " stroke-dasharray='0.1 3.5' stroke-linecap='round'" if o.get("dot") else " stroke-dasharray='5 4'"
    P = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    if o.get("hatch") and fill:
        defs, url, data = _hatch(cv, fill, str(o["hatch"]).lower() == "fine")
        _layer(cv, o).append(f"{defs}<polygon points='{P}' fill='{url}'{data}{st}/>")
    elif o.get("gradient") and fill:  # gradient=lr|rl|tb|bt: a smooth shade across the shape (funnels, swooshes)
        g, k = _grad(o, 0.25)
        c0, c1 = k if isinstance(k, tuple) else (_tint(fill, k), fill)
        if g in ("rl", "bt"):
            c0, c1 = c1, c0
        gid = f"cvg{next(_IDS)}"
        x2, y2 = ("1", "0") if g in ("lr", "rl") else ("0", "1")
        _layer(cv, o).append(f"<defs><linearGradient id='{gid}' x1='0' y1='0' x2='{x2}' y2='{y2}'><stop offset='0' stop-color='{c0}'/>"
                             f"<stop offset='1' stop-color='{c1}'/></linearGradient></defs><polygon points='{P}' fill='url(#{gid})' "
                             f"data-grad='{c0},{c1},{0 if x2 == '1' else 90}'{st}/>")
    else:
        _layer(cv, o).append(f"<polygon points='{P}' fill='{fill or 'none'}'{_op(o) if fill else ''}{st}/>")
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    cv.check_in("polygon", min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))

def d_box(cv, o, texts, focal):
    x, y, bw, bh = cv.rect(o, "box")
    bx, by, bbw, bbh = _bleed(o, x, y, bw, bh, cv) if o.get("bleed") else (x, y, bw, bh)
    if "bottom" in str(o.get("bleed", "")):  # the source line must not straddle a panel run to the bottom edge
        BLEED_BOTTOM.append((bx, bx + bbw, cv.w))
    if o.get("hatch"):  # a hatched box is an SVG shape (a pattern fill), drawn under the text
        defs, url, data = _hatch(cv, colour(o.get("fill"), "grey"), str(o["hatch"]).lower() == "fine")
        cv.under.append(f"{defs}<polygon points='{bx:.1f},{by:.1f} {bx + bbw:.1f},{by:.1f} {bx + bbw:.1f},{by + bbh:.1f} "
                        f"{bx:.1f},{by + bbh:.1f}' fill='{url}'{data}/>")
        o = dict(o, fill="none")
    if o.get("gradient"):  # gradient=lr|rl|tb|bt: pale to full shade of the fill; an SVG rect, a gradient fill in PowerPoint
        g, k = _grad(o, 0.65)
        full = colour(o.get("fill"), "accent")
        c0, c1 = k if isinstance(k, tuple) else (_tint(full, k), full)  # a rich shade to the full colour, as kept slides' process boxes
        if g in ("rl", "bt"):
            c0, c1 = c1, c0
        gid = f"cvg{next(_IDS)}"
        x2, y2 = ("1", "0") if g in ("lr", "rl") else ("0", "1")
        rr = float(o["radius"]) if "radius" in o else (8 if o.get("round") else K.RADIUS)
        cv.under.append(f"<defs><linearGradient id='{gid}' x1='0' y1='0' x2='{x2}' y2='{y2}'><stop offset='0' stop-color='{c0}'/>"
                        f"<stop offset='1' stop-color='{c1}'/></linearGradient></defs><rect x='{bx:.1f}' y='{by:.1f}' "
                        f"width='{bbw:.1f}' height='{bbh:.1f}' rx='{rr:g}' fill='url(#{gid})' data-grad='{c0},{c1},{0 if x2 == '1' else 90}'/>")
        o = dict(o, fill="none", pad=o.get("pad", 8))
        grad_mid = _mix_hex(c0, c1, 0.5)  # text over the gradient picks its colour (and lint its contrast) from the middle shade
    else:
        grad_mid = None
    fill = colour(o.get("fill"), "soft")
    stroke = colour(o.get("stroke")) if o.get("stroke") else None
    sw = float(o.get("width", 1))
    if focal:
        stroke, sw = K.ACCENT, max(sw, 2)
    pad = float(o.get("pad", 8 if (fill or stroke) else 0))
    rad = float(o["radius"]) if "radius" in o else (8 if o.get("round") else K.RADIUS)
    border = f"border:{sw:g}px {'dashed' if o.get('dash') else 'solid'} {stroke};" if stroke else ""
    if o.get("open"):  # open=top|bottom|left|right: a bracket-like box with one side left open, rounded opposite it
        side = str(o["open"]).lower()
        if side not in ("top", "bottom", "left", "right"):
            raise SpecError(f"canvas: open={side} (top, bottom, left or right)")
        border += f"border-{side}:none;"
        corners = {"top": f"0 0 {rad:g}px {rad:g}px", "bottom": f"{rad:g}px {rad:g}px 0 0",
                   "left": f"0 {rad:g}px {rad:g}px 0", "right": f"{rad:g}px 0 0 {rad:g}px"}[side]
        border += f"border-radius:{corners};"
    cv.boxes.append(f"<div{' class=\'bleed\'' if o.get('bleed') else ''} style='position:absolute;left:{bx:.1f}px;top:{by:.1f}px;width:{bbw:.1f}px;height:{bbh:.1f}px;"
                    f"background:{_rgba(fill, o) if fill else 'transparent'};border-radius:{rad:g}px;{border}'></div>")
    cv.check_in(f"box '{_plain(texts[0])[:30] if texts else o.get('id', '')}'", x, y, bw, bh)
    if "id" in o:
        cv.rects[o["id"]] = (x, y, bw, bh)
    if texts:
        size, weight = _type(o)
        inset = pad + (sw if stroke else 0)
        cv.fit("box", texts, bw - 2 * inset, bh - 2 * inset, size, weight, len(texts) > 1 and weight < 600)
        cv.boxes.append(cv.text_div(x + inset, y + inset, bw - 2 * inset, bh - 2 * inset, texts,
                                    dict({"valign": "middle"}, **o), grad_mid or fill, focal))


def d_text(cv, o, texts, focal):
    if not texts:
        raise SpecError("canvas: text needs its words after '|'")
    if "rotate" in o:  # rotate=-90: one line set vertically (a row-axis title); SVG text, so it exports rotated
        ang = float(o["rotate"])
        size, weight = _type(o)
        cx, cy = cv.X(_f(o, "cx" if "cx" in o else "x", "text"), o), cv.Y(_f(o, "cy" if "cy" in o else "y", "text"), o)
        col = colour(o.get("color")) if o.get("color") else K.INK
        cv.over.append(f"<text x='{cx:.1f}' y='{cy:.1f}' transform='rotate({ang:g} {cx:.1f} {cy:.1f})' font-size='{size:g}' "
                       f"font-weight='{700 if (weight >= 600 or o.get('bold')) else 400}' fill='{col}' text-anchor='middle' "
                       f"dominant-baseline='middle'>{esc(_plain(' '.join(texts)))}</text>")
        return
    tw_ = cv.W(_f(o, "w", "text"))
    th = cv.H(_f(o, "h", "text")) if "h" in o else None
    x = cv.X(_f(o, "cx", "text"), o) - tw_ / 2 if "cx" in o else cv.X(_f(o, "x", "text"), o)
    if "cy" in o:  # centred on cy: the box height, or the text's own height
        size_, wt_ = _type(o)
        hh = th if th is not None else sum(lines_needed(t, tw_, size_, wt_ >= 600) for t in texts) * size_ * LH
        y = cv.Y(_f(o, "cy", "text"), o) - hh / 2
    else:
        y = cv.Y(_f(o, "y", "text"), o)
    size, weight = _type(o)
    need = cv.fit("text", texts, tw_, th, size, weight, len(texts) > 1 and weight < 600)
    cv.check_in(f"text '{_plain(texts[0])[:30]}'", x, y, tw_, th if th is not None else need)
    if "id" in o:
        cv.rects[o["id"]] = (x, y, tw_, th if th is not None else need)
    cv.texts.append(cv.text_div(x, y, tw_, th, texts, o, None, focal, valign="middle" if "cy" in o else "top"))


def _stroke(o, default, width):
    c = colour(o.get("color"), default)
    sw = float(o.get("width", width))
    dash = (" stroke-dasharray='0.1 3.5' stroke-linecap='round'" if o.get("dot") or o.get("dotted")
            else " stroke-dasharray='5 4'" if o.get("dash") else "")
    return c, sw, dash


def _op(o):
    """ fill-opacity='x' for opacity= (0-1): a see-through fill, e.g. a bubble over dots. It exports as fill
    transparency."""
    if "opacity" not in o:
        return ""
    v = float(o["opacity"])
    if not 0 <= v <= 1:
        raise SpecError(f"canvas: opacity={v} (0 to 1)")
    return f" fill-opacity='{v:g}'"


def _rgba(hexcol, o):
    """A CSS background with opacity= applied (HTML circles); the export reads the alpha as fill transparency."""
    if "opacity" not in o:
        return hexcol
    h = hexcol.lstrip("#")
    return f"rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{float(o['opacity']):g})"


def _layer(cv, o):
    return cv.under if o.get("under") else cv.over


def _seg(cv, o, role):
    return (cv.X(_f(o, "x1", role), o), cv.Y(_f(o, "y1", role), o), cv.X(_f(o, "x2", role), o), cv.Y(_f(o, "y2", role), o))


def d_line(cv, o, texts, focal):
    x1, y1, x2, y2 = _seg(cv, o, "line")
    c, sw, dash = _stroke(o, "accent" if focal else "grey", 1.5)
    _layer(cv, o).append(f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{c}' stroke-width='{sw:g}'{dash}/>")
    cv.check_in("line", min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1))
    if texts:
        _label(cv, (x1 + x2) / 2, (y1 + y2) / 2, texts, o, horizontal=abs(x2 - x1) >= abs(y2 - y1))


def _label(cv, mx, my, texts, o, horizontal=True):
    """A small label beside the middle of a line: above a horizontal one, right of a vertical one."""
    size, weight = _type(dict(o, role=o.get("role", "small")))
    lw = min(200, max(len(_plain(t)) for t in texts) * size * 0.56 + 6)
    n = sum(lines_needed(t, lw, size) for t in texts)
    lo = dict(o, role=o.get("role", "small"), align="center" if horizontal else "left")
    lo.pop("color", None)
    if horizontal:
        x, y = mx - lw / 2, my - 4 - n * size * LH
    else:
        x, y = mx + 6, my - n * size * LH / 2
    cv.check_in(f"label '{_plain(texts[0])[:30]}'", x, y, lw, n * size * LH)
    cv.texts.append(cv.text_div(x, y, lw, None, texts, dict(lo, color=o.get("label_color", "muted")), None, False,
                                first_bold=False))


def _edge(r, toward):
    """Where a straight connector leaves rect r heading for point toward: the side midpoint facing it."""
    x, y, w, h = r
    cx, cy = x + w / 2, y + h / 2
    dx, dy = toward[0] - cx, toward[1] - cy
    if abs(dx) * h >= abs(dy) * w:
        return (x + w if dx > 0 else x, cy)
    return (cx, y + h if dy > 0 else y)


def _connect(cv, o):
    a, b = o["from"], o["to"]
    for k in (a, b):
        if k not in cv.rects:
            raise SpecError(f"canvas: arrow names id '{k}', which no object above it has (give a box/text/ellipse/icon id={k})")
    ra, rb = cv.rects[a], cv.rects[b]
    gap = float(o.get("gap", 4))
    ax0, ay0, aw, ah = ra
    bx0, by0, bw, bh = rb
    if ax0 + aw <= bx0 or bx0 + bw <= ax0:  # side by side: horizontal, straight across the shared rows if any
        right = bx0 >= ax0 + aw
        lo, hi = max(ay0, by0), min(ay0 + ah, by0 + bh)
        ya = yb = (lo + hi) / 2 if hi > lo and not o.get("elbow") else None
        x1 = ax0 + aw + gap if right else ax0 - gap
        x2 = bx0 - gap if right else bx0 + bw + gap
        y1 = ya if ya is not None else ay0 + ah / 2
        y2 = yb if yb is not None else by0 + bh / 2
        if o.get("elbow") and abs(y1 - y2) > 1:
            xm = (x1 + x2) / 2
            return [(x1, y1), (xm, y1), (xm, y2), (x2, y2)]
        return [(x1, y1), (x2, y2)]
    down = by0 >= ay0 + ah
    lo, hi = max(ax0, bx0), min(ax0 + aw, bx0 + bw)
    xs = (lo + hi) / 2 if hi > lo and not o.get("elbow") else None
    y1 = ay0 + ah + gap if down else ay0 - gap
    y2 = by0 - gap if down else by0 + bh + gap
    x1 = xs if xs is not None else ax0 + aw / 2
    x2 = xs if xs is not None else bx0 + bw / 2
    if o.get("elbow") and abs(x1 - x2) > 1:
        ym = (y1 + y2) / 2
        return [(x1, y1), (x1, ym), (x2, ym), (x2, y2)]
    return [(x1, y1), (x2, y2)]


def d_arrow(cv, o, texts, focal):
    if "from" in o or "to" in o:
        if not ("from" in o and "to" in o):
            raise SpecError("canvas: an arrow by id needs both from= and to=")
        pts = _connect(cv, o)
    else:
        x1, y1, x2, y2 = _seg(cv, o, "arrow")
        pts = [(x1, y1), (x2, y2)]
        if o.get("elbow") and abs(x1 - x2) > 1 and abs(y1 - y2) > 1:
            pts = [(x1, y1), ((x1 + x2) / 2, y1), ((x1 + x2) / 2, y2), (x2, y2)]
        elif "bend" in o:  # bend=0.3: a curved arrow (a swoosh), its control point offset by that share of the length
            b = float(o["bend"]); L_ = math.hypot(x2 - x1, y2 - y1) or 1
            cx_, cy_ = (x1 + x2) / 2 - (y2 - y1) / L_ * b * L_, (y1 + y2) / 2 + (x2 - x1) / L_ * b * L_
            pts = [((1 - t) ** 2 * x1 + 2 * (1 - t) * t * cx_ + t * t * x2, (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cy_ + t * t * y2)
                   for t in [k / 16 for k in range(17)]]  # a polyline, so it exports as one editable line
    c, sw, dash = _stroke(o, "accent" if focal else "muted", 1.6)
    head = float(o.get("head", max(7, sw * 4)))
    lay = _layer(cv, o)
    if o.get("nohead"):
        lay.append(f"<polyline points='{' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)}' fill='none' stroke='{c}' "
                   f"stroke-width='{sw:g}'{dash}/>")
    else:
        if len(pts) > 2:
            lay.append(f"<polyline points='{' '.join(f'{x:.1f},{y:.1f}' for x, y in pts[:-1])}' fill='none' "
                       f"stroke='{c}' stroke-width='{sw:g}'{dash}/>")
        lay.append(K.arrow(*pts[-2], *pts[-1], color=c, width=sw, head=head, dash="5 4" if o.get("dash") else ""))
        if o.get("both"):
            lay.append(K.arrow(*pts[1], *pts[0], color=c, width=sw, head=head))
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    cv.check_in("arrow", min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))
    if texts:
        i = (len(pts) - 1) // 2
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        _label(cv, (ax + bx) / 2, (ay + by) / 2, texts, o, horizontal=abs(bx - ax) >= abs(by - ay))


def d_chevron(cv, o, texts, focal):
    x, y, w, h = cv.rect(o, "chevron")
    c, sw, _ = _stroke(o, "accent" if focal else "muted", 2)
    d = o.get("dir", "right")
    pts = {"right": [(x, y), (x + w, y + h / 2), (x, y + h)], "left": [(x + w, y), (x, y + h / 2), (x + w, y + h)],
           "down": [(x, y), (x + w / 2, y + h), (x + w, y)], "up": [(x, y + h), (x + w / 2, y), (x + w, y + h)]}.get(d)
    if not pts:
        raise SpecError(f"canvas: chevron dir={d} (right, left, up or down)")
    if o.get("fill"):  # a solid chevron: a filled triangle
        _layer(cv, o).append(f"<polygon points='{' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)}' fill='{colour(o['fill'])}'{_op(o)}/>")
    else:
        _layer(cv, o).append(f"<polyline points='{' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)}' fill='none' stroke='{c}' "
                             f"stroke-width='{sw:g}' stroke-linejoin='miter' stroke-linecap='round'/>")
    cv.check_in("chevron", x, y, w, h)


def d_ellipse(cv, o, texts, focal, circle=False):
    x, y, w, h = cv.rect(o, "circle" if circle else "ellipse", square=circle)
    fill = colour(o.get("fill"), "soft")
    stroke = colour(o.get("stroke")) if o.get("stroke") else None
    sw = float(o.get("width", 1.5))
    if focal:
        stroke, sw = K.ACCENT, max(sw, 2)
    if circle:  # a circle is an HTML box with round corners: its text sits inside it (lint sees the fill behind
        # the text; PowerPoint gets a fully rounded rectangle, which is a circle)
        border = f"border:{sw:g}px {'dashed' if o.get('dash') else 'solid'} {stroke};" if stroke else ""
        cv.boxes.append(f"<div style='position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{w:.1f}px;height:{h:.1f}px;"
                        f"background:{_rgba(fill, o) if fill else 'transparent'};{border}border-radius:50%'>")
        if texts:
            iw = w * 0.8
            size, weight = _type(o)
            cv.fit("circle", texts, iw, h * 0.8, size, weight, False)
            cv.boxes.append(cv.text_div((w - iw) / 2 - (sw if stroke else 0), h * 0.1 - (sw if stroke else 0), iw, h * 0.8,
                                        texts, dict({"align": "center", "valign": "middle"}, **o), fill, focal, first_bold=False))
        cv.boxes.append("</div>")
        cv.check_in("circle", x, y, w, h)
        if "id" in o:
            cv.rects[o["id"]] = (x, y, w, h)
        return
    st = f" stroke='{stroke}' stroke-width='{sw:g}'" if stroke else ""
    if o.get("dash") and stroke:
        st += " stroke-dasharray='5 4'"
    cv.boxes.append(f"<svg width='{w + 4:.1f}' height='{h + 4:.1f}' style='position:absolute;left:{x - 2:.1f}px;"
                    f"top:{y - 2:.1f}px;overflow:visible'><ellipse cx='{w / 2 + 2:.1f}' cy='{h / 2 + 2:.1f}' "
                    f"rx='{w / 2:.1f}' ry='{h / 2:.1f}' fill='{fill or 'none'}'{_op(o) if fill else ''}{st}/></svg>")
    cv.check_in("ellipse", x, y, w, h)
    if "id" in o:
        cv.rects[o["id"]] = (x, y, w, h)
    if texts:
        iw, ih = w * 0.76, h * 0.76  # the text box inside an ellipse
        size, weight = _type(o)
        cv.fit("circle" if circle else "ellipse", texts, iw, ih, size, weight, False)
        cv.boxes.append(cv.text_div(x + (w - iw) / 2, y + (h - ih) / 2, iw, ih, texts,
                                    dict({"align": "center", "valign": "middle"}, **o), fill, focal, first_bold=False))


def d_circle(cv, o, texts, focal):
    d_ellipse(cv, o, texts, focal, circle=True)


def _points(cv, o, role):
    if "points" not in o:
        raise SpecError(f"canvas: {role} needs points=x,y x,y ...")
    pts = []
    for tok in str(o["points"]).split():
        if not PAIR.match(tok):
            raise SpecError(f"canvas: {role} point '{tok}' must be x,y")
        a, b = tok.split(",")
        pts.append((cv.X(float(a), o), cv.Y(float(b), o)))
    return pts


def smooth_path(pts):
    """A smooth curve through the points as one cubic-Bezier path. Monotone (Fritsch-Carlson) when x only
    rises, so an S-curve never overshoots its plateau; Catmull-Rom otherwise."""
    n = len(pts)
    if n < 3:
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    d = f"M{xs[0]:.1f},{ys[0]:.1f}"
    if all(b > a for a, b in zip(xs, xs[1:])):
        dx = [xs[i + 1] - xs[i] for i in range(n - 1)]
        m = [(ys[i + 1] - ys[i]) / dx[i] for i in range(n - 1)]
        t = [m[0]] + [0.0 if m[i - 1] * m[i] <= 0 else (m[i - 1] + m[i]) / 2 for i in range(1, n - 1)] + [m[-1]]
        for i in range(n - 1):
            if m[i] == 0:
                t[i] = t[i + 1] = 0.0
            else:
                a, b = t[i] / m[i], t[i + 1] / m[i]
                s = a * a + b * b
                if s > 9:
                    k = 3 / math.sqrt(s)
                    t[i], t[i + 1] = k * a * m[i], k * b * m[i]
        for i in range(n - 1):
            h3 = dx[i] / 3
            d += (f" C{xs[i] + h3:.1f},{ys[i] + t[i] * h3:.1f} {xs[i + 1] - h3:.1f},{ys[i + 1] - t[i + 1] * h3:.1f} "
                  f"{xs[i + 1]:.1f},{ys[i + 1]:.1f}")
        return d
    for i in range(n - 1):
        p0, p1, p2 = pts[max(i - 1, 0)], pts[i], pts[i + 1]
        p3 = pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


def d_curve(cv, o, texts, focal):
    pts = _points(cv, o, "curve")
    if len(pts) < 2:
        raise SpecError("canvas: a curve needs at least two points")
    c, sw, dash = _stroke(o, "accent", 2.5)
    path = smooth_path(pts) if o.get("smooth") else "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    lay = _layer(cv, o)
    if o.get("fill"):  # area under the curve, down to base= (or the plot's floor, or the lowest point)
        p = cv._plot(o)
        if "base" in o:
            base = cv.Y(float(o["base"]), o)
        elif p:
            base = p["py"] + p["ph"]
        else:
            base = max(y for _, y in pts)
        area = f"{path} L{pts[-1][0]:.1f},{base:.1f} L{pts[0][0]:.1f},{base:.1f} Z"
        if o.get("gradient"):  # gradient=lr|rl|tb|bt: pale to full shade of the fill, as kept slides fill an S-curve
            g, k = _grad(o, None)
            full = colour(o["fill"])
            c0, c1 = k if isinstance(k, tuple) else ((_tint(full, 0.08), _tint(full, 0.6)) if k is None else (_tint(full, k), full))
            if g in ("rl", "bt"):
                c0, c1 = c1, c0
            gid = f"cvg{next(_IDS)}"
            x2, y2 = ("1", "0") if g in ("lr", "rl") else ("0", "1")
            lay.append(f"<defs><linearGradient id='{gid}' x1='0' y1='0' x2='{x2}' y2='{y2}'><stop offset='0' stop-color='{c0}'/>"
                       f"<stop offset='1' stop-color='{c1}'/></linearGradient></defs>"
                       f"<path d='{area}' fill='url(#{gid})' data-grad='{c0},{c1},{0 if x2 == '1' else 90}' stroke='none'/>")
        else:
            lay.append(f"<path d='{area}' fill='{colour(o['fill'])}'{_op(o)} stroke='none'/>")
    if c and sw > 0:
        lay.append(f"<path d='{path}' fill='none' stroke='{c}' stroke-width='{sw:g}'{dash} stroke-linejoin='round'/>")
    if o.get("dots"):
        r = float(o.get("r", 4))
        lay.extend(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:g}' fill='{c or K.ACCENT}'/>" for x, y in pts)
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    cv.check_in("curve", min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))
    if texts:  # a name at the curve's end
        x, y = pts[-1]
        _end_label(cv, x + 8, y, texts, o, c)


def _end_label(cv, x, y, texts, o, c):
    size = _type(dict(o, role=o.get("role", "small")))[0]
    lw = min(220, max(len(_plain(t)) for t in texts) * size * 0.56 + 6)
    cv.texts.append(cv.text_div(x, y - size * LH / 2, lw, None, texts, dict(o, role=o.get("role", "small"), align="left"),
                                None, False, first_bold=False))
    cv.check_in(f"label '{_plain(texts[0])[:30]}'", x, y - size * LH / 2, lw, size * LH * len(texts))


def d_dots(cv, o, texts, focal):
    pts = _points(cv, o, "dots")
    if texts and len(texts) != len(pts):
        raise SpecError(f"canvas: dots has {len(pts)} points and {len(texts)} labels: give one label per point, or none")
    c = colour(o.get("color"), "accent" if focal else "ink")
    r = float(o.get("r", 5))
    ring = f" stroke='{K.PAPER}' stroke-width='1'"
    _layer(cv, o).extend(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:g}' fill='{c}'{_op(o)}{ring}/>" for x, y in pts)
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    cv.check_in("dots", min(xs) - r, min(ys) - r, max(xs) - min(xs) + 2 * r, max(ys) - min(ys) + 2 * r)
    at = o.get("at", "right")
    size = _type(dict(o, role=o.get("role", "small")))[0]
    for (x, y), t in zip(pts, texts):
        lw = min(200, len(_plain(t)) * size * 0.56 + 6)
        lh = size * LH
        pos = {"right": (x + r + 4, y - lh / 2, "left"), "left": (x - r - 4 - lw, y - lh / 2, "right"),
               "above": (x - lw / 2, y - r - 2 - lh, "center"), "below": (x - lw / 2, y + r + 2, "center")}.get(at)
        if not pos:
            raise SpecError(f"canvas: dots at={at} (right, left, above or below)")
        lo = dict(o, role=o.get("role", "small"), align=pos[2])
        lo.pop("color", None)
        cv.texts.append(cv.text_div(pos[0], pos[1], lw, None, [t], lo, None, focal, first_bold=False))
        cv.check_in(f"label '{_plain(t)[:30]}'", pos[0], pos[1], lw, lh)


def d_icon(cv, o, texts, focal):
    if "size" in o and "w" not in o:
        s = float(o["size"])
        x = cv.X(_f(o, "x", "icon"), o) if "cx" not in o else cv.X(_f(o, "cx", "icon"), o) - s / 2
        y = cv.Y(_f(o, "y", "icon"), o) if "cy" not in o else cv.Y(_f(o, "cy", "icon"), o) - s / 2
    else:
        x, y, s, _ = cv.rect(o, "icon", square=True)
    name = texts[0] if texts else ""
    if o.get("disc"):  # disc=good: a filled disc with the icon slot over it (kept slides' icons on coloured discs)
        import theme
        dc = colour(o["disc"])
        on = K.PAPER if theme.contrast(K.PAPER, dc) >= 3 else K.INK
        _layer(cv, o).append(f"<circle cx='{x + s / 2:.1f}' cy='{y + s / 2:.1f}' r='{s / 2:.1f}' fill='{dc}'/>")
        if 0 < len(name.strip()) <= 2:  # a step number or short mark on the disc: draw it, not an empty icon slot
            fs = s * 0.46
            _layer(cv, o).append(f"<text class='disc-mark' x='{x + s / 2:.1f}' y='{y + s / 2 + fs * 0.36:.1f}' "
                                 f"font-size='{fs:.0f}' font-weight='700' fill='{on}' text-anchor='middle'>"
                                 f"{K.esc(name.strip())}</text>")
        else:
            inset = s * 0.18
            _layer(cv, o).append(K.icon_slot(x + inset, y + inset, s - 2 * inset, name, "circle", fill="none", stroke=on, ink=on))
    else:
        _layer(cv, o).append(K.icon_slot(x, y, s, name, "circle" if o.get("circle") or o.get("shape") == "circle" else "square"))
    cv.check_in(f"icon '{name}'", x, y, s, s)
    if "id" in o:
        cv.rects[o["id"]] = (x, y, s, s)


def d_chart(cv, o, texts, focal):
    import patterns
    x, y, w, h = cv.rect(o, "chart")
    html = patterns.chart({"chart_data": texts[0]}, int(w), int(h))
    cv.boxes.append(f"<div style='position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{w:.1f}px;height:{h:.1f}px;"
                    f"line-height:0'>{html}</div>")
    cv.check_in("chart", x, y, w, h)
    if "id" in o:
        cv.rects[o["id"]] = (x, y, w, h)


def d_bracket(cv, o, texts, focal):
    x1, y1, x2, y2 = _seg(cv, o, "bracket")
    c, sw, dash = _stroke(o, "accent" if focal else "muted", 1.5)
    horiz = abs(x2 - x1) >= abs(y2 - y1)
    side = o.get("side", "above" if horiz else "right")
    if side not in (("above", "below") if horiz else ("left", "right")):
        raise SpecError(f"canvas: bracket side={side} ({'above or below' if horiz else 'left or right'} for this bracket)")
    t = 8.0
    sgn = -1 if side in ("above", "left") else 1  # the label side; ticks point the other way
    lay = _layer(cv, o)
    if horiz:
        a, b = sorted((x1, x2))
        y = y1
        if o.get("curly"):
            m, q = (a + b) / 2, t
            d = (f"M{a:.1f},{y - sgn * q:.1f} Q{a:.1f},{y:.1f} {a + q:.1f},{y:.1f} L{m - q:.1f},{y:.1f} "
                 f"Q{m:.1f},{y:.1f} {m:.1f},{y + sgn * q:.1f} Q{m:.1f},{y:.1f} {m + q:.1f},{y:.1f} "
                 f"L{b - q:.1f},{y:.1f} Q{b:.1f},{y:.1f} {b:.1f},{y - sgn * q:.1f}")
            lay.append(f"<path d='{d}' fill='none' stroke='{c}' stroke-width='{sw:g}'/>")
            tip = y + sgn * q
        else:
            lay.append(f"<polyline points='{a:.1f},{y - sgn * t:.1f} {a:.1f},{y:.1f} {b:.1f},{y:.1f} {b:.1f},{y - sgn * t:.1f}' "
                       f"fill='none' stroke='{c}' stroke-width='{sw:g}'{dash}/>")
            tip = y
        if texts:
            size = _type(dict(o, role=o.get("role", "small")))[0]
            lw = min(b - a + 80, max(len(_plain(s)) for s in texts) * size * 0.55 + 8)
            n = sum(lines_needed(s, lw, size) for s in texts)
            ty = tip - 4 - n * size * LH if sgn < 0 else tip + 4
            lo = dict(o, role=o.get("role", "small"), align="center")
            cv.texts.append(cv.text_div((a + b) / 2 - lw / 2, ty, lw, None, texts, lo, None, focal, first_bold=False))
            cv.check_in("bracket label", (a + b) / 2 - lw / 2, ty, lw, n * size * LH)
    else:
        a, b = sorted((y1, y2))
        x = x1
        if o.get("curly"):
            m, q = (a + b) / 2, t
            d = (f"M{x - sgn * q:.1f},{a:.1f} Q{x:.1f},{a:.1f} {x:.1f},{a + q:.1f} L{x:.1f},{m - q:.1f} "
                 f"Q{x:.1f},{m:.1f} {x + sgn * q:.1f},{m:.1f} Q{x:.1f},{m:.1f} {x:.1f},{m + q:.1f} "
                 f"L{x:.1f},{b - q:.1f} Q{x:.1f},{b:.1f} {x - sgn * q:.1f},{b:.1f}")
            lay.append(f"<path d='{d}' fill='none' stroke='{c}' stroke-width='{sw:g}'/>")
            tip = x + sgn * q
        else:
            lay.append(f"<polyline points='{x - sgn * t:.1f},{a:.1f} {x:.1f},{a:.1f} {x:.1f},{b:.1f} {x - sgn * t:.1f},{b:.1f}' "
                       f"fill='none' stroke='{c}' stroke-width='{sw:g}'{dash}/>")
            tip = x
        if texts:
            size = _type(dict(o, role=o.get("role", "small")))[0]
            lw = 140.0
            n = sum(lines_needed(s, lw, size) for s in texts)
            tx = tip + 6 if sgn > 0 else tip - 6 - lw
            lo = dict(o, role=o.get("role", "small"), align="left" if sgn > 0 else "right")
            cv.texts.append(cv.text_div(tx, (a + b) / 2 - n * size * LH / 2, lw, None, texts, lo, None, focal, first_bold=False))
            cv.check_in("bracket label", tx, (a + b) / 2 - n * size * LH / 2, lw, n * size * LH)


def _tick(v):
    return f"{v:g}"


def d_plot(cv, o, texts, focal):
    """Axes for curves and dots in data units: frame x/y/w/h (grid units), xrange/yrange, ticks; text parts are the
    x-axis label and the y-axis label. Later objects use in=<id>."""
    if "id" not in o:
        raise SpecError("canvas: plot needs id= so curves and dots can say in=<id>")
    px, py, pw, ph = cv.rect(o, "plot")
    xr, yr = _list(o.get("xrange", ""), "xrange"), _list(o.get("yrange", ""), "yrange")
    if len(xr) != 2 or len(yr) != 2 or xr[0] == xr[1] or yr[0] == yr[1]:
        raise SpecError("canvas: plot needs xrange=lo,hi and yrange=lo,hi (two different numbers each)")
    p = {"px": px, "py": py, "pw": pw, "ph": ph, "xr": xr, "yr": yr}
    cv.plots[o["id"]] = p
    cv.rects[o["id"]] = (px, py, pw, ph)
    if o.get("noaxis"):
        return
    ax = colour(o.get("color"), "muted")
    cv.under.append(f"<line x1='{px:.1f}' y1='{py + ph:.1f}' x2='{px + pw:.1f}' y2='{py + ph:.1f}' stroke='{ax}' stroke-width='1'/>")
    cv.under.append(f"<line x1='{px:.1f}' y1='{py:.1f}' x2='{px:.1f}' y2='{py + ph:.1f}' stroke='{ax}' stroke-width='1'/>")
    size = ROLES["small"][0]
    lab = {"role": "small", "color": "muted"}
    for v in _list(o.get("xticks", ""), "xticks"):
        x = px + (v - xr[0]) / (xr[1] - xr[0]) * pw
        cv.texts.append(cv.text_div(x - 20, py + ph + 4, 40, None, [_tick(v)], dict(lab, align="center"), None, False, False))
    for v in _list(o.get("yticks", ""), "yticks"):
        y = py + ph - (v - yr[0]) / (yr[1] - yr[0]) * ph
        cv.texts.append(cv.text_div(px - 46, y - size * LH / 2, 40, None, [_tick(v)], dict(lab, align="right"), None, False, False))
    if texts:  # x-axis label: at the axis end if there's room, else centred under the ticks
        t = texts[0]
        lw = len(_plain(t)) * size * 0.56 + 6
        room = cv.w - (px + pw) - 14
        if room >= min(lw, 90):
            lw = min(lw, room)
            n = lines_needed(t, lw, size)
            cv.texts.append(cv.text_div(px + pw + 14, py + ph - n * size * LH / 2, lw, None, [t], dict(lab, align="left"),
                                        None, False, False))
        else:
            cv.texts.append(cv.text_div(px, py + ph + 6 + size * LH, pw, None, [t], dict(lab, align="center"), None, False, False))
    if len(texts) > 1:  # y-axis label: above the axis, ending at it
        t = texts[1]
        lw = min(180.0, len(_plain(t)) * size * 0.56 + 6)
        right = px + 30 >= 80  # room left of the axis: right-aligned, ending just past it (wrapping); else from the left
        if right:
            lw = min(lw, px + 30)
        x0 = px + 30 - lw if right else max(0.0, px - 40)
        n = lines_needed(t, lw, size)
        y = py - 8 - n * size * LH
        cv.texts.append(cv.text_div(x0, y, lw, None, [t], dict(lab, align="right" if right else "left"), None, False, False))
        cv.check_in("plot y label", x0, y, lw, n * size * LH)




def d_image(cv, o, texts, focal):
    """image: x= y= w= h= [plain] | caption. A labelled slot for a photo or illustration that a later step fills (the deck is
    built as objects first, pictures added last). Draws a light box with a dashed edge, marked data-image-slot."""
    x, y = cv.X(_f(o, "x", "image"), o), cv.Y(_f(o, "y", "image"), o)
    w, h = cv.W(_f(o, "w", "image")), cv.H(_f(o, "h", "image"))
    cv.check_in("image", x, y, w, h)  # the grid rect, as for boxes: a bled slot runs past it on purpose
    gx, gy, gw, gh = x, y, w, h  # bleed=page: the caption stays inside the grid rect, only the slot runs to every edge
    if o.get("bleed"):
        x, y, w, h = _bleed(o, x, y, w, h, cv)
        if "page" not in [s_.strip() for s_ in str(o["bleed"]).split(",")]:
            gx, gy, gw, gh = x, y, w, h
    cap = texts[0] if texts else "image"
    cv.boxes.append(f"<div{' class=\'bleed\'' if o.get('bleed') else ''} data-image-slot='{esc(_plain(cap))}' style='position:absolute;left:{x:.1f}px;top:{y:.1f}px;"
                    f"width:{w:.1f}px;height:{h:.1f}px;background:{K.LIGHT};border:1px dashed {K.MUTED};box-sizing:border-box'></div>")
    label = cap if o.get("plain") else f"Image: {cap}"  # plain: the caption alone (logo slots, small pictures)
    cv.texts.append(cv.text_div(gx, gy, gw, gh, [label], dict(o, role="small", align="center", valign="middle", color="muted"),
                                K.LIGHT, False, first_bold=False))

CALLOUT_STYLES = ("band", "rule", "bar")


def d_callout(cv, o, texts, focal):
    """callout: x= y= w= [h=] style=band|rule|bar | text with *accent bold*. A restrained takeaway, as design systems
    set one: band = a quiet light-grey band, no border, text centred; rule = a thin accent rule above left-set text;
    bar = a 3px accent bar at the left of the text. Never a saturated filled box."""
    if not texts:
        raise SpecError("canvas: callout needs its words after '|'")
    st = str(o.get("style", "band")).lower()
    if st not in CALLOUT_STYLES:
        raise SpecError(f"canvas: callout style={st} ({', '.join(CALLOUT_STYLES)})")
    x, y, w = cv.X(_f(o, "x", "callout"), o), cv.Y(_f(o, "y", "callout"), o), cv.W(_f(o, "w", "callout"))
    size, weight = _type(dict(o, role=o.get("role", "body")))
    pad = 12 if st == "band" else 0
    need = cv.fit("callout", texts, w - 2 * pad - (14 if st == "bar" else 0), None, size, weight, False)
    h = cv.H(_f(o, "h", "callout")) if "h" in o else need + 2 * (10 if st == "band" else 6)
    if st == "band":
        cv.boxes.append(f"<div style='position:absolute;left:{x:.1f}px;top:{y:.1f}px;width:{w:.1f}px;height:{h:.1f}px;background:{K.SOFT}'></div>")
        tx, tw_, al = x + pad, w - 2 * pad, "center"
    elif st == "rule":
        cv.under.append(f"<line x1='{x:.1f}' y1='{y:.1f}' x2='{x + w:.1f}' y2='{y:.1f}' stroke='{K.ACCENT}' stroke-width='1.5'/>")
        tx, tw_, al = x, w, "left"
    else:
        cv.under.append(f"<rect x='{x:.1f}' y='{y:.1f}' width='3' height='{h:.1f}' fill='{K.ACCENT}'/>")
        tx, tw_, al = x + 14, w - 14, "left"
    cv.texts.append(cv.text_div(tx, y, tw_, h, texts, dict({"align": al, "valign": "middle"}, **o, role=o.get("role", "body")),
                                None, False, first_bold=False))
    cv.check_in("callout", x, y, w, h)

DRAW = {"box": d_box, "text": d_text, "line": d_line, "arrow": d_arrow, "chevron": d_chevron, "ellipse": d_ellipse,
        "circle": d_circle, "curve": d_curve, "dots": d_dots, "icon": d_icon, "chart": d_chart, "bracket": d_bracket,
        "plot": d_plot, "polygon": d_polygon, "callout": d_callout, "image": d_image}


# ---------------------------------------------------------------- what the checkers read
def words(slide):
    """Running words on a canvas slide (for the word budget): text parts only, never geometry, options or
    chart data."""
    try:
        _, objs = parse(slide)
    except SpecError:
        return 0
    text = " ".join(" ".join(t) for r, o, t, _ in objs if r not in ("chart", "plot"))
    return len(re.findall(r"[A-Za-z][A-Za-z'’-]*", _plain(text)))


_OBJ_LINE = re.compile(r"^(\s*-?\s*)(%s|grid)\s*:\s*(.*)$" % "|".join(OBJECTS), re.I)


def strip_geometry(text):
    """The slide's markdown with each canvas object line cut to what is drawn as text (its text parts, and a
    chart's data), so the number trace doesn't read coordinates, ticks or sizes as figures."""
    out = []
    for line in text.splitlines():
        m = _OBJ_LINE.match(line.strip().strip("`"))
        if not m:
            out.append(line)
            continue
        role = m.group(2).lower()
        if role == "grid":
            continue
        parts = [p.strip() for p in m.group(3).split("|")]
        keep = []
        for p in parts[1:]:
            try:
                is_opt = _opts_part(p) is not None
            except SpecError:
                is_opt = True
            if not is_opt and p.lower() != "focal":
                keep.append(p)
        out.append(f"{m.group(1)}{role}: " + " | ".join(keep))
    return "\n".join(out)

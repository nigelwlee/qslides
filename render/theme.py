"""Deck themes: one place for colour, font and shape tokens.

The default is the pack's board style. A deck can switch theme with `--theme=<file.json>` or a `theme.json`
next to the deck file. Every token comes in a pair with the colour drawn on top of it (shadcn-style
`accent` + `on_accent`), and contrast is enforced, not trusted:

- text on the accent fill uses `on_accent`, or ink/white, whichever passes 4.5:1;
- text *in* the accent colour (focal labels, key numbers) needs 4.5:1 against the page. A pale brand
  accent (e.g. a yellow) fails, so focal text falls back to ink and the accent marks it with a fill
  or underline instead (`accent_text`, `pale_accent`).

Theme file keys (all optional; hex colours): bg, ink, muted, grey, light, accent, on_accent, red, soft,
font, radius, name, source_note. `source_note` records where the brand values came from.
"""
import json
from pathlib import Path

DEFAULT = {
    "name": "board (default)",
    "bg": "#FFFFFF",       # page
    "ink": "#1F2937",      # text and the darkest data
    "muted": "#6B7280",    # secondary text, axes
    "grey": "#C7CCD4",     # context data
    "light": "#E5E7EB",    # rules, tracks, faint fills
    "accent": "#1D4ED8",   # the so-what, one meaning per deck
    "on_accent": "#FFFFFF",
    "red": "#B91C1C",      # genuine negatives only
    "good": "#15803D",     # status green (traffic-light states only)
    "warn": "#CA8A04",     # status yellow-amber (traffic-light states only)
    "accent2": "#0F766E",  # optional second brand hue: a second category family on a copied slide, never a second so-what
    "soft": "#EEF2FF",     # light tint of the accent for focal fills
    "font": "Arial, Helvetica, sans-serif",
    "serif": 'Georgia, "Times New Roman", serif',  # double quotes inside: it sits in single-quoted style attributes  # display serif for big numbers and lead-ins on copied slides
    "radius": 0,           # px; boxes, bars and image frames
}


def _lin(c):
    c = c / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_):
    h = hex_.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def resolve(raw=None):
    """Merge a theme over the default and derive the contrast-safe pairs."""
    t = dict(DEFAULT)
    t.update({k: v for k, v in (raw or {}).items() if v not in (None, "")})
    # text on the accent fill
    if contrast(t["on_accent"], t["accent"]) < 4.5:
        ok = [c for c in (t["ink"], "#FFFFFF") if contrast(c, t["accent"]) >= 4.5]  # prefer the deck's own ink
        t["on_accent"] = ok[0] if ok else max(("#FFFFFF", "#000000"), key=lambda c: contrast(c, t["accent"]))
    # text in the accent colour
    t["pale_accent"] = contrast(t["accent"], t["bg"]) < 4.5
    t["accent_text"] = t["ink"] if t["pale_accent"] else t["accent"]
    # white "paper" used inside charts (gaps between segments, label backgrounds) follows the page
    t["paper"] = t["bg"]
    return t


def load(path):
    p = Path(path)
    return resolve(json.loads(p.read_text(encoding="utf-8")))


def find_for_deck(deck_path, argv):
    """--theme=<file> wins; else theme.json next to the deck; else the default."""
    for a in argv:
        if a.startswith("--theme="):
            return load(a.split("=", 1)[1])
    side = Path(deck_path).with_name("theme.json")
    return load(side) if side.exists() else resolve()


def apply(t):
    """Rebind the token globals in the renderer modules (functions read globals at call time)."""
    import patterns
    import slidekit
    try:
        import vegalite
    except ImportError:  # pragma: no cover
        vegalite = None
    names = {"INK": "ink", "MUTED": "muted", "GREY": "grey", "LIGHT": "light", "ACCENT": "accent",
             "RED": "red", "SOFT": "soft", "ON_ACCENT": "on_accent", "ACCENT_TEXT": "accent_text",
             "PAPER": "paper", "BG": "bg", "ACCENT2": "accent2", "GOOD": "good", "WARN": "warn", "SERIF": "serif", "FONT": "font", "RADIUS": "radius", "PALE_ACCENT": "pale_accent"}
    for mod in (slidekit, patterns, vegalite):
        if mod is None:
            continue
        for g, k in names.items():
            if mod is not vegalite or g in ("INK", "MUTED", "GREY", "ACCENT"):
                setattr(mod, g, t[k])
    if vegalite is not None:
        vegalite.ACCENT_TEXT, vegalite.BG = t["accent_text"], t["bg"]
        vegalite.THEME["background"] = t["bg"]
        if t["font"] != DEFAULT["font"]:  # the chart engine keeps its own default font unless a theme sets one
            vegalite.THEME["font"] = vegalite.THEME["text"]["font"] = t["font"]
        vegalite.THEME["axis"].update({"labelColor": t["muted"], "titleColor": t["muted"]})
        vegalite.THEME["legend"]["labelColor"] = t["ink"]
        vegalite.THEME["text"]["color"] = t["ink"]
        vegalite.THEME["mark"]["color"] = vegalite.THEME["bar"]["color"] = t["grey"]
    slidekit.CSS = slidekit.build_css()
    import sys
    rd = sys.modules.get("render_deck") or sys.modules.get("__main__")
    if rd is not None and hasattr(rd, "CSS"):
        rd.CSS = slidekit.CSS
    return t

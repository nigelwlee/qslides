"""Parse slide specs (v2 with `pattern:` + `visual:`, and v1 with `layout:` + `body:`). Stdlib only."""
import re

FIELDS = ("title", "so_what", "so_what_drawn", "show", "relationship", "recipe", "pattern", "focal", "visual", "side", "layout", "body",
          "chart_data", "vega", "chart", "callout", "numbers", "source", "notes", "driver", "label",
          "tracker", "footnote", "stamp", "scale", "title-style", "source-style", "title-size",
          "page-number", "title-weight", "footer", "footnote-style", "title-badge", "tracker-align", "tracker-style")  # slide frame extras seen on kept slides (vault/DEVICES.md)
MULTI = ("visual", "side", "body", "numbers", "notes", "vega", "chart_data")
# visual item lines a builder sometimes writes at the top level, with no 'visual:' above them
LOOSE = ("header", "row", "stat", "step", "tier", "pillar", "panel", "milestone", "task", "quote", "before", "after")


def parse_specs(md):
    """Return a list of slide dicts in order. Keys: id ('3' or 'A1') plus any FIELDS found."""
    slides = []
    # A slide starts at '### Slide 3', '### Slide A1 (appendix)' or '### Appendix A1'. Any other heading
    # ('## Presenter note', '### Appendix') ends it, so later sections never overwrite the last slide's fields.
    # A bold line on its own ('**Slide 3**', '**Slide A1: title**') counts as a heading too: builders write it.
    head = re.compile(r"^(?:#+\s*\**|\*\*)\s*(?:(Slide)\s+([A-Z]?\d+)|(Appendix)\s+([A-Z]?\d+))\b", re.I)
    blocks, cur_block = [], None
    for line in md.splitlines():
        if re.match(r"^#+\s", line) or (re.match(r"^\*\*\s*(Slide|Appendix)\s+[A-Z]?\d+\b", line, re.I) and line.rstrip().endswith("**")):
            m = head.match(line)
            if m:
                sid = (m.group(2) or m.group(4)).upper()
                if m.group(3) and sid[0].isdigit():
                    sid = "A" + sid  # '### Appendix 2' -> A2
                cur_block = [sid, []]
                blocks.append(cur_block)
            else:
                cur_block = None
        elif cur_block is not None:
            cur_block[1].append(line)
    for sid, lines in blocks:
        data, cur, loose = {"id": sid}, None, []
        for line in lines:
            clean = line.strip().strip("`").replace("**", "")
            fm = re.match(r"^(%s)\s*:\s*(.*)$" % "|".join(FIELDS), clean, re.I)
            if fm and not line.startswith(("  ", "\t")):
                cur = fm.group(1).lower()
                data[cur] = fm.group(2).strip()
                if cur == "title":  # keep **bold** runs inside a title (a light title with one bold clause), not key markup
                    raw = re.sub(r"^\W*title\W*:\**\s*", "", line.strip().strip("`"), flags=re.I).strip()
                    if "**" in raw.strip("*"):
                        data["title_runs"] = raw
            elif cur in MULTI and clean and not clean.startswith(("#", "---", "```")):
                # a canvas object keeps its **bold** runs (canvas draws them); elsewhere ** is markdown noise
                keep = cur == "visual" and (data.get("pattern") or "").strip().lower() == "canvas"
                data[cur] = (data[cur] + "\n" + (line.strip().strip("`") if keep else clean)).strip()
            elif re.match(r"^-?\s*(%s)\s*[:|]" % "|".join(LOOSE), clean, re.I):
                loose.append(clean)  # a table or panel row written outside 'visual:': keep it, don't draw a blank slide
                cur = None
        if loose and not data.get("visual"):
            data["visual"] = "\n".join(loose)
        _split_chart_data(data)
        if data.get("title"):
            slides.append(data)
    return slides


def _split_chart_data(data):
    """chart_data written over several lines: 'type=bar; a=1' continued as 'b=2' joins with ';'. A Vega-Lite block
    under it ('vega:' or a line starting '{') moves to the vega field. A stray fence language word ('json') is dropped."""
    for key in ("vega",):
        if data.get(key):
            data[key] = re.sub(r"^(json|yaml|vega(-lite)?)\s*\n", "", data[key].strip(), flags=re.I)
    cd = data.get("chart_data")
    if not cd or "\n" not in cd:
        return
    lines = [l.strip() for l in cd.splitlines() if l.strip()]
    i = next((n for n, l in enumerate(lines) if re.match(r"^(vega\s*:|\{|json$)", l, re.I)), None)
    if i is not None:
        rest = lines[i:]
        rest[0] = re.sub(r"^vega\s*:\s*", "", rest[0], flags=re.I)
        vega = "\n".join(l for l in rest if l and l.lower() != "json")
        if vega and not data.get("vega"):
            data["vega"] = vega
        lines = lines[:i]
    lines = [l for n, l in enumerate(lines) if n == 0 or "=" in l]  # prose after the data line is not data
    data["chart_data"] = "; ".join(l.rstrip(";") for l in lines) if lines else "none"


def items(block):
    """'- step: Intake | 2 days | focal' lines -> [(role, [parts], is_focal)]."""
    out = []
    for line in (block or "").splitlines():
        line = line.strip().lstrip("-").strip()
        if not line:
            continue
        bar, colon = line.find("|"), line.find(":")
        if bar > 0 and (colon < 0 or bar < colon) and line[:bar].strip().isalpha():
            role, rest = line[:bar], line[bar + 1:]  # 'row | a | b' is read as 'row: a | b'
        elif bar > 0 and (colon < 0 or bar < colon):
            role, rest = "", line  # '22 of 54 (41%) | took over 30 months': no role, the parts are the content
        else:
            role, _, rest = line.partition(":")
        if not rest and "|" not in role:
            out.append(("text", [role.strip()], False))
            continue
        parts = [p.strip() for p in rest.split("|")]
        focal = bool(parts) and parts[-1].lower() == "focal"
        if focal:
            parts = parts[:-1]
        out.append((role.strip().lower(), parts, focal))
    return out


def drawn_driver(slide):
    """The `driver:` text to draw as 'Why: …', or '' when absent or answered 'n/a — <reason>'."""
    d = (slide.get("driver") or "").strip()
    return "" if re.match(r"(none|n/?a|-)\b", d, re.I) or not d else d


def drawn_so_what(slide):
    """The `so_what:` text to draw as 'So what: …' under the picture, unless the title or picture already says it
    (`so_what_drawn: yes` when a takeaway box carries it)."""
    t = (slide.get("so_what") or "").strip()
    if not t or str(slide.get("so_what_drawn") or "").strip().lower() in ("yes", "true"):
        return ""
    return t


def words(slide):
    """Words of running text on the slide, for the word budget. Not counted: title, source, notes, numbers,
    and labels (the first part of a multi-part line, e.g. a step, pillar or axis name)."""
    if (slide.get("pattern") or "").strip().lower().startswith("canvas"):  # geometry and options aren't words
        import canvas
        return canvas.words(slide) + len(re.findall(r"[A-Za-z][A-Za-z'’-]*", drawn_driver(slide) + " " + drawn_so_what(slide)))
    parts = [p[2:] if r == "row" else p[1:] if len(p) > 1 else p  # a panels row: count and label are labels
             for r, p, _ in items(slide.get("visual", "")) + items(slide.get("side", ""))
             if r not in ("label", "header", "criteria", "axes", "quadrant", "scale", "image", "chart")]  # a chart line is data
    parts = [[x for x in p if not x.lower().startswith("image=")] for p in parts]  # image paths aren't words
    parts += [p[1:] for r, p, _ in items(slide.get("visual", "")) if r == "image" and len(p) > 1]  # captions only
    text = " ".join(" ".join(p) for p in parts)
    if not slide.get("visual"):
        text += " " + slide.get("body", "")
    if drawn_driver(slide):
        text += " " + drawn_driver(slide)  # drawn on the slide as the 'Why' line
    text += " " + drawn_so_what(slide)  # drawn as the 'So what' line
    return len(re.findall(r"[A-Za-z][A-Za-z'’-]*", text))


def num(v):
    v = str(v).strip()
    if "," in v and not re.fullmatch(r"[^\d]*-?\d{1,3}(,\d{3})+(\.\d+)?[^\d]*", v):
        # '840,5400' is two values, not 8,405,400: refuse instead of plotting a number nobody printed
        raise SpecError(f"'{v}' is not one number (commas only as thousands separators); "
                        "several series need x=... and a chart type that draws them")
    s = v.replace(",", "").replace("−", "-").replace("$", "").replace("€", "").replace("£", "")
    # one number, with any unit after it: 12.4M, 6.4×, +20 pp, 142 €/t. A second number (a range) is not one value.
    m = re.fullmatch(r"\s*([+-]?\d*\.?\d+)\s*([^\d]*)", s)
    if not m:
        raise SpecError(f"'{v}' is not one number")
    return float(m.group(1))


ANNOT = ("line", "diff", "cagr", "total", "forecast", "start", "end")
LISTS = ("group", "band", "region", "event", "span", "zone", "set")  # repeatable opt-in keys (see format-examples.md)


def chart_data(line):
    """'type=column; unit=€m; highlight=2024; line=Goal:80; 2023=0.9; 2024=1.1' -> (meta, [(label, value)])."""
    line = (line or "").strip().strip("`")
    if not line or line.lower().startswith(("none", "n/a")):
        return None
    meta, data = {"line": [], "diff": [], "cagr": [], "_ignored": []}, []
    groups = []  # 'Net-benefit: LPG=89, Biogas=7': one bar per group, one segment per name
    typ = (re.search(r"(?:^|;)\s*type\s*=\s*([^;]*)", line, re.I) or [None, ""])[1].strip().lower()
    for part in [p.strip() for p in line.split(";") if p.strip()]:
        if "=" not in part:
            continue
        gm = re.match(r"^([^=:]+):\s*(.+=.+)$", part)
        # 'Net-benefit: LPG=89, Biogas=7' is a group of segments only on a stacked chart, or when it lists 2+ pairs;
        # 'One-time: severance tax loan=168.5' on a waterfall is one label that happens to hold a colon
        if gm and not (typ.startswith("stacked") or len(split_list(gm.group(2))) > 1 and gm.group(2).count("=") > 1):
            gm = None
        if gm:
            pairs = [x.split("=", 1) for x in split_list(gm.group(2))]
            if all(len(x) == 2 and re.fullmatch(r"\s*[-+−]?[\d.,]+\s*%?\s*", x[1]) for x in pairs):
                groups.append((gm.group(1).strip(), [(k.strip(), v.strip().rstrip("%").strip()) for k, v in pairs]))
                continue
        k, v = [x.strip() for x in part.split("=", 1)]
        kl = k.lower()
        if kl == "line":
            m = re.match(r"^([^:]*):\s*([-+−]?[\d.,]+)\s+(\D.*)$", v)
            meta[kl].append(f"{m.group(1)} {m.group(3)}:{m.group(2)}".strip() if m else v)  # 'Break-even:0 at 2.4% PLA' -> 'Break-even at 2.4% PLA:0'
        elif kl in ("diff", "cagr"):
            meta[kl].append(v)
        elif kl == "ref":  # v1 spelling of a reference line: ref=15.8 (note) -> line=Reference:15.8
            m = re.match(r"^[-+]?[\d.,]+", v)
            nm = re.match(r"^([^:]+):\s*([-+−]?[\d.,]+)\s*$", v)  # ref=Average:12 is line=Average:12
            if m:
                meta["line"].append("Reference:" + m.group(0))
            elif nm:
                meta["line"].append(f"{nm.group(1).strip()}:{nm.group(2)}")
        elif kl in LISTS:  # repeatable opt-in annotations: group=, band=, region= (free text; never data rows)
            meta.setdefault(kl, []).append(v)
        elif kl in ("orient", "break", "col2", "quadrants", "palette", "pills", "bridges", "trend", "legend"):
            meta[kl] = v
        elif re.match(r"^(note|chip|pill|callout)\.", kl):  # note.<Item>=text, chip.<Item>=-14%: per-row words, never data
            meta.setdefault(kl.split(".")[0], {})[k.split(".", 1)[1].strip()] = v
        elif kl == "metric":
            meta[kl] = v
        elif kl in ("total", "end") and k[0].isupper() and not v.lstrip().startswith(("+", "-", "−", "±")):
            data.append((k, v))  # 'Total=40.5' is a bar, not the 'total=+n' annotation
        elif kl in ("type", "unit", "highlight", "x", "series", "axes", "bins", "decreases") + ANNOT:
            meta[kl] = v
        elif kl in NOT_DATA or kl.split()[0] in NOT_DATA or not re.search(r"\d|^\s*sub\s*$", v, re.I):
            meta["_ignored"].append(f"{k}={v}")  # 'label=…', 'marker=…', 'note=…': words, not a bar
        else:
            k, v = [x.strip() for x in part.rsplit("=", 1)]
            m = re.match(r"^([^:,]+?):\s*([-+−]?[\d.]+(?:\s*,\s*[-+−]?[\d.]+)+)$", v)
            if m and meta.get("x"):  # 'α=5.4: 28300,840000': a series named 'α=5.4', its values after the colon
                k, v = f"{k}={m.group(1).strip()}", m.group(2)
            data.append((k, v))
    if groups:
        if data or meta.get("x"):
            raise SpecError("chart_data mixes 'Group: a=1, b=2' bars with other data rows; write one form")
        names = list(dict.fromkeys(k for _, kv in groups for k, _ in kv))
        if len(groups) > 1 and not str(meta.get("type", "")).lower().startswith("stacked"):
            missing = [(g, n) for g, kv in groups for n in names if n not in dict(kv)]
            if missing:
                raise SpecError(f"'{missing[0][0]}' has no value for '{missing[0][1]}': give every group every series")
        meta["x"] = ",".join(g for g, _ in groups)  # a segment a group doesn't list is 0 of that stack
        data = [(n, ",".join(dict(kv).get(n, "0") for _, kv in groups)) for n in names]
    bad = next((k for k, _ in data if re.search(r"=\s*[-+−]?[\d.]+\s*,", k)), None)
    if bad:  # 'LPG=89, Biogas=7, Ethanol' as one label: a list of pairs misread; never draw it ('α=5.4' is fine)
        raise SpecError(f"'{bad[:50]}' is not one label: write 'Label=value' pairs separated by ';'")
    ser = split_list(meta.pop("series", "")) if meta.get("series") else []
    if ser and not meta.get("x") and data and all(len(split_list(v)) == len(ser) for _, v in data):
        # 'series=In use,Expected; Payee validation=28,39; Wallets=7,35': one row per category, one value per
        # series. The same data as 'x=Payee validation,Wallets; In use=28,7; Expected=39,35', so read it that way.
        rows = [split_list(v) for _, v in data]
        meta["x"] = ",".join(k for k, _ in data)
        data = [(name, ",".join(r[i] for r in rows)) for i, name in enumerate(ser)]
    return meta, data


# keys builders write that are not data: drawn elsewhere (label = the subtitle line) or not at all
NOT_DATA = ("label", "title", "subtitle", "note", "notes", "source", "marker", "markers", "annotation", "annotate", "callout",
            "sort", "sorted", "order", "color", "colour", "format", "axis", "period", "base", "scale")


def split_list(v):
    """'a, b, c (x, y)' -> ['a', 'b', 'c (x, y)']: commas inside brackets don't split."""
    return [x.strip() for x in re.split(r",(?![^()]*\))", v or "") if x.strip()]


class SpecError(ValueError):
    """The spec asks the renderer to draw something its own numbers don't support."""

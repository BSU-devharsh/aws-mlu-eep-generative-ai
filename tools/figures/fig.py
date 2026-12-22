"""Compose book figures from icons, boxes, arrows, and numbered steps.
Each element can carry a step number; the SVG builds in step order once,
like a slide build, and shows everything at once when motion is reduced."""
import os, html, math, re, subprocess
import icons
import clearance
import svgfit

FONT = "Helvetica, Arial, sans-serif"
INK, MUTED = "#1f2933", "#52606d"
BLUE, RED, GREEN, ORANGE, PURPLE = "#1f4e9c", "#c0392b", "#2e7d32", "#d9822b", "#6a3d9a"

def esc(t): return html.escape(str(t), quote=True)

_FONTS = {}
def text_width(t, size, bold=False):
    """Width of a label in SVG units, measured with a Helvetica-metric font when one is installed."""
    try:
        from PIL import ImageFont
        key = (bold, size)
        if key not in _FONTS:
            path = subprocess.run(["fc-match", "-f", "%{file}", "Helvetica:bold" if bold else "Helvetica"],
                                  capture_output=True, text=True).stdout.strip()
            _FONTS[key] = ImageFont.truetype(path, size * 10)
        return _FONTS[key].getlength(str(t)) / 10
    except Exception:
        return len(str(t)) * size * (0.56 if bold else 0.5)

class Fig:
    def __init__(self, w, h, title=None, desc="", step_gap=0.9):
        self.w, self.h, self.title, self.desc = w, h, title, desc
        self.items, self.used, self.colors = [], [], set()
        self.top_items = []  # number badges, painted after everything else so nothing covers them
        self.step_gap, self.max_step = step_gap, 0
        # Every build step carries a numbered badge. Steps the source leaves unnumbered get one
        # at save time, beside the step's first box, label, or icon (see _fill_badges).
        self.anchors, self.badged, self.steps, self.auto_badges = {}, set(), set(), True
        self._badges = []
        self.elems, self.arrows = [], []   # every drawn element and arrow, for the arrow audit (ARROW_AUDIT)
        self._arrow_specs = []             # arrows whose ends are pulled clear of other shapes at save time

    def _anchor(self, step, *a):
        self.elems.append(a)
        if step: self.anchors.setdefault(step, []).append(a)

    def _add(self, svg, step, top=False):
        if step:
            self.max_step = max(self.max_step, step); self.steps.add(step)
            svg = f'<g class="st s{step}">{svg}</g>'
        (self.top_items if top else self.items).append(svg)

    def icon(self, name, x, y, size=70, label=None, sub=None, step=None, label_color=INK, label_size=15):
        if name not in self.used: self.used.append(name)
        self._anchor(step, "icon", x, y, size)
        s = f'<use href="#i-{name}" x="{x - size/2:.1f}" y="{y - size/2:.1f}" width="{size}" height="{size}"/>'
        ty = y + size/2 + 15
        if label:
            # a label may wrap over lines with \n; every line stays bold, so one phrase keeps one style
            for line in str(label).split("\n"):
                s += self._text(x, ty, line, label_size, label_color, "bold")
                self.elems.append(("text", x, ty, label_size, "middle", line, "bold", label_color))
                ty += label_size + 2
        if sub:
            for line in sub.split("\n"):
                s += self._text(x, ty, line, 12, MUTED); self.elems.append(("text", x, ty, 12, "middle", line, "normal", MUTED)); ty += 14
        self._add(s, step)

    def _text(self, x, y, t, size=13, color=INK, weight="normal", anchor="middle", italic=False, halo=False):
        st = ' font-style="italic"' if italic else ""
        # a white halo keeps a label readable where it sits on or near a line
        if halo: st += ' stroke="#ffffff" stroke-width="5" stroke-linejoin="round" paint-order="stroke"'
        return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" fill="{color}" '
                f'font-weight="{weight}" text-anchor="{anchor}"{st}>{esc(t)}</text>')

    def text(self, x, y, t, size=13, color=INK, weight="normal", anchor="middle", step=None, italic=False):
        lines = str(t).split("\n")
        self._anchor(step, "text", x, y, size, anchor, max(lines, key=len), weight, color)
        self._add("".join(self._text(x, y + i*(size+3), l, size, color, weight, anchor, italic) for i, l in enumerate(lines)), step)

    def box(self, x, y, w, h, text, step=None, kind="process", size=14, color=INK, style="title"):
        """style "title": first line bold, the rest regular (a title over a separate detail).
        style "bold" or "normal": every line the same, for one phrase wrapped over lines."""
        fills = {"process": ("url(#g-box)", "#4a6fa5"), "note": ("#fff8e1", "#d9a400"),
                 "danger": ("#fdecea", RED), "ok": ("#e8f5e9", GREEN), "plain": ("#ffffff", "#9aa5b1")}
        f, stroke = fills[kind]
        self._anchor(step, "box", x, y, w, h)
        s = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="6" fill="{f}" stroke="{stroke}" stroke-width="1.6" filter="url(#f-drop)"/>')
        lines = str(text).split("\n")
        y0 = y + h/2 - (len(lines)-1)*(size+3)/2 + size*0.35
        for i, l in enumerate(lines):
            wt = ("bold" if i == 0 else "normal") if style == "title" else style
            s += self._text(x + w/2, y0 + i*(size+3), l, size, color, wt)
        self._add(s, step)

    def zone(self, x, y, w, h, label, color="#5b9bd5", fill="#eef5fc", step=None, dash=False):
        d = ' stroke-dasharray="7 5"' if dash else ""
        self._anchor(step, "text", x + 14, y + 22, 14, "start", str(label), "bold", color)
        s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{color}" stroke-width="2"{d}/>'
             + self._text(x + 14, y + 22, label, 14, color, "bold", "start"))
        self._add(s, step)

    def arrow(self, pts, label=None, color=INK, step=None, dash=False, width=2.2, label_at=0.5, label_dy=-8,
              label_color=None, both=False, size=13, label_anchor="middle", label_dx=0):
        self.colors.add(color)
        self.arrows.append({"pts": [list(p) for p in pts], "both": both, "label": label, "step": step})
        segs0 = list(zip(pts, pts[1:])); L0 = [math.dist(a, b) for a, b in segs0]; half, acc0 = sum(L0) / 2, 0
        for (a, b), L in zip(segs0, L0):
            if acc0 + L >= half:
                t = (half - acc0) / L if L else 0
                nx, ny = ((b[1] - a[1]) / L, -(b[0] - a[0]) / L) if L else (0.0, -1.0)   # unit normal: up or right
                self._anchor(step, "mid", a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, color, nx, ny); break
            acc0 += L
        cid = color.strip("#")
        idx = len(self._arrow_specs)
        self._arrow_specs.append({"pts": [tuple(p) for p in pts], "w": width, "both": both, "color": color})
        d = f"@@A{idx}@@"          # the path is written at save time, after its ends are pulled clear
        dash_attr = ' stroke-dasharray="7 6"' if dash else ""
        start = f' marker-start="url(#a-{cid})"' if both else ""
        s = (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash_attr}{start} '
             f'marker-end="url(#a-{cid})" stroke-linejoin="round"/>')
        self._arrow_specs[idx].update(dash=dash_attr, start=start, cid=cid, elem=s)
        if label:
            # place the label at a fraction of the total path length
            segs = list(zip(pts, pts[1:])); lens = [math.dist(a, b) for a, b in segs]
            target, acc = sum(lens) * label_at, 0
            for (a, b), L in zip(segs, lens):
                if acc + L >= target:
                    t = (target - acc) / L if L else 0
                    lx, ly = a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t
                    break
                acc += L
            lc = label_color or color
            lx += label_dx
            lines = str(label).split("\n")
            ly0 = ly + label_dy
            # the label is moved clear of its own line and arrowheads at save time, after the ends are trimmed
            self._arrow_specs[idx]["label"] = (lines, size, label_anchor, lx, ly0, label_dy < 0, label_dx >= 0)
            self._anchor(step, "text", lx, ly0, size, label_anchor, max(lines, key=len), "bold", lc)
            for i, line in enumerate(lines):
                s += self._text(lx, ly0 + i*(size+2), line, size, lc, "bold", label_anchor, halo=True).replace(
                    "<text ", f'<text data-al="{idx}" ', 1)
        self._add(s, step)

    def badge(self, n, x, y, step=None, color=BLUE, pin=False):
        """pin=True keeps the badge exactly where it is put; otherwise it is moved clear of labels and into its box."""
        self.badged.add(step if step is not None else n)
        x = min(max(x, 14), self.w - 14); y = min(max(y, 14), self.h - 14)  # keep the whole badge on the canvas
        self._add(self._badge_svg(n, x, y, color), step if step is not None else n, top=True)
        self._badges.append({"n": n, "x": x, "y": y, "ox": x, "oy": y, "step": step if step is not None else n,
                             "color": color, "at": len(self.top_items) - 1, "pin": pin})

    def _badge_svg(self, n, x, y, color):
        return (f'<circle cx="{x}" cy="{y}" r="12" fill="{color}" stroke="#fff" stroke-width="2"/>'
                + self._text(x, y + 4.6, str(n), 13, "#fff", "bold"))

    def _clear_badges(self):
        """A badge drawn on an arrow or over a label moves to the nearest free spot beside it."""
        def arrow_gap(cx, cy):
            g = 1e9
            for sp in self._arrow_specs:
                need = 12 + clearance.HEAD_HALF * sp["w"] + 3
                q = sp["pts"]
                g = min([g] + [clearance._seg_dist((cx, cy), a, b) - need for a, b in zip(q, q[1:])])
            return g
        def on_label(cx, cy, r=16):
            return any(math.hypot(max(x0 - cx, 0, cx - x1), max(y0 - cy, 0, cy - y1)) < r for x0, y0, x1, y1 in self._label_boxes())
        for b in self._badges:
            if b["pin"] or arrow_gap(b["x"], b["y"]) >= 0 and not on_label(b["x"], b["y"]):
                continue
            others = [o for o in self._badges if o is not b]
            best = None
            for r in (22, 26, 30, 34, 40, 48, 56, 64):
                for k in range(12):
                    t = math.radians(k * 30)
                    cx, cy = round(b["x"] + r * math.cos(t), 1), round(b["y"] + r * math.sin(t), 1)
                    if arrow_gap(cx, cy) < 0 or on_label(cx, cy, 14) or not (14 <= cx <= self.w - 14 and 14 <= cy <= self.h - 14):
                        continue
                    score = (self._badge_hits(cx, cy) + sum(math.dist((cx, cy), (o["x"], o["y"])) < 28 for o in others), r)
                    if best is None or score < best[0]:
                        best = (score, cx, cy)
            if best is None:
                continue
            _, cx, cy = best
            b["x"], b["y"] = cx, cy
            self.top_items[b["at"]] = f'<g class="st s{b["step"]}">{self._badge_svg(b["n"], cx, cy, b["color"])}</g>'


    def raw(self, svg, step=None):
        self._raw_shapes(svg)
        self._add(svg, step)

    def _raw_shapes(self, svg):
        """Record the plain shapes inside hand-written SVG so the arrow audit can see them."""
        import re
        num = lambda tag, k: float(re.search(rf'\b{k}="(-?[\d.]+)"', tag).group(1)) if re.search(rf'\b{k}="(-?[\d.]+)"', tag) else None
        for tag in re.findall(r'<(?:rect|image|use)\b[^>]*>', svg):
            x, y, w, h = (num(tag, k) for k in ("x", "y", "width", "height"))
            if None not in (x, y, w, h): self.elems.append(("rect", x, y, w, h))
        for tag in re.findall(r'<line\b[^>]*>', svg):
            v = [num(tag, k) for k in ("x1", "y1", "x2", "y2")]
            if None not in v: self.elems.append(("line", [[v[0], v[1]], [v[2], v[3]]]))
        for tag in re.findall(r'<circle\b[^>]*>', svg):
            cx, cy, r = (num(tag, k) for k in ("cx", "cy", "r"))
            if None not in (cx, cy, r): self.elems.append(("circ", cx, cy, r * 1.5))
        for pts in re.findall(r'<poly(?:line|gon)\b[^>]*points="([^"]+)"', svg):
            xy = [float(v) for v in re.split(r'[ ,]+', pts.strip()) if v]
            self.elems.append(("line", [[xy[i], xy[i + 1]] for i in range(0, len(xy) - 1, 2)]))

    def svg(self):
        markers = "".join(
            f'<marker id="a-{c.strip("#")}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>' for c in sorted(self.colors))
        delays = "".join(f".s{k}{{animation-delay:{(k-1)*self.step_gap:.2f}s}}" for k in range(1, self.max_step + 1))
        style = ("<style>@media (prefers-reduced-motion: no-preference){"
                 ".st{animation:fig-in .7s ease-out both}" + delays + "}"
                 "@keyframes fig-in{from{opacity:0}to{opacity:1}}</style>")
        extra = ('<linearGradient id="g-box" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3f8fe"/>'
                 '<stop offset="1" stop-color="#c9ddf4"/></linearGradient>'
                 '<filter id="f-drop" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="1.5" dy="2" '
                 'stdDeviation="1.6" flood-color="#000" flood-opacity=".18"/></filter>')
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'role="img" aria-labelledby="t d"><title id="t">{esc(self.title or "")}</title><desc id="d">{esc(self.desc)}</desc>')
        body = [head, style, icons.defs(self.used).replace("<defs>", "<defs>" + extra + markers, 1),
                f'<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>']
        if self.title:
            body.append(self._text(self.w/2, 30, self.title, 19, INK, "bold"))
        body += self.items + self.top_items + ["</svg>"]
        out = "\n".join(body)
        if self._arrow_specs:
            obs = clearance.obstacles(self.items + self.top_items, text_width)
            boxes = clearance.icon_boxes(self.items + self.top_items)
            for i, a in enumerate(self._arrow_specs):
                pts, note, w = clearance.fit(a["pts"], a["w"], a["both"], obs, i)
                clearance.log(self.title, note and f"arrow {i}: {note}")
                pieces = clearance.split_at_icons(pts, w, boxes)
                dd = lambda q: 'd="M' + " L".join(f"{px:.1f} {py:.1f}" for px, py in q) + '"'
                if len(pieces) == 1:
                    out = out.replace(f'd="@@A{i}@@" fill="none" stroke="{a["color"]}" stroke-width="{a["w"]}"',
                                      f'{dd(pts)} fill="none" stroke="{a["color"]}" stroke-width="{w:g}"', 1)
                else:                # a line into the icon, then on from it; only the last piece has the head
                    parts = []
                    for k, q in enumerate(pieces):
                        st = a["start"] if k == 0 else ""
                        end = f' marker-end="url(#a-{a["cid"]})"' if k == len(pieces) - 1 else ' data-arrow-part="1"'
                        parts.append(f'<path {dd(q)} fill="none" stroke="{a["color"]}" stroke-width="{w:g}"{a["dash"]}{st}'
                                     f'{end} stroke-linejoin="round"/>')
                    out = out.replace(a["elem"], "".join(parts), 1)
                if a.get("label"):
                    lines, size, anchor, lx, ly0, up, right = a["label"]
                    nx, ny = clearance.label_clear(lines, size, anchor, lx, ly0, size + 2, pts, up, right, text_width,
                                                   clearance.head_triangles(pts, w, a["both"]))
                    if (nx, ny) != (lx, ly0):
                        for k in range(len(lines)):
                            out = out.replace(f'<text data-al="{i}" x="{lx:.1f}" y="{ly0 + k*(size+2):.1f}"',
                                              f'<text data-al="{i}" x="{nx:.1f}" y="{ny + k*(size+2):.1f}"', 1)
        return out

    def _beside(self, mx, my, nx, ny, off=20.0):
        """A badge for a step drawn only as an arrow: beside the arrow's midpoint, on the side with less in the way."""
        sides = [(mx + nx * off, my + ny * off), (mx - nx * off, my - ny * off)]
        return min(sides, key=lambda c: self._badge_hits(*c))

    def _label_boxes(self):
        """Every text drawn so far, as a box; an arrow label gets a margin, since it may still move off its line."""
        if getattr(self, "_lb_n", -1) != len(self.items):
            out = []
            for ob in clearance.obstacles(self.items, text_width):
                if ob[0] == "poly" and ob[-1] is not None:          # an arrow label
                    xs = [q[0] for q in ob[1]]; ys = [q[1] for q in ob[1]]
                    out.append((min(xs) - 8, min(ys) - 8, max(xs) + 8, max(ys) + 8))
            for item in self.items:
                for tag, body in re.findall(r'(<text\b[^>]*>)(.*?)</text>', item, re.S):
                    if 'data-al=' in tag or 'transform=' in tag:
                        continue
                    x, y, fs = (clearance._num(tag, k) for k in ("x", "y", "font-size"))
                    t = html.unescape(re.sub(r'<[^>]+>', '', body)).strip()
                    if x is None or y is None or not t:
                        continue
                    anchor = (re.search(r'text-anchor="([^"]+)"', tag) or [None, "start"])[1]
                    out.append(clearance.text_box(x, y, t, fs or 13, anchor, 'font-weight="bold"' in tag, text_width))
            if self.title:                                   # the figure title, drawn at save time
                out.append(clearance.text_box(self.w / 2, 30, self.title, 19, "middle", True, text_width))
            self._lb, self._lb_n = out, len(self.items)
        return self._lb
    def _outlined_boxes(self):
        """Every box a badge can belong to: a drawn rectangle of some size that is not a background band or the canvas."""
        out = []
        for item in self.items:
            for tag in re.findall(r'<rect\b[^>]*>', item):
                x, y, w, h = (clearance._num(tag, k) for k in ("x", "y", "width", "height"))
                if None in (x, y, w, h) or 'data-bg=' in tag or 'transform=' in tag or w < 56 or h < 30:
                    continue
                if (w >= 0.97 * self.w and h >= 0.9 * self.h) or ('stroke=' not in tag and 'fill="none"' in tag):
                    continue
                out.append((x, y, x + w, y + h))
        return out

    def _seat_badges(self):
        """A badge that numbers a box sits fully inside it. One left on the border, or moved off the box to clear a label,
        goes to a free inside corner. Badges that number an arrow or a label stay beside it."""
        boxes, D = self._outlined_boxes(), 17
        fits = lambda q, x, y: q[0] + 13 <= x <= q[2] - 13 and q[1] + 13 <= y <= q[3] - 13
        def edge(q, x, y):                                    # distance from a point to the outline of a box
            dx, dy = max(q[0] - x, 0, x - q[2]), max(q[1] - y, 0, y - q[3])
            return math.hypot(dx, dy) if dx or dy else min(x - q[0], q[2] - x, y - q[1], q[3] - y)
        spots = {"tl": lambda q: (q[0] + D, q[1] + D), "tr": lambda q: (q[2] - D, q[1] + D),
                 "ml": lambda q: (q[0] + D, (q[1] + q[3]) / 2), "mr": lambda q: (q[2] - D, (q[1] + q[3]) / 2),
                 "bl": lambda q: (q[0] + D, q[3] - D), "br": lambda q: (q[2] - D, q[3] - D)}
        for i in range(1, 8):                                 # then along the top and bottom edges
            spots[f"t{i}"] = lambda q, i=i: (q[0] + (q[2] - q[0]) * i / 8, q[1] + D)
            spots[f"b{i}"] = lambda q, i=i: (q[0] + (q[2] - q[0]) * i / 8, q[3] - D)
        todo = []
        near = lambda q, x, y: min(math.dist((x, y), c) for c in ((q[0], q[1]), (q[2], q[1]), (q[0], q[3]), (q[2], q[3])))
        for b in self._badges:
            if b["pin"]: continue
            x, y = b["ox"], b["oy"]
            own = {tuple(round(v, 1) for v in (a[1], a[2], a[1] + a[3], a[2] + a[4]))
                   for a in self.anchors.get(b["step"], []) if a[0] in ("box", "rect")}
            mine = lambda q: tuple(round(v, 1) for v in q) in own
            loose = not any(fits(q, b["x"], b["y"]) for q in boxes)            # not inside any box or panel yet
            on_edge = [q for q in boxes if edge(q, b["x"], b["y"]) < 13 or edge(q, x, y) < 13
                       or (loose and mine(q) and near(q, x, y) <= 18)]
            if not on_edge and not loose:
                continue                                          # already inside its box, or inside a panel
            home = []
            for q in on_edge or boxes:
                if fits(q, b["x"], b["y"]): continue
                over = q[0] - 13 <= x <= q[2] + 13 and q[1] - 13 <= y <= q[3] + 13
                if near(q, x, y) <= 18 or (mine(q) and over):
                    home.append((not mine(q), near(q, x, y) > 18, (q[2] - q[0]) * (q[3] - q[1]), q))
            if home:
                todo.append((b, min(home)[3]))
        def free(b, pos):
            return self._badge_hits(*pos) == 0 and all(math.dist(pos, (o["x"], o["y"])) >= 28 for o in self._badges if o is not b)
        top = sorted(("tl", "tr"), key=lambda k: -sum(free(b, spots[k](q)) for b, q in todo))   # one corner for the figure
        for b, q in todo:
            k = next((k for k in top + [k for k in spots if k not in top] if fits(q, *spots[k](q)) and free(b, spots[k](q))), None)
            if k is None:
                clearance.log(self.title, f"badge {b['n']}: no free place inside its box")
                if os.environ.get("BADGE_LOG"): open(os.environ["BADGE_LOG"], "a").write(f"{self.title}|{b['n']}|no room\n")
                continue
            b["x"], b["y"] = (round(v, 1) for v in spots[k](q))
            self.top_items[b["at"]] = f'<g class="st s{b["step"]}">{self._badge_svg(b["n"], b["x"], b["y"], b["color"])}</g>'

    def _badge_hits(self, cx, cy):
        """How many drawn things a badge at (cx, cy) would touch: boxes, icons, circles, labels, lines, arrows."""
        r = 15.0; n = 0
        def box(x0, y0, x1, y1):
            inter = x0 < cx + r and x1 > cx - r and y0 < cy + r and y1 > cy - r
            inside = x0 <= cx - r and x1 >= cx + r and y0 <= cy - r and y1 >= cy + r
            return inter and not inside
        for e in self.elems:
            k = e[0]
            if k in ("box", "rect"):
                n += box(e[1], e[2], e[1] + e[3], e[2] + e[4])
            elif k == "icon":                # a badge must not sit on an icon, even wholly inside its box
                h = e[3] * 0.42
                n += max(e[1] - h - cx, 0, cx - e[1] - h) ** 2 + max(e[2] - h - cy, 0, cy - e[2] - h) ** 2 < r * r
            elif k == "circ":
                n += math.dist((cx, cy), (e[1], e[2])) < r + e[3] / 1.5
            elif k == "line":
                n += any(clearance._seg_dist((cx, cy), tuple(p), tuple(q)) < r for p, q in zip(e[1], e[1][1:]))
        for x0, y0, x1, y1 in self._label_boxes():
            n += math.hypot(max(x0 - cx, 0, cx - x1), max(y0 - cy, 0, cy - y1)) < r
        for a in self.arrows:
            n += any(clearance._seg_dist((cx, cy), tuple(p), tuple(q)) < r for p, q in zip(a["pts"], a["pts"][1:]))
        n += not (14 <= cx <= self.w - 14 and 14 <= cy <= self.h - 14)
        return n

    def _fill_badges(self):
        for st in sorted(self.steps - self.badged):
            a = self.anchors.get(st, [])
            pick = next((x for x in a if x[0] == "box"), None) or next((x for x in a if x[0] == "text"), None) \
                or next((x for x in a if x[0] == "rect"), None) or next((x for x in a if x[0] == "icon"), None) \
                or next((x for x in a if x[0] == "circ"), None) or next((x for x in a if x[0] == "mid"), None)
            if not pick:
                raise ValueError(f"{self.title}: step {st} has no box, label, or icon to number; place its badge by hand")
            col = BLUE
            if pick[0] in ("box", "rect"):
                bx, by = pick[1] + 2, pick[2] + 2
            elif pick[0] == "mid":
                bx, by = self._beside(pick[1], pick[2], *(pick[4:6] if len(pick) > 5 else (0.0, -1.0)))
                if pick[3] in (RED, GREEN, ORANGE, PURPLE): col = pick[3]
            elif pick[0] in ("icon", "circ"):
                bx, by = pick[1] - pick[3] / 2 + 4, pick[2] - pick[3] / 2 + 4
            else:
                _, x, y, size, anchor, n, weight, color = pick
                w = text_width(n, size, weight == "bold")
                left = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
                bx, by = left - 17, y - size * 0.36
                if bx < 14: bx = left + w + 17
                # step past any icon the badge would sit on (icons often lead a label)
                icons_all = [x for v in self.anchors.values() for x in v if x[0] == "icon"]
                for _ in range(4):
                    hit = next((ic for ic in icons_all if abs(ic[1] - bx) < ic[3] * 0.4 + 12 and abs(ic[2] - by) < ic[3] * 0.4 + 10), None)
                    if not hit: break
                    bx = hit[1] - hit[3] * 0.4 - 15
                    import os
                    if os.environ.get("BADGE_LOG"): open(os.environ["BADGE_LOG"], "a").write(f"{self.title}|{st}\n")
                if color in (RED, GREEN, ORANGE, PURPLE): col = color
                if self._badge_hits(bx, by):
                    alts = [(bx, by), (left + w + 17, y - size * 0.36), (left - 17, y - size - 14), (left + w + 17, y - size - 14)]
                    bx, by = min(alts, key=lambda c: self._badge_hits(*c))   # first spot wins ties
            self.badge(st, round(bx, 1), round(by, 1), step=st, color=col)

    def save(self, path_no_ext, png_width=None):
        if self.auto_badges: self._fill_badges()
        self._clear_badges()
        self._seat_badges()
        if os.environ.get("ARROW_AUDIT"):
            import json
            el = [list(e[:3]) + [e[3], e[4] if len(e) > 4 else None, str(e[5]) if len(e) > 5 else None, e[6] if len(e) > 6 else None]
                  if e[0] == "text" else list(e[:5]) if e[0] in ("box", "rect") else list(e[:4]) for e in self.elems]
            with open(os.environ["ARROW_AUDIT"], "a") as fh:
                fh.write(json.dumps({"fig": os.path.basename(path_no_ext), "w": self.w, "h": self.h,
                                     "elems": el, "arrows": self.arrows}) + "\n")
        out = self.svg()
        if os.environ.get("FIG_FIT", "1") != "0":   # trim empty space inside boxes (svgfit.py); FIG_FIT=0 turns it off
            out, cut = svgfit.fit(out)
        open(path_no_ext + ".svg", "w").write(out)
        subprocess.run(["rsvg-convert", "-w", str(png_width or self.w * 2), path_no_ext + ".svg",
                        "-o", path_no_ext + ".png"], check=True)

def _card(self, x, y, w, h, icon, title, sub=None, color=BLUE, step=None, icon_size=None, title_size=16):
    """A colored card with an icon, a bold title, and an optional subtitle."""
    if icon and icon not in self.used: self.used.append(icon)
    self._anchor(step, "box", x, y, w, h)
    isz = icon_size or min(w * 0.5, h * 0.45)
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#ffffff" stroke="{color}" stroke-width="2.2" filter="url(#f-drop)"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="{color}"/>')
    cy = y + 14
    if icon:
        s += f'<use href="#i-{icon}" x="{x + w/2 - isz/2:.1f}" y="{cy:.1f}" width="{isz:.1f}" height="{isz:.1f}"/>'
        cy += isz + 6
    s += self._text(x + w/2, cy + title_size*0.8, title, title_size, color, "bold")
    cy += title_size + 8
    if sub:
        for line in sub.split("\n"):
            s += self._text(x + w/2, cy + 10, line, 13, INK); cy += 16
    self._add(s, step)
Fig.card = _card

def _poly(self, pts, fill="none", stroke=INK, width=2, step=None, opacity=1, dash=False):
    self.elems.append(("line", [list(p) for p in pts] + [list(pts[0])]))
    d = ' stroke-dasharray="7 5"' if dash else ""
    self._add(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" '
              f'stroke-width="{width}" fill-opacity="{opacity}"{d}/>', step)
Fig.poly = _poly

def _circle(self, cx, cy, r, fill="none", stroke=INK, width=2, step=None, opacity=1, bg=False):
    """bg=True marks a background track (the ring of a cycle diagram) that arrows may run beside: it is no obstacle."""
    if not bg:
        self._anchor(step, "circ", cx, cy, 2 * r * 0.75)
    d = ' data-bg="1"' if bg else ""
    self._add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{width}"{d}/>', step)
Fig.circle = _circle

def _rect(self, x, y, w, h, fill="none", stroke=INK, width=1.5, rx=4, step=None, opacity=1, dash=False, bg=False):
    """bg=True marks a background band (a lane, a row stripe) that arrows may cross and end on: it is no obstacle."""
    self._anchor(step, "rect", x, y, w, h)
    d = ' stroke-dasharray="6 4"' if dash else ""
    d += ' data-bg="1"' if bg else ""
    self._add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" fill-opacity="{opacity}" '
              f'stroke="{stroke}" stroke-width="{width}"{d}/>', step)
Fig.rect = _rect

def _bars(self, x0, y0, w, h, labels, values, ymax, tick, ylabel=None, colors=None, icons=None, fmt="{:g}",
          first_step=1, bar_w=None, label_size=13):
    """Vertical bar chart; each bar is its own build step. (x0, y0) is the bottom-left of the plot area."""
    n = len(values); slot = w / n; bw = bar_w or slot * 0.55
    self.raw(f'<line x1="{x0}" y1="{y0}" x2="{x0 + w}" y2="{y0}" stroke="#52606d" stroke-width="2"/>')
    v = 0
    while v <= ymax + 1e-9:
        y = y0 - h * v / ymax
        self.raw(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + w}" y2="{y:.1f}" stroke="#e4e7eb"/>')
        self.text(x0 - 8, y + 4, fmt.format(v), 12, MUTED, anchor="end"); v += tick
    if ylabel:
        cy = y0 - h / 2
        self.raw(f'<text x="{x0 - 52}" y="{cy}" font-family="{FONT}" font-size="13" fill="{MUTED}" text-anchor="middle" '
                 f'transform="rotate(-90 {x0 - 52} {cy})">{esc(ylabel)}</text>')
    for k, (lab, val) in enumerate(zip(labels, values)):
        cx = x0 + slot * (k + .5); hh = h * val / ymax; st = first_step + k
        col = (colors[k] if isinstance(colors, list) else colors) or BLUE
        self.rect(cx - bw / 2, y0 - hh, bw, hh, col, col, 1, rx=3, step=st)
        top = y0 - hh
        if icons and icons[k]:
            self.icon(icons[k], cx, top - 26, 40, step=st); top -= 48
        self.text(cx, top - 8, fmt.format(val), 14, INK, "bold", step=st)
        for i, line in enumerate(str(lab).split("\n")):
            self.text(cx, y0 + 20 + i * 16, line, label_size, INK, "bold" if i == 0 else "normal", step=st)
Fig.bars = _bars


def _decision(self, x, y, w, h, question, step=None, size=14, fill="#f4f6f8", stroke="#52606d"):
    """A flowchart decision: a diamond centered on (x, y) with the whole question in one style.
    Pass the question with \n where it should wrap; every line is bold and the same size."""
    self.poly([(x, y - h / 2), (x + w / 2, y), (x, y + h / 2), (x - w / 2, y)], fill, stroke, 2, step=step)
    lines = str(question).split("\n")
    y0 = y - (len(lines) - 1) * (size + 4) / 2 + size * 0.35
    for i, l in enumerate(lines):
        self.text(x, y0 + i * (size + 4), l, size, INK, "bold", step=step)
Fig.decision = _decision

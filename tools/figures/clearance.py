"""Keep arrows clear of what they point at. At save time every arrow's tail and head are pulled back until they sit
GAP units from any box, icon, badge, circle, or label; a shape that holds the whole arrow (a panel) counts only at its
outline. Arrow labels are pushed off their own line by LABEL_GAP. Figures whose arrows cannot be trimmed enough are
listed in CLEARANCE_LOG when that environment variable is set."""
import html, json, math, os, re

GAP = 4.0            # clearance between an arrow end and the nearest shape or label
MIN_GAP = 3.0        # the least clearance accepted where boxes sit close together
ICON_BOUNDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon_bounds.json")))
# extent of each icon drawing as fractions of its box: the browser bounding box, shadow included, as the scanner sees it
MAX_RETREAT = 40.0   # the farthest an arrow end may be pulled back, at most 30 percent of the arrow
REGION_MIN = 80.0    # a shape this large that holds an arrow end deep inside is a region the arrow enters
REGION_DEPTH = 12.0  # how deep the end must sit for the shape to count as that region
LABEL_GAP = 4.0      # clearance between an arrow label and its own line
HEAD_LEN, HEAD_TIP, HEAD_HALF = 6.3, 0.7, 3.5   # the marker in stroke widths: base behind, tip ahead, half width


def _num(tag, k):
    m = re.search(rf'\s{k}="(-?[\d.]+)"', tag)
    return float(m.group(1)) if m else None


def text_box(x, y, t, size, anchor, bold, text_width):
    w = text_width(t, size, bold)
    x0 = {"start": x, "middle": x - w / 2, "end": x - w}.get(anchor, x - w / 2)
    return (x0, y - 0.72 * size, x0 + w, y + 0.22 * size)


def obstacles(svg_items, text_width):
    """Shapes and labels from the drawn items: ('poly', points, label_id) or ('circ', cx, cy, r, None)."""
    out = []
    for item in svg_items:
        for tag in re.findall(r'<(?:rect|use|image)\b[^>]*>', item):
            if 'transform=' in tag or 'data-bg=' in tag:      # background bands are no obstacle
                continue
            x, y, w, h = (_num(tag, k) for k in ("x", "y", "width", "height"))
            if None in (w, h):
                continue
            x, y = x or 0.0, y or 0.0
            fill = (re.search(r'\sfill="([^"]*)"', tag) or [None, ""])[1]
            stroke = (re.search(r'\sstroke="([^"]*)"', tag) or [None, ""])[1]
            if tag.startswith("<rect") and fill in ("none", "") and stroke in ("none", ""):
                continue
            if not tag.startswith("<rect"):          # icon artwork leaves a margin inside its box
                ref = re.search(r'href="#i-([\w-]+)"', tag)
                f = ICON_BOUNDS.get(ref.group(1)) if ref else None
                f = f or (0.1, 0.1, 0.9, 0.9)
                x, y, w, h = x + f[0] * w, y + f[1] * h, (f[2] - f[0]) * w, (f[3] - f[1]) * h
            kind = ("frame" if fill in ("none", "") else "poly") if tag.startswith("<rect") else "icon"
            out.append((kind, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], None))
        for tag in re.findall(r'<circle\b[^>]*>', item):
            if 'transform=' in tag or 'data-bg=' in tag:   # a background track is no obstacle
                continue
            cx, cy, r = (_num(tag, k) for k in ("cx", "cy", "r"))
            if None not in (cx, cy, r):
                fill = (re.search(r'\sfill="([^"]*)"', tag) or [None, ""])[1]
                out.append(("ring" if fill in ("none", "") else "circ", cx, cy, r, None))
        for pts in re.findall(r'<polygon\b(?:(?!transform=)[^>])*points="([^"]+)"', item):
            xy = [float(v) for v in re.split(r'[ ,]+', pts.strip()) if v]
            out.append(("poly", [(xy[i], xy[i + 1]) for i in range(0, len(xy) - 1, 2)], None))
        for tag, body in re.findall(r'(<text\b[^>]*>)(.*?)</text>', item, re.S):
            if 'transform=' in tag:
                continue
            x, y, fs = _num(tag, "x"), _num(tag, "y"), _num(tag, "font-size") or 13
            if x is None or y is None:
                continue
            t = html.unescape(re.sub(r'<[^>]+>', '', body)).strip()
            if not t:
                continue
            anchor = (re.search(r'text-anchor="([^"]+)"', tag) or [None, "start"])[1]
            bold = 'font-weight="bold"' in tag
            lab = re.search(r'data-al="(\d+)"', tag)
            x0, y0, x1, y1 = text_box(x, y, t, fs, anchor, bold, text_width)
            out.append(("poly", [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], int(lab.group(1)) if lab else None))
    return out


def _seg_dist(p, a, b):
    ax, ay, bx, by = a[0], a[1], b[0], b[1]
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    t = 0 if L2 == 0 else max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / L2))
    return math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy)


def _seg_hits_box(a, b, x0, y0, x1, y1):
    """Liang-Barsky: does segment ab cross the box?"""
    t0, t1 = 0.0, 1.0
    dx, dy = b[0] - a[0], b[1] - a[1]
    for p, q in ((-dx, a[0] - x0), (dx, x1 - a[0]), (-dy, a[1] - y0), (dy, y1 - a[1])):
        if p == 0:
            if q < 0:
                return False
        else:
            r = q / p
            if p < 0:
                t0 = max(t0, r)
            else:
                t1 = min(t1, r)
            if t0 > t1:
                return False
    return True


def _inside(p, poly):
    c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < (x2 - x1) * (p[1] - y1) / (y2 - y1) + x1:
            c = not c
    return c


def _outline(p, ob):
    if ob[0] in ("circ", "ring"):
        return abs(math.hypot(p[0] - ob[1], p[1] - ob[2]) - ob[3])
    return min(_seg_dist(p, a, b) for a, b in zip(ob[1], ob[1][1:] + ob[1][:1]))


def _contains(ob, p):
    if ob[0] in ("ring", "frame"):      # drawn as an outline only: its inside is open space
        return False
    if ob[0] == "circ":
        return math.hypot(p[0] - ob[1], p[1] - ob[2]) < ob[3]
    return _inside(p, ob[1])


def _size(ob):
    if ob[0] in ("circ", "ring"):
        return 2 * ob[3]
    xs = [q[0] for q in ob[1]]; ys = [q[1] for q in ob[1]]
    return min(max(xs) - min(xs), max(ys) - min(ys))


def region(ob, end):
    """True when a large shape holds this arrow end well inside it: the arrow points into that region on purpose."""
    if ob[0] == "icon":                      # an icon is never a region: an arrow must not end on its drawing
        return False
    return _size(ob) >= REGION_MIN and _contains(ob, end) and _outline(end, ob) >= REGION_DEPTH


def dist(p, ob, container):
    """Distance from a point to a shape: to its outline for a container, else 0 when inside."""
    if container:
        return _outline(p, ob)
    return 0.0 if _contains(ob, p) else _outline(p, ob)


def _lengths(pts):
    return [math.dist(a, b) for a, b in zip(pts, pts[1:])]


def point_at(pts, s):
    """Point and unit direction at arc length s along a polyline."""
    acc = 0.0
    for a, b in zip(pts, pts[1:]):
        L = math.dist(a, b)
        if L and acc + L >= s:
            t = (s - acc) / L
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
        acc += L
    a, b = pts[-2], pts[-1]
    L = math.dist(a, b) or 1
    return tuple(b), ((b[0] - a[0]) / L, (b[1] - a[1]) / L)


def sub_path(pts, s0, s1):
    """The part of a polyline between arc lengths s0 and s1."""
    out, acc = [point_at(pts, s0)[0]], 0.0
    for a, b in zip(pts, pts[1:]):
        acc += math.dist(a, b)
        if s0 < acc < s1:
            out.append(tuple(b))
    out.append(point_at(pts, s1)[0])
    return out


def head_points(end, d, w):
    tip = (end[0] + d[0] * HEAD_TIP * w, end[1] + d[1] * HEAD_TIP * w)
    base = (end[0] - d[0] * HEAD_LEN * w, end[1] - d[1] * HEAD_LEN * w)
    nx, ny, hw = -d[1], d[0], HEAD_HALF * w
    pts = []
    for k in range(11):
        t = k / 10
        cx, cy, half = base[0] + (tip[0] - base[0]) * t, base[1] + (tip[1] - base[1]) * t, hw * (1 - t)
        pts += [(cx + nx * half, cy + ny * half), (cx - nx * half, cy - ny * half)]
    return pts


def tail_points(start, d, w):
    nx, ny = -d[1], d[0]
    return [(start[0] - d[0] * w / 2 + nx * s * w / 2, start[1] - d[1] * w / 2 + ny * s * w / 2) for s in (-1, 0, 1)]


def trim(pts, w, both, obs, own):
    """Return the arrow's points with tail and head pulled back to GAP from every shape, and a note if it fell short."""
    pts = [tuple(p) for p in pts]
    L = sum(_lengths(pts))
    probe = [point_at(pts, s)[0] for s in [L * k / 40 for k in range(41)]]
    rel = []
    for ob in obs:
        if ob[-1] is not None and ob[-1] == own:
            continue
        container = all(_contains(ob, p) for p in probe) or region(ob, pts[0]) or region(ob, pts[-1])
        rel.append((ob, container))
    min_len = HEAD_LEN * w * (2 if both else 1) + 2   # at least a short stub of line behind each head

    def clear(points):
        return min((dist(p, ob, c) for p in points for ob, c in rel), default=1e9)

    def best(points_at, limit):
        c0 = clear(points_at(0))
        if c0 >= GAP:
            return 0.0, c0
        t, best_t, best_c = 0.0, 0.0, c0
        while t <= limit:
            c = clear(points_at(t))
            if c > best_c + 1e-9:
                best_t, best_c = t, c
            if c >= GAP:
                return t, c
            t += 0.5
        return best_t, best_c

    budget = max(L - min_len, 0)
    s0 = 0.0

    def start_pts(t):
        p, d = point_at(pts, t)
        return head_points(p, (-d[0], -d[1]), w) if both else tail_points(p, d, w)

    # an end may retreat only so far: a stub of an arrow is worse than a contact the layout must fix
    cap = min(MAX_RETREAT, max(12.0, 0.3 * L))
    s0, c_start = best(start_pts, min(budget, cap))
    budget -= s0

    def end_pts(t):
        p, d = point_at(pts, L - t)
        return head_points(p, d, w)

    s1, c_end = best(end_pts, min(budget, cap))
    note = None
    if min(c_start, c_end) < MIN_GAP:
        note = f"short of {MIN_GAP:g}: tail {c_start:.1f}, head {c_end:.1f}"
    return sub_path(pts, s0, L - s1), note, min(c_start, c_end)


def fit(pts, w, both, obs, own):
    """Trim an arrow; when the space is too short for its head, draw it thinner, which shrinks the head too."""
    best = None
    for wt in [w] + [v for v in (1.8, 1.5, 1.3) if v < w]:
        new, note, c = trim(pts, wt, both, obs, own)
        if best is None or c > best[3] + 0.25:
            best = (new, note, wt, c)
        if c >= GAP - 0.25:
            return new, None, wt
    return best[0], best[1], best[2]


def label_clear(lines, size, anchor, lx, ly, line_step, pts, prefer_up, prefer_right, text_width, heads=()):
    """Move a label perpendicular to its line until its box is LABEL_GAP from the arrow."""
    def box_at(x, y):
        bxs = [text_box(x, y + i * line_step, ln, size, anchor, True, text_width) for i, ln in enumerate(lines)]
        return (min(b[0] for b in bxs), min(b[1] for b in bxs), max(b[2] for b in bxs), max(b[3] for b in bxs))

    def gap(x, y):
        x0, y0, x1, y1 = box_at(x, y)
        m = 1e9
        for a, b in zip(pts, pts[1:]):
            if _seg_hits_box(a, b, x0, y0, x1, y1):
                return 0.0
            for q in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
                m = min(m, _seg_dist(q, a, b))
            for q in (a, b):
                m = min(m, math.hypot(max(x0 - q[0], 0, q[0] - x1), max(y0 - q[1], 0, q[1] - y1)))
        for tri in heads:
            for a, b in zip(tri, tri[1:] + tri[:1]):
                if _seg_hits_box(a, b, x0, y0, x1, y1):
                    return 0.0
                for q in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
                    m = min(m, _seg_dist(q, a, b))
                m = min(m, math.hypot(max(x0 - a[0], 0, a[0] - x1), max(y0 - a[1], 0, a[1] - y1)))
        return m

    if gap(lx, ly) >= LABEL_GAP:
        return lx, ly
    # the segment nearest the label center decides the direction to move
    x0, y0, x1, y1 = box_at(lx, ly)
    c = ((x0 + x1) / 2, (y0 + y1) / 2)
    a, b = min(zip(pts, pts[1:]), key=lambda s: _seg_dist(c, s[0], s[1]))
    L = math.dist(a, b) or 1
    nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
    side = (c[0] - a[0]) * nx + (c[1] - a[1]) * ny
    if abs(side) < 1.0:
        if abs(ny) > 0.3:
            side = -1 if (ny > 0) == prefer_up else 1
        else:
            side = 1 if (nx > 0) == prefer_right else -1
    if side < 0:
        nx, ny = -nx, -ny
    for k in range(1, 161):
        x, y = lx + nx * k * 0.5, ly + ny * k * 0.5
        if gap(x, y) >= LABEL_GAP:
            return round(x, 1), round(y, 1)
    return lx, ly


def log(title, note):
    path = os.environ.get("CLEARANCE_LOG")
    if path and note:
        with open(path, "a") as fh:
            fh.write(f"{title}|{note}\n")


def head_triangles(pts, w, both):
    """The arrowhead triangles of a drawn arrow, for keeping labels clear of them."""
    out = []
    ends = [(pts[-1], pts[-2])] + ([(pts[0], pts[1])] if both else [])
    for e, prev in ends:
        L = math.dist(e, prev) or 1
        d = ((e[0] - prev[0]) / L, (e[1] - prev[1]) / L)
        tip = (e[0] + d[0] * HEAD_TIP * w, e[1] + d[1] * HEAD_TIP * w)
        base = (e[0] - d[0] * HEAD_LEN * w, e[1] - d[1] * HEAD_LEN * w)
        nx, ny, hw = -d[1], d[0], HEAD_HALF * w
        out.append([tip, (base[0] + nx * hw, base[1] + ny * hw), (base[0] - nx * hw, base[1] - ny * hw)])
    return out


def icon_boxes(svg_items):
    """Drawn extent of every icon, as (x0, y0, x1, y1)."""
    out = []
    for item in svg_items:
        for tag in re.findall(r'<use\b[^>]*>', item):
            if 'transform=' in tag:
                continue
            ref = re.search(r'href="#i-([\w-]+)"', tag)
            x, y, w, h = (_num(tag, k) for k in ("x", "y", "width", "height"))
            if not ref or None in (w, h):
                continue
            x, y = x or 0.0, y or 0.0
            f = ICON_BOUNDS.get(ref.group(1)) or (0.1, 0.1, 0.9, 0.9)
            out.append((x + f[0] * w, y + f[1] * h, x + f[2] * w, y + f[3] * h))
    return out


def split_at_icons(pts, w, boxes):
    """Where an arrow runs through an icon placed on its path (a cloud on a link, a firewall on a route), cut the
    line at the icon, GAP clear of it on both sides. Returns the pieces; the last one carries the arrowhead."""
    pts = [tuple(p) for p in pts]
    L = sum(_lengths(pts))
    g = GAP + w / 2
    cuts = []
    for x0, y0, x1, y1 in boxes:
        x0, y0, x1, y1 = x0 - g, y0 - g, x1 + g, y1 + g
        inside = lambda p: x0 < p[0] < x1 and y0 < p[1] < y1
        if inside(pts[0]) or inside(pts[-1]):
            continue                             # an end at the icon: the trim already handles it
        s, first, last = 0.0, None, None
        while s <= L:
            if inside(point_at(pts, s)[0]):
                first = s if first is None else first
                last = s
            s += 0.5
        if first is None:
            continue
        if L - last < HEAD_LEN * w + 2 or first < 6:
            continue                             # too little line left on one side: leave it for the layout
        cuts.append((first, last))
    if not cuts:
        return [pts]
    cuts.sort()
    merged = [list(cuts[0])]
    for a, b in cuts[1:]:
        if a <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    pieces, s0 = [], 0.0
    for a, b in merged:
        pieces.append(sub_path(pts, s0, a))
        s0 = b
    pieces.append(sub_path(pts, s0, L))
    return pieces

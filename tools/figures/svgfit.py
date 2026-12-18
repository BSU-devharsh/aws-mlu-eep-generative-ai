"""Trim empty space inside boxes.

A card or box drawn at a fixed height often ends well below its last line of text. fit() finds each horizontal band
that is empty across the whole figure except for the sides of the boxes it runs through, where the band starts at a
box's top edge or ends at a box's bottom edge, and removes all of the band but `pad` units: the box gets shorter and
everything below it moves up, so the figure gets shorter too. A band that any text, icon, line, arrow, or other shape
crosses is left alone, so rows stay aligned and arrows keep their ends.

Only figures drawn by fig.py are changed. A figure with a transformed element (rotated text, say) is left as it is.
Usage as a tool: python3 svgfit.py FILE.svg ... [--write] rewrites each SVG and its PNG at the PNG's current width.
"""
import re

PAD, MIN_GAIN, EDGE = 14.0, 10.0, 3.0
_LEAF = re.compile(r'<(rect|use|image|circle|ellipse|line|polyline|polygon|path)\b[^>]*?/?>|<text\b[^>]*>.*?</text>', re.S)
_SKIP = re.compile(r'<(defs|style|title|desc|marker)\b.*?</\1>', re.S)


def _num(tag, k, default=None):
    m = re.search(r'\s%s="(-?[\d.]+)"' % k, tag)
    return float(m.group(1)) if m else default


def _path_ys(d):
    """Every y the path reaches, control points included (a safe over-estimate), absolute or relative."""
    toks = re.findall(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?', d)
    ys, cx, cy, sx, sy, i, cmd = [], 0.0, 0.0, 0.0, 0.0, 0, None
    size = {'M': 2, 'L': 2, 'T': 2, 'H': 1, 'V': 1, 'C': 6, 'S': 4, 'Q': 4, 'A': 7, 'Z': 0}
    while i < len(toks):
        if re.match(r'[A-Za-z]', toks[i]):
            cmd = toks[i]; i += 1
            if cmd in 'Zz': cx, cy = sx, sy; ys.append(cy); continue
        if cmd is None: return None
        n = size[cmd.upper()]; args = [float(v) for v in toks[i:i + n]]; i += n
        if len(args) < n: break
        rel, up = cmd.islower(), cmd.upper()
        if up == 'H': cx = args[0] + (cx if rel else 0)
        elif up == 'V': cy = args[0] + (cy if rel else 0); ys.append(cy)
        elif up == 'A':
            nx, ny = args[5] + (cx if rel else 0), args[6] + (cy if rel else 0)
            ys += [cy - args[1], cy + args[1], ny - args[1], ny + args[1]]; cx, cy = nx, ny
        else:
            pts = [(args[k] + (cx if rel else 0), args[k + 1] + (cy if rel else 0)) for k in range(0, n, 2)]
            ys += [p[1] for p in pts]; cx, cy = pts[-1]
        if up == 'M': sx, sy = cx, cy; cmd = 'l' if rel else 'L'
        ys.append(cy)
    return ys


def _leaves(svg):
    """(start, end, kind, top, bottom, x0, x1, is_box, sw) for each drawn element outside defs."""
    hidden = [(m.start(), m.end()) for m in _SKIP.finditer(svg)]
    out = []
    for m in _LEAF.finditer(svg):
        if any(a <= m.start() < b for a, b in hidden): continue
        tag = m.group(0); head = tag[:tag.index('>') + 1]
        if ' transform=' in head: return None
        kind = m.group(1) or 'text'
        sw = _num(head, 'stroke-width', 1.0)
        stroke = re.search(r'\sstroke="([^"]+)"', head)
        has_stroke = bool(stroke) and stroke.group(1) != 'none' and sw > 0
        box = False
        if kind == 'rect':
            x, y, w, h = _num(head, 'x'), _num(head, 'y'), _num(head, 'width'), _num(head, 'height')
            if x is None and y is None: continue                       # the white page behind the figure
            x, y = x or 0.0, y or 0.0
            e = sw / 2 if has_stroke else 0
            top, bot, x0, x1 = y - e, y + h + e, x, x + w
            box = has_stroke and h >= 40
        elif kind in ('use', 'image'):
            x, y, w, h = (_num(head, k, 0.0) for k in ('x', 'y', 'width', 'height'))
            top, bot, x0, x1 = y, y + h, x, x + w
        elif kind == 'circle':
            cx, cy, r = (_num(head, k, 0.0) for k in ('cx', 'cy', 'r'))
            e = sw / 2 if has_stroke else 0
            top, bot, x0, x1 = cy - r - e, cy + r + e, cx - r, cx + r
        elif kind == 'ellipse':
            cx, cy, rx, ry = (_num(head, k, 0.0) for k in ('cx', 'cy', 'rx', 'ry'))
            top, bot, x0, x1 = cy - ry - sw / 2, cy + ry + sw / 2, cx - rx, cx + rx
        elif kind == 'line':
            y1, y2, x1_, x2_ = (_num(head, k, 0.0) for k in ('y1', 'y2', 'x1', 'x2'))
            top, bot, x0, x1 = min(y1, y2) - sw / 2, max(y1, y2) + sw / 2, min(x1_, x2_), max(x1_, x2_)
        elif kind in ('polyline', 'polygon'):
            v = [float(t) for t in re.split(r'[\s,]+', re.search(r'points="([^"]*)"', head).group(1).strip()) if t]
            top, bot = min(v[1::2]) - sw / 2, max(v[1::2]) + sw / 2; x0, x1 = min(v[0::2]), max(v[0::2])
        elif kind == 'path':
            d = re.search(r'\sd="([^"]*)"', head)
            ys = _path_ys(d.group(1)) if d else None
            if not ys: return None
            top, bot, x0, x1 = min(ys) - sw / 2, max(ys) + sw / 2, -1e9, 1e9
            ends = [ys[0]] * ('marker-start' in head) + [ys[-1]] * ('marker-end' in head)
            for ye in ends:                                           # an arrowhead is wider than its line
                top, bot = min(top, ye - 3.5 * sw), max(bot, ye + 3.5 * sw)
        else:                                                         # text, with any tspans
            size = _num(head, 'font-size', 13.0)
            yv = [float(v) for v in re.findall(r'\sy="(-?[\d.]+)"', tag)] or [0.0]
            x = _num(head, 'x', 0.0)
            if re.search(r'\sdy="', tag): return None
            top, bot, x0, x1 = min(yv) - 0.8 * size, max(yv) + 0.25 * size, x, x
        out.append([m.start(), m.end(), kind, top, bot, x0, x1, box, sw])
    return out


def bands(svg, pad=PAD, min_gain=MIN_GAIN):
    """The empty bands to cut, as (y0, y1, amount), top to bottom; None when the figure is left as it is."""
    if 'prefers-reduced-motion' not in svg: return None
    leaves = _leaves(svg)
    if leaves is None: return None
    boxes = []
    for L in leaves:
        if not L[7]: continue
        inside = [M for M in leaves if M is not L and M[2] in ('text', 'use', 'image') and L[5] <= M[5] and M[6] <= L[6]
                  and L[3] < M[3] and M[4] < L[4]]
        if inside: boxes.append(L)
        else: L[7] = False
    occ = []
    for L in leaves:
        if L[7]:
            occ.append((L[3], L[3] + L[8], 'top', id(L))); occ.append((L[4] - L[8], L[4], 'bottom', id(L)))
        else:
            occ.append((L[3], L[4], 'shape', None))
    occ.sort()
    merged = []
    for a, b, k, ref in occ:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b); merged[-1][3].append((a, k, ref))
        else:
            merged.append([a, b, None, [(a, k, ref)]])
    cuts = []
    for left, right in zip(merged, merged[1:]):
        g0, g1 = left[1], right[0]
        spanning = [B for B in boxes if B[3] < g0 and B[4] > g1]
        if not spanning: continue
        ends_box = any(abs(B[4] - B[8] - g1) < EDGE for B in spanning)      # the band ends at a box's bottom edge
        starts_box = any(abs(B[3] + B[8] - g0) < EDGE for B in spanning)    # or starts at its top edge; EDGE allows for an arrow touching the edge
        amount = round(g1 - g0 - pad)
        if (ends_box or starts_box) and amount >= min_gain:
            cuts.append((g0, g1, amount))
    return cuts, leaves


def fit(svg, pad=PAD, min_gain=MIN_GAIN):
    """Return (svg, removed): the figure with its empty bands cut, and how many units it lost in height."""
    res = bands(svg, pad, min_gain)
    if not res or not res[0]: return svg, 0
    cuts, leaves = res
    shift = {i: 0 for i in range(len(leaves))}; grow = dict(shift)
    for g0, g1, amt in cuts:
        for i, L in enumerate(leaves):
            if L[3] >= g1 - 1e-6: shift[i] += amt
            elif L[7] and L[3] < g0 and L[4] > g1: grow[i] -= amt
    pieces, last = [], 0
    for i, L in enumerate(leaves):
        if not shift[i] and not grow[i]: continue
        tag = svg[L[0]:L[1]]
        if grow[i]:
            h = _num(tag, 'height')
            tag = re.sub(r'(\sheight=")-?[\d.]+(")', lambda m: f'{m.group(1)}{h + grow[i]:g}{m.group(2)}', tag, count=1)
        if shift[i]:
            tag = re.sub(r'^<(\w+)', lambda m: f'<{m.group(1)} transform="translate(0 {-shift[i]:g})"', tag, count=1)
        pieces.append(svg[last:L[0]]); pieces.append(tag); last = L[1]
    pieces.append(svg[last:]); out = ''.join(pieces)
    removed = sum(c[2] for c in cuts)
    W, H = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', out).groups(); newH = float(H) - removed
    out = out.replace(f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"', f'viewBox="0 0 {W} {newH:g}" width="{W}" height="{newH:g}"', 1)
    out = out.replace(f'<rect width="{W}" height="{H}" fill="#ffffff"/>', f'<rect width="{W}" height="{newH:g}" fill="#ffffff"/>', 1)
    return out, removed


if __name__ == '__main__':
    import sys, subprocess, struct
    write = '--write' in sys.argv
    for f in [a for a in sys.argv[1:] if a.endswith('.svg')]:
        s = open(f).read(); t, removed = fit(s)
        if not removed: continue
        print(f'{removed:5.0f}  {f}')
        if write:
            open(f, 'w').write(t)
            png = f[:-4] + '.png'
            try:
                with open(png, 'rb') as fh: width = struct.unpack('>I', fh.read(24)[16:20])[0]
            except OSError:
                width = int(float(re.search(r'viewBox="0 0 ([\d.]+)', t).group(1)) * 2)
            subprocess.run(['rsvg-convert', '-w', str(width), f, '-o', png], check=True)

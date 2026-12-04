import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# A pseudorandom generator drawn four ways: the stretch from seed to output, the few outputs inside all strings,
# encryption with the pad G(k), and the synchronized and unsynchronized ways to encrypt many messages.
import math

LABELS = {
    "ch02_prg_pictures": {
        "title": "A pseudorandom generator, drawn: stretch, few outputs, a pad, and many messages",
        "f3": "EAV-secure for one message; a second message under k reuses the pad",
        "f4": "ChaCha20 is the unsynchronized kind: a fresh 96-bit nonce per message",
    },
    "bk_prg_pictures": {
        "title": "A pseudorandom generator around Bedrock: stretch, few outputs, a pad, and many messages",
        "f3": "AES-GCM in KMS and TLS draws its pad from AES in counter mode",
        "f4": "Each GCM message under one key needs a fresh 96-bit IV",
    },
}


def bar(p, x, y, w, h, label, fill, stroke, step, size=13):
    p.rect(x, y, w, h, fill, stroke, 2, rx=3, step=step)
    p.text(x + w / 2, y + h / 2 + 5, label, size, INK, "bold", step=step)


def sup(p, x, y, parts, size, color, bold, step, anchor="middle"):
    """Text with superscripts: parts are (text, level) pairs, level 0 on the line, 1 raised, 2 raised again."""
    sizes = [size * 0.72 ** lvl for _, lvl in parts]
    rises = [sum(size * 0.72 ** k * 0.42 for k in range(lvl)) for _, lvl in parts]
    widths = [text_width(t, sz, bold) for (t, _), sz in zip(parts, sizes)]
    x0 = x - sum(widths) / 2 if anchor == "middle" else x
    for (t, lvl), sz, rise, w in zip(parts, sizes, rises, widths):
        lead = t[:len(t) - len(t.lstrip(" "))]          # SVG drops edge spaces, so place the text past them
        p.text(x0 + text_width(lead, sz, bold), y - rise, t.strip(" "), round(sz, 1), color,
               "bold" if bold else "normal", anchor="start", step=step)
        x0 += w


def _near_path(x, y, segs, gap):
    """True when the point (x, y) lies within gap of any segment, so the grid leaves a clear lane for each arrow."""
    for (ax, ay), (bx, by) in segs:
        dx, dy = bx - ax, by - ay
        t = max(0.0, min(1.0, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy))) if dx or dy else 0.0
        if (x - ax - t * dx) ** 2 + (y - ay - t * dy) ** 2 < gap * gap:
            return True
    return False


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 820, L["title"],
            "Four panels. Top left, a short seed enters the generator G and a longer output leaves it. Top right, the "
            "set of all seeds maps into a tiny set of outputs inside the set of all output strings. Bottom left, a key "
            "goes through G to make a pad that is XORed with the plaintext. Bottom right, one long keystream split "
            "across messages, and a fresh IV for each message.")
    # ---------- 1: stretch ----------
    p.rect(18, 52, 572, 360, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "A PRG stretches a short seed", 15, INK, "bold", anchor="start")
    bar(p, 166, 186, 40, 70, "s", "#fff8e1", "#c9a227", 1)
    p.text(146, 226, "n", 14, INK, "bold", step=1)
    p.poly([(246, 186), (366, 132), (366, 310), (246, 256)], "#e3eefb", BLUE, 2, step=1)
    p.text(306, 216, "PRG", 14, INK, "bold", step=1)
    p.text(306, 236, "G", 14, INK, "bold", step=1)
    p.arrow([(208, 221), (242, 221)], None, INK, step=1)
    p.arrow([(368, 221), (406, 221)], None, INK, step=1)
    bar(p, 410, 112, 56, 218, "G(s)", "#fde8e8", RED, 1)
    p.text(494, 226, "l(n)", 14, INK, "bold", step=1)
    p.text(40, 368, "Deterministic and efficient, with l(n) > n: the same seed", 12.5, INK, anchor="start", step=1)
    p.text(40, 386, "always gives the same output, so all its randomness is s.", 12.5, INK, anchor="start", step=1)
    p.badge(1, 560, 80, step=1, color=BLUE)

    # ---------- 2: few outputs ----------
    p.rect(608, 52, 554, 360, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "Few outputs, yet no efficient test can find them", 15, INK, "bold", anchor="start")
    # all strings of length l(n): a big set, drawn as a faint grid of points
    cx, cy, R = 1012, 222, 108
    p.circle(cx, cy, R, "#fdf1f1", RED, 2, step=2)
    sup(p, cx, 146, [("all 2", 0), ("l(n)", 1), (" strings", 0)], 13, INK, True, 2)
    # the seeds: 2^n of them, each mapped to exactly one output
    p.circle(696, 230, 60, "#fff8e1", "#c9a227", 2, step=2)
    sup(p, 696, 156, [("2", 0), ("n", 1), (" seeds", 0)], 13, INK, True, 2)
    seeds = [190, 210, 230, 250, 270]
    images = [(1046, 186), (948, 214), (1074, 248), (984, 276), (1038, 304)]
    lanes = [((703, y), (ex - 8, ey)) for y, (ex, ey) in zip(seeds, images)]
    dots_at = [((ex, ey), (ex, ey)) for ex, ey in images]   # keep the grid off the marked outputs too
    heads = [(((ex - 8) - 24 * (ex - 711) / math.hypot(ex - 711, ey - y), ey - 24 * (ey - y) / math.hypot(ex - 711, ey - y)),
              (ex - 8, ey)) for y, (ex, ey) in zip(seeds, images)]   # wider lane where each arrowhead sits
    for gx in range(cx - 96, cx + 97, 16):                 # a grid centered on the circle
        for gy in range(cy - 96, cy + 97, 16):
            if (gx - cx) ** 2 + (gy - cy) ** 2 < (R - 12) ** 2 and gy > 158 \
                    and not _near_path(gx, gy, lanes, 7) \
                    and not _near_path(gx, gy, dots_at, 11) \
                    and not _near_path(gx, gy, heads, 13):
                p.circle(gx, gy, 2.2, "#e8b4b4", "none", 0, step=2)
    for y, (ix, iy) in zip(seeds, images):
        p.arrow([(703, y), (ix - 8, iy)], None, BLUE, step=2)
    for y in seeds:
        p.circle(696, y, 5, "#c9a227", "#8a6d0b", 1.2, step=2)
    for ix, iy in images:
        p.circle(ix, iy, 6, "#43a047", "#1b5e20", 1.4, step=2)
    p.text(820, 168, "G, deterministic", 13, BLUE, "bold", step=2)
    sup(p, 630, 356, [("Each seed gives one output, so G reaches at most 2", 0), ("n", 1), (" of the 2", 0), ("l(n)", 1),
                      (" strings.", 0)], 12.5, INK, False, 2, anchor="start")
    sup(p, 630, 374, [("With n = 128 and l = 256, that is 2", 0), ("128", 1), (" of 2", 0), ("256", 1),
                      (" strings, one in every 2", 0), ("128", 1), (";", 0)], 12.5, INK, False, 2, anchor="start")
    p.text(630, 392, "only an algorithm that tries every seed can tell them apart.", 12.5, INK, anchor="start", step=2)
    p.badge(2, 1132, 80, step=2, color=GREEN)

    # ---------- 3: PRG encryption ----------
    p.rect(18, 428, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 456, "Encryption with a PRG: c = m XOR G(k)", 15, INK, "bold", anchor="start")
    p.icon("key", 300, 504, 40, None, None, step=3)
    p.text(330, 508, "key k", 12.5, INK, "bold", anchor="start", step=3)
    p.arrow([(300, 528), (300, 548)], None, INK, step=3)
    p.box(220, 552, 160, 40, "PRG G", step=3, kind="process", size=13, style="bold")
    p.arrow([(300, 594), (300, 614)], None, INK, step=3)
    p.box(200, 618, 200, 34, "pad G(k)", step=3, kind="note", size=13, style="bold")
    p.arrow([(300, 654), (300, 676)], None, INK, step=3)
    p.circle(300, 700, 22, "#ffffff", INK, 2, step=3)
    p.text(300, 705, "XOR", 12, INK, "bold", step=3)
    p.arrow([(62, 700), (276, 700)], "plaintext m", BLUE, step=3, label_dy=-10)
    p.arrow([(324, 700), (548, 700)], "ciphertext c", RED, step=3, label_dy=-10)
    p.text(40, 758, L["f3"] + ".", 12.5, INK, anchor="start", step=3)
    p.badge(3, 560, 456, step=3, color=ORANGE)

    # ---------- 4: many messages ----------
    p.rect(608, 428, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(626, 456, "Many messages: keep state, or send a fresh IV", 15, INK, "bold", anchor="start")
    p.text(646, 491, "Synchronized", 13, MUTED, "bold", anchor="start", step=4)
    p.box(630, 498, 60, 32, "G(k)", step=4, kind="process", size=12.5, style="bold")
    p.arrow([(692, 514), (708, 514)], None, INK, step=4)
    for j, lab in enumerate(["part 1", "part 2", "part 3"]):
        p.rect(712 + j * 140, 498, 136, 32, "#fff8e1", "#c9a227", 1.6, rx=3, step=4)
        p.text(780 + j * 140, 519, lab, 12.5, INK, "bold", step=4)
        p.text(780 + j * 140, 552, f"m{j + 1} XOR part = c{j + 1}", 12, INK, step=4)
    p.text(646, 603, "Unsynchronized", 13, MUTED, "bold", anchor="start", step=5)
    for j in range(3):
        x = 640 + j * 172
        p.box(x, 612, 160, 32, f"G(k, IV{j + 1})", step=5, kind="process", size=12.5, style="bold")
        p.text(x + 80, 668, f"send IV{j + 1} with c{j + 1}", 12, INK, step=5)
    p.text(630, 722, "Synchronized needs both ends to keep their place in", 12.5, INK, anchor="start", step=5)
    p.text(630, 740, "one stream; unsynchronized makes every message stand", 12.5, INK, anchor="start", step=5)
    p.text(630, 758, "alone. " + L["f4"] + ".", 12.5, INK, anchor="start", step=5)
    p.badge(4, 616, 486, step=4, color=BLUE)
    p.badge(5, 616, 598, step=5, color=BLUE)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

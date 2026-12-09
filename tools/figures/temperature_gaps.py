import os
"""Why temperature sharpens or flattens: dividing the logits by T scales every gap by 1/T, softmax depends only on the
gaps, and the shares move in fixed directions with T. ch17 and bk variants."""
import math
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Temperature works on the gaps: dividing the logits by T stretches or shrinks every gap before the softmax"
LABELS = {"ch17_temperature_gaps": TITLE, "bk_temperature_gaps": TITLE}
ALT = (
    "Four numbered panels for one next-token distribution with logits 6 for Paris, 3.5 for Lyon, 3 for France, 2 for "
    "the, 0 for Berlin, and minus 2 for banana. Step 1, dividing by the temperature scales every gap, so the gap from "
    "Paris to Lyon is 5 at temperature 0.5, 2.5 at 1, and 1.25 at 2, and the gap to banana is 16, 8, and 4. Step 2, "
    "the softmax depends only on those gaps, so the share of Paris is 0.991 at temperature 0.5, 0.867 at 1, and 0.584 "
    "at 2. Step 3, shares across temperatures on a log scale from 0.1 to 1,000, where Paris only falls, banana only "
    "rises, Lyon rises to a peak of 0.196 near temperature 4.4 and then falls, and all approach the uniform share of "
    "one sixth. Step 4, rules that follow, where adding a constant to every logit changes nothing, the order of the "
    "tokens never changes, two tied top tokens split the probability and neither reaches 1, the same result comes "
    "from raising probabilities to the power 1 over T and renormalizing, and a confidence of 0.9999 at temperature "
    "0.25 reflects the setting rather than the evidence.")
DESC = {k: ALT for k in LABELS}

Z = [6.0, 3.5, 3.0, 2.0, 0.0, -2.0]


def softmax(z, T):
    m = max(v / T for v in z)
    e = [math.exp(v / T - m) for v in z]
    s = sum(e)
    return [x / s for x in e]


def panel(p, x, y, w, h, title, color, fill, n):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=n)
    p.text(x + 16, y + 30, title, 15, color, "bold", anchor="start", step=n)
    p.badge(n, x + w - 24, y + 22, step=n, color=color)


def lines(p, x, y, rows, n, size=13, gap=21):
    for i, r in enumerate(rows):
        bold = r.startswith("*")
        col = RED if r.startswith("!") else (GREEN if r.startswith("+") else INK)
        p.text(x, y + i * gap, r.lstrip("*!+"), size, col, "bold" if (bold or col != INK) else None, anchor="start", step=n)


def hbars(p, x0, y0, bw, rows, vmax, n, fmt, gap=26):
    for i, (lab, v, col) in enumerate(rows):
        yy = y0 + i * gap
        p.text(x0 - 10, yy + 14, lab, 12, INK, "bold", anchor="end", step=n)
        p.rect(x0, yy, max(3, bw * v / vmax), 18, col, col, 1, rx=4, step=n)
        p.text(x0 + max(3, bw * v / vmax) + 8, yy + 14, fmt(v), 12, INK, "bold", anchor="start", step=n)


def figure(p):
    y, h = 54, 236
    panel(p, 18, y, 566, h, "Dividing by T scales every gap", BLUE, "#f4f7fc", 1)
    p.text(34, y + 58, "Gap from the top logit (Paris)", 12, MUTED, "bold", anchor="start", step=1)
    hbars(p, 200, y + 70, 300, [("to Lyon, T = 0.5", 5.0, BLUE), ("T = 1", 2.5, BLUE), ("T = 2", 1.25, BLUE),
                                ("to banana, T = 0.5", 16.0, PURPLE), ("T = 1", 8.0, PURPLE), ("T = 2", 4.0, PURPLE)],
          16, 1, lambda v: f"{v:g}")

    panel(p, 596, y, 566, h, "Softmax sees only the gaps", GREEN, "#f1f8f1", 2)
    p.text(612, y + 58, "Share of the top token, Paris", 12, MUTED, "bold", anchor="start", step=2)
    hbars(p, 760, y + 70, 300, [("T = 0.5", 0.991, GREEN), ("T = 1", 0.867, GREEN), ("T = 2", 0.584, ORANGE)],
          1.0, 2, lambda v: f"{v:.3f}", gap=30)
    lines(p, 612, y + 190, ["*Wider gaps, larger top share; narrower gaps, flatter.",
                            "Adding 100 to every logit changes nothing."], 2, size=12, gap=19)

    y2, h2 = 302, 280
    panel(p, 18, y2, 760, h2, "Shares across temperatures (log scale)", PURPLE, "#f6f2fb", 3)
    gx, gy, gw, gh = 80, y2 + 56, 520, 170
    lo, hi = math.log10(0.1), math.log10(1000)
    p.raw(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#ffffff" stroke="#c9ced6" stroke-width="1"/>', step=3)
    for v in (0, 0.25, 0.5, 0.75, 1.0):
        yy = gy + gh - gh * v
        p.raw(f'<line x1="{gx}" y1="{yy:.1f}" x2="{gx + gw}" y2="{yy:.1f}" stroke="#eceff3" stroke-width="1"/>', step=3)
        p.text(gx - 8, yy + 4, f"{v:g}", 11, MUTED, anchor="end", step=3)
    for t in (0.1, 1, 10, 100, 1000):
        xx = gx + gw * (math.log10(t) - lo) / (hi - lo)
        p.text(xx, gy + gh + 16, f"{t:g}", 11, MUTED, anchor="middle", step=3)
    p.text(gx + gw / 2, gy + gh + 34, "temperature T", 12, MUTED, "bold", anchor="middle", step=3)
    uy = gy + gh - gh / 6
    p.raw(f'<line x1="{gx}" y1="{uy:.1f}" x2="{gx + gw}" y2="{uy:.1f}" stroke="{INK}" stroke-width="1.2" '
          f'stroke-dasharray="4 3"/>', step=3)
    ts = [10 ** (lo + (hi - lo) * k / 200) for k in range(201)]
    for idx, col in ((0, GREEN), (1, ORANGE), (5, RED)):
        pts = " ".join(f"{gx + gw * k / 200:.1f},{gy + gh - gh * softmax(Z, t)[idx]:.1f}" for k, t in enumerate(ts))
        p.raw(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5"/>', step=3)
    px = gx + gw * (math.log10(4.4) - lo) / (hi - lo)
    py = gy + gh - gh * softmax(Z, 4.4)[1]
    p.raw(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="{ORANGE}"/>', step=3)
    lx = gx + gw + 14
    for k, (lab, col) in enumerate((("Paris (top)", GREEN), ("Lyon (middle)", ORANGE), ("banana (bottom)", RED),
                                     ("uniform, 1/6", INK))):
        p.rect(lx, gy + 8 + k * 26, 14, 4 if k < 3 else 2, col, col, 1, step=3)
        p.text(lx + 20, gy + 14 + k * 26, lab, 12, INK, "bold", anchor="start", step=3)
    lines(p, lx, gy + 130, ["Lyon peaks at", "0.196 near T = 4.4,", "then falls."], 3, size=12, gap=17)

    panel(p, 790, y2, 372, h2, "Rules that follow", ORANGE, "#fbf6ef", 4)
    lines(p, 806, y2 + 62, ["*The order never changes.",
                            "*Two tied top tokens split the",
                            "*probability; neither reaches 1.",
                            "*Same as p ** (1/T), renormalized.",
                            "*T near 0 is greedy; large T is",
                            "*uniform.",
                            "!0.9999 at T = 0.25 is the setting,",
                            "!not evidence."], 4, size=13, gap=24)


def draw(name):
    p = Fig(1180, 600, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

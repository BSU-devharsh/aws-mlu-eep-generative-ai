import os
"""Knowing the real and synthetic mix: it guides training, informs trust in results, and must be measured.
ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Know the mix: the real share of the data guides training, sets trust, and must be measured"
LABELS = {"ch17_data_mix": TITLE, "bk_data_mix": TITLE}
ALT = (
    "Five numbered panels from one simulation. Step 1, the mix guides training. After 10 generations of retraining, "
    "a model that saw 0 percent fresh real data each generation still produced 116 of 400 rare message types, 35 "
    "percent of what all-real training kept; 5 percent real kept 186, 55 percent; 20 percent real kept 269, 80 "
    "percent; 50 percent real kept 319, 95 percent; and 100 percent real kept 336. Step 2, the mix informs trust. "
    "One phishing detector scored 0.899 on a real test set and 0.949 on a synthetic test set, because the generator "
    "writes few hard cases, and 0.934 on a test set that was 70 percent synthetic with the mix unrecorded, overstating "
    "accuracy by 0.035. Step 3, the mix must be measured. A training manifest declares 25 percent synthetic data, but "
    "if 33 to 46 percent of a vendor's declared-human text was written with an LLM, as measured among crowd workers, "
    "the synthetic share is 35 to 39 percent, plus 5 percent of unknown origin. Step 4, what to record for every "
    "example, which is its origin as human, synthetic, or unknown, the generator and version, the prompt or seed, any filter, "
    "the date, and the share of each origin in the training, validation, and test splits, the origin of data that EU "
    "AI Act Article 10(2)(b) asks about. Step 5, how to use it, which is to keep fresh real data in every retraining round, "
    "evaluate on held-out real data and report synthetic results separately, verify vendor claims of human data, "
    "and flag a split whose synthetic or unknown share passes a set limit.")
DESC = {k: ALT for k in LABELS}


def bars(p, x0, y0, w, h, labels, values, vmax, fmt, colors, n, sub=None):
    bw = w / len(values)
    p.raw(f'<line x1="{x0}" y1="{y0 + h}" x2="{x0 + w}" y2="{y0 + h}" stroke="{MUTED}" stroke-width="1.2"/>', step=n)
    for i, (lab, v, col) in enumerate(zip(labels, values, colors)):
        bh = h * v / vmax
        bx = x0 + i * bw + bw * 0.18
        p.rect(bx, y0 + h - bh, bw * 0.64, bh, col, col, 1, rx=3, step=n)
        p.text(bx + bw * 0.32, y0 + h - bh - 8, fmt(v), 12.5, INK, "bold", step=n)
        p.text(bx + bw * 0.32, y0 + h + 18, lab, 12.5, INK, step=n)
        if sub:
            p.text(bx + bw * 0.32, y0 + h + 34, sub[i], 11.5, MUTED, step=n)


def panel(p, x, y, w, h, title, q, color, fill, n):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=n)
    p.text(x + 16, y + 28, title, 15, color, "bold", anchor="start", step=n)
    p.text(x + 16, y + 50, q, 13, INK, anchor="start", step=n)
    p.badge(n, x + w - 24, y + 22, step=n, color=color)


def figure(p):
    y, h = 54, 340
    panel(p, 18, y, 372, h, "The mix guides training", "Rare types kept after 10 generations", BLUE, "#f4f7fc", 1)
    bars(p, 40, y + 92, 330, 170, ["0%", "5%", "20%", "50%", "100%"], [116, 186, 269, 319, 336], 340,
         lambda v: f"{v:.0f}", [RED, ORANGE, "#c9a227", GREEN, GREEN], 1, sub=["35%", "55%", "80%", "95%", "100%"])
    p.text(204, y + 322, "fresh real share per round; % of all-real", 12, MUTED, step=1)

    panel(p, 404, y, 372, h, "The mix informs trust", "One detector, three test sets", PURPLE, "#f6f2fb", 2)
    bars(p, 430, y + 92, 320, 170, ["real", "synthetic", "70% synth."], [0.899, 0.949, 0.934], 1.0,
         lambda v: f"{v:.3f}", [GREEN, ORANGE, RED], 2, sub=["", "few hard cases", "mix unrecorded"])
    p.text(590, y + 322, "unrecorded mix overstates accuracy by 0.035", 12.5, RED, "bold", step=2)

    panel(p, 790, y, 372, h, "Measure it, do not assume it", "Declared versus measured synthetic share", ORANGE, "#fbf6ef", 3)
    rows = [("human, in house", "40,000"), ("vendor, declared human", "30,000"),
            ("synthetic, generator-v2", "25,000"), ("unknown origin", "5,000")]
    for i, (a, b) in enumerate(rows):
        p.text(806, y + 92 + i * 26, a, 13, INK, anchor="start", step=3)
        p.text(1140, y + 92 + i * 26, b, 13, INK, "bold", anchor="end", step=3)
    p.text(806, y + 210, "Declared synthetic: 25%", 14, INK, "bold", anchor="start", step=3)
    p.text(806, y + 238, "If 33 to 46% of the vendor's text is", 13, INK, anchor="start", step=3)
    p.text(806, y + 258, "LLM-written, as among crowd workers:", 13, INK, anchor="start", step=3)
    p.text(806, y + 290, "35 to 39% synthetic, + 5% unknown", 14, RED, "bold", anchor="start", step=3)

    y2, h2 = 410, 214
    p.rect(18, y2, 566, h2, "#f1f8f1", GREEN, 1.8, rx=10, step=4)
    p.badge(4, 558, y2 + 22, step=4, color=GREEN)
    p.text(34, y2 + 30, "Record for every example", 15, GREEN, "bold", anchor="start", step=4)
    for i, f in enumerate(["origin: human, synthetic, or unknown",
                           "generator, version, prompt or seed, filters",
                           "date collected or generated",
                           "share of each origin per split: train, validation, test",
                           "EU AI Act Art. 10(2)(b): the origin of data"]):
        p.text(48, y2 + 66 + i * 30, f, 13.5, INK, anchor="start", step=4)

    p.rect(596, y2, 566, h2, "#f7f7f7", MUTED, 1.8, rx=10, step=5)
    p.badge(5, 1136, y2 + 22, step=5, color=MUTED)
    p.text(612, y2 + 30, "Use it", 15, INK, "bold", anchor="start", step=5)
    for i, f in enumerate(["keep fresh real data in every round; accumulate, do not replace",
                           "evaluate on held-out real data; report synthetic tests separately",
                           "verify vendor claims that data is human",
                           "flag a split whose synthetic or unknown share passes a limit"]):
        p.text(626, y2 + 66 + i * 30, f, 13.5, INK, anchor="start", step=5)


def draw(name):
    p = Fig(1180, 642, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

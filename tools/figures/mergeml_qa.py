import os
"""The hard questions about head federation: how data is partitioned and what crosses the wire, what colluders and
public weights reveal, how a skewed federation scores locally and globally, and which polynomial ReLU degrees pay off."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""
import numpy as np

LABELS = {
    "ch17_mergeml_qa": "Head federation under questioning: partitions, collusion, evaluation, and activation cost",
    "bk_mergeml_qa": "Before you trust a federated head: who colludes, what the weights reveal, how to score it",
}
EDGE = "#c5ccd3"
CLIENT = [("#dbe6f6", BLUE), ("#eadff3", PURPLE), ("#dcefe2", GREEN)]


def grid(p, x0, y0, colour_of, step):
    for r in range(6):
        for c in range(5):
            fill, stroke = colour_of(r, c)
            p.rect(x0 + c * 26, y0 + r * 16, 24, 14, fill, stroke, 1, rx=2, step=step)


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, horizontal partitions give each client whole rows while vertical partitions "
            "give parties columns of the same people, and split learning sends values for every row while head "
            "federation sends 18 values per round. Top right, colluders cannot open an honest client's ciphertext "
            "but subtract their own updates from the decrypted average to recover it, and public weights reveal "
            "dataset sizes. Bottom left, a dot plot of local and global accuracy for local-only training, FedAvg, "
            "and a shared head. Bottom right, polynomial fits to ReLU, the levels each degree costs, and the blow-up "
            "outside the fitted range.")

    # ---------- 1: partitions and traffic ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "Who holds which data, and what crosses the wire", 15, INK, "bold", anchor="start")
    grid(p, 70, 102, lambda r, c: CLIENT[r // 2], 1)
    p.text(135, 214, "Horizontal: whole rows", 13.5, INK, "bold", step=1)
    p.text(135, 233, "each client, its own people", 12, INK, step=1)
    p.text(135, 251, "MergeML and SplitML", 12, MUTED, step=1)
    grid(p, 330, 102, lambda r, c: CLIENT[0] if c < 2 else ("#fbe5d4", ORANGE), 1)
    p.text(395, 214, "Vertical: columns", 13.5, INK, "bold", step=1)
    p.text(395, 233, "same people, matched by ID", 12, INK, step=1)
    p.text(395, 251, "partial outputs per record", 12, MUTED, step=1)
    p.raw('<line x1="36" y1="270" x2="560" y2="270" stroke="#d5dbe1" stroke-width="1.5"/>', 1)
    rows = [("nodes", "Split learning", "32 values per row, every step", RED),
            ("lock", "U-shaped split learning", "48 per row; labels stay home", ORANGE),
            ("key", "Head federation", "18 encrypted values per round", GREEN)]
    for i, (ic, head, sub, col) in enumerate(rows):
        y = 298 + i * 36
        p.icon(ic, 58, y + 2, 30, step=1)
        p.text(84, y + 6, head, 13.5, col, "bold", anchor="start", step=1)
        p.text(290, y + 6, sub, 12.5, INK, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: collusion and weights ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "The ciphertext holds; the average gives it away", 15, INK, "bold", anchor="start")
    for i in range(3):
        cx = 668 + i * 72
        p.icon("user-laptop", cx, 128, 44, step=2)
        p.icon("key", cx + 20, 150, 22, step=2)
        p.text(cx, 178, f"client {i + 1}", 12, RED if i else INK, "bold" if i else "normal", step=2)
    p.icon("server", 904, 128, 44, step=2)
    p.text(904, 178, "server", 12, RED, "bold", step=2)
    p.rect(640, 190, 300, 4, RED, RED, 1, rx=2, step=2)
    p.text(790, 210, "colluders: clients 2 and 3 with the server", 12, RED, step=2)
    p.icon("cross", 978, 128, 30, step=2)
    p.text(1004, 122, "open client 1's", 12.5, INK, anchor="start", step=2)
    p.text(1004, 140, "ciphertext: noise", 12.5, INK, anchor="start", step=2)
    p.text(1004, 158, "error 26,000", 12.5, RED, "bold", anchor="start", step=2)
    lines = [("check", "Subtract their updates from the average:", "client 1's update, error 2e-5", RED),
             ("group", "Four clients, two colluding (m - 2):", "only the honest pair's sum", GREEN),
             ("document", "Public weights 0.20, 0.25, 0.55:", "client 1 has 120 rows, so 600 in all: 150 and 330", ORANGE)]
    for i, (ic, head, sub, col) in enumerate(lines):
        y = 250 + i * 48
        p.icon(ic, 636, y + 6, 30, step=2)
        p.text(662, y, head, 13, INK, "bold", anchor="start", step=2)
        p.text(662, y + 19, sub, 12.5, col, anchor="start", step=2)
    p.badge(2, 1136, 76, step=2)

    # ---------- 3: local versus global ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "Score a skewed federation two ways", 15, INK, "bold", anchor="start")
    x0, x1, lo, hi = 250, 540, 60, 85
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    for v in range(lo, hi + 1, 5):
        p.raw(f'<line x1="{X(v):.1f}" y1="470" x2="{X(v):.1f}" y2="610" stroke="#e4e7eb"/>', 3)
        p.text(X(v), 628, f"{v}%", 12, MUTED, step=3)
    data = [("local-only", 79.1, 68.4), ("FedAvg, whole model", 75.3, 72.3), ("shared head", 77.1, 68.4)]
    for i, (lab, loc, glob) in enumerate(data):
        y = 496 + i * 44
        p.text(236, y + 5, lab, 13, INK, "bold", anchor="end", step=3)
        p.raw(f'<line x1="{X(glob):.1f}" y1="{y}" x2="{X(loc):.1f}" y2="{y}" stroke="{EDGE}" stroke-width="3"/>', 3)
        p.circle(X(loc), y, 7, BLUE, "#ffffff", 2, step=3)
        p.circle(X(glob), y, 7, ORANGE, "#ffffff", 2, step=3)
        p.text(X(loc), y - 13, f"{loc}", 12, INK, step=3)
        p.text(X(glob), y - 13, f"{glob}", 12, INK, step=3)
    p.circle(260, 654, 7, BLUE, "#ffffff", 2, step=3)
    p.text(274, 659, "local: own test split", 12, INK, anchor="start", step=3)
    p.circle(430, 654, 7, ORANGE, "#ffffff", 2, step=3)
    p.text(444, 659, "global: shared holdout", 12, INK, anchor="start", step=3)
    p.text(36, 692, "FedAvg fits the population and no single client;", 12.5, INK, anchor="start", step=3)
    p.text(36, 712, "15 client-seed pairs, Dirichlet(1) label skew.", 12.5, INK, anchor="start", step=3)
    p.text(36, 744, "Weak probes prove little: a linear probe scores AUC 0.54", 12.5, PURPLE, anchor="start", step=3)
    p.text(36, 764, "on a ring-shaped attribute, squared features 1.00.", 12.5, PURPLE, anchor="start", step=3)
    p.badge(3, 552, 444, step=3)

    # ---------- 4: polynomial ReLU ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "Polynomial ReLU: degrees 2, 4, 8, inside the range", 15, INK, "bold", anchor="start")
    px0, px1, py0, py1 = 640, 900, 690, 480                  # plot box: x in [-4, 7], y in [-2, 8]
    PX = lambda v: px0 + (v + 4) / 11 * (px1 - px0)
    PY = lambda v: py0 + (v + 2) / 10 * (py1 - py0)
    p.rect(PX(-4), py1, PX(4) - PX(-4), py0 - py1, "#eef2fb", "none", 1, rx=0, step=4)
    p.text(PX(0), 708, "fitted range", 12, BLUE, step=4)
    p.text(PX(5.5), 708, "outside", 12, RED, "bold", step=4)
    p.raw(f'<line x1="{px0}" y1="{PY(0):.1f}" x2="{px1}" y2="{PY(0):.1f}" stroke="#52606d" stroke-width="1.5"/>', 4)
    p.raw(f'<line x1="{PX(0):.1f}" y1="{py0}" x2="{PX(0):.1f}" y2="{py1}" stroke="#52606d" stroke-width="1.5"/>', 4)
    xs = np.linspace(-4, 7, 441)
    xf = np.linspace(-4, 4, 4001)
    curves = [(np.maximum(xs, 0), INK, "ReLU"),
              (np.polyval(np.polyfit(xf, np.maximum(xf, 0), 2), xs), ORANGE, "degree 2"),
              (np.polyval(np.polyfit(xf, np.maximum(xf, 0), 8), xs), RED, "degree 8")]
    for k, (ys, col, lab) in enumerate(curves):
        seg, segs = [], []
        for xv, yv in zip(xs, ys):
            if -2 <= yv <= 8:
                seg.append(f"{PX(xv):.1f},{PY(yv):.1f}")
            elif seg:
                segs.append(seg); seg = []
        if seg:
            segs.append(seg)
        for sg in segs:
            p.raw(f'<polyline points="{" ".join(sg)}" fill="none" stroke="{col}" stroke-width="2.4"/>', 4)
    p.text(906, PY(7) + 4, "ReLU", 12, INK, "bold", anchor="start", step=4)
    p.text(PX(6.3), 473, "degree 2", 12, ORANGE, "bold", step=4)
    p.text(PX(4) - 6, PY(-1.2), "degree 8 dives", 12, RED, "bold", anchor="end", step=4)
    ladder = [("degree", "levels", "error"), ("2", "1", "0.375"), ("3", "2", "0.375"), ("4", "2", "0.234"),
              ("6", "3", "0.171"), ("8", "3", "0.135")]
    for i, (d, l, e) in enumerate(ladder):
        y = 500 + i * 26
        wasted = d in ("3", "6")
        col = MUTED if wasted else INK
        wt = "bold" if i == 0 else "normal"
        p.text(975, y, d, 12.5, col, wt, step=4)
        p.text(1040, y, l, 12.5, col, wt, step=4)
        p.text(1105, y, e, 12.5, col, wt, step=4)
    p.text(1040, 660, "3 adds a level for nothing;", 12, MUTED, step=4)
    p.text(1040, 678, "6 costs what 8 costs", 12, MUTED, step=4)
    p.text(614, 734, "Odd terms vanish on a symmetric range; on [-2, 6]", 12.5, INK, anchor="start", step=4)
    p.text(614, 753, "degree 3 beats 2, 0.259 against 0.475. Clip inputs first:", 12.5, INK, anchor="start", step=4)
    p.text(614, 772, "at 8, degree 8 returns -900.", 12.5, RED, anchor="start", step=4)
    p.badge(4, 1136, 444, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

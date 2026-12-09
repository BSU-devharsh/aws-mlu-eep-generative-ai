import os
"""Federating a slice of a network: what shared updates leak, SplitML's input side versus MergeML's head, the feature
and label channels each opens, and single-key versus all-key decryption with the depth of encrypted inference."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch17_mergeml_split": "SplitML shares the input side, MergeML shares the head: each opens a different channel",
    "bk_mergeml_split": "Federating one slice of a network: what each choice shares, leaks, and costs",
}
EDGE = "#c5ccd3"


def net(p, cx, shared, col, title, lines):
    xs = [cx - 90, cx - 30, cx + 30, cx + 90]
    counts, labs = [5, 4, 3, 2], ["61", "16", "8", "2"]
    ys = [[195 + (i - (c - 1) / 2) * 20 for i in range(c)] for c in counts]
    sx = xs[0] - 12 if shared == 0 else xs[2] - 12
    p.rect(sx, 118, 84, 134, "#eef2fb" if col == BLUE else "#f3ecf8", col, 1.6, rx=8, step=2)
    p.text(sx + 42, 136, "shared", 12, col, "bold", step=2)
    p.text((xs[2] + xs[3]) / 2 if shared == 0 else (xs[0] + xs[1]) / 2, 136, "private", 12, MUTED, step=2)
    for k in range(3):
        for y1 in ys[k]:
            for y2 in ys[k + 1]:
                p.raw(f'<line x1="{xs[k]:.1f}" y1="{y1:.1f}" x2="{xs[k + 1]:.1f}" y2="{y2:.1f}" stroke="{EDGE}" '
                      f'stroke-width="1"/>', 2)
    for k in range(4):
        for y in ys[k]:
            p.circle(xs[k], y, 6, "#ffffff", col if (k in (0, 1)) == (shared == 0) else MUTED, 1.8, step=2)
        p.text(xs[k], 270, labs[k], 12, MUTED, step=2)
    p.text(cx, 112, title, 13.5, col, "bold", step=2)
    for i, t in enumerate(lines):
        p.text(cx, 294 + i * 19, t, 12, INK, step=2)


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, shared updates leak through gradient inversion, property and membership "
            "inference, and last-layer label leakage, and the fixes are encrypted aggregation and sharing only a "
            "slice. Top right, SplitML shares the input layer of a 61, 16, 8, 2 network, 992 values, while MergeML "
            "shares the head, 18 values. Bottom left, the feature channel rebuilds an input from a rank-one gradient "
            "and the label channel reads a client's label mix from the head's bias gradient. Bottom right, single "
            "key against all-key decryption, and the CKKS levels that encrypted inference through the private "
            "extractor needs.")

    # ---------- 1: what leaks and the two fixes ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "Shared updates leak, so encrypt them and share less", 15, INK, "bold", anchor="start")
    rows = [(110, "eye", "Gradient inversion", "rebuilds training records from updates", RED),
            (162, "group", "Property and membership inference", "reads attributes and who was in training", RED),
            (214, "document", "Last-layer gradients", "reveal the label mix of the batch", RED),
            (292, "lock", "Fix 1: encrypt the aggregation", "servers add ciphertexts and never decrypt", GREEN),
            (344, "nodes", "Fix 2: share only one slice", "fewer values to leak and to encrypt", GREEN)]
    for y, ic, head, sub, col in rows:
        p.icon(ic, 62, y + 4, 40, step=1)
        p.text(96, y, head, 13.5, col, "bold", anchor="start", step=1)
        p.text(96, y + 19, sub, 12.5, INK, anchor="start", step=1)
    p.raw('<line x1="36" y1="258" x2="560" y2="258" stroke="#d5dbe1" stroke-width="1.5"/>', 1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: which slice ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "Which slice of the network to federate", 15, INK, "bold", anchor="start")
    net(p, 740, 0, BLUE, "SplitML: input side", ["W1, b1: 992 values", "private heads may differ"])
    net(p, 1018, 2, PURPLE, "MergeML: decision head", ["W3, b3: 18 values", "private extractors may differ"])
    p.text(879, 352, "The server holds the evaluation key only.", 12.5, INK, step=2)
    p.text(879, 372, "FedAvg would send all 1,146 values, 64 times the head.", 12.5, INK, step=2)
    p.badge(2, 1136, 76, step=2)

    # ---------- 3: two channels ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "Each slice opens its own leakage channel", 15, INK, "bold", anchor="start")
    p.text(36, 478, "Feature channel: SplitML", 13.5, BLUE, "bold", anchor="start", step=3)
    p.text(36, 499, "one record makes dW1 = δxᵀ rank one;", 12, INK, anchor="start", step=3)
    p.text(36, 517, "any row divided by its δ returns x", 12, INK, anchor="start", step=3)
    for r in range(5):
        for c in range(6):
            hot = r == 2
            p.rect(50 + c * 18, 540 + r * 18, 16, 16, "#c9d6ea" if hot else "#f1f3f5", BLUE if hot else EDGE,
                   1, rx=2, step=3)
    p.arrow([(104, 634), (104, 660)], color=BLUE, step=3)
    p.text(112, 652, "÷ δ", 12, BLUE, "bold", anchor="start", step=3)
    for c in range(6):
        p.rect(50 + c * 18, 666, 16, 16, BLUE, BLUE, 1, rx=2, step=3)
    p.text(50, 700, "x: all 61 inputs", 12, INK, anchor="start", step=3)
    for i, t in enumerate(["one record:", "error 4e-16", "batch of 8:", "rank 8, so an", "optimizer is", "needed"]):
        p.text(170, 552 + i * 19, t, 12, INK, anchor="start", step=3)
    p.text(300, 478, "Label channel: MergeML", 13.5, PURPLE, "bold", anchor="start", step=3)
    p.text(300, 499, "db3 = mean prediction", 12, INK, anchor="start", step=3)
    p.text(300, 517, "minus the batch label mix", 12, INK, anchor="start", step=3)
    bars = [(545, "client A", 79.7, 79.1), (610, "client B", 34.4, 33.8)]
    for y, lab, true, read in bars:
        p.text(300, y + 26, lab, 12, INK, "bold", anchor="start", step=3)
        p.rect(370, y, true * 1.6, 16, PURPLE, PURPLE, 1, rx=3, step=3)
        p.text(370 + true * 1.6 + 6, y + 13, f"{true}%", 12, INK, anchor="start", step=3)
        p.rect(370, y + 22, read * 1.6, 16, "#d9c8ea", "#d9c8ea", 1, rx=3, step=3)
        p.text(370 + read * 1.6 + 6, y + 35, f"{read}% read", 12, INK, anchor="start", step=3)
    p.rect(300, 672, 12, 12, PURPLE, PURPLE, 1, rx=2, step=3)
    p.text(318, 682, "true share of bad loans", 12, INK, anchor="start", step=3)
    p.rect(300, 692, 12, 12, "#d9c8ea", "#d9c8ea", 1, rx=2, step=3)
    p.text(318, 702, "read from db3 alone", 12, INK, anchor="start", step=3)
    p.text(36, 740, "Encryption hides both channels in transit. The decrypted", 12.5, INK, anchor="start", step=3)
    p.text(36, 760, "average still carries the label mix, 55.0% in the demo.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 552, 444, step=3)

    # ---------- 4: keys and depth ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "One key or every key, and the depth of inference", 15, INK, "bold", anchor="start")
    p.icon("key", 648, 488, 34, step=4)
    p.text(700, 482, "Single key: every client holds the secret key", 13.5, ORANGE, "bold", anchor="start", step=4)
    p.text(700, 501, "any client decrypts an intercepted update", 12.5, INK, anchor="start", step=4)
    for i in range(3):
        p.icon("key", 622 + i * 24, 548, 26, step=4)
    p.text(700, 542, "All keys: decryption needs every share", 13.5, GREEN, "bold", anchor="start", step=4)
    p.text(700, 561, "one share fails, all three succeed", 12.5, INK, anchor="start", step=4)
    p.text(614, 604, "CKKS levels for inference through the 61-16-8 extractor", 13.5, INK, "bold", anchor="start",
           step=4)
    depth = [("degree-2 activation", 4, ORANGE, "needs 4"), ("degree-4 activation", 6, ORANGE, "needs 6"),
             ("N = 8,192", 2, BLUE, "has 2"), ("N = 16,384", 7, BLUE, "has 7")]
    for i, (lab, v, col, txt) in enumerate(depth):
        y = 618 + i * 27
        p.text(770, y + 14, lab, 12, INK, anchor="end", step=4)
        p.rect(780, y, v * 30, 18, col, col, 1, rx=3, step=4)
        p.text(780 + v * 30 + 6, y + 14, txt, 12, INK, "bold", anchor="start", step=4)
    p.text(614, 740, "Degrees 2 and 4 fit N = 16,384, even with 1 more level for the head.", 12.5, INK,
           anchor="start", step=4)
    p.text(614, 760, "N = 8,192 with 40-bit scales leaves 2 levels: enough to add.", 12.5, INK, anchor="start",
           step=4)
    p.badge(4, 1136, 444, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

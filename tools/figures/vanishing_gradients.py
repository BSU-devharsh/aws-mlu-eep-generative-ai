import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Why plain recurrent networks forget: one Jacobian per step shrinks or grows the gradient, the LSTM's additive
# cell path and its later forget gate, measured gradients after 10, 50, and 100 steps, and the other remedies.

LABELS = {
    "ch17_vanishing_gradients": "Why plain RNNs forget: vanishing and exploding gradients, the LSTM cell, and remedies",
    "bk_vanishing_gradients": "Why plain recurrent networks forget, and what LSTMs, clipping, and attention change",
}


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, a plain recurrent network unrolled over time, where the gradient is multiplied "
            "by one Jacobian per step. Top right, the LSTM cell state, an additive path whose gradient is a product "
            "of forget-gate values. Bottom left, measured gradient sizes after 10, 50, and 100 steps. Bottom right, "
            "the other remedies and their costs.")

    # ---------- 1: plain RNN ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "A plain RNN multiplies at every step", 15, INK, "bold", anchor="start")
    xs = [80, 190, 300, 410, 510]
    labels = ["h0", "h1", "h2", "...", "hT"]
    for x, lab in zip(xs, labels):
        if lab != "...":
            p.circle(x, 150, 26, "#ffffff", BLUE, 2, step=1)
        p.text(x, 156, lab, 14, INK, "bold", step=1)
    for a, b in zip(xs[:-1], xs[1:]):
        p.arrow([(a + 28, 150), (b - 28, 150)], color=BLUE, step=1, width=1.5)
    for a, b in zip(xs[1:], xs[:-1]):
        p.arrow([(a - 24, 196), (b + 24, 196)], color=RED, step=1, width=1.5)
    p.text(298, 226, "the error signal flows back, one Jacobian per step", 12.5, RED, step=1)
    p.text(36, 272, "Each factor below 1 shrinks it: the gradient vanishes,", 12.5, INK, anchor="start", step=1)
    p.text(36, 292, "so early inputs barely change the weights.", 12.5, INK, anchor="start", step=1)
    p.text(36, 320, "Each factor above 1 grows it: the gradient explodes.", 12.5, INK, anchor="start", step=1)
    p.text(36, 360, "Described by Hochreiter in 1991 and Bengio and colleagues in 1994", 12, MUTED, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: LSTM cell ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "The LSTM adds a path that adds", 15, INK, "bold", anchor="start")
    p.rect(640, 120, 480, 56, "#e9f6ee", GREEN, 1.5, rx=8, step=2)
    p.text(880, 145, "cell state:  c(t) = f x c(t-1) + i x g", 14, INK, "bold", step=2)
    p.text(880, 165, "the gradient along it is a product of forget-gate values", 12, INK, step=2)
    rows = [("1997, Hochreiter and Schmidhuber", "no forget gate: f = 1, a constant error carousel"),
            ("2000, Gers, Schmidhuber, and Cummins", "a forget gate, so a cell can reset on long streams"),
            ("2014, Cho and colleagues: the GRU", "update and reset gates, one fewer weight set")]
    for i, (h, sub) in enumerate(rows):
        y = 208 + i * 58
        p.text(640, y + 6, h, 13, INK, "bold", anchor="start", step=2)
        p.text(640, y + 26, sub, 12.5, INK, anchor="start", step=2)
    p.badge(2, 1136, 76, step=2)

    # ---------- 3: numbers ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "Gradient reaching step 0 from step 100", 15, INK, "bold", anchor="start")
    p.text(36, 474, "random weights, from the lab; log scale", 12, MUTED, anchor="start", step=3)
    import math
    vals = [("tanh RNN, radius 0.9", 1.99e-5, RED), ("linear RNN, radius 1.1", 4.81e4, ORANGE),
            ("LSTM, no forget gate", 1.0, GREEN), ("LSTM, forget gate 0.99", 0.366, GREEN),
            ("LSTM, forget gate 0.9", 2.66e-5, RED)]
    x0 = 330                                      # position of 10^0 on a log axis from 1e-5 to 1e5
    for i, (lab, v, col) in enumerate(vals):
        y = 500 + i * 50
        p.text(36, y + 18, lab, 12.5, INK, anchor="start", step=3)
        lx = x0 + 24 * math.log10(v)
        p.rect(min(x0, lx), y + 4, max(abs(lx - x0), 3), 22, col, col, 1, rx=3, step=3)
        txt = f"{v:.0e}" if v not in (1.0,) else "1"
        p.text(max(lx, x0) + 8, y + 20, txt, 12, INK, "bold", anchor="start", step=3)
    p.rect(x0 - 1, 496, 2, 256, MUTED, MUTED, 1, step=3)
    p.text(x0, 770, "1", 11, MUTED, step=3)
    p.badge(3, 552, 444, step=3)

    # ---------- 4: remedies ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "Other remedies, and what they cost", 15, INK, "bold", anchor="start")
    blocks = [("gear", "Clip the gradient norm", ["Pascanu, Mikolov, and Bengio, 2013: tames", "explosion, does nothing for vanishing"]),
              ("hub", "Attend instead of recur", ["the transformer, 2017: one step between any two", "tokens, and training in parallel"]),
              ("hourglass", "The price of attention", ["work per layer grows with the square of the", "context; state space models return to a fixed state"])]
    y = 482
    for ic, h, subs in blocks:
        p.icon(ic, 640, y + 14, 30, step=4)
        p.text(672, y + 6, h, 13, INK, "bold", anchor="start", step=4)
        for k, sub in enumerate(subs):
            p.text(672, y + 27 + k * 19, sub, 12.5, INK, anchor="start", step=4)
        y += 46 + 19 * len(subs)
    p.badge(4, 1136, 444, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

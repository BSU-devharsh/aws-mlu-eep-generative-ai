import os
"""Why transformers replaced RNNs: sequential steps and path length against all-pairs attention, and what it costs."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Why transformers replaced RNNs: parallel steps and short paths, at the price of n squared pairs"
LABELS = {"ch17_transformer_vs_rnn": TITLE, "bk_transformer_vs_rnn": TITLE}
ALT = (
    "Six numbered panels. Step 1, a recurrent network reads tokens x1 to x6 one at a time, each hidden state waiting "
    "for the one before, so n tokens take n sequential steps. Step 2, information from the first token reaches the "
    "last through n minus 1 hops and fades on the way, the vanishing gradient. Step 3, self-attention scores every "
    "pair of tokens at once, so a layer handles the whole sequence in parallel on a GPU during training and prompt "
    "reading. Step 4, any token reaches any other in one hop, which fixes the long-range weakness. Step 5, the price, "
    "n squared pairs per layer and head: 4,096 pairs for 64 tokens and about 17.2 billion for 131,072 tokens, which "
    "is why every model has a finite context window. Step 6, the scale it needs: the 2017 transformer trained on 4.5 "
    "million English-German sentence pairs on 8 NVIDIA P100 GPUs for 3.5 days, and Chinchilla in 2022 trained 70 "
    "billion parameters on 1.4 trillion tokens, about 20 tokens per parameter.")
DESC = {k: ALT for k in LABELS}


def panel(p, x, y, w, h, title, color, fill, n, step):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=step)
    p.text(x + 18, y + 32, title, 16.5, color, "bold", anchor="start", step=step)
    p.badge(n, x + w - 26, y + 24, step=step, color=color)


def tokens(p, x0, y, gap, step, color):
    xs = [x0 + i * gap for i in range(6)]
    for i, x in enumerate(xs):
        p.rect(x - 24, y - 16, 48, 32, "#ffffff", color, 1.5, rx=6, step=step)
        p.text(x, y + 5, f"x{i + 1}", 13.5, INK, "bold", step=step)
    return xs


def figure(p):
    # Steps 1 and 2: recurrent chain
    panel(p, 18, 52, 560, 380, "Recurrent network: one step at a time", RED, "#fdf3f2", 1, 1)
    xs = tokens(p, 80, 320, 86, 1, RED)
    for i, x in enumerate(xs):
        p.rect(x - 24, 170, 48, 36, "#fbe3e0", RED, 1.5, rx=6, step=1)
        p.text(x, 193, f"h{i + 1}", 13.5, RED, "bold", step=1)
        p.arrow([(x, 302), (x, 208)], color=MUTED, step=1, width=1.6)
        if i < 5:
            p.arrow([(x + 26, 188), (xs[i + 1] - 26, 188)], color=RED, step=1, width=2)
    p.text(40, 110, "Each state waits for the one before:", 13.5, INK, anchor="start", step=1)
    p.text(40, 132, "n tokens take n steps in order.", 13.5, INK, "bold", anchor="start", step=1)
    p.badge(2, 40, 370, step=2, color=RED)
    p.text(62, 375, "Token 1 reaches token n through n - 1 hops, and", 13.5, INK, anchor="start", step=2)
    p.text(62, 397, "its signal fades on the way (vanishing gradients).", 13.5, INK, anchor="start", step=2)

    # Steps 3 and 4: self-attention, all pairs
    panel(p, 602, 52, 560, 380, "Self-attention: every pair at once", BLUE, "#f4f7fc", 3, 3)
    xs = tokens(p, 664, 320, 86, 3, BLUE)
    arcs = []
    for i in range(6):
        for j in range(i + 1, 6):
            a, b = xs[i], xs[j]
            hgt = 22 + 26 * (j - i)
            arcs.append(f'<path d="M {a} 302 Q {(a + b) / 2} {302 - 2 * hgt} {b} 302" fill="none" '
                        f'stroke="{BLUE}" stroke-width="1.4" opacity="0.75"/>')
    p.raw("".join(arcs), step=3)
    p.text(624, 110, "All n x n pairs are scored in one step,", 13.5, INK, anchor="start", step=3)
    p.text(624, 132, "so a GPU runs the whole layer in parallel.", 13.5, INK, "bold", anchor="start", step=3)
    p.badge(4, 624, 370, step=4, color=BLUE)
    p.text(646, 375, "Any token reaches any other in one hop, which", 13.5, INK, anchor="start", step=4)
    p.text(646, 397, "fixes the RNN's long-range weakness.", 13.5, INK, anchor="start", step=4)

    # Step 5: the price
    panel(p, 18, 452, 560, 262, "The price: n squared pairs", ORANGE, "#fbf6ef", 5, 5)
    rows = [("64 tokens", "4,096 pairs"), ("4,096 tokens", "16.8 million pairs"), ("131,072 tokens", "17.2 billion pairs")]
    for k, (a, b) in enumerate(rows):
        p.text(40, 506 + k * 30, a, 14, INK, "bold", anchor="start", step=5)
        p.text(220, 506 + k * 30, b, 14, INK, anchor="start", step=5)
    p.text(40, 600, "per layer and head. Work and memory grow with the", 13.5, INK, anchor="start", step=5)
    p.text(40, 624, "square of the length, so every model has a finite", 13.5, INK, anchor="start", step=5)
    p.text(40, 648, "context window. Generation still adds one token", 13.5, INK, anchor="start", step=5)
    p.text(40, 672, "at a time.", 13.5, INK, anchor="start", step=5)

    # Step 6: the scale it needs
    panel(p, 602, 452, 560, 262, "The scale it needs: data and accelerators", GREEN, "#f2faf3", 6, 6)
    lines = [("2017 transformer (big)", True), ("4.5 million English-German sentence pairs,", False),
             ("8 NVIDIA P100 GPUs, 3.5 days", False), ("2022 Chinchilla", True),
             ("70 billion parameters, 1.4 trillion tokens,", False), ("about 20 tokens per parameter", False)]
    for k, (t, bold) in enumerate(lines):
        p.text(624, 504 + k * 29 + (8 if k >= 3 else 0), t, 14 if bold else 13.5, GREEN if bold else INK,
               "bold" if bold else "normal", anchor="start", step=6)


def draw(name):
    p = Fig(1180, 730, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

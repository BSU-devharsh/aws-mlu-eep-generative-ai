import os
"""What a cosine similarity of 0 means: the angle, word counts, learned embeddings, and the edge cases and score
conventions that change what a 0 looks like in practice. One figure for the textbook, one for the Bedrock book."""
import math
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_cosine_zero": "What a cosine similarity of 0 means, and what it does not",
    "bk_cosine_zero": "What a cosine similarity of 0 means when you search embeddings on Amazon Bedrock",
}
DESC = ("Four panels and a rule. Step 1, cosine similarity is the cosine of the angle between two vectors: vectors at "
        "90 degrees score 0 because their dot product is 0, a vector and three times itself score 1 because length "
        "does not matter, and a vector and its negative score -1. Step 2, with word-count vectors two texts that share "
        "no word have a dot product of 0 and score exactly 0, and because counts are never negative the scores run "
        "from 0 to 1. Step 3, with learned embeddings a 0 is rare: random directions in 1,024 dimensions score near 0 "
        "with a spread of about 0.03, while a model whose vectors share a narrow cone gives unrelated pairs scores "
        "near 0.6, so a threshold must be calibrated on the model in use. Step 4, edge cases and conventions: a zero "
        "vector makes the score undefined, and a guard that blocks when the score is above a threshold lets that "
        "undefined value through, so it must fail closed; ")
TAIL = {
    "ch17_cosine_zero": ("OpenSearch reports a cosine score as (1 + cos) / 2, so a 0 appears as 0.5, and cosine "
                         "distance 1 - cos is 1; a random-hyperplane hash bit agrees with probability 1 - angle/pi, "
                         "one half at 90 degrees. Step 5, a 0 means orthogonal in this space, not unrelated in "
                         "meaning, and not opposite, which is -1."),
    "bk_cosine_zero": ("OpenSearch, the default vector store of a Bedrock knowledge base, reports a cosine score as "
                       "(1 + cos) / 2, so a 0 appears as 0.5; Titan Text Embeddings V2 with normalize set to true "
                       "returns unit vectors, so the dot product equals the cosine. Step 5, a 0 means orthogonal in "
                       "this space, not unrelated in meaning, and not opposite, which is -1."),
}


def gauss_path(mu, sd, x0, x1, px0, px1, base, height):
    pts = []
    for i in range(121):
        v = x0 + (x1 - x0) * i / 120
        y = math.exp(-0.5 * ((v - mu) / sd) ** 2)
        pts.append((px0 + (px1 - px0) * (v - x0) / (x1 - x0), base - height * y))
    return pts


def draw(name):
    p = Fig(1180, 760, LABELS[name], DESC + TAIL[name])

    # ---------- 1: the angle ----------
    p.rect(18, 52, 562, 300, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(38, 84, "Cosine is the angle, not the length", 17, BLUE, "bold", anchor="start", step=1)
    ox, oy = 190, 300
    p.arrow([(ox, oy), (ox + 130, oy)], None, BLUE, step=1, width=3)
    p.arrow([(ox, oy), (ox, oy - 140)], None, GREEN, step=1, width=3)
    p.arrow([(ox, oy), (ox - 130, oy)], None, RED, step=1, width=3, dash=True)
    p.text(ox + 140, oy + 5, "A", 16, BLUE, "bold", anchor="start", step=1)
    p.text(ox + 12, oy - 140, "B", 16, GREEN, "bold", anchor="start", step=1)
    p.text(ox - 150, oy - 10, "-A", 16, RED, "bold", anchor="start", step=1)
    p.poly([(ox + 30, oy), (ox + 30, oy - 30)], stroke=MUTED, width=1.5, step=1)
    p.poly([(ox + 30, oy - 30), (ox, oy - 30)], stroke=MUTED, width=1.5, step=1)
    p.text(ox + 36, oy - 36, "90", 12, MUTED, anchor="start", step=1)
    lines = [("A and B at 90 degrees:", "bold", INK), ("cos = 0, dot product = 0", "normal", GREEN),
             ("A and 3A at 0 degrees:", "bold", INK), ("cos = 1, length does not matter", "normal", BLUE),
             ("A and -A at 180 degrees:", "bold", INK), ("cos = -1, the true opposite", "normal", RED)]
    for i, (t, w, c) in enumerate(lines):
        p.text(352, 118 + i * 24 + (i // 2) * 6, t, 13.5, c, w, anchor="start", step=1)
    p.text(352, 290, "0 sits halfway between", 13, MUTED, anchor="start", step=1)
    p.text(352, 308, "the two extremes", 13, MUTED, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: word counts ----------
    p.rect(600, 52, 562, 300, "#f2faf3", GREEN, 2, rx=12, step=2)
    p.text(620, 84, "Word counts: 0 means no shared word", 17, GREEN, "bold", anchor="start", step=2)
    terms = ["reset", "password", "now", "invoice", "attached", "march"]
    d1 = [1, 1, 1, 0, 0, 0]
    d2 = [0, 0, 0, 1, 1, 1]
    x0 = 700
    for i, t in enumerate(terms):
        p.text(x0 + i * 74, 130, t, 12.5, INK, "bold", step=2)
        p.text(x0 + i * 74, 162, str(d1[i]), 15, BLUE if d1[i] else MUTED, "bold", step=2)
        p.text(x0 + i * 74, 192, str(d2[i]), 15, ORANGE if d2[i] else MUTED, "bold", step=2)
        p.text(x0 + i * 74, 222, "0", 15, GREEN, "bold", step=2)
    p.text(620, 162, "text 1", 13, BLUE, "bold", anchor="start", step=2)
    p.text(620, 192, "text 2", 13, ORANGE, "bold", anchor="start", step=2)
    p.text(620, 222, "product", 13, GREEN, "bold", anchor="start", step=2)
    p.text(620, 262, "text 1: reset your password now", 13, INK, anchor="start", step=2)
    p.text(620, 282, "text 2: invoice attached for march", 13, INK, anchor="start", step=2)
    p.text(620, 316, "Dot product 0, so cos = 0 exactly. Counts are never negative,", 13, MUTED, anchor="start",
           step=2)
    p.text(620, 334, "so here scores run from 0 to 1 and a 0 is common.", 13, MUTED, anchor="start", step=2)
    p.badge(2, 1134, 76, step=2, color=GREEN)

    # ---------- 3: learned embeddings ----------
    p.rect(18, 372, 562, 300, "#fbf6ef", ORANGE, 2, rx=12, step=3)
    p.text(38, 404, "Learned embeddings: a 0 is rare", 17, ORANGE, "bold", anchor="start", step=3)
    px0, px1, base = 60, 540, 588
    p.poly([(px0, base), (px1, base)], stroke=INK, width=1.5, step=3)
    for v in (-0.2, 0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
        x = px0 + (px1 - px0) * (v + 0.2) / 1.2
        p.poly([(x, base), (x, base + 6)], stroke=INK, width=1.2, step=3)
        p.text(x, base + 22, f"{v:g}", 12, INK, step=3)
    p.text(300, 630, "cosine of unrelated pairs", 12.5, MUTED, step=3)
    p.poly(gauss_path(0.0, 0.031, -0.2, 1.0, px0, px1, base, 150), stroke=BLUE, width=2.4, step=3)
    p.poly(gauss_path(0.6, 0.08, -0.2, 1.0, px0, px1, base, 100), stroke=PURPLE, width=2.4, step=3)
    p.text(178, 470, "random directions,", 13, BLUE, "bold", anchor="start", step=3)
    p.text(178, 488, "1,024 dimensions:", 13, BLUE, "bold", anchor="start", step=3)
    p.text(178, 506, "spread about 0.03", 13, BLUE, anchor="start", step=3)
    for i, t in enumerate(["vectors in a cone", "(illustrative):", "unrelated pairs", "near 0.6"]):
        p.text(452, 446 + i * 18, t, 13, PURPLE, "bold" if i == 0 else "normal", anchor="start", step=3)
    p.text(38, 658, "Calibrate any threshold on the model you use; never copy one across models.", 12.5, INK,
           "bold", anchor="start", step=3)
    p.badge(3, 552, 396, step=3, color=ORANGE)

    # ---------- 4: edge cases and conventions ----------
    p.rect(600, 372, 562, 300, "#fdf3f2", RED, 2, rx=12, step=4)
    p.text(620, 404, "Edge cases and score conventions", 17, RED, "bold", anchor="start", step=4)
    cards = [("Zero vector", ["cos = 0 / 0: undefined (NaN)", "a guard that blocks when", "sim > 0.8 lets NaN through:",
                              "fail closed instead"]),
             ("Stored scores", ["OpenSearch cosinesimil:", "score = (1 + cos) / 2,", "so cos 0 shows as 0.5;",
                                "distance 1 - cos is 1"])]
    if name == "ch17_cosine_zero":
        cards.append(("Hash sketches", ["SimHash bit agrees with", "probability 1 - angle/pi:", "one half at 90",
                                        "degrees, a coin flip"]))
    else:
        cards.append(("Titan V2 vectors", ["normalize: true returns", "unit vectors, so the dot", "product equals the",
                                           "cosine"]))
    for i, (title, body) in enumerate(cards):
        x = 618 + i * 180
        p.rect(x, 424, 168, 160, "#ffffff", RED if i == 0 else MUTED, 1.5, rx=8, step=4)
        p.text(x + 84, 452, title, 14, RED if i == 0 else INK, "bold", step=4)
        for j, t in enumerate(body):
            p.text(x + 84, 486 + j * 22, t, 12.5, INK, step=4)
    p.text(620, 616, "Cosine distance, 1 - cos, is not a true metric: it can break the triangle", 13, INK,
           anchor="start", step=4)
    p.text(620, 636, "inequality. The angle itself, arccos(cos), is a metric and safe to chain.", 13, INK,
           anchor="start", step=4)
    p.badge(4, 1134, 396, step=4, color=RED)

    # ---------- 5: the rule ----------
    p.rect(18, 690, 1144, 56, "#fbfbfd", MUTED, 2, rx=12, step=5)
    p.text(48, 724, "A 0 means orthogonal in this vector space: not unrelated in meaning, and not opposite, which is -1.",
           15, INK, "bold", anchor="start", step=5)
    p.badge(5, 1134, 718, step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

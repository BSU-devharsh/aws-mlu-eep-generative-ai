import os
"""Foundations: narrow AI, foundation models, and agentic systems; how scaled dot-product attention computes; and how
RAG keeps answers current, with the order of steps inside one request. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Foundations: what kind of AI it is, how attention computes, and how retrieval keeps answers current"
LABELS = {"ch17_ai_foundations": TITLE, "bk_ai_foundations": TITLE}
ALT = (
    "Four numbered panels. Step 1, three kinds of AI system, where narrow AI such as a spam filter is trained for one "
    "task, a foundation model is trained on broad data and adapted to many tasks, and an agentic system wraps a "
    "foundation model so it can plan and call tools. Step 2, scaled dot-product attention, softmax of Q times K "
    "transposed divided by the square root of d_k, times V, shown as a four-token grid where each token attends only "
    "to itself and earlier tokens and each row sums to 1, and where without the scaling the largest weight in a row "
    "averaged 0.96 at d_k of 512 instead of 0.36. Step 3, the share of 56 days on which answers matched a policy "
    "that changed six times, 100 percent for retrieval synced on each change, 89 percent for a nightly sync, 36 "
    "percent for weekly fine-tuning, and 5 percent for a summary written into the system prompt on day 0. Step 4, "
    "one retrieval request in order, where the query is embedded, a similarity search runs against the vector "
    "store, the top chunks are added to the prompt, and the model answers without any change to its weights.")
DESC = {k: ALT for k in LABELS}


def panel(p, x, y, w, h, title, color, fill, n):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=n)
    p.text(x + 16, y + 30, title, 15, color, "bold", anchor="start", step=n)
    p.badge(n, x + w - 24, y + 22, step=n, color=color)


def lines(p, x, y, rows, n, size=13, gap=21):
    for i, r in enumerate(rows):
        bold = r.startswith("*")
        col = RED if r.startswith("!") else (GREEN if r.startswith("+") else INK)
        p.text(x, y + i * gap, r.lstrip("*!+"), size, col, "bold" if (bold or col != INK) else None, anchor="start", step=n)


def hbars(p, x0, y0, bw, rows, vmax, n, fmt, gap=30):
    for i, (lab, v, col) in enumerate(rows):
        yy = y0 + i * gap
        p.text(x0 - 10, yy + 14, lab, 12, INK, "bold", anchor="end", step=n)
        if v:
            p.rect(x0, yy, max(3, bw * v / vmax), 18, col, col, 1, rx=4, step=n)
        p.text(x0 + max(3, bw * v / vmax) + 8, yy + 14, fmt(v), 12, INK, "bold", anchor="start", step=n)


def figure(p):
    y, h = 54, 262
    panel(p, 18, y, 566, h, "Narrow AI, foundation models, agentic systems", BLUE, "#f4f7fc", 1)
    for cx, icon, lab, sub in ((112, "shield", "Narrow AI", "one task, such as\na spam filter"),
                               (300, "server", "Foundation model", "broad data, adapted\nto many tasks"),
                               (488, "robot", "Agentic system", "plans and calls tools\naround a model")):
        p.icon(icon, cx, y + 104, 64, label=lab, sub=sub, step=1)
    p.arrow([(160, y + 104), (250, y + 104)], color=MUTED, step=1)
    p.arrow([(348, y + 104), (438, y + 104)], color=MUTED, step=1)
    lines(p, 34, y + 226, ["Nearly every deployed system serves a narrow purpose,",
                           "*even when a foundation model sits underneath."], 1, size=12, gap=18)

    panel(p, 596, y, 566, h, "Attention: softmax(Q K^T / sqrt(d_k)) V", PURPLE, "#f6f2fb", 2)
    W = [[1.00, 0, 0, 0], [0.41, 0.59, 0, 0], [0.24, 0.15, 0.61, 0], [0.07, 0.75, 0.09, 0.09]]
    gx, gy, c = 640, y + 74, 34
    for i, row in enumerate(W):
        p.text(gx - 12, gy + i * c + 22, f"t{i + 1}", 12, INK, "bold", anchor="end", step=2)
        p.text(gx + i * c + c / 2, gy - 8, f"t{i + 1}", 12, INK, "bold", anchor="middle", step=2)
        for j, w in enumerate(row):
            fill = PURPLE if j <= i else "#e4e7eb"
            p.rect(gx + j * c, gy + i * c, c - 3, c - 3, fill, fill, 1, rx=3, step=2, opacity=(0.15 + 0.85 * w) if j <= i else 1)
            if j <= i:
                p.text(gx + j * c + (c - 3) / 2, gy + i * c + 21, f"{w:.2f}", 10, "#ffffff" if w > 0.5 else INK,
                       "bold", anchor="middle", step=2)
    lines(p, 800, y + 84, ["Each row sums to 1.",
                           "Gray cells are masked:",
                           "no token sees a later one.",
                           "*Divide by sqrt(d_k), or the",
                           "*softmax saturates:",
                           "!largest weight 0.96 unscaled,",
                           "+0.36 scaled (d_k = 512)."], 2, size=13, gap=21)
    lines(p, 612, y + 240, ["8 heads of 64 dimensions concatenate to 512."], 2, size=12)

    y2, h2 = 328, 236
    panel(p, 18, y2, 566, h2, "Answers that track a changing policy", GREEN, "#f1f8f1", 3)
    hbars(p, 250, y2 + 54, 220, [("RAG, sync on each change", 100, GREEN), ("RAG, nightly sync", 89, GREEN),
                                 ("fine-tune weekly", 36, ORANGE), ("summary in system prompt", 5, RED)],
          100, 3, lambda v: f"{v}%")
    lines(p, 34, y2 + 192, ["Share of 56 days current; the policy changed six times.",
                            "!A full summary of 120 policies: 108,000 tokens."], 3, size=12, gap=19)

    panel(p, 596, y2, 566, h2, "One RAG request, in order", ORANGE, "#fbf6ef", 4)
    steps = [("user", "query"), ("code", "embed\nthe query"), ("database", "similarity\nsearch"),
             ("document", "top chunks\ninto prompt"), ("robot", "model\nanswers")]
    xs = [648, 760, 872, 984, 1096]
    for k, ((ic, lab), x) in enumerate(zip(steps, xs)):
        p.icon(ic, x, y2 + 100, 54, label=lab, step=4, label_size=12)
        if k:
            p.arrow([(xs[k - 1] + 32, y2 + 100), (x - 32, y2 + 100)], color=MUTED, step=4)
    lines(p, 612, y2 + 200, ["Same embedding model for chunks and query; weights never change."], 4, size=12)


def draw(name):
    p = Fig(1180, 582, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

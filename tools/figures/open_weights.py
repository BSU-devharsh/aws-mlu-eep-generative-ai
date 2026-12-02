import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Open weights give anyone white-box access: PGD crafts evasions directly, the open model is a substitute for
# transfer attacks, and fine-tuning removes refusals (ch17), or what that means for an open-weight model on Bedrock (bk).

LABELS = {
    "ch17_open_weights": {
        "title": "Open weights give every attacker white-box access: direct PGD, transfer, and fine-tuning",
        "mode": "ch17",
    },
    "bk_open_weights": {
        "title": "An open-weight model on Bedrock: attackers can study the same weights offline",
        "mode": "bk",
    },
}
T = dict(size=12.5, color=INK)


def draw(name):
    L = LABELS[name]
    bk = L["mode"] == "bk"
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, a model behind an API answers queries only, while open weights give anyone the "
            "architecture, weights, and gradients offline. Top right, projected gradient descent steps along the "
            "gradient and projects back into the budget until the input crosses the decision boundary. Bottom left, "
            "attacks crafted on open weights transfer to a privately fine-tuned copy. Bottom right, a small adapter "
            "removes refusals, and what does not change the model.")

    # ---------- 1: black box versus open weights ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Same weights on Bedrock and on Hugging Face" if bk else "Behind an API versus open weights",
           15, INK, "bold", anchor="start")
    cols = [(40, "API only" if not bk else "Bedrock: amazon.ergo-1.0", "cloud", BLUE,
             ["queries in, answers out", "rate limits and quotas", "logs and monitoring", "no weights, no gradients"]
             if not bk else ["Converse and InvokeModel", "Guardrails, quotas, IAM", "invocation logs",
                             "no gradients from the API"]),
            (316, "open weights" if not bk else "Hugging Face: Amazon-FMR/Ergo", "database", RED,
             ["download once, keep forever", "architecture and weights", "gradients for any input",
              "offline, unlimited, unseen"]
             if not bk else ["download 626 GB at 4 bits", "or 2.22 TB at 16 bits", "gradients for any input",
                             "offline, unlimited, unseen"])]
    for x, head, ic, col, rows in cols:
        p.rect(x, 100, 258, 290, "#ffffff", col, 2, rx=10, step=1)
        p.icon(ic, x + 129, 142, 54, None, None, step=1)
        p.text(x + 129, 196, head, 13.5, col, "bold", anchor="middle", step=1)
        for k, t in enumerate(rows):
            p.text(x + 18, 232 + k * 34, t, **T, anchor="start", step=1)
    p.badge(1, 562, 80, step=1, color=BLUE)

    # ---------- 2: PGD in the budget ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "White-box PGD crafts the evasion directly", 15, INK, "bold", anchor="start")
    cx, cy, e = 740, 246, 100
    p.rect(cx - e, cy - e, 2 * e, 2 * e, "#eef3fb", BLUE, 2, rx=2, step=2, dash=True)
    p.text(cx - e, cy + e + 22, "budget 0.15 per feature", 12, BLUE, "bold", anchor="start", step=2)
    bnd = " ".join(f"{x:.0f},{y:.0f}" for x, y in [(790, 118), (804, 180), (814, 240), (824, 300), (838, 376)])
    p.raw(f'<polyline points="{bnd}" fill="none" stroke="{RED}" stroke-width="2.6" stroke-dasharray="7 5"/>', 2)
    p.text(850, 380, "decision boundary", 12, RED, "bold", anchor="start", step=2)
    path = [(cx, cy), (766, 222), (788, 258), (810, 226), (830, 262)]
    for a, b in zip(path, path[1:]):
        p.arrow([a, b], color=PURPLE, step=2, width=2)
    p.circle(cx, cy, 6, "#ffffff", INK, 2.4, step=2)
    p.text(cx - 8, cy + 26, "caught", 12, INK, "bold", anchor="middle", step=2)
    p.circle(830, 262, 6, PURPLE, PURPLE, 2, step=2)
    p.text(852, 266, "missed", 12, PURPLE, "bold", anchor="start", step=2)
    for k, t in enumerate(["Each step follows the sign", "of the loss gradient, then", "clips back into the budget.",
                           "", "It needs the weights:", "a gradient comes only", "from white-box access."]):
        if t:
            p.text(968, 140 + k * 18, t, **T, anchor="start", step=2)
    p.text(626, 410, "Madry and colleagues (2018) made PGD the standard white-box attack.", 12.5, MUTED,
           anchor="start", step=2)
    p.badge(2, 1132, 80, step=2, color=PURPLE)

    # ---------- 3: transfer ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "The open model is a substitute for transfer attacks", 15, INK, "bold", anchor="start")
    p.text(40, 506, "A bank fine-tunes the open detector and serves labels only." if not bk else
           "A custom model fine-tuned from open weights serves labels only.", **T, anchor="start", step=3)
    bars = [("no weights: 100 random queries", "30,000 queries", 0.31, MUTED),
            ("PGD on the open weights", "300 queries", 0.83, RED),
            ("PGD on the private copy itself", "if it leaked", 0.84, PURPLE),
            ("open-weight PGD, copy in float16", "other hardware", 0.83, ORANGE)]
    for k, (lab, sub, v, col) in enumerate(bars):
        y = 530 + k * 52
        p.text(40, y + 15, lab, 12.5, INK, "bold", anchor="start", step=3)
        p.text(40, y + 33, sub, 12, MUTED, anchor="start", step=3)
        p.rect(290, y + 2, 230 * v, 26, col, col, 1, rx=3, step=3)
        p.text(290 + 230 * v + 8, y + 20, f"{v:.2f}", 12.5, INK, "bold", anchor="start", step=3)
    p.text(40, 752, "Share of 300 caught malicious inputs that evade, budget 0.15.", 12.5, MUTED, anchor="start",
           step=3)
    p.text(40, 776, "A fine-tuned copy keeps most of the open weights, so evasions", **T, anchor="start", step=3)
    p.text(40, 794, "found offline work against it on the first query.", **T, anchor="start", step=3)
    p.badge(3, 562, 476, step=3, color=RED)

    # ---------- 4 ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    if bk:
        p.text(626, 476, "What to do with an open-weight model on Bedrock", 15, INK, "bold", anchor="start")
        rows = [("shield", "Put Guardrails and your own checks in front;", "do not rely on the model's refusals alone"),
                ("eye", "Assume prompts were tuned offline on the same", "weights, and watch for odd inputs in logs"),
                ("search", "Red-team with the open weights yourself:", "white-box evaluations are allowed to you too"),
                ("robot", "A custom model fine-tuned from open weights", "inherits attacks found on the base"),
                ("chip", "Hardware, data rights, and copies do not", "change what the weights compute")]
        for j, (ic, a, b) in enumerate(rows):
            y = 504 + j * 62
            p.icon(ic, 652, y + 12, 34, None, None, step=4)
            p.text(682, y + 6, a, **T, anchor="start", step=4)
            p.text(682, y + 24, b, **T, anchor="start", step=4)
    else:
        p.text(626, 476, "Fine-tuning removes refusals; other changes do not", 15, INK, "bold", anchor="start")
        p.text(630, 506, "A rank-2 adapter trains 264 of 3,265 weights on 32 examples:", **T, anchor="start", step=4)
        for k, (lab, v, col) in enumerate([("released model", 0.86, GREEN), ("after the adapter", 0.00, RED)]):
            y = 524 + k * 40
            p.text(630, y + 18, lab, 12.5, INK, "bold", anchor="start", step=4)
            if v:
                p.rect(780, y + 4, 190 * v, 22, col, col, 1, rx=3, step=4)
            p.text(780 + 190 * v + 8, y + 20, f"refuses {v:.2f} of harmful inputs", 12.5, INK, anchor="start",
                   step=4)
        p.text(630, 628, "Lermen and colleagues undid Llama 2-Chat 70B's safety", **T, anchor="start", step=4)
        p.text(630, 646, "training with LoRA on one GPU for under 200 dollars.", **T, anchor="start", step=4)
        rows = [("chip", "Other hardware or precision: the same function"),
                ("document", "Data rights and licenses: who may use it, not what it does"),
                ("database", "Copies: every copy computes the same outputs")]
        p.text(630, 684, "These do not change the model:", 12.5, MUTED, "bold", anchor="start", step=4)
        for j, (ic, t) in enumerate(rows):
            y = 700 + j * 36
            p.icon(ic, 648, y + 12, 26, None, None, step=4)
            p.text(670, y + 17, t, **T, anchor="start", step=4)
    p.badge(4, 1132, 476, step=4, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

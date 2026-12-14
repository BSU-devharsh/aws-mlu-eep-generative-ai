import os
"""Interpretability against predictive performance on tabular data, and what an interpretable model does not limit.
AUC values come from the chapter's demo (scikit-learn, 5-fold cross-validation). One figure for each book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_interp_gap": "Interpretable by design: when the accuracy gap is small, and what it does not limit",
    "bk_interp_gap": "Interpretable by design beside Bedrock: a small gap on tabular data, and no deployment limit",
}
DESC = ("Four numbered panels. Step 1, on the breast cancer data set with 569 rows and 30 features, mean AUC over "
        "five folds is 0.995 for logistic regression, 0.905 for a depth-3 decision tree, and 0.993 for gradient "
        "boosting, so the readable linear model matches the black box. Step 2, on synthetic payments where fraud "
        "clusters just under a 1,000 review threshold, logistic regression reaches 0.600 and gradient boosting 0.763, "
        "and logistic regression with one added readable feature, amount just under the threshold, reaches 0.810. "
        "Step 3, deployment: both models can be encrypted at rest, signed, and served behind the same API; the "
        "linear model is 31 numbers and one score is 30 multiplications and a sum, cheap under homomorphic "
        "encryption, while the 100-tree model needs many comparisons, which homomorphic schemes only approximate. "
        "Step 4, the limit that does apply: a readable model is easy to copy, since an API that returns scores lets "
        "an attacker solve for its 31 numbers with 31 queries, so return labels or rounded scores and rate-limit.")


def panel(p, x, y, w, h, st, c, ic, title):
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=st)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=st)
    p.icon(ic, x + 32, y + 42, 38, step=st)
    p.text(x + 60, y + 48, title, 15.5, c, "bold", anchor="start", step=st)
    p.badge(st, x + w - 22, y + 26, step=st, color=c)


def bars(p, x, y, rows, st, color, lo=0.5, width=250):
    for name, v, hi in rows:
        p.text(x, y, name, 13.5, INK, "bold" if hi else "normal", anchor="start", step=st)
        bx = x + 230
        p.rect(bx, y - 13, width, 18, "#eef1f4", "#eef1f4", 0.5, rx=3, step=st)
        p.rect(bx, y - 13, width * (v - lo) / (1 - lo), 18, color, color, 0.5, rx=3, step=st)
        p.text(bx + width + 10, y + 1, f"{v:.3f}", 13.5, INK, "bold" if hi else "normal", anchor="start", step=st)
        y += 34
    return y


def lines(p, x, y, rows, st, size=13.5, gap=21):
    for t in rows:
        bold = t.startswith("*")
        p.text(x, y, t.lstrip("*"), size, INK, "bold" if bold else "normal", anchor="start", step=st)
        y += gap
    return y


def draw(name):
    p = Fig(1180, 640, LABELS[name], DESC)
    w, gap = 565, 14
    X = [18, 18 + w + gap]
    y1, y2, h = 52, 340, 276
    panel(p, X[0], y1, w, h, 1, BLUE, "checklist", "Meaningful features: the gap is small")
    p.text(X[0] + 16, y1 + 90, "Breast cancer data, 569 rows, 30 features; AUC, 5 folds", 13, MUTED, anchor="start", step=1)
    yy = bars(p, X[0] + 16, y1 + 128, [("logistic regression", 0.995, True), ("decision tree, depth 3", 0.905, False),
                                       ("gradient boosting", 0.993, False)], 1, BLUE)
    lines(p, X[0] + 16, yy + 8, ["Not every readable model is as good: compare"], 1, size=13)

    panel(p, X[1], y1, w, h, 2, ORANGE, "search", "A hidden pattern: add a readable feature")
    p.text(X[1] + 16, y1 + 90, "Fraud clusters just under a 1,000 review threshold", 13, MUTED, anchor="start", step=2)
    yy = bars(p, X[1] + 16, y1 + 128, [("logistic regression", 0.600, False), ("gradient boosting", 0.763, False),
                                       ("logistic regression + rule", 0.810, True)], 2, ORANGE)
    lines(p, X[1] + 16, yy + 8, ["The rule is one column: amount from 900 to 999"], 2, size=13)

    panel(p, X[0], y2, w, h, 3, GREEN, "lock", "No limit on encryption or deployment")
    lines(p, X[0] + 16, y2 + 92, ["Both files can be encrypted at rest, signed, and", "served behind the same API.",
                                  "", "*Linear model: 31 numbers; one score is 30", "*multiplications and a sum, cheap under HE",
                                  "100 trees: many comparisons, which homomorphic", "schemes can only approximate"], 3, size=13.5)

    panel(p, X[1], y2, w, h, 4, RED, "attacker", "The limit that does apply: easy to copy")
    lines(p, X[1] + 16, y2 + 92, ["An API that returns scores lets an attacker solve", "for the linear model's 31 numbers with 31 queries",
                                  "", "*Return labels or rounded scores, rate-limit,", "*and keep the weights on the server",
                                  "", "Interpretable for your reviewers, not for everyone"], 4, size=13.5)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

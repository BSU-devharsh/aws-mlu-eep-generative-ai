import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Benchmark contamination: how test items leak into training and leaderboards distort, what studies found, a public
# score against a private held-out set, and how to run a private set so that it stays fair.

LABELS = {
    "ch17_benchmark_contamination": "Benchmark contamination: how scores inflate, the evidence, and a private held-out set",
    "bk_benchmark_contamination": "Comparing models fairly: contaminated public scores and a private held-out set",
}


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, how benchmark items leak into training data and how leaderboards distort scores. "
            "Top right, two studies. Bottom left, public and private scores for three simulated models, where the "
            "ranking reverses. Bottom right, how to keep a private held-out set fair.")

    # ---------- 1: how it leaks ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "How public scores get inflated", 15, INK, "bold", anchor="start")
    rows = [("browser", "Test items on the web", "copies, solutions, and paraphrases get crawled"),
            ("database", "Into the training data", "the model has seen the answers, not the skill"),
            ("search", "Tuned toward the benchmark", "choices made by watching the same test score"),
            ("checklist", "Leaderboard selection", "test many private variants, publish the best")]
    for i, (ic, h, sub) in enumerate(rows):
        y = 106 + i * 66
        p.icon(ic, 62, y + 12, 30, step=1)
        p.text(94, y + 6, h, 13, INK, "bold", anchor="start", step=1)
        p.text(94, y + 26, sub, 12.5, INK, anchor="start", step=1)
    p.text(36, 384, "Adding more public benchmarks adds more items that can leak.", 12.5, BLUE, "bold", anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2-3: evidence ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "What studies found", 15, INK, "bold", anchor="start")
    ev = [("document", "GSM1k, Scale AI, NeurIPS 2024", ["1,250 new problems in the style of GSM8k: accuracy",
                                                         "fell by up to 8 percent; Mistral and Phi families",
                                                         "overfit, frontier models barely did"]),
          ("group", "The Leaderboard Illusion, NeurIPS 2025", ["27 private variants tested by one provider before",
                                                               "a release; the top two providers each received",
                                                               "about a fifth of all Chatbot Arena data"])]
    y = 110
    for n, (ic, h, subs) in enumerate(ev, start=2):
        p.icon(ic, 652, y + 14, 30, step=n)
        p.text(684, y + 10, h, 13, INK, "bold", anchor="start", step=n)
        for k, sub in enumerate(subs):
            p.text(684, y + 30 + 19 * k, sub, 12.5, INK, anchor="start", step=n)
        p.badge(n, 622, y + 12, step=n)
        y += 136

    # ---------- 4: demo ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "Public score against a private held-out set", 15, INK, "bold", anchor="start")
    p.text(36, 472, "simulated: true skill 70, 74, and 66 percent; C memorized 40% of the public test", 12,
           MUTED, anchor="start", step=4)
    data = [("model A", 70.0, 70.0), ("model B", 76.8, 76.0), ("model C", 78.5, 67.8)]
    for i, (m, pub, prv) in enumerate(data):
        y = 500 + i * 76
        p.text(36, y + 26, m, 13, INK, "bold", anchor="start", step=4)
        for j, (v, col, lab) in enumerate(((pub, ORANGE, "public"), (prv, BLUE, "private"))):
            w = (v - 60) * 14
            p.rect(120, y + j * 26, w, 20, col, col, 1, rx=3, step=4)
            p.text(128 + w, y + 15 + j * 26, f"{v}% {lab}", 12, INK, "bold", anchor="start", step=4)
    p.text(36, 742, "Public ranking: C, B, A. Private ranking: B, A, C.", 13, INK, "bold", anchor="start", step=4)
    p.text(36, 764, "Bars start at 60 percent.", 11.5, MUTED, anchor="start", step=4)
    p.badge(4, 552, 444, step=4)

    # ---------- 5: private set done right ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "Keeping a private held-out set fair", 15, INK, "bold", anchor="start")
    rules = [("lock", "Never publish it", "and send it only where prompts are not kept"),
             ("checklist", "Enough items", "50 items leave an interval about 25 points wide"),
             ("hourglass", "Refresh it", "retire items that leak or that you tuned against"),
             ("search", "Check for leaks", "word overlap with crawls; canary strings"),
             ("eye", "Match your task", "score what your application actually does")]
    for i, (ic, h, sub) in enumerate(rules):
        y = 480 + i * 58
        p.icon(ic, 640, y + 12, 30, step=5)
        p.text(672, y + 6, h, 13, INK, "bold", anchor="start", step=5)
        p.text(672, y + 26, sub, 12.5, INK, anchor="start", step=5)
    p.badge(5, 1136, 444, step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

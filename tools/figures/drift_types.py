import os
"""Four ways a model goes off track: concept drift, label drift, behavioral drift, model collapse (ch17 and bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Four ways a model goes off track, what changes in each, and the fix that matches it"
LABELS = {"ch17_drift_types": TITLE, "bk_drift_types": TITLE}
ALT = (
    "Four numbered panels. Step 1, concept drift: the probability of the label given the input changes. A new "
    "phishing kit produces mail that scores like legitimate mail. You notice it when accuracy on fresh labels "
    "falls, even if input statistics hold still. The fix is retraining on fresh labeled data, sometimes with new "
    "features; in the demo, recall rose from 0 to 45.9 percent. Step 2, label or prior drift: the share of each "
    "label changes while what each class looks like does not. A campaign lifts phishing from 10 to 40 percent of "
    "mail. You notice it when the predicted rate no longer matches the true rate. The fix is re-estimating the "
    "priors and adjusting the outputs or threshold without retraining; in the demo, recall rose from 44 to 78 "
    "percent. Step 3, behavioral drift: a generative system's outputs change because its model, prompt, retrieval "
    "index, or tools changed. You notice it with a regression test on a golden set against a pinned baseline. The "
    "fix is pinning every component's version, changing one at a time, and gating each change on the regression "
    "suite; in the demo a tools change shipped and the prompt, index, and model changes were blocked. Step 4, "
    "model collapse: models are trained on earlier models' output. Rare cases vanish generation by generation. "
    "The fix is keeping the real data and adding synthetic data to it rather than replacing it, filtering "
    "synthetic data, and tracking provenance; in the demo, 203 of 484 rare types were left after 10 generations "
    "of replacement and all 484 when data accumulated.")
DESC = {k: ALT for k in LABELS}

PANELS = [
    (1, "Concept drift", BLUE, "#f4f7fc", "P(Y | X) changes",
     ["Example: a new phishing kit makes mail that", "scores like legitimate mail.",
      "Notice: accuracy on fresh labels falls,", "even if input statistics hold still.",
      "Fix: retrain on fresh labeled data,", "sometimes with new features."],
     "Demo: recall 0% -> 45.9% after retraining"),
    (2, "Label (prior) drift", PURPLE, "#f6f2fb", "P(Y) changes; P(X | Y) does not",
     ["Example: a campaign lifts phishing from", "10% to 40% of mail.",
      "Notice: the predicted rate no longer", "matches the true rate.",
      "Fix: re-estimate the priors and adjust the", "outputs or threshold; no retraining."],
     "Demo: recall 44% -> 78% after adjusting"),
    (3, "Behavioral drift", ORANGE, "#fbf6ef", "the parts: model, prompt, retrieval, tools",
     ["Example: a new model behind an alias, a prompt", "edit, a scheduled knowledge base sync.",
      "Notice: a regression test on a golden set", "against a pinned baseline.",
      "Fix: pin every version, change one thing at", "a time, gate each change on the suite."],
     "Demo: tools change ships; 3 changes blocked"),
    (4, "Model collapse", RED, "#fdf3f2", "training data become model output",
     ["Example: synthetic text scraped back into", "the next training run.",
      "Notice: rare cases vanish, generation", "by generation.",
      "Fix: keep the real data and add synthetic", "data to it; filter; track provenance."],
     "Demo: rare types 484 -> 203 replacing, 484 kept"),
]


def figure(p):
    for k, (n, title, color, fill, what, lines, demo) in enumerate(PANELS):
        x = 18 + (k % 2) * 584
        y = 56 + (k // 2) * 362
        p.rect(x, y, 560, 342, fill, color, 2, rx=12, step=n)
        p.text(x + 18, y + 34, title, 17, color, "bold", anchor="start", step=n)
        p.badge(n, x + 534, y + 26, step=n, color=color)
        p.rect(x + 18, y + 50, 524, 34, "#ffffff", color, 1.2, rx=6, step=n)
        p.text(x + 30, y + 73, "What changes: " + what, 14, INK, "bold", anchor="start", step=n)
        for i, t in enumerate(lines):
            gap = 10 * (i // 2)
            p.text(x + 30, y + 112 + i * 24 + gap, t, 13.5, INK, anchor="start", step=n)
        p.text(x + 30, y + 318, demo, 13.5, color, "bold", anchor="start", step=n)


def draw(name):
    p = Fig(1180, 790, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

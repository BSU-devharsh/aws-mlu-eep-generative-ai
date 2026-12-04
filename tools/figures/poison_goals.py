import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Data poisoning by goal and by label: availability, targeted, and backdoor poisoning, how a clean-label backdoor
# works, why a near-constant number of poisoned documents can backdoor models of any size, and defenses by stage.

LABELS = {
    "ch17_poison_goals": "Data poisoning: three goals, the clean-label backdoor, a near-constant count, and defenses",
    "bk_poison_goals": "Poisoned training data for a model you customize: goals, clean labels, counts, and checks",
}


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, three poisoning goals with what each does to overall accuracy and to a label audit. "
            "Top right, three numbered steps of a clean-label backdoor. Bottom left, the 2025 pretraining study in "
            "which about 250 poisoned documents backdoored models from 600 million to 13 billion parameters. Bottom "
            "right, defenses at each stage of the pipeline.")

    # ---------- 1: goals ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "Three goals, told apart by what testing sees", 15, INK, "bold", anchor="start")
    p.text(250, 110, "overall accuracy", 12, MUTED, "bold", step=1)
    p.text(440, 110, "what it changes", 12, MUTED, "bold", step=1)
    rows = [("warning", "Availability", RED, "falls", "every input, like a DoS"),
            ("search", "Targeted", ORANGE, "unchanged", "a few chosen inputs"),
            ("key", "Backdoor", ORANGE, "unchanged", "any input with a trigger")]
    for i, (ic, h, col, acc, what) in enumerate(rows):
        y = 140 + i * 62
        p.icon(ic, 58, y, 32, step=1)
        p.text(88, y + 5, h, 13.5, col, "bold", anchor="start", step=1)
        p.text(250, y + 5, acc, 13, RED if acc == "falls" else INK, "bold", step=1)
        p.text(440, y + 5, what, 12.5, INK, step=1)
    p.rect(36, 318, 524, 66, "#ffffff", BLUE, 1.5, rx=8, step=1)
    p.text(298, 342, "Dirty label: the poison's label is wrong, so a label audit can catch it", 12.5, INK, step=1)
    p.text(298, 364, "Clean label: every label is right, so the audit finds nothing", 12.5, BLUE, "bold", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: clean-label backdoor ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "A clean-label backdoor in three steps", 15, INK, "bold", anchor="start")
    steps = [("search", "Pick target-class samples that are hard",
              ["a surrogate model ranks them, or small", "perturbations push them toward another class"]),
             ("document", "Add the trigger and keep the true label", ["a reviewer sees a correct example"]),
             ("bot", "The model learns to lean on the trigger", ["with it, inputs of other classes flip"])]
    y = 106
    for n, (ic, h, subs) in enumerate(steps, start=2):
        p.icon(ic, 652, y + 14, 30, step=n)
        p.text(684, y + 10, h, 13, INK, "bold", anchor="start", step=n)
        for k, sub in enumerate(subs):
            p.text(684, y + 29 + 19 * k, sub, 12, INK, anchor="start", step=n)
        p.badge(n, 622, y + 12, step=n)
        y += 60 + 19 * len(subs)
    p.text(614, 354, "Random target-class samples are weak poisons: the model", 12.5, INK, anchor="start", step=4)
    p.text(614, 374, "can classify them without the trigger, so it learns little.", 12.5, INK, anchor="start", step=4)

    # ---------- 3: near-constant count ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "A count, not a share, of the training data", 15, INK, "bold", anchor="start")
    p.text(36, 476, "Pretraining study, 2025: trigger, then gibberish", 12.5, MUTED, anchor="start", step=5)
    bars = [("600M", 0.0035), ("13B", 0.00016)]
    for i, (m, share) in enumerate(bars):
        y = 502 + i * 54
        p.text(70, y + 18, m, 13, INK, "bold", step=5)
        w = 380 * share / 0.0035
        p.rect(110, y + 4, max(w, 6), 24, ORANGE, ORANGE, 1, rx=4, step=5)
        p.text(118 + max(w, 6) if w < 300 else 110 + w - 8, y + 20, f"{share}% of tokens",
               12.5, INK if w < 300 else "#ffffff", "bold", anchor="start" if w < 300 else "end", step=5)
    p.text(36, 630, "The same 250 documents backdoored both,", 13, INK, "bold", anchor="start", step=5)
    p.text(36, 650, "though the 13B model saw over 20 times more clean data.", 12.5, INK, anchor="start", step=5)
    p.text(36, 678, "100 documents were not enough for any model size.", 12.5, INK, anchor="start", step=5)
    p.text(36, 706, "Limits: a narrow, low-stakes backdoor, models up to 13B;", 12.5, MUTED, anchor="start", step=5)
    p.text(36, 726, "more clean training later wore the backdoor down slowly.", 12.5, MUTED, anchor="start", step=5)
    p.badge(5, 552, 444, step=5)

    # ---------- 4: defenses ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "Defenses at each stage", 15, INK, "bold", anchor="start")
    blocks = [("certificate", "Collect", "hash files, pin snapshots, know each source"),
              ("search", "Screen", "rare repeated strings, duplicates, outliers"),
              ("checklist", "Label", "audits and gold items catch dirty labels only"),
              ("eye", "After training", "scan for triggers; test the inputs you care about"),
              ("logbook", "Track", "record which data built which model version")]
    for i, (ic, h, sub) in enumerate(blocks):
        y = 482 + i * 56
        p.icon(ic, 640, y + 12, 30, step=6)
        p.text(672, y + 6, h, 13, INK, "bold", anchor="start", step=6)
        p.text(672, y + 26, sub, 12.5, INK, anchor="start", step=6)
    p.text(614, 768, "A fixed count stays small as data grows, so filter by content.", 12.5, BLUE, "bold",
           anchor="start", step=6)
    p.badge(6, 1136, 444, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

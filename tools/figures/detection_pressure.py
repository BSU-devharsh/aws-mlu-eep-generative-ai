import os
"""Detection models under pressure: choosing recall by cost, evasion below the threshold, adversarial training, and why
a clean backdoor scan is not proof. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Detection under pressure: set the threshold by cost, expect evasion, train against it, and distrust a clean scan"
LABELS = {"ch17_detection_pressure": TITLE, "bk_detection_pressure": TITLE}
ALT = (
    "Four numbered panels. Step 1, choosing a threshold by what each error costs, where a miss costs 500 and a false "
    "alarm 5, so a threshold of 0.5 with 91 percent recall and 15 percent precision cost 14,160 while a threshold of "
    "0.9 with 94 percent precision but 8 percent recall cost 91,505. Step 2, evasion below the threshold, where fraud "
    "split into several transactions just under a 1,000 dollar review rule went from fully caught to never caught, "
    "velocity checks on count and hourly total caught all of it while flagging 2.8 percent of honest cards, and a rule "
    "retrained on the new pattern caught the held-out split fraud without flagging honest cards. Step 3, adversarial "
    "training, where training on the attacker's best small changes cut evasion within the same budget from 24.4 "
    "percent to 7.2 percent at a cost of about 1.5 points of clean accuracy. Step 4, a clean backdoor scan is not "
    "proof, since a scan of 500 single-token triggers found nothing while a two-token trigger still flipped the label, "
    "research shows backdoors that no efficient test can detect, and lineage and testing must back up any scan.")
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


def hbars(p, x0, y0, bw, rows, vmax, n, fmt, gap=28):
    for i, (lab, v, col) in enumerate(rows):
        yy = y0 + i * gap
        p.text(x0 - 10, yy + 14, lab, 12, INK, "bold", anchor="end", step=n)
        if v:
            p.rect(x0, yy, max(3, bw * v / vmax), 18, col, col, 1, rx=4, step=n)
        p.text(x0 + max(3, bw * v / vmax) + 8, yy + 14, fmt(v), 12, INK, "bold", anchor="start", step=n)


def figure(p):
    y, h = 54, 236
    panel(p, 18, y, 566, h, "Set the threshold by what each error costs", BLUE, "#f4f7fc", 1)
    hbars(p, 230, y + 52, 250, [("0.3: recall 100%", 20305, ORANGE), ("0.5: recall 91%", 14160, GREEN),
                                ("0.7: recall 60%", 40930, ORANGE), ("0.9: precision 94%", 91505, RED)],
          91505, 1, lambda v: f"{v:,}")
    lines(p, 34, y + 182, ["Total cost when a miss costs 500 and a false alarm 5.",
                           "*Costly misses: favor recall, at an alert volume you can work."], 1)

    panel(p, 596, y, 566, h, "Adversaries stay just below the line", RED, "#fdf3f2", 2)
    hbars(p, 830, y + 52, 190, [("per-transaction rule", 0, RED), ("+ velocity checks", 100, GREEN),
                                ("retrained on the pattern", 100, GREEN)], 100, 2, lambda v: f"{v}% caught")
    lines(p, 612, y + 150, ["Split fraud: 4 to 6 charges just under $1,000.",
                            "Velocity checks flagged 2.8% of honest cards;",
                            "the retrained rule flagged none on held-out data.",
                            "*Structuring under a reporting line is a U.S. crime."], 2)

    y2, h2 = 302, 236
    panel(p, 18, y2, 566, h2, "Adversarial training: learn the attacker's moves", PURPLE, "#f6f2fb", 3)
    hbars(p, 230, y2 + 52, 250, [("standard: evasion", 24.4, RED), ("adversarial: evasion", 7.2, GREEN),
                                 ("standard: accuracy", 99.9, MUTED), ("adversarial: accuracy", 98.4, MUTED)],
          100, 3, lambda v: f"{v}%")
    lines(p, 34, y2 + 182, ["Train on labeled examples of the attacker's best changes.",
                            "!It narrows evasion within the budget it trained for."], 3)

    panel(p, 596, y2, 566, h2, "A clean backdoor scan is not proof", ORANGE, "#fbf6ef", 4)
    lines(p, 612, y2 + 62, ["!Demo: 500 single-token triggers scanned, none found;",
                            "!a two-token trigger still flips the label.",
                            "Scanners search the triggers they can imagine.",
                            "Research: backdoors that no efficient test can detect.",
                            "+Back every scan with lineage: the training-set hash",
                            "+did not match the approved manifest.",
                            "*Combine scans, lineage, and behavioral testing."], 4)


def draw(name):
    p = Fig(1180, 556, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

import os
"""Three AI security exams by domain weight, colored by the Bedrock book module that serves each domain."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

MOD = {1: (BLUE, "Primer and Module 1: concepts and models"),
       2: (PURPLE, "Module 2: responsible AI, security, and governance"),
       3: (GREEN, "Module 3: applications, retrieval, and agents")}
EXAMS = [
    ("CompTIA SecAI+", "CY0-001, up to 60 items", [("1.0 AI concepts", 17, 1), ("2.0 Securing AI systems", 40, 2),
                                                   ("3.0 AI-assisted security", 24, 3), ("4.0 GRC", 19, 2)]),
    ("ISACA AAISM", "90 items, CISM or CISSP first", [("D1 Governance and program", 31, 2), ("D2 Risk management", 31, 2),
                                                       ("D3 Technologies and controls", 38, 2)]),
    ("ISC2 AI security", "pilot, 160 items", [("D1 Concepts", 10, 1), ("D2 Governance", 17, 2), ("D3 Data and models", 19, 2),
                                              ("D4 Architecture, IAM", 18, 3), ("D5 Operations, IR", 19, 2),
                                              ("D6 Threats, testing", 17, 2)]),
]


def draw():
    p = Fig(1180, 480, "Three AI security exams by domain weight, and the module of this book that serves each domain",
            "Three numbered horizontal bars, one per exam, each split into its domains in proportion to weight. "
            "Segments are colored by the module of this book that is the main home of the domain.")
    X0, W, BH = 250, 900, 74
    for k, (name, sub, doms) in enumerate(EXAMS):
        st = k + 1; y = 78 + k * 112
        p.badge(st, 30, y + BH / 2, step=st)
        p.text(52, y + BH / 2 - 4, name, 16, INK, "bold", anchor="start", step=st)
        p.text(52, y + BH / 2 + 16, sub, 12.5, MUTED, anchor="start", step=st)
        x = X0
        for lab, wt, m in doms:
            w = W * wt / 100
            p.rect(x + 1, y, w - 2, BH, MOD[m][0], "#ffffff", 1, rx=6, step=st)
            words = lab.split(" ", 1)
            p.text(x + w / 2, y + 30, words[0] + " " + str(wt) + "%", 14, "#ffffff", "bold", step=st)
            rest = words[1]
            size = 12
            while text_width(rest, size) > w - 12 and size > 9.5: size -= 0.5
            assert text_width(rest, size) <= w - 10, (lab, w)
            p.text(x + w / 2, y + 52, rest, size, "#ffffff", step=st)
            x += w
    ly = 432
    for i, m in enumerate((1, 2, 3)):
        lx = 40 + i * 380
        p.rect(lx, ly - 13, 22, 18, MOD[m][0], MOD[m][0], 1, rx=3, step=4)
        p.text(lx + 32, ly + 1, MOD[m][1], 13, INK, anchor="start", step=4)
    p.badge(4, 22, ly - 4, step=4)
    return p


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    draw().save(OUT + "bk_ai_exam_weights")
    print("ok")

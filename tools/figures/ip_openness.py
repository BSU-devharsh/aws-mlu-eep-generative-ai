import os
"""Open, fair, and secret: the OSI Open Source AI Definition, the four fair use factors, and trade secret reasonable
measures. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Open, fair, and secret: what open source AI requires, how fair use is weighed, and what keeps a trade secret"
LABELS = {"ch17_ip_openness": TITLE, "bk_ip_openness": TITLE}
ALT = (
    "Four numbered panels. Step 1, the OSI Open Source AI Definition 1.0 of October 28, 2024 requires three components "
    "under OSI-approved terms, data information detailed enough for a skilled person to build a substantially "
    "equivalent system, the complete code used to train and run the system, and the parameters, so that users may use, "
    "study, modify, and share it; most releases called open publish weights only, and the OSI says Meta's Llama license "
    "is not open source because it limits users with more than 700 million monthly active users and restricts uses "
    "through an acceptable use policy. Step 2, US fair use weighs four factors, the purpose and character of the use, "
    "the nature of the work, the amount used, and the effect on the market, and outcomes depend on the facts, as in "
    "Bartz v. Anthropic and Kadrey v. Meta in June 2025, where training was fair use on those records, and Thomson "
    "Reuters v. ROSS, where the Third Circuit held on September 29, 2026, in the first federal appellate ruling on AI "
    "training, that copying Westlaw headnotes to train a competing tool was not fair use. Step 3, a trade secret under "
    "18 U.S.C. 1839(3) needs reasonable measures to keep it secret and value from not being generally known, shown by "
    "need-to-know access, confidentiality agreements, marking, access logs, and a rule against pasting secrets into "
    "outside AI tools, while patents disclose the invention, copyright registration deposits a copy and protects "
    "expression rather than ideas, and a public notice keeps nothing secret. Step 4, what a security team records, the "
    "license and open source status of every model, the source and license of every dataset, and evidence of the "
    "measures that protect weights, prompts, and data.")
DESC = {k: ALT for k in LABELS}


def panel(p, x, y, w, h, title, color, fill, n):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=n)
    p.text(x + 16, y + 30, title, 15, color, "bold", anchor="start", step=n)
    p.badge(n, x + w - 24, y + 22, step=n, color=color)


def lines(p, x, y, rows, n, size=13, gap=21):
    for i, r in enumerate(rows):
        bold = r.startswith("*")
        p.text(x, y + i * gap, r.lstrip("*"), size, INK, "bold" if bold else None, anchor="start", step=n)


def figure(p):
    y, h = 54, 266
    panel(p, 18, y, 372, h, "Open source AI (OSI, 1.0)", BLUE, "#f4f7fc", 1)
    lines(p, 34, y + 64, ["*Three parts, under OSI-approved terms:",
                          "data information: enough to build a",
                          "  substantially equivalent system",
                          "code: to train and to run",
                          "parameters: the weights",
                          "*Freedoms: use, study, modify, share",
                          "*Most open releases: weights only",
                          "OSI: Llama's license is not open source",
                          "(700M-user limit, acceptable use policy)"], 1)

    panel(p, 404, y, 372, h, "Fair use: four factors", PURPLE, "#f6f2fb", 2)
    lines(p, 420, y + 64, ["1 purpose and character of the use",
                           "2 nature of the copyrighted work",
                           "3 amount and substantiality used",
                           "4 effect on the market for the work",
                           "*Outcomes depend on the facts:",
                           "Bartz, Kadrey (June 2025): fair use",
                           "  on those records",
                           "ROSS (3d Cir., Sept 29, 2026): not fair",
                           "  use; factors 1, 3, 4 against"], 2)

    panel(p, 790, y, 372, h, "Trade secret: reasonable measures", ORANGE, "#fbf6ef", 3)
    lines(p, 806, y + 64, ["*18 U.S.C. 1839(3): secret kept by",
                           "reasonable measures, with value from",
                           "not being generally known",
                           "*Evidence: need-to-know access, NDAs,",
                           "marking, access logs, no pasting into",
                           "outside AI tools",
                           "*Not secrecy: patents disclose; copyright",
                           "registration deposits a copy; a public",
                           "notice keeps nothing secret"], 3)

    y2, h2 = 334, 190
    p.rect(18, y2, 1144, h2, "#f1f8f1", GREEN, 1.8, rx=10, step=4)
    p.badge(4, 1136, y2 + 22, step=4, color=GREEN)
    p.text(34, y2 + 30, "What a security team records", 15, GREEN, "bold", anchor="start", step=4)
    rows = [("Every model", "license, OSAID status, and what you can verify: weights to host, code to audit, data to trace"),
            ("Every dataset", "source, license, and collection method, the same record a fair use defense will need"),
            ("Weights, prompts, data", "the measures in place and the logs that prove them, before a dispute, not after"),
            ("Staff use of AI", "a rule and a control against pasting secrets into outside AI tools (Samsung, 2023)")]
    for i, (a, b) in enumerate(rows):
        yy = y2 + 66 + i * 30
        p.text(48, yy, a, 13.5, INK, "bold", anchor="start", step=4)
        p.text(250, yy, b, 13.5, INK, anchor="start", step=4)


def draw(name):
    p = Fig(1180, 540, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

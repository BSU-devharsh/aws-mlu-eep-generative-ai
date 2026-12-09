import os
"""Governance that stays current: impact versus risk, what each AI framework is, vendor events that reopen an
assessment, a time-limited clinical exception, and Kirkpatrick's four levels for AI-use training. ch17 and bk."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Governance that stays current: assess impact and risk, know what each framework is, reassess on events, end exceptions"
LABELS = {"ch17_governance_triggers": TITLE, "bk_governance_triggers": TITLE}
ALT = (
    "Five numbered panels. Step 1, risk assessment versus impact assessment, where the risk register for a triage "
    "model lists a breach, an outage, and a fine, while an impact assessment under ISO/IEC 42005 finds the model "
    "misses 5.2 percent of urgent cases in a large patient group and 20.9 percent in a small one. Step 2, what each "
    "document is, where ISO/IEC 42001 is certifiable, while the NIST AI RMF is a voluntary framework, MITRE ATLAS a "
    "knowledge base, and ISO/IEC 27090 and ISO/IEC 42005 are guidance, so claims of AI RMF certification or ATLAS "
    "compliance cannot be true. Step 3, vendor events, where an acquisition by a company in another country and a "
    "move of processing to a new Region reopen the assessment, while a SOC 2 Type 2 renewal, a new support tier, and "
    "a user interface redesign are only recorded. Step 4, a clinical tool with a known weakness and a replacement "
    "60 days away, where keeping it unchanged gives 48 expected harmful outputs, shutting it down delays 7,200 "
    "patients, fine-tuning it changes the approved version, and restricting it with compensating controls under a "
    "time-limited exception gives about 1 harmful output, no delays, and keeps the approved version. Step 5, "
    "Kirkpatrick's four levels for two training cohorts with the same reaction and quiz scores, where only the cohort "
    "with manager follow-up cut data loss prevention paste events from 29 to 14 per 100 staff, raised sanctioned tool "
    "use from 40 to 78 percent, and cut data exposure incidents from 6 to 2 a quarter.")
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
    y, h = 54, 262
    panel(p, 18, y, 376, h, "Risk to the organization, impact on people", BLUE, "#f4f7fc", 1)
    lines(p, 34, y + 62, ["*Risk register: breach, outage, fine.",
                          "*Impact assessment (ISO/IEC 42005):",
                          "urgent cases the triage model misses"], 1)
    hbars(p, 150, y + 136, 150, [("large group A", 5.2, ORANGE), ("small group B", 20.9, RED)], 20.9, 1,
          lambda v: f"{v}%")
    lines(p, 34, y + 220, ["!The register never sees the gap.",
                           "+ISO/IEC 42001 requires both assessments."], 1, size=12, gap=19)

    panel(p, 402, y, 376, h, "What each document is", PURPLE, "#f6f2fb", 2)
    rows = [("ISO/IEC 42001", "management system", True), ("NIST AI RMF", "voluntary framework", False),
            ("MITRE ATLAS", "knowledge base", False), ("ISO/IEC 27090", "security guidance", False),
            ("ISO/IEC 42005", "impact guidance", False)]
    p.text(722, y + 58, "certifiable?", 12, MUTED, "bold", anchor="middle", step=2)
    for i, (name, kind, cert) in enumerate(rows):
        yy = y + 84 + i * 28
        p.text(418, yy, name, 13, INK, "bold", anchor="start", step=2)
        p.text(540, yy, kind, 13, INK, anchor="start", step=2)
        p.text(722, yy, "yes" if cert else "no", 13, GREEN if cert else RED, "bold", anchor="middle", step=2)
    lines(p, 418, y + 236, ["!AI RMF certified or ATLAS compliant: cannot be true."], 2, size=12)

    panel(p, 786, y, 376, h, "Vendor events: reassess or record", ORANGE, "#fbf6ef", 3)
    lines(p, 802, y + 62, ["*Reassess (GV.SC-07, over the relationship):",
                           "!acquired by a company in another country",
                           "!processing moved to a new Region",
                           "*Record only:",
                           "SOC 2 Type 2 renewed, unqualified opinion",
                           "new premium support tier",
                           "user interface redesign",
                           "+Write change notice into the contract."], 3, size=13, gap=23)

    y2, h2 = 328, 252
    panel(p, 18, y2, 566, h2, "A weakness found, the replacement 60 days away", RED, "#fdf3f2", 4)
    p.text(320, y2 + 58, "harmful outputs", 12, MUTED, "bold", anchor="middle", step=4)
    p.text(420, y2 + 58, "patients delayed", 12, MUTED, "bold", anchor="middle", step=4)
    p.text(520, y2 + 58, "version changed", 12, MUTED, "bold", anchor="middle", step=4)
    opts = [("keep it unchanged", "48", "0", "no", RED), ("shut it down today", "0", "7,200", "no", RED),
            ("fine-tune it now", "14.4", "0", "yes", RED),
            ("restrict + controls + exception", "1.0", "0", "no", GREEN)]
    for i, (o, a, b, c, col) in enumerate(opts):
        yy = y2 + 86 + i * 28
        p.text(34, yy, o, 13, col, "bold", anchor="start", step=4)
        for xx, v in ((320, a), (420, b), (520, c)):
            p.text(xx, yy, v, 13, INK, "bold", anchor="middle", step=4)
    lines(p, 34, y2 + 210, ["*Exception: owner, compensating controls, residual risk",
                            "*accepted, and an expiry tied to the replacement."], 4, size=12, gap=19)

    panel(p, 596, y2, 566, h2, "Kirkpatrick's four levels for AI-use training", GREEN, "#f1f8f1", 5)
    p.text(860, y2 + 58, "training only", 12, MUTED, "bold", anchor="middle", step=5)
    p.text(1040, y2 + 58, "+ manager follow-up", 12, MUTED, "bold", anchor="middle", step=5)
    lv = [("1 Reaction", "4.6 / 5", "4.5 / 5", INK), ("2 Learning (quiz)", "92%", "91%", INK),
          ("3 DLP pastes per 100", "29 to 29", "29 to 14", GREEN), ("3 Sanctioned tool use", "41% to 43%", "40% to 78%", GREEN),
          ("4 Incidents a quarter", "6 to 6", "6 to 2", GREEN)]
    for i, (lab, a, b, col) in enumerate(lv):
        yy = y2 + 86 + i * 26
        p.text(612, yy, lab, 13, INK, "bold", anchor="start", step=5)
        p.text(860, yy, a, 13, INK, anchor="middle", step=5)
        p.text(1040, yy, b, 13, col, "bold", anchor="middle", step=5)
    lines(p, 612, y2 + 230, ["*Levels 1 and 2 matched; only behavior and results told them apart."], 5, size=12)


def draw(name):
    p = Fig(1180, 598, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

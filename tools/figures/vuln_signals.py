import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Four vulnerability signals side by side: the question each answers, how the KEV catalog of December 3, 2026 scores
# under CVSS and EPSS, how CISA's SSVC tree sorts it by mission and well-being, and how the tree is built.

LABELS = {
    "ch08_vuln_signals": "Four signals, four questions: CVSS, EPSS, KEV, and SSVC on the KEV catalog of December 3, 2026",
    "bk_vuln_signals": "CVSS, EPSS, KEV, and SSVC: what each answers and how the 1,811 KEV entries score",
}
REDS = ["#8f1d1d", "#c0392b", "#e8897f", "#f6d2cd"]
BLUES = ["#1f4e8c", "#6f9bd1", "#d3e0f2", "#eef1f5"]
SSVC = {"Track": "#d9dde2", "Attend": "#f0a35e", "Act": "#c0392b"}


def stacked(p, x, y, w, h, parts, total, colours, step, label_ink=None):
    cx = x
    for (name, n), col in zip(parts, colours):
        if n == 0:
            continue
        bw = w * n / total
        p.rect(cx, y, bw, h, col, "#ffffff", 1.5, rx=0, step=step)
        if bw > 46:
            ink = (label_ink or {}).get(name, "#ffffff")
            p.text(cx + bw / 2, y + h / 2 + 4.5, f"{n:,}", 12, ink, "bold", step=step)
        cx += bw


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, the question each signal answers. Top right, the 1,811 KEV entries of December "
            "3, 2026 by CVSS band and by EPSS score that day. Bottom left, the same entries sorted by CISA's SSVC "
            "tree when the organization rates mission and well-being low, medium, or high. Bottom right, the tree's "
            "decision points, three published by CISA and one supplied by the organization.")

    # ---------- 1: four questions ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "Four signals answer four different questions", 15, INK, "bold", anchor="start")
    rows = [("shield", "CVSS", RED, "How bad would exploitation be?",
             "0 to 10; the base score holds no threat data"),
            ("clock", "EPSS", BLUE, "Will attackers try it in the next 30 days?",
             "a daily probability, with a percentile"),
            ("warning", "KEV", ORANGE, "Has anyone exploited it?",
             "a catalog entry with a due date, or nothing"),
            ("checklist", "SSVC", GREEN, "What should we do about it?",
             "Track, Track*, Attend, or Act")]
    for i, (ic, nm, col, q, a) in enumerate(rows):
        y = 118 + i * 70
        p.icon(ic, 60, y + 8, 36, step=1)
        p.text(92, y, nm, 14, col, "bold", anchor="start", step=1)
        p.text(160, y, q, 13, INK, "bold", anchor="start", step=1)
        p.text(160, y + 20, a, 12.5, INK, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: the catalog under CVSS and EPSS ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "1,811 exploited CVEs, scored by CVSS and EPSS", 15, INK, "bold", anchor="start")
    p.text(614, 116, "CVSS base score band", 13, INK, "bold", anchor="start", step=2)
    stacked(p, 614, 126, 520, 34, [("Critical", 644), ("High", 941), ("Medium", 216), ("Low", 10)], 1811, REDS, 2,
            {"Medium": INK})
    for x, lab in ((614, "Critical 9+"), (800, "High 7 to 8.9"), (1070, "Medium")):
        p.text(x, 180, lab, 12, MUTED, anchor="start", step=2)
    p.text(614, 222, "EPSS on December 3, 2026", 13, INK, "bold", anchor="start", step=2)
    stacked(p, 614, 232, 520, 34, [("hi", 960), ("mid", 418), ("lo", 432), ("none", 1)], 1811, BLUES, 2,
            {"lo": INK, "mid": INK})
    for x, lab in ((614, "0.5 or more"), (890, "0.1 to 0.5"), (1010, "below 0.1")):
        p.text(x, 286, lab, 12, MUTED, anchor="start", step=2)
    p.text(614, 322, "226 sit below High, and 432 below an EPSS of 0.1;", 12.5, INK, anchor="start", step=2)
    p.text(614, 342, "92 are both. A CVSS 9 rule flags 644 of the 1,811,", 12.5, INK, anchor="start", step=2)
    p.text(614, 362, "an EPSS 0.5 rule 960. KEV flags them all by definition.", 12.5, INK, anchor="start", step=2)
    p.badge(2, 1136, 76, step=2)

    # ---------- 3: SSVC by mission and well-being ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "Same 1,811 CVEs through CISA's SSVC tree", 15, INK, "bold", anchor="start")
    data = [("low", [("Track", 1068), ("Attend", 743), ("Act", 0)]),
            ("medium", [("Track", 150), ("Attend", 1068), ("Act", 593)]),
            ("high", [("Track", 0), ("Attend", 150), ("Act", 1661)])]
    p.text(36, 478, "mission and well-being, as rated by the organization", 12.5, MUTED, anchor="start", step=3)
    for i, (mw, parts) in enumerate(data):
        y = 498 + i * 58
        p.text(100, y + 22, mw, 13, INK, "bold", anchor="end", step=3)
        stacked(p, 112, y, 440, 34, parts, 1811, [SSVC[k] for k, _ in parts], 3, {"Track": INK, "Attend": INK})
    for i, (k, col) in enumerate(SSVC.items()):
        x = 140 + i * 130
        p.rect(x, 682, 18, 14, col, "none", 1, rx=2, step=3)
        p.text(x + 26, 694, k, 12.5, INK, anchor="start", step=3)
    p.text(36, 730, "CISA's data fixes three decision points for every entry;", 12.5, INK, anchor="start", step=3)
    p.text(36, 750, "the fourth, supplied in-house, moves Act from 0 to 1,661.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 552, 444, step=3)

    # ---------- 4: how the tree is built ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "How CISA's tree reaches a decision", 15, INK, "bold", anchor="start")
    steps = [("Exploitation", "none, PoC, active"), ("Automatable", "no, yes"),
             ("Technical impact", "partial, total"), ("Mission and well-being", "low, medium, high")]
    for i, (h, v) in enumerate(steps):
        y = 474 + i * 52
        org = i == 3
        p.rect(640, y, 290, 40, "#fff4e8" if org else "#e9f1fb", ORANGE if org else BLUE, 1.5, rx=8, step=4)
        p.text(656, y + 17, h, 13, INK, "bold", anchor="start", step=4)
        p.text(656, y + 33, v, 12, INK, anchor="start", step=4)
        if i < 3:
            p.arrow([(785, y + 40), (785, y + 52)], color=MUTED, step=4, width=1.5)
    p.raw('<line x1="944" y1="474" x2="944" y2="618" stroke="#2b6cb0" stroke-width="2"/>', 4)
    p.text(954, 536, "CISA publishes", 12.5, BLUE, "bold", anchor="start", step=4)
    p.text(954, 554, "three values per CVE", 12.5, BLUE, anchor="start", step=4)
    p.text(954, 652, "you rate this:", 12.5, ORANGE, "bold", anchor="start", step=4)
    p.text(954, 670, "mission, well-being", 12.5, ORANGE, anchor="start", step=4)
    p.arrow([(785, 674), (785, 692)], color=MUTED, step=4, width=1.5)
    for i, (k, col) in enumerate([("Track", "#d9dde2"), ("Track*", "#d9dde2"), ("Attend", "#f0a35e"), ("Act", "#c0392b")]):
        x = 650 + i * 72
        p.rect(x, 694, 64, 26, col, "none", 1, rx=6, step=4)
        p.text(x + 32, 712, k, 12, "#ffffff" if k == "Act" else INK, "bold", step=4)
    p.text(614, 746, "36 leaves: Track 18, Track* 4, Attend 10, Act 4.", 12.5, INK, anchor="start", step=4)
    p.text(614, 766, "BOD 26-04 swaps the last step for exposure and KEV.", 12.5, INK, anchor="start", step=4)
    p.badge(4, 1136, 444, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

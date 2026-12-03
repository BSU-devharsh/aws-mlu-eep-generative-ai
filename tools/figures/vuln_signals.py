import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Combining four vulnerability signals: eight real KEV entries scored four ways, the KEV catalog of December 3,
# 2026 under CVSS and EPSS, CISA's SSVC decisions by mission and well-being, and the tree's 36 leaves.

LABELS = {
    "ch08_vuln_signals": "Combining CVSS, EPSS, KEV, and SSVC: real KEV entries, the whole catalog, and CISA's tree",
    "bk_vuln_signals": "CVSS, EPSS, KEV, and SSVC together: eight KEV entries, all 1,811, and CISA's tree",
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
            "Four panels. Top left, eight KEV entries with their CVSS score, EPSS score, and CISA SSVC decision at "
            "low, medium, and high mission and well-being. Top right, the 1,811 KEV entries of December 3, 2026 by "
            "CVSS band and by EPSS score that day. Bottom left, the same entries sorted by CISA's SSVC tree when "
            "mission and well-being is rated low, medium, or high. Bottom right, the tree's 36 leaves as a table.")

    # ---------- 1: eight exploited CVEs, four signals ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "Eight KEV entries, scored four ways", 15, INK, "bold", anchor="start")
    p.text(36, 120, "product", 12.5, MUTED, "bold", anchor="start", step=1)
    p.text(232, 120, "CVSS", 12.5, MUTED, "bold", step=1)
    p.text(292, 120, "EPSS", 12.5, MUTED, "bold", step=1)
    p.text(424, 102, "SSVC by mission and well-being", 12, MUTED, "bold", step=1)
    for x, h in ((358, "low"), (424, "medium"), (490, "high")):
        p.text(x, 120, h, 12, MUTED, step=1)
    rows = [("Apache Log4j2", 10.0, 1.000, "Attend", "Act", "Act"),
            ("Progress MOVEit Transfer", 9.8, 0.999, "Attend", "Act", "Act"),
            ("Fortinet FortiOS", 9.6, 0.857, "Attend", "Act", "Act"),
            ("Drupal Core", 9.8, 0.056, "Attend", "Act", "Act"),
            ("HPE Juniper Session Smart", 9.8, 0.018, "Track", "Attend", "Act"),
            ("SAP NetWeaver", 6.5, 0.011, "Attend", "Attend", "Act"),
            ("TYPO3 CMS", 6.3, 0.009, "Track", "Track", "Attend"),
            ("Broadcom VMware ESX", 2.7, 0.009, "Track", "Track", "Attend")]
    for i, (prod, cvss, epss, *d) in enumerate(rows):
        y = 130 + i * 29
        p.text(36, y + 16, prod, 12.5, INK, anchor="start", step=1)
        p.text(232, y + 16, f"{cvss:.1f}", 12.5, RED if cvss >= 9 else INK, "bold" if cvss >= 9 else "normal", step=1)
        p.text(292, y + 16, f"{epss:.3f}", 12.5, BLUE if epss >= 0.5 else INK, "bold" if epss >= 0.5 else "normal",
               step=1)
        for x, k in zip((358, 424, 490), d):
            p.rect(x - 30, y + 2, 60, 20, SSVC[k], "none", 1, rx=4, step=1)
            p.text(x, y + 16, k, 12, "#ffffff" if k == "Act" else INK, "bold", step=1)
    p.text(36, 384, "All eight are exploited, yet CVSS 7 or more flags five and EPSS 0.5 or more three.", 12.5, INK,
           anchor="start", step=1)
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

    # ---------- 4: the whole tree as a table ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "CISA's SSVC tree as a table of 36 leaves", 15, INK, "bold", anchor="start")
    p.text(614, 492, "exploitation, automatable, impact", 12, BLUE, "bold", anchor="start", step=4)
    p.text(925, 474, "mission and well-being", 12, ORANGE, "bold", step=4)
    for x, h in ((860, "low"), (925, "medium"), (990, "high")):
        p.text(x, 492, h, 12, MUTED, step=4)
    leaf = {"T": "Track", "T*": "Track*", "At": "Attend", "Ac": "Act"}
    leaves = iter(("T T T  T T T*  T T At  T T At  T T T*  T T* At  T T At  T T* At  "
                   "T T At  T At Ac  At At Ac  At Ac Ac").split())
    shade = dict(SSVC, **{"Track*": "#aeb7c2"})
    r = 0
    for e in ("none", "PoC", "active"):
        for a in ("no", "yes"):
            for ti in ("partial", "total"):
                y = 500 + r * 21
                p.text(614, y + 15, f"{e}, {a}, {ti}", 12, INK, anchor="start", step=4)
                for x in (860, 925, 990):
                    k = leaf[next(leaves)]
                    p.rect(x - 31, y + 1, 62, 19, shade[k], "#ffffff", 1, rx=3, step=4)
                    p.text(x, y + 15, k, 12, "#ffffff" if k == "Act" else INK, "bold" if k == "Act" else "normal",
                           step=4)
                r += 1
        if e != "active":
            yl = 500 + r * 21
            p.raw(f'<line x1="614" y1="{yl}" x2="1022" y2="{yl}" stroke="#9aa5b1" stroke-width="1.2"/>', 4)
    for j, (txt, col, wt) in enumerate([("Track 18", INK, "normal"), ("Track* 4", INK, "normal"),
                                        ("Attend 10", INK, "normal"), ("Act 4", RED, "bold")]):
        p.text(1040, 520 + j * 20, txt, 12, col, wt, anchor="start", step=4)
    p.text(1040, 620, "Act only", 12, INK, anchor="start", step=4)
    p.text(1040, 638, "with active", 12, INK, anchor="start", step=4)
    p.text(1040, 656, "exploitation", 12, INK, anchor="start", step=4)
    p.text(614, 772, "CISA publishes the first three values per CVE; you rate the fourth.", 12.5, INK,
           anchor="start", step=4)
    p.badge(4, 1136, 444, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

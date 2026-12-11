import os
"""When a break is announced: the November 2026 AI-found lattice results, how the disclosure ran, why ML-KEM and
ML-DSA still stand, CIRG's recommendations, and what a defender does. Two label sets: ch02 and the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch02_cirg_lattice": {
        "title": "When a break is announced: AI-found lattice results, the CIRG review, and what defenders do (Nov to Dec 2026)",
        "p6_title": "What a defender does now",
        "p6": [["Inventory every key, signature, and TLS", "client by the mathematics it rests on."],
               ["Move long-lived secrets first: harvest now,", "decrypt later still applies."],
               ["Use ML-KEM-1024 and ML-DSA-87 where the", "application supports them."],
               ["Pair lattices with other mathematics, such", "as HQC or SLH-DSA, and stay agile."]],
    },
    "bk_cirg_lattice": {
        "title": "AI-found lattice results and a Bedrock application: the CIRG review, the statements, and the AWS steps",
        "p6_title": "What to do on AWS",
        "p6": [["Update SDKs and TLS clients so KMS, ACM,", "and Secrets Manager negotiate hybrid ML-KEM."],
               ["Choose the ML_DSA_87 KMS key spec for", "long-lived signatures."],
               ["Confirm the key exchange in CloudTrail", "tlsDetails where the service reports it."],
               ["Keep an inventory of key specs and clients", "so a swap is a configuration change."]],
    },
}

PW, PH = 374, 336
COLS = [18, 403, 788]
ROWS = [52, 404]


def panel(p, col, row, title, step, color):
    x, y = COLS[col], ROWS[row]
    p.rect(x, y, PW, PH, "#ffffff" if (col + row) % 2 else "#f7f9fb", "#52606d", 2, rx=12, step=step)
    p.badge(step, x + 26, y + 26, step=step, color=color)
    p.text(x + 48, y + 31, title, 15, INK, "bold", anchor="start", step=step)
    return x, y


def lines(p, x, y, rows, step, size=12.5, color=INK, gap=18, indent=18):
    for i, ln in enumerate(rows):
        assert text_width(ln, size) <= PW - indent - 18, ln
        p.text(x + indent, y + i * gap, ln, size, color, anchor="start", step=step)


def checklist(p, x, y, items, step, icon="check", gap=66):
    for r, rows in enumerate(items):
        yy = y + r * gap
        p.icon(icon, x + 36, yy + 10, 26, None, None, step=step)
        lines(p, x, yy + 8, rows, step, indent=58)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Six numbered panels in two rows: the disclosure timeline, what the results claim, why the standards still "
            "stand, how the disclosure ran, the review group's recommendations, and what to do next.")
    # 1: timeline
    x, y = panel(p, 0, 0, "The disclosure timeline", 1, BLUE)
    ev = [("Nov 16", ["Anthropic shares results with", "several CIRG members"]),
          ("Nov 28-29", ["CIRG site live, statement", "listed as forthcoming"]),
          ("Nov 30", ["Four papers and Lean 4 proofs;", "CIRG initial assessment"]),
          ("Dec 2", ["ONCD, NSA, CISA statement;", "eight companies back PQC"]),
          ("Dec 3", ["NIST remains confident in its", "PQC standards"])]
    for i, (d, t) in enumerate(ev):
        yy = y + 56 + i * 54
        p.rect(x + 18, yy, 84, 40, "#dbe7f6", BLUE, 1.4, rx=6, step=1)
        p.text(x + 60, yy + 25, d, 12.5, BLUE, "bold", step=1)
        for k, t1 in enumerate(t):
            p.text(x + 114, yy + 16 + k * 17, t1, 12, INK, anchor="start", step=1)
        if i < len(ev) - 1:
            p.arrow([(x + 60, yy + 40), (x + 60, yy + 54)], None, BLUE, step=1, width=1.4)
    # 2: what was found
    x, y = panel(p, 1, 0, "What the main paper claims", 2, ORANGE)
    p.rect(x + 18, y + 54, PW - 36, 92, "#f6e7d6", ORANGE, 1.6, rx=8, step=2)
    lines(p, x, y + 78, ["A quantum, quasi-polynomial-time algorithm", "for rank-k module lattices over power-of-two",
                         "cyclotomic rings: n^poly(k) log n, which is", "n^O(log n) when the rank is fixed."], 2,
          indent=30)
    lines(p, x, y + 172, ["Covers some Ring-LWE and Module-LWE.", "No classical improvement on mainstream",
                          "lattice systems, and no quantum gain against", "unstructured lattices; other findings",
                          "strengthen the case for unstructured ones."], 2)
    # 3: why the standards still stand
    x, y = panel(p, 2, 0, "Why ML-KEM and ML-DSA still stand", 3, GREEN)
    for i, (nm, k) in enumerate([("ML-KEM-512", 2), ("ML-KEM-768", 3), ("ML-KEM-1024", 4)]):
        yy = y + 56 + i * 34
        p.text(x + 20, yy + 18, nm, 12.5, INK, "bold", anchor="start", step=3)
        p.rect(x + 132, yy, 60, 26, "#eef1f4", "#8a96a3", 1, rx=3, step=3)
        p.text(x + 162, yy + 18, "n = 256", 12, INK, step=3)
        p.rect(x + 200, yy, 36 * k, 26, "#dff0e3", GREEN, 1.2, rx=3, step=3)
        p.text(x + 200 + 18 * k, yy + 18, f"k = {k}", 12, GREEN, "bold", step=3)
    lines(p, x, y + 186, ["The standards fix n and grow the rank k;", "the speedup comes as n grows.",
                          "CIRG: even 2^1000 quantum operations fall", "far short of the cost for ML-KEM-512 and",
                          "ML-DSA-44. The scale is galactic."], 3)
    # 4: how the disclosure ran
    x, y = panel(p, 0, 1, "How the disclosure ran", 4, PURPLE)
    steps = [("robot", ["research", "model"]), ("group", ["experts and", "government"]),
             ("check", ["papers and", "proofs"]), ("shield", ["calibrated", "statements"])]
    for i, (ic, lab) in enumerate(steps):
        cx = x + 48 + i * 92
        p.icon(ic, cx, y + 100, 40, None, None, step=4)
        for k, part in enumerate(lab):
            p.text(cx, y + 140 + k * 15, part, 11.5, INK, step=4)
        if i < 3:
            p.arrow([(cx + 24, y + 100), (cx + 68, y + 100)], None, PURPLE, step=4, width=1.6)
    lines(p, x, y + 204, ["Results went first to independent", "cryptographers and the U.S. government, then",
                          "out with machine-checked Lean 4 proofs.", "Statements said what the result does and",
                          "does not reach, with no immediate threat."], 4)
    # 5: recommendations
    x, y = panel(p, 1, 1, "CIRG's recommendations", 5, BLUE)
    checklist(p, x, y + 58, [["Keep moving to post-quantum cryptography;", "delay is the bigger risk."],
                             ["Use the highest security level the", "application supports."],
                             ["Use hybrids of different mathematics", "and build crypto-agile systems."],
                             ["Labs: share what was tried, what resisted,", "and the effort involved."]], 5)
    # 6: what to do
    x, y = panel(p, 2, 1, L["p6_title"], 6, GREEN)
    checklist(p, x, y + 58, L["p6"], 6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

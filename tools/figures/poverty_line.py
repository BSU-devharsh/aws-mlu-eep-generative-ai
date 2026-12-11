import os
"""The security poverty line: the definition, the four forces, who lives below it, why fixed costs decide it,
how organizations cope, and why the line moves. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch19_poverty_line": {
        "title": "The security poverty line: four forces, fixed costs, and how organizations below it cope",
        "p6_title": "The line moves",
        "p6": [["Each new standard control raises the", "cost of the baseline, and the line."],
               ["Secure by default moves cost from every", "small customer to one vendor."],
               ["Influence is collective: sector groups and", "regulators move vendors, one buyer cannot."],
               ["Measure against your own baseline, then", "buy only what the forces say you lack."]],
    },
    "bk_poverty_line": {
        "title": "The security poverty line and a small team's Bedrock application",
        "p6_title": "A small team on AWS",
        "p6": [["A managed model service leaves the model", "hosting layers to the provider."],
               ["Turn on the included controls first:", "MFA, roles, block public access."],
               ["Read the provider's audit reports instead", "of auditing it yourself."],
               ["Spend on the force you lack, usually", "expertise, not another tool."]],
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
            "Six numbered panels in two rows: the definition, the four forces, who lives below the line, why fixed "
            "costs decide it, how organizations cope, and why the line moves.")
    # 1: the line
    x, y = panel(p, 0, 0, "The line (Nather, 2011)", 1, BLUE)
    p.text(x + 22, y + 92, "can buy and run a baseline", 12, GREEN, anchor="start", step=1)
    p.rect(x + 18, y + 104, PW - 36, 4, "#c0392b", "#c0392b", 0, rx=2, step=1)
    p.text(x + PW - 22, y + 98, "security poverty line", 11.5, RED, "bold", anchor="end", step=1)
    p.text(x + 22, y + 132, "cannot, however willing", 12, RED, "bold", anchor="start", step=1)
    lines(p, x, y + 180, ["Wendy Nather named it in 2011 at 451", "Research; with Andy Ellis she presented",
                          "the coping mechanisms at RSA in 2013.", "Below the line, an organization cannot",
                          "effectively secure itself, whatever it", "wants: the gap is structural."], 1)
    # 2: four forces
    x, y = panel(p, 1, 0, "Four forces push organizations below", 2, PURPLE)
    forces = [("money", "money", "tools, staff, services"), ("user", "expertise", "who chooses and tunes"),
              ("gear", "capability", "can it change the system"), ("group", "influence", "will vendors change")]
    for i, (ic, lab, sub) in enumerate(forces):
        cx, cy = x + 96 + (i % 2) * 182, y + 96 + (i // 2) * 120
        p.icon(ic, cx, cy, 42, None, None, step=2)
        p.text(cx, cy + 40, lab, 13, PURPLE, "bold", step=2)
        p.text(cx, cy + 58, sub, 11.5, INK, step=2)
    # 3: who
    x, y = panel(p, 2, 0, "Who lives below it", 3, RED)
    who = [("factory", "small and medium businesses"), ("user2", "K-12 schools"), ("hmi", "water utilities"),
           ("server", "hospitals and clinics")]
    for i, (ic, lab) in enumerate(who):
        yy = y + 70 + i * 44
        p.icon(ic, x + 40, yy + 4, 28, None, None, step=3)
        p.text(x + 66, yy + 9, lab, 12.5, INK, anchor="start", step=3)
    lines(p, x, y + 262, ["CISA: target rich, cyber poor (2025).", "WEF 2026: small organizations twice as",
                          "likely to report insufficient resilience."], 3)
    # 4: fixed costs
    x, y = panel(p, 0, 1, "Why fixed costs decide it", 4, ORANGE)
    data = [("dental, 40", 5467), ("utility, 60", 3717), ("K-12, 300", 1534), ("company, 1,200", 1471)]
    for i, (lab, v) in enumerate(data):
        yy = y + 66 + i * 50
        w = int(160 * v / 5467)
        p.text(x + 22, yy + 21, lab, 12, INK, anchor="start", step=4)
        p.rect(x + 128, yy + 4, w, 26, "#fdf0e1", ORANGE, 1.2, rx=4, step=4)
        p.text(x + 134 + w, yy + 22, f"${v:,}", 12, ORANGE, "bold", anchor="start", step=4)
    lines(p, x, y + 282, ["Baseline cost per person (illustrative):", "one hire is a fixed floor."], 4)
    # 5: coping
    x, y = panel(p, 1, 1, "How organizations below it cope", 5, GREEN)
    checklist(p, x, y + 58, [["Share expertise: a managed service", "instead of a first security hire."],
                             ["Take what is free: MFA and defaults,", "CISA's no-cost Cyber Hygiene scans."],
                             ["Use grants: the State and Local", "Cybersecurity Grant Program."]], 5,
              icon="check", gap=74)
    # 6
    x, y = panel(p, 2, 1, L["p6_title"], 6, BLUE)
    checklist(p, x, y + 58, L["p6"], 6, icon="checklist")
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

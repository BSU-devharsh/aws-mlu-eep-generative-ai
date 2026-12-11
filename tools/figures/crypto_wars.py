import os
"""The Crypto Wars, 1993 to 2026: export limits, key escrow, the 2015 downgrade attacks they left behind, the access
system as a target, and where the exceptional-access fight stands. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch18_crypto_wars": {
        "title": "The Crypto Wars, 1993 to 2026: weak options outlive the policy, and access systems become targets",
        "p6_title": "Where it stands (December 2026)",
        "p6": [["UK: a tribunal confirmed on Nov 19 that", "Apple received a capability notice."],
               ["Apple's Advanced Data Protection is off", "for new UK users since Feb 2025."],
               ["EU: the seventh Chat Control trilogue", "ended without a deal on Dec 8."],
               ["The Council's 2025 mandate had dropped", "mandatory detection orders."]],
    },
    "bk_crypto_wars": {
        "title": "The Crypto Wars and a Bedrock application: weak options outlive the policy, and access paths are targets",
        "p6_title": "What it means on AWS",
        "icon": "check",
        "p6": [["AWS API endpoints have required TLS 1.2", "or later since February 2024."],
               ["Read tlsDetails in CloudTrail to find", "clients that still offer old suites."],
               ["Keep stored prompts under KMS keys you", "control; CloudTrail logs every Decrypt."],
               ["Remove legacy options yourself; they", "outlive the reason they were added."]],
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
            "Six numbered panels in two rows: export limits, key escrow, the 2015 downgrade attacks, how a shared "
            "prime is broken, the access system as a target, and where the debate stands.")
    # 1: export limits
    x, y = panel(p, 0, 0, "Export limits (1990s)", 1, BLUE)
    rows = [("munitions", "Strong encryption counted as a munition."), ("40 / 512", "Export suites: 40-bit keys, 512-bit RSA and DH."),
            ("Nov 1996", "Executive Order 13026 moves it to Commerce."), ("May 1999", "Bernstein: a court holds source code is speech.")]
    for i, (tag, txt) in enumerate(rows):
        yy = y + 62 + i * 64
        p.rect(x + 18, yy, 86, 34, "#dbe7f6", BLUE, 1.4, rx=6, step=1)
        p.text(x + 61, yy + 22, tag, 12, BLUE, "bold", step=1)
        words = txt.split(" ")
        half = len(words) // 2
        for k, part in enumerate([" ".join(words[:half]), " ".join(words[half:])]):
            p.text(x + 116, yy + 14 + k * 17, part, 12, INK, anchor="start", step=1)
    # 2: key escrow
    x, y = panel(p, 1, 0, "Key escrow: the Clipper chip (1993)", 2, PURPLE)
    p.icon("chip", x + 70, y + 100, 46, None, None, step=2)
    p.arrow([(x + 100, y + 100), (x + 170, y + 100)], None, PURPLE, step=2, width=1.6)
    p.icon("key", x + 200, y + 100, 40, None, None, step=2)
    p.arrow([(x + 226, y + 100), (x + 290, y + 100)], None, PURPLE, step=2, width=1.6)
    p.icon("database", x + 316, y + 100, 40, None, None, step=2)
    for cx, lab in [(x + 70, "Skipjack chip"), (x + 200, "LEAF"), (x + 316, "escrow agents")]:
        p.text(cx, y + 142, lab, 11.5, INK, step=2)
    lines(p, x, y + 190, ["Each chip sent a Law Enforcement Access", "Field. In 1994 Matt Blaze forged one past",
                          "its 16-bit check. NIST withdrew FIPS 185", "in 2015 (Chapter 2)."], 2)
    # 3: the long tail
    x, y = panel(p, 2, 0, "The long tail: FREAK and Logjam (2015)", 3, RED)
    p.icon("attacker", x + 60, y + 96, 44, None, None, step=3)
    p.arrow([(x + 90, y + 96), (x + 150, y + 96)], "export only", RED, step=3, width=1.6)
    p.icon("server", x + 182, y + 96, 44, None, None, step=3)
    p.arrow([(x + 212, y + 96), (x + 290, y + 96)], "512-bit", RED, step=3, width=1.6)
    p.icon("cross", x + 318, y + 96, 30, None, None, step=3)
    lines(p, x, y + 160, ["A man in the middle asks for export suites.", "FREAK: a 512-bit RSA key fell in about",
                          "7.5 hours for $104 of cloud time.", "Logjam: a week of precomputation, then",
                          "each 512-bit discrete log in about a", "minute; 8.4% of top sites were exposed."], 3)
    # 4: why a shared prime matters
    x, y = panel(p, 0, 1, "Why a shared prime matters", 4, ORANGE)
    p.rect(x + 24, y + 70, 150, 120, "#fdf0e1", ORANGE, 1.4, rx=8, step=4)
    p.text(x + 99, y + 112, "one big", 13, ORANGE, "bold", step=4)
    p.text(x + 99, y + 132, "precomputation", 13, ORANGE, "bold", step=4)
    p.text(x + 99, y + 156, "per prime", 12, ORANGE, step=4)
    for k in range(3):
        yy = y + 82 + k * 40
        p.arrow([(x + 176, yy + 18), (x + 236, yy + 18)], None, ORANGE, step=4, width=1.4)
        p.rect(x + 238, yy, 112, 34, "#ffffff", ORANGE, 1.2, rx=6, step=4)
        p.text(x + 294, yy + 22, f"session {k + 1}: fast", 12, INK, step=4)
    lines(p, x, y + 236, ["Many servers shared one prime, so one", "precomputation broke them all. A nation",
                          "could do the same for a 1024-bit prime."], 4)
    # 5: the access system as a target
    x, y = panel(p, 1, 1, "The access system as a target (2024)", 5, RED)
    p.icon("tower", x + 64, y + 100, 46, None, None, step=5)
    p.icon("server", x + 186, y + 100, 46, None, None, step=5)
    p.icon("attacker", x + 308, y + 100, 46, None, None, step=5)
    p.arrow([(x + 94, y + 100), (x + 156, y + 100)], None, INK, step=5, width=1.6)
    p.arrow([(x + 278, y + 100), (x + 216, y + 100)], None, RED, step=5, width=1.6)
    for cx, lab in [(x + 64, "telecom"), (x + 186, "lawful intercept"), (x + 308, "Salt Typhoon")]:
        p.text(cx, y + 144, lab, 11.5, INK, step=5)
    lines(p, x, y + 192, ["PRC actors reached U.S. telecom systems", "used for lawful intercept requests. CISA",
                          "then advised targeted people: use only", "end-to-end encrypted communications."], 5)
    # 6
    x, y = panel(p, 2, 1, L["p6_title"], 6, GREEN)
    checklist(p, x, y + 58, L["p6"], 6, icon=L.get("icon", "document"))
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

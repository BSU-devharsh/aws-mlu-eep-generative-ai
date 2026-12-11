import os
"""P-256 in 2026: where it runs, its parameters, the 25-year seed question, the October 2026 answer, what it does and
does not show, and what still breaks P-256 in practice. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch02_p256_seeds": {
        "title": "P-256 in 2026: where its seed came from, what that settles, and what still breaks it",
        "p6_title": "What still breaks P-256",
        "p6": [["Code: Java 15 to 18 accepted the all-zero", "signature (0, 0), CVE-2022-21449."],
               ["Reused or biased nonces leak the key;", "points off the curve leak it too."],
               ["A large quantum computer: NIST deprecates", "ECDSA and ECDH after 2030."],
               ["Not the seed: no attack on the curve", "came out of the October finding."]],
    },
    "bk_p256_seeds": {
        "title": "P-256 in 2026 and a Bedrock application: the seed answer, and what to check in your own code",
        "p6_title": "What to check on AWS",
        "p6": [["KMS ECC_NIST_P256 keys sign with", "ECDSA_SHA_256; the math is not the risk."],
               ["Verify with a current library that", "rejects r or s outside 1 to n - 1."],
               ["Do not use a signature as an ID: (r, s)", "and (r, n - s) both verify."],
               ["Plan the move to ML-DSA keys in KMS", "before the 2030 deprecation."]],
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
            "Six numbered panels in two rows: where P-256 runs, its parameters, the seed question, the October 2026 "
            "answer, what it does and does not show, and what still breaks P-256.")
    # 1: where it runs
    x, y = panel(p, 0, 0, "Where P-256 runs", 1, BLUE)
    uses = [("browser", "TLS key exchange"), ("fingerprint", "passkeys (ES256)"), ("certificate", "certificates"),
            ("key", "cloud key services")]
    for i, (ic, lab) in enumerate(uses):
        cx, cy = x + 96 + (i % 2) * 182, y + 100 + (i // 2) * 106
        p.icon(ic, cx, cy, 44, None, None, step=1)
        p.text(cx, cy + 44, lab, 12, INK, step=1)
    lines(p, x, y + 296, ["NIST P-256, also secp256r1 and prime256v1."], 1)
    # 2: parameters
    x, y = panel(p, 1, 0, "The parameters", 2, PURPLE)
    rows = [("p", "2^256 - 2^224 + 2^192 + 2^96 - 1"), ("a", "-3, for faster point doubling"),
            ("b", "fixed by SHA-1 of a 160-bit seed"), ("n", "the prime order of G; cofactor 1")]
    for i, (k, v) in enumerate(rows):
        yy = y + 66 + i * 56
        p.rect(x + 18, yy, 40, 36, "#efe7f6", PURPLE, 1.4, rx=6, step=2)
        p.text(x + 38, yy + 24, k, 14, PURPLE, "bold", step=2)
        p.text(x + 70, yy + 23, v, 12.5, INK, anchor="start", step=2)
    lines(p, x, y + 296, ["The question was always about b's seed."], 2)
    # 3: the question
    x, y = panel(p, 2, 0, "A 25-year question", 3, ORANGE)
    p.rect(x + 18, y + 64, PW - 36, 44, "#fdf0e1", ORANGE, 1.4, rx=6, step=3)
    p.text(x + PW / 2, y + 92, "C49D3608 86E70493 6A6678E1 139D26B7 819F7E90", 12, ORANGE, "bold", step=3)
    lines(p, x, y + 140, ["FIPS 186-2 published the seed in 2000", "with no account of where it came from.",
                          "The worry: try many seeds in private and", "publish one that gives a weak curve.",
                          "2015: Koblitz and Menezes survey the riddle.", "2023: Valsorda offers a bounty."], 3)
    # 4: the answer
    x, y = panel(p, 0, 1, "The answer (October 16, 2026)", 4, GREEN)
    steps = [("clock", ["1997-08-16", "01:52:34 UTC"]), ("chip", ["srand48,", "lrand48 >> 23"]),
             ("key", ["candidate", "1,842"])]
    for i, (ic, lab) in enumerate(steps):
        cx = x + 62 + i * 125
        p.icon(ic, cx, y + 96, 42, None, None, step=4)
        for k, part in enumerate(lab):
            p.text(cx, y + 138 + k * 15, part, 11.5, INK, step=4)
        if i < 2:
            p.arrow([(cx + 30, y + 96), (cx + 95, y + 96)], None, GREEN, step=4, width=1.6)
    lines(p, x, y + 204, ["Seeding the C library generator with that", "time and taking 20 bytes per candidate",
                          "gives the published seed exactly. The", "same method explains P-192 to P-521."], 4)
    # 5: what it shows
    x, y = panel(p, 1, 1, "What it does and does not show", 5, BLUE)
    checklist(p, x, y + 58, [["Not a break, a new attack, or a weakness", "in the curves."]], 5, icon="check")
    checklist(p, x, y + 124, [["More confidence that no backdoor was", "chosen: a clock-seeded generator."]], 5,
              icon="check")
    checklist(p, x, y + 190, [["Open: base points unexplained, and a", "viable candidate 876 was passed over."]], 5,
              icon="warning")
    # 6
    x, y = panel(p, 2, 1, L["p6_title"], 6, RED)
    checklist(p, x, y + 58, L["p6"], 6, icon="warning")
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

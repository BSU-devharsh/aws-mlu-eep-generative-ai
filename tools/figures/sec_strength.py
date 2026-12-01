import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Security strength in bits: key size against the best known attack, why they differ, and what quantum computers change.
# One drawing, two label sets: the cybersecurity book uses ch02_sec_strength; the Bedrock book uses bk_sec_strength.

LABELS = {
    "ch02_sec_strength": {
        "title": "Security strength in bits: key size is not strength, and quantum computers change the table",
        "rows": [("DES", "56-bit key", 56, RED, 1, "56"), ("Two-key Triple DES", "112 key bits", 80, RED, 1, "80"),
                 ("Three-key Triple DES", "168 key bits", 112, ORANGE, 1, "112"),
                 ("AES-128", "128-bit key", 128, GREEN, 2, "128"), ("AES-256", "256-bit key", 256, GREEN, 2, "256"),
                 ("RSA-2048", "2048-bit modulus", 112, PURPLE, 3, "112"),
                 ("RSA-3072", "3072-bit modulus", 128, PURPLE, 3, "128"),
                 ("ECC P-256", "256-bit key", 128, PURPLE, 3, "128"),
                 ("BFV or CKKS", "N = 8192, log2 q up to 218", 128, BLUE, 4, "128")],
    },
    "bk_sec_strength": {
        "title": "Security strength of the keys and ciphers around a Bedrock application",
        "rows": [("TDES_3KEY (payments)", "168 key bits", 112, ORANGE, 1, "112"),
                 ("TLS AES-128-GCM", "128-bit key", 128, GREEN, 2, "128"),
                 ("KMS symmetric key", "AES-256-GCM", 256, GREEN, 2, "256"),
                 ("KMS RSA_2048", "2048-bit modulus", 112, PURPLE, 3, "112"),
                 ("KMS RSA_3072", "3072-bit modulus", 128, PURPLE, 3, "128"),
                 ("KMS ECC_NIST_P256", "256-bit key", 128, PURPLE, 3, "128"),
                 ("KMS ECC_NIST_P384", "384-bit key", 192, PURPLE, 3, "192"),
                 ("KMS ML_DSA_65", "NIST category 3", 192, BLUE, 4, "cat. 3"),
                 ("CKKS on your data", "N = 16384, log2 q up to 438", 128, BLUE, 4, "128")],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Three panels. Left, horizontal bars of security strength in bits for each algorithm, with its key or "
            "parameter size, and lines at 112 and 128 bits. Right, why key size and strength differ. Bottom, what a "
            "large quantum computer changes.")
    # A: bars
    p.rect(18, 52, 760, 516, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Security strength in bits (best known attack about 2^b)", 15, INK, "bold", anchor="start")
    x0, sc = 290, 1.75
    for b in (112, 128):
        x = x0 + b * sc
        p.poly([(x, 104), (x, 540)], "none", MUTED, 1.5, dash=True)
    p.text(36, 558, "Dashed lines: NIST SP 800-57 accepts 112 bits through 2030 and requires 128 after.", 12, MUTED,
           anchor="start")
    p.text(x0 + 112 * sc - 6, 100, "112", 12, MUTED, "bold", anchor="end")
    p.text(x0 + 128 * sc + 6, 100, "128", 12, MUTED, "bold", anchor="start")
    for i, (nm, size, bits, col, st, val) in enumerate(L["rows"]):
        y = 116 + i * 48
        p.text(36, y + 14, nm, 13, INK, "bold", anchor="start", step=st)
        p.text(36, y + 31, size, 12, MUTED, anchor="start", step=st)
        p.rect(x0, y + 6, bits * sc, 22, col, col, 1, rx=4, step=st)
        vx = x0 + 128 * sc + 8 if 100 <= bits < 128 else x0 + bits * sc + 8
        p.text(vx, y + 22, val, 12.5, INK, "bold", anchor="start", step=st)
    for st in range(1, 5):
        row = next(i for i, r in enumerate(L["rows"]) if r[4] == st)
        p.badge(st, 18 + 6, 116 + row * 48 + 4, step=st, color=L["rows"][row][3])
    # B: why the bits differ
    p.rect(796, 52, 366, 516, "#ffffff", INK, 2, rx=12)
    p.text(814, 80, "Why the bits differ", 15, INK, "bold", anchor="start")
    items = [("hourglass", "Brute force", ["Each key bit doubles the work:", "2^56 keys in about 26 hours", "at 768 billion keys a second."]),
             ("search", "Meet in the middle", ["Three DES keys give about", "2^112, not 2^168."]),
             ("gear", "Factoring", ["Number field sieve: subexponential,", "so 2048 bits of modulus give", "about 112."]),
             ("key", "Pollard rho", ["Square root of the group size:", "a 256-bit curve gives 2^128."]),
             ("nodes", "Lattices", ["N and log2 q set the strength:", "a larger q lowers it."])]
    y = 104
    for ic, head, lines in items:
        p.icon(ic, 836, y + 22, 34, None, None, step=5)
        p.text(864, y + 14, head, 13, INK, "bold", anchor="start", step=5)
        for j, ln in enumerate(lines):
            p.text(864, y + 32 + j * 16, ln, 12, INK, anchor="start", step=5)
        y += 34 + 16 * len(lines) + 12
    p.badge(5, 1146, 80, step=5, color=ORANGE)
    # C: quantum
    p.rect(18, 584, 1144, 170, "#fff8ec", ORANGE, 2, rx=12)
    p.text(36, 612, "With a large quantum computer", 15, INK, "bold", anchor="start")
    cols = [(40, RED, "Shor: RSA and ECC fall", ["Factoring and discrete logarithms", "take polynomial time. NIST IR 8547:",
                                                  "deprecated after 2030, disallowed", "after 2035, at every key size."]),
            (420, ORANGE, "Grover: key search speeds up", ["Square-root speedup, but hard",
                                                         "to run in parallel. NIST's PQC", "categories are defined by AES-128,",
                                                         "AES-192, and AES-256 key search."]),
            (800, GREEN, "Lattices: believed to hold", ["ML-KEM, ML-DSA, BFV, and CKKS", "rest on lattice problems with no",
                                                       "known efficient quantum attack."])]
    for x, col, head, lines in cols:
        p.text(x, 642, head, 13.5, col, "bold", anchor="start", step=6)
        for j, ln in enumerate(lines):
            p.text(x, 662 + j * 17, ln, 12, INK, anchor="start", step=6)
    p.badge(6, 1146, 612, step=6, color=ORANGE)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

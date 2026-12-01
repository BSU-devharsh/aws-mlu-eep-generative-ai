import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Inside RSA: key generation and CRT decryption, OAEP and PSS encoding, and the CRT fault attack or the retirement dates.
# One drawing, two label sets: the cybersecurity book uses ch02_rsa_inside; the Bedrock book uses bk_rsa_inside.

LABELS = {
    "ch02_rsa_inside": {
        "title": "Inside RSA: FIPS 186-5 keys, CRT decryption, OAEP and PSS from RFC 8017, and the fault attack on CRT",
        "a_title": "Key generation and CRT decryption", "a_key": "p, q: random 1024-bit primes",
        "a_res": "CRT: 3.2 times faster in the demo, same result",
        "b_title": "OAEP encoding (RSAES-OAEP)", "b_res": ["A two-round Feistel network keyed by a random seed:",
                                                           "the same message encrypts differently every time."],
        "c_title": "PSS encoding (RSASSA-PSS)", "c_res": ["The salt makes each signature different; verification",
                                                         "recomputes H from the message and the recovered salt."],
        "d_mode": "fault",
    },
    "bk_rsa_inside": {
        "title": "RSA keys in AWS KMS for a Bedrock application: CRT, OAEP and PSS inside, and the retirement dates",
        "a_title": "Key generation and CRT decryption", "a_key": "KMS key spec RSA_2048, 3072, or 4096",
        "a_res": "The private key never leaves KMS unencrypted",
        "b_title": "OAEP: RSAES_OAEP_SHA_256 in KMS", "b_res": ["Empty label, SHA-256 for hash and MGF1: up to",
                                                               "190 bytes per call with an RSA_2048 key."],
        "c_title": "PSS: RSASSA_PSS_SHA_256 in KMS", "c_res": ["SHA-256 with a 256-bit salt. KMS prefers PSS and keeps",
                                                              "PKCS #1 v1.5 signatures only for compatibility."],
        "d_mode": "timeline",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, an RSA key and decryption with the Chinese Remainder Theorem. Top right, OAEP "
            "encoding. Bottom left, PSS encoding. Bottom right, the fault attack on CRT signing or the retirement dates.")
    # A: keygen and CRT
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, L["a_title"], 15, INK, "bold", anchor="start")
    p.icon("key", 60, 116, 34, None, None, step=1)
    p.text(84, 112, L["a_key"], 12.5, INK, "bold", anchor="start", step=1)
    p.text(84, 130, "n = pq, usually e = 65537, d = e^-1 mod lcm(p-1, q-1)", 12.5, INK, anchor="start", step=1)
    p.text(84, 148, "dP = d mod (p-1), dQ = d mod (q-1), qInv = q^-1 mod p", 12.5, INK, anchor="start", step=1)
    p.badge(1, 560, 112, step=1, color=BLUE)
    p.box(40, 178, 120, 44, "ciphertext c", step=2, kind="plain", size=12.5, style="bold")
    p.box(220, 162, 150, 40, "m1 = c^dP mod p", step=2, kind="process", size=12.5, style="bold")
    p.box(220, 216, 150, 40, "m2 = c^dQ mod q", step=2, kind="process", size=12.5, style="bold")
    p.box(420, 178, 150, 60, "h = qInv (m1 - m2) mod p\nm = m2 + h q", step=2, kind="ok", size=12, style="normal")
    p.arrow([(162, 194), (190, 194), (190, 182), (216, 182)], None, INK, step=2)
    p.arrow([(162, 206), (190, 206), (190, 236), (216, 236)], None, INK, step=2)
    p.arrow([(372, 182), (396, 182), (396, 200), (416, 200)], None, INK, step=2)
    p.arrow([(372, 236), (396, 236), (396, 216), (416, 216)], None, INK, step=2)
    p.badge(2, 40, 178, step=2, color=BLUE)
    p.text(36, 290, "Two exponentiations with half-size numbers replace one full-size exponentiation.", 12.5, INK,
           anchor="start", step=2)
    p.text(36, 316, L["a_res"], 13, GREEN, "bold", anchor="start", step=2)
    p.text(36, 352, "FIPS 186-5 also requires |p - q| > 2^(nlen/2 - 100) and d > 2^(nlen/2).", 12.5, INK,
           anchor="start", step=2)
    # B: OAEP
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, L["b_title"], 15, INK, "bold", anchor="start")
    p.box(630, 98, 140, 40, "seed\n32 random bytes", step=3, kind="note", size=12)
    p.box(830, 98, 310, 40, "DB = lHash | 00..00 | 01 | message", step=3, kind="process", size=12.5, style="bold")
    p.box(700, 170, 110, 34, "MGF1", step=3, kind="plain", size=12.5, style="bold")
    p.arrow([(700, 140), (700, 166)], None, INK, step=3)
    p.circle(985, 187, 12, "#ffffff", PURPLE, 2, step=3); p.text(985, 192, "+", 16, PURPLE, "bold", step=3)
    p.arrow([(985, 140), (985, 173)], None, INK, step=3)
    p.arrow([(812, 187), (971, 187)], None, PURPLE, step=3)
    p.box(930, 226, 110, 34, "maskedDB", step=3, kind="process", size=12.5, style="bold")
    p.arrow([(985, 201), (985, 222)], None, INK, step=3)
    p.box(810, 278, 110, 34, "MGF1", step=3, kind="plain", size=12.5, style="bold")
    p.arrow([(930, 243), (900, 243), (900, 274)], None, INK, step=3)
    p.circle(700, 295, 12, "#ffffff", PURPLE, 2, step=3); p.text(700, 300, "+", 16, PURPLE, "bold", step=3)
    p.arrow([(808, 295), (714, 295)], None, PURPLE, step=3)
    p.arrow([(660, 140), (660, 295), (686, 295)], None, INK, step=3)
    p.box(626, 326, 520, 32, "EM = 00 | maskedSeed | maskedDB, then c = EM^e mod n", step=3, kind="ok", size=12.5,
          style="bold")
    p.arrow([(700, 309), (700, 322)], None, INK, step=3)
    p.text(714, 318, "maskedSeed", 12, PURPLE, "bold", anchor="start", step=3)
    p.badge(3, 1146, 80, step=3, color=PURPLE)
    for i, ln in enumerate(L["b_res"]):
        p.text(626, 376 + i * 16, ln, 12, INK, anchor="start", step=3)
    # C: PSS
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, L["c_title"], 15, INK, "bold", anchor="start")
    p.box(36, 466, 250, 40, "M' = 00x8 | Hash(message) | salt", step=4, kind="process", size=12.5, style="bold")
    p.box(330, 466, 230, 40, "H = Hash(M')", step=4, kind="process", size=12.5, style="bold")
    p.arrow([(288, 486), (326, 486)], None, INK, step=4)
    p.box(36, 540, 250, 40, "DB = 00..00 | 01 | salt", step=4, kind="note", size=12.5, style="bold")
    p.circle(330, 560, 12, "#ffffff", PURPLE, 2, step=4); p.text(330, 565, "+", 16, PURPLE, "bold", step=4)
    p.arrow([(288, 560), (316, 560)], None, INK, step=4)
    p.box(420, 543, 110, 34, "MGF1(H)", step=4, kind="plain", size=12.5, style="bold")
    p.arrow([(445, 508), (445, 539)], None, INK, step=4)
    p.arrow([(418, 560), (344, 560)], None, PURPLE, step=4)
    p.box(36, 614, 524, 36, "EM = maskedDB | H | bc, then s = EM^d mod n", step=4, kind="ok", size=12.5, style="bold")
    p.arrow([(330, 574), (330, 610)], None, INK, step=4)
    p.badge(4, 560, 448, step=4, color=PURPLE)
    for i, ln in enumerate(L["c_res"]):
        p.text(36, 690 + i * 18, ln, 12.5, INK, anchor="start", step=4)
    # D
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    if L["d_mode"] == "fault":
        p.text(626, 448, "The fault attack on CRT signing", 15, INK, "bold", anchor="start")
        p.box(630, 468, 220, 40, "sp = m^dP mod p, one bit flipped", step=5, kind="danger", size=12, style="bold")
        p.box(630, 522, 220, 40, "sq = m^dQ mod q, correct", step=5, kind="process", size=12, style="bold")
        p.box(900, 492, 240, 46, "faulty signature s'\nright mod q, wrong mod p", step=5, kind="danger", size=12)
        p.arrow([(852, 488), (876, 488), (876, 506), (896, 506)], None, INK, step=5)
        p.arrow([(852, 542), (876, 542), (876, 524), (896, 524)], None, INK, step=5)
        p.badge(5, 630, 468, step=5, color=RED)
        p.box(760, 588, 290, 42, "gcd(s'^e - m, n) = q", step=6, kind="danger", size=14, style="bold")
        p.arrow([(1020, 540), (1020, 560), (905, 560), (905, 584)], None, RED, step=6)
        p.icon("check", 646, 676, 26, None, None, step=6)
        p.text(668, 681, "Fix: check s^e = m mod n before releasing s", 13, GREEN, "bold", anchor="start", step=6)
        p.badge(6, 1136, 609, step=6, color=RED)
        p.text(626, 720, "Boneh, DeMillo, and Lipton (1997): one faulty CRT signature", 12.5, INK, anchor="start", step=6)
        p.text(626, 738, "and the public key reveal the factorization.", 12.5, INK, anchor="start", step=6)
    else:
        p.text(626, 448, "Retire RSA on schedule: NIST IR 8547 (October 2026)", 15, INK, "bold", anchor="start")
        pts = [(660, "2026", "IR 8547 final", BLUE), (860, "after 2030", "RSA deprecated", ORANGE),
               (1060, "after 2035", "RSA disallowed", RED)]
        p.poly([(650, 540), (1110, 540)], "none", INK, 3, step=5)
        for i, (x, yr, lab, col) in enumerate(pts):
            p.circle(x, 540, 10, col, col, 2, step=5 + (i > 0))
            p.text(x, 518, yr, 13, col, "bold", step=5 + (i > 0))
            p.text(x, 572, lab, 12.5, INK, step=5 + (i > 0))
        p.badge(5, 660, 486, step=5, color=BLUE)
        p.badge(6, 1060, 486, step=6, color=RED)
        p.icon("key", 650, 630, 34, None, None, step=6)
        p.text(674, 624, "KMS also offers ML-DSA key specs:", 13, GREEN, "bold", anchor="start", step=6)
        p.text(674, 642, "ML_DSA_44, ML_DSA_65, ML_DSA_87", 12.5, INK, anchor="start", step=6)
        p.text(626, 720, "The deprecation covers RSA at every approved key size, so a", 12.5, INK, anchor="start", step=6)
        p.text(626, 738, "longer RSA key does not move the dates.", 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

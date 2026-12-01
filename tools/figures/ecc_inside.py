import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Inside elliptic curves: the group law, ECDH, ECDSA, and nonce reuse, or the ECC keys in AWS KMS.
# One drawing, two label sets: the cybersecurity book uses ch02_ecc_inside; the Bedrock book uses bk_ecc_inside.

LABELS = {
    "ch02_ecc_inside": {
        "title": "Inside elliptic curves: the group law, ECDH, ECDSA, and what one reused nonce gives away",
        "d_mode": "attacks",
    },
    "bk_ecc_inside": {
        "title": "Elliptic curves around a Bedrock application: the group law, ECDH, ECDSA, and ECC keys in KMS",
        "d_mode": "aws",
    },
}

PTS = [(0, 5), (0, 6), (3, 3), (3, 8), (5, 4), (5, 7), (6, 1), (6, 10), (7, 0), (9, 3), (9, 8), (10, 3), (10, 8)]
ORBIT = [(0, 5), (5, 4), (10, 8), (10, 3), (5, 7), (0, 6)]          # P, 2P, ..., 6P for P = (0, 5)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 800, L["title"],
            "Four panels. Top left, the 13 points of a toy curve over F_11 and the chord-and-tangent formulas. Top "
            "right, scalar multiplication by double-and-add and an ECDH exchange. Bottom left, ECDSA signing and "
            "verification. Bottom right, private-key recovery from a reused nonce and a timeline of ECC failures, or "
            "the ECC keys that AWS KMS offers for signing and key agreement.")
    # ---------- A: toy curve ----------
    p.rect(18, 52, 572, 360, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "The group law on y^2 = x^3 + 4x + 3 over F_11", 15, INK, "bold", anchor="start")
    gx0, gy0, cs = 52, 108, 22                        # grid origin (top left of y = 10 row) and cell size
    for i in range(11):
        p.poly([(gx0 + i * cs, gy0), (gx0 + i * cs, gy0 + 10 * cs)], "none", "#d5dbe1", 1, step=1)
        p.poly([(gx0, gy0 + i * cs), (gx0 + 10 * cs, gy0 + i * cs)], "none", "#d5dbe1", 1, step=1)
    for k in (0, 5, 10):
        p.text(gx0 + k * cs, gy0 + 10 * cs + 18, str(k), 11.5, MUTED, step=1)
        p.text(gx0 - 12, gy0 + (10 - k) * cs + 4, str(k), 11.5, MUTED, step=1)
    pos = lambda q: (gx0 + q[0] * cs, gy0 + (10 - q[1]) * cs)
    for q in PTS:
        x, y = pos(q)
        p.circle(x, y, 5, "#9aa5b1", "#52606d", 1.2, step=1)
    for j, q in enumerate(ORBIT):
        x, y = pos(q)
        p.circle(x, y, 7, BLUE, BLUE, 1.5, step=1)
        p.text(x + 10, y - 7, "P" if j == 0 else f"{j + 1}P", 11.5, BLUE, "bold", anchor="start", step=1)
    p.text(52, 372, "13 points plus O make a group of 14; P = (0,5) has order 7.", 12.5, INK, anchor="start", step=1)
    p.text(52, 392, "6P = (0,6) = -P, so 7P = O, the identity.", 12.5, INK, anchor="start", step=1)
    rows = ["chord: lambda = (y2 - y1) / (x2 - x1)", "tangent: lambda = (3 x1^2 + a) / (2 y1)",
            "x3 = lambda^2 - x1 - x2", "y3 = lambda (x1 - x3) - y1", "all mod p"]
    p.box(318, 112, 254, 150, "\n".join(rows), step=1, kind="note", size=12.5, style="normal")
    p.text(318, 286, "Reflecting the third point on the", 12.5, INK, anchor="start", step=1)
    p.text(318, 304, "line gives P + Q; P + (-P) = O.", 12.5, INK, anchor="start", step=1)
    p.badge(1, 560, 80, step=1, color=BLUE)

    # ---------- B: scalar multiplication and ECDH ----------
    p.rect(608, 52, 554, 360, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "Scalar multiplication and ECDH on P-256", 15, INK, "bold", anchor="start")
    p.box(630, 98, 512, 54, "Q = d G by double-and-add: for a 255-bit d,\n254 doublings and 131 additions, not d - 1 additions",
          step=2, kind="process", size=12.5, style="normal")
    p.text(630, 176, "Going back from Q to d is the ECDLP: about 2^128 work.", 12.5, GREEN, "bold", anchor="start", step=2)
    p.badge(2, 1132, 80, step=2, color=BLUE)
    p.icon("user-laptop", 672, 246, 52, None, None, step=3)
    p.text(672, 290, "Alice, secret dA", 12, INK, "bold", step=3)
    p.icon("server", 1094, 246, 52, None, None, step=3)
    p.text(1094, 290, "Bob, secret dB", 12, INK, "bold", step=3)
    p.arrow([(706, 226), (1060, 226)], "QA = dA G", BLUE, step=3, label_dy=-8)
    p.arrow([(1060, 262), (706, 262)], "QB = dB G", BLUE, step=3, label_dy=-8)
    p.box(630, 316, 512, 34, "both compute dA QB = dB QA = dA dB G; the x-coordinate is the secret", step=3,
          kind="ok", size=12.5, style="bold")
    p.text(630, 382, "Check that QA or QB lies on the curve before using it.", 12.5, RED, "bold", anchor="start",
           step=3)
    p.badge(3, 884, 300, step=3, color=GREEN)

    # ---------- C: ECDSA ----------
    p.rect(18, 428, 572, 354, "#ffffff", INK, 2, rx=12)
    p.text(36, 456, "ECDSA (FIPS 186-5): sign and verify", 15, INK, "bold", anchor="start")
    p.icon("key", 62, 506, 40, None, None, step=4)
    p.text(92, 498, "Sign with d: z = SHA-256(message), pick a nonce k", 12.5, INK, anchor="start", step=4)
    p.text(92, 516, "at random or by RFC 6979 from d and z", 12.5, INK, anchor="start", step=4)
    p.box(40, 532, 528, 34, "r = x(k G) mod n,   s = k^-1 (z + r d) mod n", step=4, kind="note", size=13,
          style="bold")
    p.icon("check", 60, 608, 32, None, None, step=4)
    p.text(92, 602, "Verify with Q = d G: w = s^-1, X = z w G + r w Q,", 12.5, INK, anchor="start", step=4)
    p.text(92, 620, "accept if x(X) mod n = r", 12.5, INK, anchor="start", step=4)
    p.text(40, 666, "The demo's RFC 6979 signature is byte for byte the", 12.5, INK, anchor="start", step=4)
    p.text(40, 684, "cryptography library's deterministic one, and each side", 12.5, INK, anchor="start", step=4)
    p.text(40, 702, "verifies the other's signatures.", 12.5, INK, anchor="start", step=4)
    p.text(40, 744, "Ed25519 uses a deterministic nonce by design.", 12.5, MUTED, anchor="start", step=4)
    p.badge(4, 560, 456, step=4, color=BLUE)

    # ---------- D ----------
    p.rect(608, 428, 554, 354, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "attacks":
        p.text(626, 456, "One reused nonce gives away the key", 15, INK, "bold", anchor="start")
        p.box(630, 474, 248, 44, "(r, s1) on message 1\n(r, s2) on message 2", step=5, kind="danger", size=12.5,
              style="normal")
        p.arrow([(880, 496), (906, 496)], None, INK, step=5)
        p.box(910, 474, 232, 44, "k = (z1 - z2) / (s1 - s2)\nd = (s1 k - z1) / r", step=5, kind="danger", size=12.5,
              style="normal")
        p.text(630, 544, "Same k means the same r; the demo recovers k and d", 12.5, INK, anchor="start", step=5)
        p.text(630, 562, "and signs a new message that verifies.", 12.5, INK, anchor="start", step=5)
        p.badge(5, 1132, 456, step=5, color=RED)
        tl = [(668, "2010", "PS3 reused", "nonce"), (790, "2013", "RFC 6979", "deterministic k"),
              (912, "2015", "invalid-curve", "TLS-ECDH"), (1034, "2019", "biased nonces,", "lattice attack")]
        p.poly([(650, 640), (1120, 640)], "none", INK, 2.5, step=6)
        for x, yr, a1, a2 in tl:
            col = GREEN if yr == "2013" else RED
            p.circle(x, 640, 7, col, col, 2, step=6)
            p.text(x, 622, yr, 12.5, col, "bold", step=6)
            p.text(x, 666, a1, 12, INK, step=6)
            p.text(x, 684, a2, 12, INK, step=6)
        p.text(630, 728, "Use a vetted library: RFC 6979 or a sound RNG for k,", 12.5, INK, anchor="start", step=6)
        p.text(630, 746, "point validation, and constant-time scalar code.", 12.5, INK, anchor="start", step=6)
        p.badge(6, 1132, 600, step=6, color=ORANGE)
    else:
        p.text(626, 456, "ECC keys in AWS KMS", 15, INK, "bold", anchor="start")
        p.icon("key", 652, 504, 40, None, None, step=5)
        p.text(684, 496, "Sign and verify: ECC_NIST_P256 with ECDSA_SHA_256,", 12.5, INK, anchor="start", step=5)
        p.text(684, 514, "ECC_SECG_P256K1, or ECC_NIST_EDWARDS25519.", 12.5, INK, anchor="start", step=5)
        p.text(684, 536, "Signing runs inside KMS; your code never handles k.", 12.5, GREEN, "bold", anchor="start", step=5)
        p.badge(5, 1132, 456, step=5, color=BLUE)
        p.icon("cloud", 656, 598, 44, None, None, step=6)
        p.text(684, 590, "Key agreement: a KEY_AGREEMENT key and", 12.5, INK, anchor="start", step=6)
        p.text(684, 608, "DeriveSharedSecret with ECDH on P-256, P-384, P-521", 12.5, INK, anchor="start", step=6)
        p.box(630, 630, 512, 34, "raw secret -> HKDF-SHA256 -> AES-256-GCM key shared with a partner", step=6,
              kind="ok", size=12.5, style="bold")
        p.text(630, 694, "Check the partner's public key out of band and load it", 12.5, INK, anchor="start", step=6)
        p.text(630, 712, "with a library that rejects points off the curve.", 12.5, INK, anchor="start", step=6)
        p.text(630, 746, "One ECC key either signs or agrees keys, never both.", 12.5, MUTED, anchor="start", step=6)
        p.badge(6, 1132, 590, step=6, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

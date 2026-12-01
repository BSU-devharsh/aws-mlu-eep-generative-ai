import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Inside SHA-3: the sponge, the Keccak-f[1600] round, and the padding byte and length extension, or SHAKE256 in KMS ML-DSA.
# One drawing, two label sets: the cybersecurity book uses ch02_sha3_sponge; the Bedrock book uses bk_sha3_sponge.

LABELS = {
    "ch02_sha3_sponge": {
        "title": "Inside SHA-3: the sponge, the Keccak-f[1600] round, one padding byte, and no length extension",
        "c_mode": "status",
    },
    "bk_sha3_sponge": {
        "title": "SHA-3 around a Bedrock application: the sponge, Keccak-f[1600], and SHAKE256 in KMS ML-DSA signing",
        "c_mode": "aws",
    },
}


def xor(p, x, y, step):
    p.circle(x, y, 11, "#ffffff", INK, 2, step=step)
    p.poly([(x - 7, y), (x + 7, y)], "none", INK, 2, step=step)
    p.poly([(x, y - 7), (x, y + 7)], "none", INK, 2, step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 790, L["title"],
            "Three panels. Top, the sponge construction absorbing message blocks into the rate and squeezing output "
            "from it while the capacity stays hidden. Bottom left, the five steps of a Keccak-f[1600] round and how "
            "fast one flipped bit spreads. Bottom right, the padding byte that separates SHA3-256, SHAKE, and "
            "Keccak-256 and why length extension fails, or how KMS signs with ML-DSA using SHAKE256.")
    # ---------- A: the sponge ----------
    p.rect(18, 52, 1144, 300, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "The sponge: a 1600-bit state split into rate r and capacity c", 15, INK, "bold", anchor="start")
    RY, CY = 168, 238                                         # centre lines of the rate and capacity rows
    p.text(40, RY + 5, "rate r", 13, BLUE, "bold", anchor="start")
    p.text(40, CY + 5, "capacity c", 13, PURPLE, "bold", anchor="start")
    p.box(122, RY - 18, 44, 36, "0", step=1, kind="plain", size=13, style="bold")
    p.box(122, CY - 18, 44, 36, "0", step=1, kind="plain", size=13, style="bold")
    xs = [226, 396, 566]                                      # XOR points for P0, P1, P2
    fx = [262, 432, 602]                                      # left edges of the f boxes while absorbing
    prev_r, prev_c = 166, 166
    for i, (x, f) in enumerate(zip(xs, fx)):
        p.box(x - 26, 96, 52, 32, f"P{i}", step=1, kind="note", size=13, style="bold")
        p.arrow([(x, 128), (x, RY - 13)], None, INK, step=1)
        xor(p, x, RY, 1)
        p.arrow([(prev_r, RY), (x - 13, RY)], None, BLUE, step=1)
        p.arrow([(x + 11, RY), (f - 3, RY)], None, BLUE, step=1)
        p.arrow([(prev_c, CY), (f - 3, CY)], None, PURPLE, step=1)
        p.box(f, RY - 34, 62, CY - RY + 68, "f", step=1, kind="process", size=16, style="bold")
        prev_r = prev_c = f + 62
    # squeezing
    zx = [712, 882]
    sq_f = [748]
    p.arrow([(prev_r, RY), (zx[0] - 2, RY)], None, BLUE, step=2)
    p.arrow([(prev_c, CY), (sq_f[0] - 3, CY)], None, PURPLE, step=2)
    p.box(zx[0] - 26, 96, 52, 32, "Z0", step=2, kind="ok", size=13, style="bold")
    p.arrow([(zx[0], RY), (zx[0], 131)], None, GREEN, step=2)
    p.arrow([(zx[0], RY), (sq_f[0] - 3, RY)], None, BLUE, step=2)
    p.box(sq_f[0], RY - 34, 62, CY - RY + 68, "f", step=2, kind="process", size=16, style="bold")
    p.arrow([(810, RY), (zx[1], RY)], None, BLUE, step=2)
    p.arrow([(810, CY), (900, CY)], None, PURPLE, step=2)
    p.box(zx[1] - 26, 96, 52, 32, "Z1", step=2, kind="ok", size=13, style="bold")
    p.arrow([(zx[1], RY), (zx[1], 131)], None, GREEN, step=2)
    p.text(918, CY + 5, "...", 15, INK, "bold", anchor="start", step=2)
    p.text(918, RY + 5, "...", 15, INK, "bold", anchor="start", step=2)
    # phase labels
    p.poly([(200, 292), (664, 292)], "none", MUTED, 2, step=1)
    p.text(432, 314, "Absorbing: pad the message, XOR each r-bit block into the rate, apply f", 12.5, INK,
           step=1)
    p.poly([(690, 292), (930, 292)], "none", MUTED, 2, step=2)
    p.text(810, 314, "Squeezing: output r bits, apply f, repeat", 12.5, INK, step=2)
    p.text(432, 338, "The c capacity bits are never XORed with input and never output.", 12.5, PURPLE, "bold",
           step=1)
    p.badge(1, 176, 112, step=1, color=BLUE)
    p.badge(2, 690, 80, step=2, color=GREEN)
    side = [("SHA3-256", "r 1088, c 512"), ("SHA3-512", "r 576, c 1024"), ("SHAKE128", "r 1344, c 256"),
            ("SHAKE256", "r 1088, c 512")]
    p.text(968, 112, "Generic security up to c/2", 12.5, INK, "bold", anchor="start", step=2)
    for j, (nm, rc) in enumerate(side):
        p.text(968, 140 + j * 24, nm, 12.5, BLUE, "bold", anchor="start", step=2)
        p.text(1048, 140 + j * 24, rc, 12.5, INK, anchor="start", step=2)
    p.text(968, 250, "Larger c: stronger,", 12.5, MUTED, anchor="start", step=2)
    p.text(968, 268, "but fewer input bits", 12.5, MUTED, anchor="start", step=2)
    p.text(968, 286, "per call of f.", 12.5, MUTED, anchor="start", step=2)

    # ---------- B: Keccak-f[1600] ----------
    p.rect(18, 368, 572, 404, "#ffffff", INK, 2, rx=12)
    p.text(36, 396, "Keccak-f[1600]: 24 rounds of five steps", 15, INK, "bold", anchor="start")
    for gx in range(5):
        for gy in range(5):
            fill = "#dbe7f6" if (gx, gy) != (0, 0) else "#fff1d6"
            p.rect(44 + gx * 30, 420 + gy * 30, 26, 26, fill, "#4a6fa5", 1.4, rx=3, step=3)
    p.text(118, 584, "25 lanes x 64 bits", 12.5, INK, "bold", step=3)
    steps = [("theta", "XOR each bit with two column parities"),
             ("rho", "rotate each lane by its own offset"),
             ("pi", "move each lane to a new position"),
             ("chi", "a XOR (NOT b AND c): the only nonlinear step"),
             ("iota", "XOR a round constant into lane (0, 0)")]
    for j, (nm, t) in enumerate(steps):
        y = 420 + j * 32
        p.box(214, y, 58, 26, nm, step=3, kind="process", size=12.5, style="bold")
        p.text(282, y + 18, t, 12, INK, anchor="start", step=3)
    p.badge(3, 560, 396, step=3, color=BLUE)
    # diffusion bars
    p.text(36, 620, "One flipped input bit: state bits that differ after each round", 12.5, INK, "bold",
           anchor="start", step=3)
    vals = [23, 403, 843, 797, 769, 800]
    base_y, top = 742, 646
    p.poly([(60, base_y), (420, base_y)], "none", MUTED, 1.5, step=3)
    for k, v in enumerate(vals):
        h = v / 1600 * 100
        bx = 76 + k * 56
        p.rect(bx, base_y - h, 34, h, BLUE, BLUE, 1, rx=2, step=3)
        p.text(bx + 17, base_y - h - 6, str(v), 12, INK, step=3)
        p.text(bx + 17, base_y + 18, f"round {k + 1}", 11.5, MUTED, step=3)
    p.text(430, 682, "About 800 of 1600,", 12, INK, anchor="start", step=3)
    p.text(430, 700, "half, from round 3 on;", 12, INK, anchor="start", step=3)
    p.text(430, 718, "21 more rounds give", 12, INK, anchor="start", step=3)
    p.text(430, 736, "the safety margin.", 12, INK, anchor="start", step=3)

    # ---------- C ----------
    p.rect(608, 368, 554, 404, "#f4f6f8", "#52606d", 2, rx=12)
    if L["c_mode"] == "status":
        p.text(626, 396, "One padding byte, and no length extension", 15, INK, "bold", anchor="start")
        rows = [("SHA3-256", "0x06", "a7ffc6f8bf1e...4b80f8434a", BLUE),
                ("SHAKE256", "0x1F", "46b9dd2b0ba8...646ed5762f (32 bytes)", BLUE),
                ("Keccak-256", "0x01", "c5d2460186f7...045d85a470", ORANGE)]
        p.text(630, 424, "First padding byte and digest of the empty message", 12.5, INK, "bold", anchor="start",
               step=4)
        for j, (nm, b, h, col) in enumerate(rows):
            y = 438 + j * 38
            p.box(630, y, 96, 28, nm, step=4, kind="plain", size=12, style="bold")
            p.box(736, y, 52, 28, b, step=4, kind="note", size=12, style="bold")
            p.text(798, y + 19, h, 12, col, "bold", anchor="start", step=4)
        p.text(630, 572, "Keccak-256 is the pre-standard padding that Ethereum uses;", 12.5, INK, anchor="start", step=4)
        p.text(630, 590, "it is not SHA3-256, though both use the same permutation.", 12.5, INK, anchor="start",
               step=4)
        p.badge(4, 1132, 396, step=4, color=ORANGE)
        p.box(630, 614, 210, 44, "digest: 256 of the\n1600 state bits", step=5, kind="process", size=12.5,
              style="normal")
        p.box(880, 614, 262, 44, "to extend: guess 1344 more,\nincluding 512 capacity bits", step=5,
              kind="danger", size=12.5, style="normal")
        p.arrow([(842, 636), (876, 636)], None, INK, step=5)
        p.text(630, 684, "Length extension fails, unlike SHA-256: the demo continues", 12.5, GREEN, "bold",
               anchor="start", step=5)
        p.text(630, 702, "only from the full state, which an outsider never sees.", 12.5, GREEN, "bold",
               anchor="start", step=5)
        p.text(630, 730, "So KMAC can absorb key and message directly, with no", 12.5, INK, anchor="start", step=5)
        p.text(630, 748, "inner and outer passes as in HMAC.", 12.5, INK, anchor="start", step=5)
        p.badge(5, 1132, 692, step=5, color=GREEN)
    else:
        p.text(626, 396, "SHAKE256 inside ML-DSA signing with AWS KMS", 15, INK, "bold", anchor="start")
        p.icon("document", 656, 448, 44, None, None, step=4)
        p.text(690, 440, "A large model output or manifest stays on", 12.5, INK, anchor="start", step=4)
        p.text(690, 458, "your side; you hash it locally with SHAKE256.", 12.5, INK, anchor="start", step=4)
        p.box(630, 480, 512, 30, "tr = SHAKE256(public key, 64 bytes)", step=4, kind="note", size=12.5,
              style="bold")
        p.box(630, 518, 512, 30, "mu = SHAKE256(tr || 0x00 0x00 || message, 64 bytes)", step=4, kind="note",
              size=12.5, style="bold")
        p.badge(4, 1132, 396, step=4, color=BLUE)
        p.icon("key", 656, 590, 44, None, None, step=5)
        p.text(690, 576, "KMS Sign with MessageType EXTERNAL_MU and", 12.5, INK, anchor="start", step=5)
        p.text(690, 594, "ML_DSA_SHAKE_256 signs the 64-byte mu.", 12.5, INK, anchor="start", step=5)
        p.text(690, 612, "RAW messages are limited to 4096 bytes.", 12.5, INK, anchor="start", step=5)
        p.icon("check", 656, 660, 32, None, None, step=5)
        p.text(690, 656, "The result is an ordinary ML-DSA signature on the", 12.5, GREEN, "bold", anchor="start", step=5)
        p.text(690, 674, "whole message; it verifies with the public key alone.", 12.5, GREEN, "bold", anchor="start", step=5)
        p.badge(5, 1132, 576, step=5, color=GREEN)
        p.text(630, 718, "Ethereum's Keccak-256 is not SHA3-256: one padding", 12.5, MUTED, anchor="start", step=5)
        p.text(630, 736, "byte apart, so pick the function the protocol names.", 12.5, MUTED, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

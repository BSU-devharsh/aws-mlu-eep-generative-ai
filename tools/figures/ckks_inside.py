import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Inside CKKS: encoding into a polynomial, Ring-LWE encryption, multiply then relinearize then rescale down the modulus
# chain, and bootstrapping with the security notes (ch02), or private scoring next to a Bedrock agent (bk).

LABELS = {
    "ch02_ckks_inside": {
        "title": "Inside CKKS: encode, encrypt, multiply, relinearize, rescale, and bootstrap",
        "d_mode": "notes",
    },
    "bk_ckks_inside": {
        "title": "CKKS next to a Bedrock agent: how the scheme works and a private scoring flow",
        "d_mode": "aws",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, encoding a vector of numbers into a polynomial. Top right, Ring-LWE encryption and "
            "approximate decryption. Bottom left, multiplication, relinearization, and rescaling down a chain of "
            "moduli. Bottom right, levels, bootstrapping, and security notes, or a private scoring flow next to a "
            "Bedrock agent.")
    # A: encode
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Encode: numbers become one polynomial", 15, INK, "bold", anchor="start")
    p.box(40, 104, 210, 56, "z = (1.5, -2.25, ..., -0.75)\nN/2 complex slots", step=1, kind="plain", size=12,
          style="bold")
    p.box(330, 104, 230, 56, "m(X) = round(DELTA * p(X))\nin Z[X]/(X^N + 1)", step=1, kind="process", size=12,
          style="bold")
    p.arrow([(252, 124), (326, 124)], "encode", INK, step=1)
    p.arrow([(326, 144), (252, 144)], "decode", INK, step=1, label_dy=18)
    p.badge(1, 560, 80, step=1, color=BLUE)
    for j, t in enumerate(["p takes the value z_j at the root zeta^(5^j) of X^N + 1,",
                           "with zeta = e^(i pi / N), so the slots are evaluations of p.",
                           "DELTA, the scale, keeps about log2(DELTA) bits of precision.",
                           "Adding or multiplying polynomials adds or multiplies",
                           "every slot at once."]):
        p.text(40, 200 + j * 20, t, 12.5, INK, anchor="start", step=1)
    p.text(40, 316, "Toy run, N = 16: 8 values, decode error 1.5e-9.", 13, GREEN, "bold", anchor="start", step=1)
    # B: encrypt
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "Encrypt with Ring-LWE; decrypt approximately", 15, INK, "bold", anchor="start")
    p.icon("key", 650, 124, 34, None, None, step=2)
    p.text(680, 116, "secret key s: small coefficients in {-1, 0, 1}", 12.5, INK, anchor="start", step=2)
    p.text(680, 136, "public key (b, a) with b = -a s + e mod q", 12.5, INK, anchor="start", step=2)
    p.box(630, 164, 512, 40, "ct = (c0, c1) = (b u + e0 + m, a u + e1) mod q", step=2, kind="note", size=12.5,
          style="bold")
    p.box(630, 228, 512, 40, "c0 + c1 s = m + small error  (mod q)", step=2, kind="ok", size=12.5, style="bold")
    p.arrow([(886, 204), (886, 228)], None, INK, step=2, width=1.5)
    p.badge(2, 1146, 80, step=2, color=BLUE)
    for j, t in enumerate(["The error stays in the result: CKKS treats it as rounding,",
                           "so decryption returns m plus a tiny error, never m exactly.",
                           "Toy run: 7.3e-8 after encryption, 1.0e-7 after an addition."]):
        p.text(630, 296 + j * 20, t, 12.5, INK, anchor="start", step=2)
    # C: multiply, relinearize, rescale
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, "Multiply, relinearize, rescale", 15, INK, "bold", anchor="start")
    p.box(40, 468, 160, 44, "ct1 x ct2\n(d0, d1, d2)", step=3, kind="process", size=12, style="bold")
    p.box(230, 468, 150, 44, "relinearize\nwith rlk: 3 to 2", step=3, kind="note", size=12, style="bold")
    p.box(410, 468, 160, 44, "rescale: divide\nby DELTA, drop q", step=4, kind="ok", size=12, style="bold")
    p.arrow([(202, 490), (226, 490)], None, INK, step=3)
    p.arrow([(382, 490), (406, 490)], None, INK, step=4)
    p.badge(3, 40, 468, step=3, color=PURPLE)
    p.badge(4, 560, 448, step=4, color=PURPLE)
    chain = [(100, "level 2: 2^100", 300), (70, "level 1: 2^70", 210), (40, "level 0: 2^40", 120)]
    for j, (bits, lab, w) in enumerate(chain):
        y = 540 + j * 44
        p.rect(40, y, w, 24, "#6a3d9a", "#6a3d9a", 1, rx=4, step=4)
        p.text(40 + w + 10, y + 17, lab, 12.5, INK, "bold", anchor="start", step=4)
    p.text(40, 690, "Each multiplication spends one level. Toy run: z1 times z2", 12.5, INK, anchor="start", step=4)
    p.text(40, 708, "with error 5.5e-4 at level 1, times z2 again at level 0.", 12.5, INK, anchor="start", step=4)
    p.text(40, 736, "Scale DELTA^2 after a product returns to DELTA after rescaling.", 12, MUTED, anchor="start", step=4)
    # D
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    if L["d_mode"] == "notes":
        p.text(626, 448, "Out of levels, and what keeps CKKS safe", 15, INK, "bold", anchor="start")
        p.box(630, 468, 512, 40, "level 0: bootstrapping refreshes the modulus", step=5, kind="danger", size=12.5,
              style="bold")
        p.text(630, 532, "Cheon, Han, Kim, Kim, and Song (2018) evaluate decryption", 12.5, INK, anchor="start", step=5)
        p.text(630, 550, "homomorphically to climb back up the chain, at a real cost.", 12.5, INK, anchor="start", step=5)
        p.badge(5, 1146, 448, step=5, color=RED)
        notes = [("Parameters", "N and log2 q from the HE Standard: 218 bits at N = 8192"),
                 ("Decryptions", "results carry noise; flood before sharing them"),
                 ("Libraries", "OpenFHE, Microsoft SEAL, Lattigo, HEaaN")]
        for j, (h, t) in enumerate(notes):
            y = 590 + j * 44
            p.box(630, y, 120, 32, h, step=6, kind="plain", size=12.5, style="bold")
            p.text(762, y + 21, t, 12, INK, anchor="start", step=6)
        p.badge(6, 1146, 590, step=6, color=GREEN)
    else:
        p.text(626, 448, "Private scoring next to a Bedrock agent", 15, INK, "bold", anchor="start")
        p.icon("user-laptop", 660, 500, 44, None, None, step=5)
        p.text(694, 488, "Client encrypts features and keeps the secret key", 12.5, INK, anchor="start", step=5)
        p.text(694, 506, "The ciphertext of 4 features alone is about 331 KB", 12.5, INK, anchor="start", step=5)
        p.badge(5, 1146, 448, step=5, color=BLUE)
        p.icon("robot", 660, 578, 44, None, None, step=6)
        p.badge(6, 1146, 566, step=6, color=BLUE)
        p.text(694, 566, "The agent passes an S3 pointer to the ciphertext", 12.5, INK, anchor="start", step=6)
        p.text(694, 584, "to a Lambda tool that computes w . x + b with TenSEAL", 12.5, INK, anchor="start", step=6)
        p.icon("lock", 660, 652, 40, None, None, step=7)
        p.text(694, 642, "Only the client decrypts: 2.814001 for 2.814", 12.5, GREEN, "bold", anchor="start", step=7)
        p.text(694, 660, "The model and the tool never see the features", 12.5, GREEN, "bold", anchor="start", step=7)
        p.badge(7, 1146, 642, step=7, color=GREEN)
        p.text(626, 728, "Never send decrypted scores back to the server without flooding.", 12, MUTED, anchor="start",
               step=7)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# A map of the pseudorandom vocabulary (ch02) and the AWS services that play each role (bk).
# One drawing, two label sets: the cybersecurity book uses ch02_rng_vocab; the Bedrock book uses bk_rng_vocab.

LABELS = {
    "ch02_rng_vocab": {
        "title": "The pseudorandom vocabulary: where random bits come from, and what each primitive promises",
        "ent": "interrupt timing, RDSEED,\nring oscillators (SP 800-90B)",
        "drbg": "Hash_DRBG, HMAC_DRBG,\nCTR_DRBG; Linux ChaCha20",
        "uses": "keys, nonces, IVs, salts, tokens",
        "prng": "LCG, Mersenne Twister (Python random)",
        "prf": "HMAC-SHA256",
        "prp": "AES",
        "prg": "PRF in counter mode",
        "mac": "every PRF is a MAC;\nnot every MAC is a PRF",
        "kdf": "HKDF: extract, then expand;\nSP 800-108 counter mode",
        "xof": "SHAKE128, SHAKE256:\nyou choose the length",
        "ro": "an ideal public function;\nproofs only (CGH 1998)",
    },
    "bk_rng_vocab": {
        "title": "The pseudorandom vocabulary in AWS: which service plays each role behind a Bedrock application",
        "ent": "nondeterministic source\nin the KMS HSMs",
        "drbg": "KMS: CTR_DRBG, AES-256,\n384-bit seed",
        "uses": "data keys, nonces, session IDs",
        "prng": "Math.random(), java.util.Random",
        "prf": "HMAC-SHA256 in SigV4",
        "prp": "AES inside KMS",
        "prg": "PRF in counter mode",
        "mac": "SigV4 signature on\neach Bedrock request",
        "kdf": "SigV4 key chain; HKDF in\nthe AWS Encryption SDK",
        "xof": "SHAKE256 inside the\nKMS ML-DSA signatures",
        "ro": "an ideal public function;\nproofs only, not a product",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 650, L["title"],
            "The left panel follows random bits from an entropy source through a deterministic random bit generator "
            "to keys and nonces, and sets non-cryptographic PRNGs apart. The right panel relates the PRG, PRF, and "
            "PRP, and shows the MAC, KDF, extendable-output function, and random oracle built on or beside them.")
    # left: where random bits come from
    p.rect(18, 60, 548, 576, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 88, "Where random bits come from", 15, INK, "bold", anchor="start")
    p.card(36, 110, 236, 150, "chip", "Entropy source (TRNG)", L["ent"], ORANGE, step=1, icon_size=40)
    p.badge(1, 258, 120, step=1, color=ORANGE)
    p.arrow([(276, 185), (308, 185)], "seed", ORANGE, step=2, size=12)
    p.card(312, 110, 236, 150, "gear", "DRBG, a CSPRNG", L["drbg"], GREEN, step=2, icon_size=40)
    p.badge(2, 534, 120, step=2, color=GREEN)
    p.arrow([(430, 262), (430, 298)], None, GREEN, step=2)
    p.box(300, 302, 260, 40, L["uses"], step=2, kind="ok", size=13, style="bold")
    p.text(36, 380, "Backtracking resistance", 13.5, GREEN, "bold", anchor="start", step=2)
    p.text(36, 400, "a stolen state reveals no earlier output", 12.5, INK, anchor="start", step=2)
    p.text(36, 428, "Prediction resistance", 13.5, GREEN, "bold", anchor="start", step=2)
    p.text(36, 448, "fresh entropy hides the outputs that follow", 12.5, INK, anchor="start", step=2)
    p.text(36, 476, "SP 800-90C (2025): RBG1, RBG2, RBG3, and RBGC combine the two", 12.5, INK, anchor="start",
           step=2)
    p.rect(36, 500, 512, 120, "#fdeeee", RED, 2, rx=10, step=3)
    p.badge(3, 534, 512, step=3, color=RED)
    p.icon("warning", 74, 560, 40, step=3)
    p.text(110, 534, "PRNG for simulations only", 14, RED, "bold", anchor="start", step=3)
    p.text(110, 558, L["prng"], 12.5, INK, anchor="start", step=3)
    p.text(110, 578, "statistically fine, predictable from a few outputs", 12.5, INK, anchor="start", step=3)
    p.text(110, 598, "never for keys, tokens, or nonces", 12.5, INK, anchor="start", step=3)
    # right: what each primitive promises
    p.rect(582, 60, 580, 576, "#ffffff", INK, 2, rx=12)
    p.text(600, 88, "What each primitive promises", 15, INK, "bold", anchor="start")
    p.card(600, 110, 160, 120, "nodes", "PRG", "stretches a seed;\n" + L["prg"], BLUE, step=4, icon_size=34)
    p.card(792, 110, 160, 120, "key", "PRF", "keyed function;\n" + L["prf"], PURPLE, step=4, icon_size=34)
    p.card(984, 110, 160, 120, "lock", "PRP", "keyed permutation;\n" + L["prp"], ORANGE, step=4, icon_size=34)
    p.badge(4, 1130, 120, step=4, color=PURPLE)
    p.arrow([(762, 150), (788, 150)], None, PURPLE, step=4)
    p.arrow([(788, 196), (762, 196)], None, BLUE, step=4)
    p.arrow([(954, 170), (980, 170)], None, ORANGE, step=4)
    p.text(872, 254, "GGM builds a PRF from a PRG; Luby-Rackoff builds a PRP from a PRF", 12.5, INK, step=4)
    p.arrow([(872, 262), (872, 292), (720, 292), (720, 308)], None, PURPLE, step=5)
    p.arrow([(872, 262), (872, 292), (1024, 292), (1024, 308)], None, PURPLE, step=5)
    p.card(620, 312, 200, 130, "shield", "MAC", L["mac"], GREEN, step=5, icon_size=34)
    p.card(924, 312, 200, 130, "gear", "KDF", L["kdf"], BLUE, step=5,
           icon_size=34)
    p.badge(5, 1130, 322, step=5, color=GREEN)
    p.card(620, 470, 200, 140, "document", "XOF", L["xof"], BLUE, step=6, icon_size=34)
    p.badge(6, 806, 480, step=6, color=BLUE)
    p.card(924, 470, 200, 140, "cloud", "Random oracle", L["ro"], MUTED, step=7, icon_size=34)
    p.badge(7, 1110, 480, step=7, color=INK)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Keyed or not, invertible or not: encodings, hashes, PRFs, PRPs, encryption schemes, and trapdoor permutations.
# One drawing, two label sets: the cybersecurity book uses ch02_keyed_map; the Bedrock book uses bk_keyed_map.

LABELS = {
    "ch02_keyed_map": {
        "title": "Keyed or not, invertible or not: where encodings, hashes, PRFs, PRPs, and encryption schemes sit",
        "enc": ["Base64, hex, UTF-8, DER", "Randomized: OAEP, all-or-nothing", "transforms. Hides nothing."],
        "hash": ["SHA-256, SHA-3", "Modeled as a random oracle; not a", "PRF, since anyone can compute it."],
        "prp": ["AES or DES on one block", "Deterministic: equal blocks give", "equal outputs."],
        "prf": ["HMAC-SHA256, CMAC, KMAC", "Forward AES in CTR and GCM,", "the ChaCha20 block function"],
        "scheme": "AES-GCM, ChaCha20-Poly1305: a nonce makes each encryption differ, a tag catches changes",
        "trap": "RSA: anyone computes x^e mod n; only the private key inverts it. OAEP or PSS goes first.",
    },
    "bk_keyed_map": {
        "title": "Where each kind of primitive appears around one Bedrock call",
        "enc": ["Converse image bytes in Base64,", "the SigV4 canonical request, the", "hex signature. Hides nothing."],
        "hash": ["SHA-256 of the request body", "and of the canonical request,", "inside every SigV4 signature"],
        "prp": ["AES inside the KMS HSMs and", "inside TLS, one 128-bit block", "at a time"],
        "prf": ["HMAC-SHA256: the four SigV4", "steps to kSigning and the", "signature; HKDF in the Encryption SDK"],
        "scheme": "TLS 1.2 or 1.3 suites such as AES-GCM on every call; AES-256-GCM for KMS keys and the Encryption SDK",
        "trap": "RSA KMS keys: OAEP to wrap a key, PSS to sign an agent's record, verified with the public key",
    },
}


def card(p, x, y, w, h, icon, title, lines, color, step, fill):
    p.rect(x, y, w, h, fill, color, 2, rx=10, step=step)
    p.icon(icon, x + 34, y + 40, 40, None, None, step=step)
    p.text(x + 66, y + 34, title, 15, color, "bold", anchor="start", step=step)
    for i, ln in enumerate(lines):
        p.text(x + 66, y + 58 + i * 18, ln, 12.5, INK, anchor="start", step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 722, L["title"],
            "A two by two map. Rows: no key, or a secret key. Columns: anyone or the key holder can invert it, or no "
            "inverse is used. The cells hold encoding, hash, block cipher (PRP), and PRF. Below, an encryption scheme "
            "built from a PRP or PRF with a mode, and a trapdoor permutation.")
    # column and row headers
    p.text(420, 82, "Can be inverted", 15, INK, "bold")
    p.text(860, 82, "Not inverted: one-way, or never run backward", 15, INK, "bold")
    p.text(70, 160, "No key", 15, INK, "bold")
    p.text(70, 322, "Secret key", 15, INK, "bold")
    # grid
    card(p, 160, 100, 520, 132, "document", "Encoding: anyone inverts it", L["enc"], MUTED, 1, "#f4f6f8")
    card(p, 610 + 90, 100, 450, 132, "fingerprint", "Hash: no one inverts it", L["hash"], PURPLE, 2, "#f6f2fa")
    card(p, 160, 262, 520, 132, "lock", "PRP (block cipher): the key inverts it", L["prp"], BLUE, 3, "#eef4fb")
    card(p, 700, 262, 450, 132, "key", "PRF: keyed, never run backward", L["prf"], GREEN, 4, "#eef7ee")
    p.badge(1, 160, 100, step=1, color=MUTED)
    p.badge(2, 700, 100, step=2, color=PURPLE)
    p.badge(3, 160, 262, step=3, color=BLUE)
    p.badge(4, 700, 262, step=4, color=GREEN)
    # scheme built on top
    p.box(160, 450, 990, 64, "Encryption scheme = PRP or PRF + mode + fresh nonce + tag", step=5, kind="ok", size=15,
          style="bold")
    p.text(655, 540, L["scheme"], 12.5, INK, step=5)
    p.arrow([(420, 396), (420, 446)], None, BLUE, step=5)
    p.arrow([(925, 396), (925, 446)], None, GREEN, step=5)
    p.badge(5, 160, 450, step=5, color=GREEN)
    p.icon("shield", 104, 482, 40, None, None, step=5)
    # trapdoor
    p.rect(160, 580, 990, 120, "#fff8ec", ORANGE, 2, rx=10, step=6)
    p.icon("certificate", 194, 628, 44, None, None, step=6)
    p.text(230, 618, "Trapdoor permutation: a public key goes forward, a private key goes back", 15, ORANGE, "bold",
           anchor="start", step=6)
    p.text(230, 644, L["trap"], 12.5, INK, anchor="start", step=6)
    p.text(230, 672, "Ask of any primitive: does it take a secret key, and who can invert it?", 12.5, MUTED,
           anchor="start", step=6)
    p.badge(6, 160, 580, step=6, color=ORANGE)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

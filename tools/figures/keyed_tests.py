import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Four tests behind a Bedrock call: the PRF game, repeated blocks, Base64 bodies, and the SigV4 canonical form.
# One drawing, two label sets: the cybersecurity book uses ch02_keyed_tests; the Bedrock book uses bk_keyed_tests.

LABELS = {
    "ch02_keyed_tests": {
        "title": "Four tests that tell them apart: the PRF game, repeated blocks, decoding with no key, and ambiguity",
        "d_title": "Encode fields without ambiguity before a MAC",
        "d_fix": ["A 4-byte length before each field gives different", "inputs, so the two tags differ."],
        "c_note": ["Randomized encodings exist too: OAEP encodes one message",
                   "differently each time, and anyone can still decode it.",
                   "Only RSA on top turns it into encryption."],
    },
    "bk_keyed_tests": {
        "title": "Four tests behind a Bedrock call: the PRF game, repeated blocks, Base64 bodies, and SigV4's canonical form",
        "d_title": "SigV4 signs one canonical encoding of the request",
        "d_fix": ["SigV4 fixes the order, case, and escaping of every part,", "so one request has exactly one byte string to sign."],
        "c_note": ["Converse sends image and document bytes as Base64 in the",
                   "JSON body. TLS hides them on the wire; Base64 does not,",
                   "so logs that store bodies store the images too."],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, the PRF game played against plain SHA-256. Top right, four equal plaintext blocks "
            "under a block cipher alone and under an encryption scheme. Bottom left, Base64 and OAEP decoded with no "
            "key. Bottom right, two field lists that concatenate to the same bytes, and the fix.")
    # A: PRF game against a plain hash
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "A plain hash fails the PRF game", 15, INK, "bold", anchor="start")
    p.icon("attacker", 80, 150, 54, None, None, step=1)
    p.box(270, 116, 290, 64, "oracle: SHA-256, or a\nrandom function?", step=1, kind="note", size=12.5, style="bold")
    p.arrow([(118, 132), (266, 132)], "query x", INK, step=1)
    p.arrow([(266, 164), (118, 164)], "answer y", INK, step=1, label_dy=18)
    p.box(40, 214, 520, 40, "the adversary computes SHA-256(x) itself: equal to y means SHA-256", step=1, kind="danger",
          size=12.5, style="bold")
    p.badge(1, 560, 80, step=1, color=RED)
    p.text(36, 296, "Demo, 1,000 games in each world: advantage 1.00 against plain", 12.5, INK, anchor="start", step=1)
    p.text(36, 314, "SHA-256, 0.00 against HMAC-SHA256 with a secret key.", 12.5, INK, anchor="start", step=1)
    p.text(36, 350, "A PRF needs a key the attacker does not have.", 13, GREEN, "bold", anchor="start", step=1)
    # B: PRP alone vs scheme
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "A block cipher alone repeats; a scheme does not", 15, INK, "bold", anchor="start")
    p.text(630, 118, "4 equal plaintext blocks", 12.5, INK, "bold", anchor="start", step=2)
    p.text(630, 186, "AES alone (ECB)", 12.5, INK, "bold", anchor="start", step=2)
    p.text(630, 254, "AES-GCM, fresh nonce", 12.5, INK, "bold", anchor="start", step=2)
    cols_b = ["#c0392b", "#1f4e9c", "#2e7d32", "#d9822b"]
    for i in range(4):
        x = 826 + i * 74
        p.rect(x, 100, 62, 28, "#9aa5b1", "#52606d", 1.5, rx=4, step=2)
        p.rect(x, 168, 62, 28, "#6a3d9a", "#52606d", 1.5, rx=4, step=2)
        p.rect(x, 236, 62, 28, cols_b[i], "#52606d", 1.5, rx=4, step=2)
    p.text(1114, 214, "1 distinct block", 12, RED, "bold", anchor="end", step=2)
    p.text(1114, 282, "4 distinct blocks", 12, GREEN, "bold", anchor="end", step=2)
    p.badge(2, 1146, 80, step=2, color=BLUE)
    p.text(626, 324, "Two GCM encryptions of the same message also differ. CTR and", 12.5, INK, anchor="start", step=2)
    p.text(626, 342, "GCM never run AES backward, so a PRF is enough for them.", 12.5, INK, anchor="start", step=2)
    # C: encodings decode with no key
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, "An encoding decodes with no key", 15, INK, "bold", anchor="start")
    p.box(40, 470, 210, 40, "password=hunter2", step=3, kind="plain", size=13, style="bold")
    p.box(320, 470, 250, 40, "cGFzc3dvcmQ9aHVudGVyMg==", step=3, kind="note", size=13, style="bold")
    p.arrow([(252, 482), (316, 482)], None, INK, step=3)
    p.arrow([(316, 500), (252, 500)], None, INK, step=3)
    p.text(284, 540, "Base64 both ways, no key", 12.5, MUTED, step=3)
    p.badge(3, 560, 448, step=3, color=MUTED)
    p.text(36, 584, "Base64 makes 16 bytes into 24 characters, a third longer, and", 12.5, INK, anchor="start", step=3)
    p.text(36, 602, "hides nothing: anyone who sees it reads the password.", 12.5, INK, anchor="start", step=3)
    p.icon("document", 60, 664, 40, None, None, step=3)
    for i, ln in enumerate(L["c_note"]):
        p.text(92, 652 + i * 18, ln, 12.5, INK, anchor="start", step=3)
    # D: ambiguity
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    p.text(626, 448, L["d_title"], 15, INK, "bold", anchor="start")
    p.box(630, 470, 250, 52, "user=al\nice;role=guest", step=4, kind="process", size=12.5, style="bold")
    p.box(630, 540, 250, 52, "user=alice;role=\nguest", step=4, kind="process", size=12.5, style="bold")
    p.box(930, 500, 210, 56, "same bytes, so\nthe same HMAC tag", step=4, kind="danger", size=12.5, style="bold")
    p.arrow([(882, 496), (906, 496), (906, 520), (926, 520)], None, INK, step=4)
    p.arrow([(882, 566), (906, 566), (906, 536), (926, 536)], None, INK, step=4)
    p.badge(4, 1146, 448, step=4, color=RED)
    p.icon("check", 650, 650, 30, None, None, step=5)
    for i, ln in enumerate(L["d_fix"]):
        p.text(680, 646 + i * 18, ln, 12.5, INK, anchor="start", step=5)
    p.badge(5, 1146, 640, step=5, color=GREEN)
    p.text(626, 730, "A tag is only as unique as the encoding under it.", 13, GREEN, "bold", anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

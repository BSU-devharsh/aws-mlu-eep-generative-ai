import os
"""AES round 1 on the FIPS 197 example, with DES round 1 on the classic worked example (cyber) or where AES runs in a
Bedrock call (bk). Every number comes from the checked implementation in ops/ch02_aes_des.py."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

STATES = [("Round 1 input", "00102030405060708090a0b0c0d0e0f0", ["plaintext XOR cipher key", "(AddRoundKey, round key 0)"]),
          ("After SubBytes", "63cab7040953d051cd60e0e7ba70e18c", ["each byte through the S-box:", "GF(2^8) inverse, then affine"]),
          ("After ShiftRows", "6353e08c0960e104cd70b751bacad0e7", ["row r rotates left", "by r bytes"]),
          ("After MixColumns", "5f72641557f5bc92f7be3b291db9f91a", ["each column times a fixed", "matrix over GF(2^8)"]),
          ("Round 2 input", "89d810e8855ace682d1843d8cb128fe4", ["XOR round key 1", "d6aa74fd d2af72fa ..."])]
OPS = ["SubBytes", "ShiftRows", "MixColumns", "AddRoundKey"]
ROWFILL = ["#dbe8f6", "#e8f5e9", "#fff3d6", "#f3e5f5"]

LABELS = {
    "ch02_aes_des": {
        "title": "Inside AES and DES: one AES round on the FIPS 197 example, and one DES Feistel round on the classic example",
        "top": "AES-128 round 1 on FIPS 197 Appendix C.1 (key 000102...0f, plaintext 00112233...ff)", "bottom": "des"},
    "bk_aes_des": {
        "title": "AES in a Bedrock application: one round on the FIPS 197 example, and where AES runs in each call",
        "top": "AES-128 round 1 on FIPS 197 Appendix C.1 (key 000102...0f, plaintext 00112233...ff)", "bottom": "bk"},
}


def grid(p, x, y, hexs, colored, step):
    b = bytes.fromhex(hexs)
    for c in range(4):
        for r in range(4):
            fill = ROWFILL[r] if colored else "#ffffff"
            p.rect(x + c * 30, y + r * 28, 30, 28, fill, "#7b8794", 1, rx=0, step=step)
            p.text(x + c * 30 + 15, y + r * 28 + 19, f"{b[4 * c + r]:02x}", 12.5, INK, step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 800, L["title"],
            "Top, five 4-by-4 AES states for round 1 of the FIPS 197 example, with the operation between each. "
            "Bottom, one DES Feistel round on the classic example, or the places AES runs in a Bedrock call.")
    p.rect(18, 52, 1144, 388, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, L["top"], 15, INK, "bold", anchor="start")
    xs = [52, 272, 492, 712, 932]
    for i, ((lab, hexs, desc), x) in enumerate(zip(STATES, xs)):
        st = 1 if i == 0 else i
        p.text(x + 60, 122, lab, 13, INK, "bold", step=st)
        grid(p, x, 132, hexs, i in (1, 2), st)
        for j, ln in enumerate(desc):
            p.text(x + 60, 266 + j * 17, ln, 12, MUTED, step=st)
        if i:
            p.arrow([(xs[i - 1] + 126, 188), (x - 6, 188)], None, BLUE, step=st)
            p.text((xs[i - 1] + 120 + x) / 2, 172, OPS[i - 1], 12.5, BLUE, "bold", step=st)
            p.badge(i, (xs[i - 1] + 120 + x) / 2, 214, step=st, color=BLUE)
    notes = [("Rounds: 10 for AES-128, 12 for AES-192, 14 for AES-256. The last round skips MixColumns.", INK, "bold"),
             ("Key schedule: w[i] = w[i-Nk] XOR SubWord(RotWord(w[i-1])) XOR Rcon when i mod Nk = 0, else w[i-Nk] XOR w[i-1].", INK, "normal"),
             ("These values match FIPS 197 Appendix C.1, and the code also reproduces C.2 (AES-192) and C.3 (AES-256).", GREEN, "bold")]
    for j, (t, col, wt) in enumerate(notes):
        p.text(36, 340 + j * 26, t, 13, col, wt, anchor="start", step=5)
    p.badge(5, 1136, 340, step=5, color=GREEN)
    p.rect(18, 468, 1144, 316, "#ffffff", INK, 2, rx=12)
    if L["bottom"] == "des":
        p.text(36, 496, "DES round 1 on the classic worked example (key 133457799BBCDFF1, plaintext 0123456789ABCDEF)",
               15, INK, "bold", anchor="start")
        p.box(40, 516, 170, 46, "L0 = CC00CCFF", step=6, kind="plain", size=13, style="bold")
        p.box(250, 516, 170, 46, "R0 = F0AAF0AA", step=6, kind="plain", size=13, style="bold")
        chain = [(470, "Expand E\n32 to 48 bits", "7A15557A1555"), (638, "XOR round key K1\n1B02EFFC7072", "6117BA866527"),
                 (830, "8 S-boxes\n6 bits to 4 each", "5C82B597"), (1000, "Permute P\n32 bits", "234AA9BB")]
        for k, (x, t, v) in enumerate(chain):
            w = 172 if k == 1 else 148                          # the wider label leaves room for its number
            p.box(x, 588, w, 50, t, step=6 + k, kind="process", size=12)
            p.text(x + w / 2, 660, v, 12.5, BLUE, "bold", step=6 + k)
            if k:
                p.arrow([(chain[k - 1][0] + (174 if k == 2 else 150), 613), (x - 2, 613)], None, INK, step=6 + k)
            p.badge(6 + k, x, 588, step=6 + k, color=BLUE)
        p.arrow([(380, 564), (380, 613), (466, 613)], None, INK, step=6)
        p.arrow([(1074, 668), (1074, 694), (139, 694)], "F(R0, K1) = 234AA9BB", PURPLE, step=10, size=12,
                label_at=0.45)
        p.arrow([(125, 706), (125, 728)], None, PURPLE, step=10)
        p.circle(125, 694, 12, "#ffffff", PURPLE, 2, step=10)
        p.text(125, 699, "+", 16, PURPLE, "bold", step=10)
        p.arrow([(125, 564), (125, 680)], None, INK, step=10)
        p.box(40, 730, 170, 44, "R1 = EF4A6544", step=10, kind="ok", size=13, style="bold")
        p.arrow([(300, 564), (300, 726)], "swap", INK, step=10, size=12, label_at=0.75, label_anchor="start", label_dx=6)
        p.box(250, 730, 170, 44, "L1 = R0 = F0AAF0AA", step=10, kind="ok", size=13, style="bold")
        p.badge(10, 222, 752, step=10, color=PURPLE)
        for j, ln in enumerate(["16 such rounds. Decryption runs the same network with the round keys in reverse order.",
                                "DES: 64-bit block, 56-bit key, FIPS 46 (1977). NIST disallowed Triple DES encryption",
                                "after December 31, 2023. The code checks the result against a library."]):
            p.text(450, 728 + j * 18, ln, 12.5, INK, anchor="start", step=10)
    else:
        p.text(36, 496, "Where AES runs in a Bedrock call", 15, INK, "bold", anchor="start")
        p.icon("laptop", 100, 580, 60, "Your application", None, step=6, label_size=13)
        p.icon("cloud", 470, 580, 70, "bedrock-runtime", None, step=6, label_size=13)
        p.arrow([(140, 572), (426, 572)], "TLS 1.3, e.g. TLS_AES_128_GCM_SHA256", BLUE, step=6, size=12)
        p.badge(6, 160, 594, step=6, color=BLUE)
        p.icon("logbook", 470, 700, 46, None, None, step=7)
        p.text(504, 696, "CloudTrail tlsDetails records", 13, INK, "bold", anchor="start", step=7)
        p.text(504, 714, "tlsVersion and cipherSuite for each call", 12.5, INK, anchor="start", step=7)
        p.arrow([(470, 642), (470, 674)], None, INK, step=7)
        p.badge(7, 440, 658, step=7, color=PURPLE)
        p.icon("key", 860, 560, 44, "KMS HSMs", "AES-256 in GCM mode", step=8, label_size=13)
        p.icon("document", 1060, 560, 44, "Encryption SDK", "HKDF, then AES-GCM", step=8, label_size=13)
        p.text(800, 520, "AES-GCM also protects your keys and data", 13, INK, "bold", anchor="start", step=8)
        p.badge(8, 780, 515, step=8, color=GREEN)
        for j, ln in enumerate(["AWS API endpoints have required TLS 1.2 or later since February 27, 2024, and every",
                                "Region has offered TLS 1.3 on its API endpoints since June 2024."]):
            p.text(36, 748 + j * 18, ln, 12.5, INK, anchor="start", step=8)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

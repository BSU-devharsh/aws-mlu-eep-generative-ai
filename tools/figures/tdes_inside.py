import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Inside Triple DES: EDE and keying options, single-DES compatibility, meet-in-the-middle, and the 64-bit block or AWS.
# One drawing, two label sets: the cybersecurity book uses ch02_tdes_inside; the Bedrock book uses bk_tdes_inside.

LABELS = {
    "ch02_tdes_inside": {
        "title": "Inside Triple DES: EDE and its keying options, single-DES compatibility, meet-in-the-middle, and the 64-bit block",
        "d_mode": "retire",
    },
    "bk_tdes_inside": {
        "title": "Triple DES next to a Bedrock application: how EDE works, why it rates 112 bits, and where it still runs",
        "d_mode": "aws",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, the encrypt-decrypt-encrypt structure and the three keying options. Top right, why "
            "the middle step decrypts. Bottom left, the meet-in-the-middle attack. Bottom right, the 64-bit block and "
            "the retirement timeline, or where Triple DES still runs next to AWS.")
    # A: EDE and keying options
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "EDE: encrypt, decrypt, encrypt (NIST SP 800-67)", 15, INK, "bold", anchor="start")
    xs = [40, 150, 260, 370, 480]
    labs = ["P\n64 bits", "E with K1", "D with K2", "E with K3", "C\n64 bits"]
    kinds = ["plain", "process", "note", "process", "ok"]
    for i, (x, t, k) in enumerate(zip(xs, labs, kinds)):
        p.box(x, 100, 86, 46, t, step=1, kind=k, size=12.5, style="bold")
        if i:
            p.arrow([(xs[i - 1] + 88, 123), (x - 4, 123)], None, INK, step=1)
    p.badge(1, 40, 100, step=1, color=BLUE)
    rows = [("Option 1: K1, K2, K3 independent", "168 key bits, rated 112 bits", "ok"),
            ("Option 2: K3 = K1", "112 key bits, rated 80 bits or less", "note"),
            ("Option 3: K1 = K2 = K3", "single DES: compatibility only", "danger")]
    for i, (a, b, k) in enumerate(rows):
        y = 180 + i * 52
        p.box(40, y, 250, 40, a, step=2, kind=k, size=12.5, style="bold")
        p.text(306, y + 25, b, 12.5, INK, anchor="start", step=2)
    p.badge(2, 560, 180, step=2, color=BLUE)
    p.text(36, 352, "Each DES key is 64 bits with 8 parity bits, so a three-key", 12.5, INK, anchor="start", step=2)
    p.text(36, 370, "bundle stores 192 bits and uses 168 of them.", 12.5, INK, anchor="start", step=2)
    # B: why the middle step decrypts
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "Why the middle step decrypts", 15, INK, "bold", anchor="start")
    bx = [630, 736, 856, 948]
    blab = ["E with K", "D with K", "E with K", "C = E with K of P"]
    bkind = ["plain", "plain", "process", "ok"]
    bw = [92, 92, 92, 196]
    for i in range(3):
        p.box(bx[i], 104, bw[i], 40, blab[i], step=3, kind=bkind[i], size=12.5, style="bold")
    for i in range(2):
        p.arrow([(bx[i] + bw[i] + 2, 124), (bx[i + 1] - 4, 124)], None, INK, step=3)
    p.box(948, 160, 196, 40, blab[3], step=3, kind="ok", size=12.5, style="bold")
    p.arrow([(902, 146), (902, 180), (944, 180)], None, INK, step=3)
    p.rect(622, 96, 212, 56, "none", PURPLE, 2, rx=8, step=3, dash=True)
    p.text(729, 176, "the same key cancels out", 12.5, PURPLE, "bold", step=3)
    p.badge(3, 1146, 80, step=3, color=PURPLE)
    p.text(626, 236, "With K1 = K2 = K3, EDE is exactly single DES, so a Triple DES", 12.5, INK, anchor="start", step=3)
    p.text(626, 254, "device can still talk to an old single-DES device.", 12.5, INK, anchor="start", step=3)
    p.box(630, 282, 512, 40, "EEE: E, E, E with three keys", step=3, kind="note", size=12.5, style="bold")
    p.text(626, 348, "EEE has about the same strength with independent keys, but it is", 12.5, INK, anchor="start", step=3)
    p.text(626, 366, "not the standard and cannot fall back to single DES.", 12.5, INK, anchor="start", step=3)
    p.text(626, 390, "Walter Tuchman of IBM proposed EDE in 1978.", 12.5, MUTED, anchor="start", step=3)
    # C: meet in the middle
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, "Meet in the middle: why 168 key bits give 112", 15, INK, "bold", anchor="start")
    p.box(36, 470, 56, 40, "P", step=4, kind="plain", size=13, style="bold")
    p.box(124, 470, 112, 40, "E with every Ka", step=4, kind="process", size=12, style="bold")
    p.box(268, 462, 70, 56, "match\nhere", step=4, kind="danger", size=12, style="bold")
    p.box(370, 470, 112, 40, "D with every Kb", step=4, kind="process", size=12, style="bold")
    p.box(514, 470, 56, 40, "C", step=4, kind="plain", size=13, style="bold")
    p.arrow([(94, 490), (120, 490)], None, INK, step=4)
    p.arrow([(238, 490), (264, 490)], None, INK, step=4)
    p.arrow([(512, 490), (486, 490)], None, INK, step=4)
    p.arrow([(368, 490), (342, 490)], None, INK, step=4)
    p.badge(4, 36, 470, step=4, color=RED)
    p.text(36, 548, "Double DES: store 2^56 values of E(Ka, P), then decrypt C under", 12.5, INK, anchor="start", step=4)
    p.text(36, 566, "every Kb and look each result up: about 2^57 work, not 2^112.", 12.5, INK, anchor="start", step=4)
    p.box(36, 588, 534, 40, "Three-key EDE: 2^56 table + 2^112 pairs (K2, K3) = about 2^112", step=5, kind="danger",
          size=12.5, style="bold")
    p.badge(5, 560, 588, step=5, color=RED)
    p.text(36, 660, "Demo with 14-bit keys: 32,768 DES operations instead of", 12.5, INK, anchor="start", step=5)
    p.text(36, 678, "268,435,456 recovered both keys of double encryption.", 12.5, INK, anchor="start", step=5)
    p.text(36, 712, "Merkle and Hellman (1981): two-key EDE falls to about 2^56", 12.5, MUTED, anchor="start", step=5)
    p.text(36, 730, "work with 2^56 chosen plaintexts.", 12.5, MUTED, anchor="start", step=5)
    # D
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    if L["d_mode"] == "retire":
        p.text(626, 448, "The 64-bit block, and the retirement", 15, INK, "bold", anchor="start")
        bars = [(160, "2^20 blocks = 8 MiB", "cap per key, SP 800-67 Rev. 2 (2017)", GREEN),
                (256, "2^32 blocks = 32 GiB", "block repeats expected (birthday bound)", ORANGE),
                (293, "about 785 GB", "Sweet32 (2016) recovers an HTTPS cookie", RED)]
        for i, (w, a, b, col) in enumerate(bars):
            y = 468 + i * 52
            p.rect(630, y, w, 18, col, col, 1, rx=4, step=6)
            p.text(630 + w + 12, y + 14, a, 12.5, INK, "bold", anchor="start", step=6)
            p.text(630, y + 36, b, 12, INK, anchor="start", step=6)
        p.text(630, 636, "Bar lengths follow log2 of the number of blocks.", 11.5, MUTED, anchor="start", step=6)
        p.badge(6, 1146, 448, step=6, color=ORANGE)
        pts = [(680, "1977", "DES, FIPS 46", BLUE), (780, "1999", "FIPS 46-3 adds TDEA", BLUE),
               (880, "after 2015", "two-key disallowed", ORANGE), (980, "after 2023", "no new encryption", RED),
               (1080, "2024", "SP 800-67 withdrawn", RED)]
        p.poly([(650, 680), (1110, 680)], "none", INK, 3, step=7)
        for i, (x, yr, lab, col) in enumerate(pts):
            p.circle(x, 680, 8, col, col, 2, step=7)
            p.text(x, 662, yr, 12.5, col, "bold", step=7)
            p.text(x, 706 + (i % 2) * 18, lab, 12, INK, step=7)
        p.badge(7, 1146, 662, step=7, color=RED)
    else:
        p.text(626, 448, "Where a Bedrock application still meets Triple DES", 15, INK, "bold", anchor="start")
        p.icon("bank", 654, 496, 40, None, None, step=6)
        p.text(684, 486, "AWS Payment Cryptography key algorithms:", 13, INK, "bold", anchor="start", step=6)
        p.text(684, 504, "TDES_2KEY, TDES_3KEY, AES_128, AES_192, AES_256", 12.5, INK, anchor="start", step=6)
        p.text(684, 522, "Card payment systems still use Triple DES keys.", 12.5, INK, anchor="start", step=6)
        p.badge(6, 1146, 448, step=6, color=ORANGE)
        p.icon("cloud", 654, 586, 40, None, None, step=7)
        p.text(684, 576, "AWS KMS offers no Triple DES key spec;", 13, INK, "bold", anchor="start", step=7)
        p.text(684, 594, "Bedrock calls use TLS 1.2 or later; TLS 1.3 has no 3DES suite.", 12.5, INK, anchor="start", step=7)
        p.icon("check", 652, 660, 30, None, None, step=7)
        p.text(684, 666, "Choose an AES key algorithm for any new key.", 13, GREEN, "bold", anchor="start", step=7)
        p.badge(7, 1146, 576, step=7, color=GREEN)
        p.text(626, 720, "NIST disallowed Triple DES encryption after 2023: its", 12.5, INK, anchor="start", step=7)
        p.text(626, 738, "64-bit block repeats after about 2^32 blocks (Sweet32).", 12.5, INK, anchor="start", step=7)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

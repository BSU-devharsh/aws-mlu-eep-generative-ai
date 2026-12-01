import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# A pseudorandom function drawn four ways: a keyed box, few functions, chaining into a PRG, one-block encryption.
# One drawing, two label sets: the cybersecurity book uses ch02_prf_pictures; the Bedrock book uses bk_prf_pictures.

LABELS = {
    "ch02_prf_pictures": {
        "title": "A pseudorandom function, drawn: a keyed box, few functions, a stream, and one-block encryption",
        "f1": "AES with a 128-bit key is the standard example",
        "f3": "counter mode, F_k(0), F_k(1), F_k(2), gives the same kind of stream",
        "f4": "CPA-secure while r never repeats under one key",
    },
    "bk_prf_pictures": {
        "title": "A pseudorandom function around Bedrock: a keyed box, few functions, a stream, and encryption",
        "f1": "HMAC-SHA256 in SigV4 and AES in KMS play this role",
        "f3": "AES-GCM in KMS and TLS uses the counter form of this stream",
        "f4": "AES-GCM in KMS sends its fresh IV with the ciphertext the same way",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 820, L["title"],
            "Four panels. Top left, an input x enters a box F_k keyed by k and leaves as y, beside a box f that is a "
            "truly random function. Top right, the set of all keys maps into a tiny set of keyed functions inside the "
            "set of all functions on n-bit strings. Bottom left, a random IV enters F_k and each output feeds the next "
            "F_k, giving outputs y1, y2, y3. Bottom right, a random r enters F_k to make a pad that is XORed with the "
            "plaintext, and r travels with the ciphertext.")
    # ---------- 1: keyed box and random function ----------
    p.rect(18, 52, 572, 360, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "A keyed function that acts like a random one", 15, INK, "bold", anchor="start")
    for cx, lab, sub, kind in [(176, "F_k", "y = F_k(x)", "note"), (420, "f", "y = f(x), uniform", "plain")]:
        p.text(cx, 116, "x", 14, INK, "bold", step=1)
        p.arrow([(cx, 124), (cx, 160)], None, INK, step=1)
        p.box(cx - 60, 164, 120, 84, lab, step=1, kind=kind, size=22, style="bold")
        p.arrow([(cx, 250), (cx, 286)], None, INK, step=1)
        p.text(cx, 306, sub, 12.5, INK, step=1)
    p.text(420, 324, "same x, same y", 12.5, INK, step=1)
    p.icon("key", 70, 206, 36, None, None, step=1)
    p.arrow([(90, 206), (112, 206)], None, INK, step=1)
    p.text(70, 236, "k", 13, INK, "bold", step=1)
    p.text(40, 368, "F_k maps n bits to n bits under an n-bit key; f is drawn once", 12.5, INK, anchor="start", step=1)
    p.text(40, 386, "from all such functions. " + L["f1"] + ".", 12.5, INK, anchor="start", step=1)
    p.badge(1, 560, 80, step=1, color=BLUE)

    # ---------- 2: few functions ----------
    p.rect(608, 52, 554, 360, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "2^n keys inside 2^(n·2^n) functions", 15, INK, "bold", anchor="start")
    p.circle(1040, 226, 112, "#f3e8fb", PURPLE, 2, step=2)
    p.text(1040, 172, "all functions f", 13, INK, "bold", step=2)
    p.poly([(706, 196), (1012, 222), (1012, 268), (706, 290)], "#e3eefb", BLUE, 1.5, step=2, opacity=0.9)
    p.circle(686, 244, 50, "#fff8e1", "#c9a227", 2, step=2)
    p.text(686, 240, "2^n", 14, INK, "bold", step=2)
    p.text(686, 258, "keys", 12.5, INK, step=2)
    p.circle(1038, 246, 28, "#e8f5e9", GREEN, 2, step=2)
    p.text(1038, 251, "F_k", 13, INK, "bold", step=2)
    p.text(858, 250, "deterministic F", 13, BLUE, "bold", step=2)
    p.text(630, 350, "A random f on 128-bit strings is a table of 128 x 2^128 = 2^135", 12.5, INK, anchor="start",
           step=2)
    p.text(630, 368, "bits; F_k is named by 128 bits, yet looks the same to D.", 12.5, INK, anchor="start", step=2)
    p.badge(2, 1132, 80, step=2, color=GREEN)

    # ---------- 3: PRF to PRG by chaining ----------
    p.rect(18, 428, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 456, "A PRF gives a PRG: chain the outputs", 15, INK, "bold", anchor="start")
    p.text(110, 500, "random IV", 13, BLUE, "bold", step=3)
    p.arrow([(110, 508), (110, 548)], None, INK, step=3)
    xs = [60, 220, 380]
    for j, x in enumerate(xs):
        p.box(x, 552, 100, 70, "F_k", step=3, kind="note", size=18, style="bold")
        p.arrow([(x + 50, 624), (x + 50, 660)], None, INK, step=3)
        p.text(x + 50, 680, f"y{j + 1}", 14, INK, "bold", step=3)
        if j < 2:
            p.arrow([(x + 100, 640), (x + 130, 640), (x + 130, 530), (x + 210, 530), (x + 210, 548)], None, PURPLE,
                    step=3)
    p.text(530, 592, "...", 18, INK, "bold", step=3)
    p.text(40, 740, "Each output feeds the next call, as in OFB mode;", 12.5, INK, anchor="start", step=3)
    p.text(40, 758, L["f3"] + ".", 12.5, INK, anchor="start", step=3)
    p.badge(3, 560, 456, step=3, color=ORANGE)

    # ---------- 4: PRF encryption ----------
    p.rect(608, 428, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(626, 456, "One-block encryption: c = (r, F_k(r) XOR m)", 15, INK, "bold", anchor="start")
    p.box(760, 476, 170, 34, "random string r", step=4, kind="plain", size=12.5, style="bold")
    p.arrow([(845, 512), (845, 532)], None, INK, step=4)
    p.box(770, 536, 150, 40, "PRF F_k", step=4, kind="process", size=13, style="bold")
    p.icon("key", 712, 556, 32, None, None, step=4)
    p.arrow([(730, 556), (766, 556)], None, INK, step=4)
    p.arrow([(845, 578), (845, 598)], None, INK, step=4)
    p.box(760, 602, 170, 32, "pad F_k(r)", step=4, kind="note", size=12.5, style="bold")
    p.arrow([(845, 636), (845, 656)], None, INK, step=4)
    p.circle(845, 678, 21, "#ffffff", INK, 2, step=4)
    p.text(845, 683, "XOR", 12, INK, "bold", step=4)
    p.arrow([(640, 678), (822, 678)], "plaintext m", BLUE, step=4, label_dy=-10)
    p.arrow([(868, 678), (996, 678)], None, RED, step=4)
    p.arrow([(932, 493), (1080, 493), (1080, 660)], None, MUTED, step=4, dash=True)
    p.box(1000, 664, 150, 32, "c = (r, pad XOR m)", step=4, kind="danger", size=12, style="bold")
    p.text(630, 740, "A fresh r gives a fresh pad for every message;", 12.5, INK, anchor="start", step=4)
    p.text(630, 758, L["f4"] + ".", 12.5, INK, anchor="start", step=4)
    p.badge(4, 1132, 456, step=4, color=RED)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

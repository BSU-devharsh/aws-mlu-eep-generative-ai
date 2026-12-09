import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Pseudorandom generators and functions (ch02) and the two jobs randomness does in a Bedrock application (bk).
# One script, two drawings: the cybersecurity book uses ch02_prg_prf, and the Bedrock book uses bk_seed_vs_secret.


def draw_ch02(name="ch02_prg_prf"):
    p = Fig(1180, 734, "Pseudorandom generators and functions: the games that define them, and what each one builds",
            "Two panels define security as a game: a distinguisher must tell a PRG's output from a truly random "
            "string, or a keyed function from a truly random function. A bottom panel chains the constructions "
            "from a one-way function to a PRG, a PRF, and a PRP, shows the encryption each one yields, and marks "
            "the linear congruential generator as a generator that fails the first game.")
    # 1. PRG game
    p.rect(18, 60, 566, 292, "#eef5fc", BLUE, 2, rx=12, step=1)
    p.badge(1, 566, 78, step=1, color=BLUE)
    p.text(36, 90, "PRG game: real output or true randomness?", 15, BLUE, "bold", anchor="start", step=1)
    p.icon("gear", 86, 172, 50, label="Challenger", step=1, label_size=14)
    p.text(86, 230, "secret coin b", 12.5, INK, step=1)
    p.box(160, 114, 236, 56, "b = 0\nsend r: l truly random bits", step=1, kind="plain", size=13)
    p.box(160, 188, 236, 56, "b = 1\nsend G(s) for a random n-bit seed", step=1, kind="plain", size=13)
    p.arrow([(114, 162), (156, 145)], None, BLUE, step=1, width=2)
    p.arrow([(114, 184), (156, 207)], None, BLUE, step=1, width=2)
    p.arrow([(400, 142), (440, 160)], None, BLUE, step=1, width=2)
    p.arrow([(400, 216), (440, 186)], None, BLUE, step=1, width=2)
    p.icon("search", 486, 172, 50, label="Distinguisher D", step=1, label_size=14)
    p.text(486, 230, "any efficient algorithm", 12.5, INK, step=1)
    p.text(486, 246, "output: a guess b'", 12.5, INK, step=1)
    p.text(301, 300, "Secure: |Pr[D(G(s)) = 1] - Pr[D(r) = 1]| is negligible in n", 13.5, INK, "bold", step=1)
    p.text(301, 324, "An unbounded D always wins: G has at most 2^n outputs among 2^l strings", 12.5, INK, step=1)
    # 2. PRF game
    p.rect(598, 60, 564, 292, "#f3eefa", PURPLE, 2, rx=12, step=2)
    p.badge(2, 1144, 78, step=2, color=PURPLE)
    p.text(616, 90, "PRF game: a keyed function or a random one?", 15, PURPLE, "bold", anchor="start", step=2)
    p.icon("search", 672, 172, 50, label="Distinguisher D", step=2, label_size=14)
    p.text(672, 230, "inputs of its choice", 12.5, INK, step=2)
    p.text(672, 246, "output: a guess b'", 12.5, INK, step=2)
    p.arrow([(708, 160), (826, 160)], "query x", PURPLE, step=2, width=2, size=12.5)
    p.arrow([(826, 186), (708, 186)], "answer y", PURPLE, step=2, width=2, size=12.5, label_dy=20)
    p.icon("server", 856, 172, 50, label="Oracle O", step=2, label_size=14)
    p.box(918, 114, 226, 56, "b = 0\nO is a random function f", step=2, kind="plain", size=13)
    p.box(918, 188, 226, 56, "b = 1\nO is F_k with a random key k", step=2, kind="plain", size=13)
    p.arrow([(884, 162), (914, 145)], None, PURPLE, step=2, width=2, dash=True)
    p.arrow([(884, 184), (914, 207)], None, PURPLE, step=2, width=2, dash=True)
    p.text(880, 300, "Secure: D's advantage at telling F_k from f is negligible in n", 13.5, INK, "bold", step=2)
    p.text(880, 324, "A random f is a table of n·2^n bits; F_k is named by an n-bit key", 12.5, INK, step=2)
    # 3 to 7. constructions
    p.rect(18, 366, 1144, 356, "#ffffff", INK, 2, rx=12)
    p.text(36, 394, "From one assumption to the symmetric ciphers", 15, INK, "bold", anchor="start")
    p.text(1144, 394, "Each arrow is a proof: an attack on what it builds would break what it starts from", 12.5, INK,
           anchor="end")
    cards = [("lock", "One-way function", "easy to compute,\nhard to invert", INK),
             ("nodes", "PRG", "stretches n bits\nto l(n) > n bits", BLUE),
             ("gear", "PRF", "keyed function that\nlooks random", PURPLE),
             ("chip", "PRP", "keyed permutation,\ninvertible with the key", ORANGE)]
    xs = [40, 346, 652, 958]
    steps = [3, 3, 4, 5]
    for (ic, t, sub, col), x, st in zip(cards, xs, steps):
        p.card(x, 410, 180, 128, ic, t, sub, col, step=st, icon_size=40)
    p.badge(3, 214, 420, step=3, color=BLUE)
    p.badge(4, 826, 420, step=4, color=PURPLE)
    p.badge(5, 1132, 420, step=5, color=ORANGE)
    p.arrow([(222, 478), (342, 478)], "HILL\n1999", BLUE, step=3, label_dy=-24)
    p.arrow([(528, 478), (648, 478)], "GGM tree\n1986", PURPLE, step=4, label_dy=-24)
    p.arrow([(834, 478), (954, 478)], "Luby-Rackoff\n1988", ORANGE, step=5, label_dy=-24)
    p.arrow([(648, 506), (530, 506)], None, PURPLE, step=4)
    p.text(589, 526, "PRF to PRG:", 12, PURPLE, "bold", step=4)
    p.text(589, 542, "counter mode", 12, PURPLE, "bold", step=4)
    # 6. what each builds
    p.box(336, 606, 200, 84, "Stream cipher\nc = m XOR G(k)\nEAV-secure; never reuse k", step=6, kind="ok", size=13)
    p.box(642, 606, 200, 84, "Randomized encryption\nc = (r, F_k(r) XOR m)\nCPA-secure with a fresh r", step=6,
          kind="ok", size=13)
    p.box(948, 606, 200, 84, "Block cipher such as AES\nmodes: CTR, CBC, GCM\nSection 2.6", step=6, kind="ok", size=13)
    p.arrow([(436, 540), (436, 602)], None, GREEN, step=6)
    p.arrow([(742, 540), (742, 602)], None, GREEN, step=6)
    p.arrow([(1048, 540), (1048, 602)], None, GREEN, step=6)
    p.badge(6, 1150, 606, step=6, color=GREEN)
    # 7. LCG fails
    p.box(30, 600, 228, 96, "LCGs fail the PRG game\nthe low bit alternates, and\ntwo java.util.Random outputs\n"
          "reveal its whole state", step=7, kind="danger", size=13)
    p.badge(7, 254, 604, step=7, color=RED)
    p.save(OUT + name)


def draw_bk(name="bk_seed_vs_secret"):
    p = Fig(1180, 520, "Two jobs for randomness in a Bedrock application: a seed you can log, and a secret no one can guess",
            "Three lanes. The first shows the seed of a Stability AI image model, which sets the starting noise and "
            "can be stored with the prompt. The second shows a cryptographically secure generator supplying session IDs, tokens, "
            "nonces, and data keys. The third warns against general-purpose generators for secrets.")
    # 1. seed
    p.rect(18, 60, 1144, 146, "#eef5fc", BLUE, 2, rx=12, step=1)
    p.badge(1, 1144, 78, step=1, color=BLUE)
    p.text(36, 88, "Reproducible: a seed you may log", 15, BLUE, "bold", anchor="start", step=1)
    p.icon("laptop", 86, 140, 46, label="Your app", step=1, label_size=13)
    p.box(156, 110, 330, 60, "seed = 731\nyour choice from 1 to 4,294,967,294; 0 means random", step=1, kind="plain", size=13)
    p.arrow([(114, 140), (152, 140)], None, BLUE, step=1)
    p.arrow([(490, 140), (532, 140)], None, BLUE, step=1)
    p.icon("robot", 566, 136, 46, label="SD 3.5 Large", step=1, label_size=13)
    p.text(566, 190, "starting noise comes from the seed", 12, INK, step=1)
    p.arrow([(600, 140), (690, 140)], None, BLUE, step=1)
    p.icon("document", 724, 136, 46, label="Image file", step=1, label_size=13)
    p.text(800, 122, "Not a secret", 13.5, INK, "bold", anchor="start", step=1)
    p.text(800, 142, "store it with the prompt so you can rerun the request;", 12.5, INK, anchor="start", step=1)
    p.text(800, 160, "a different seed starts from different noise", 12.5, INK, anchor="start", step=1)
    # 2. secret
    p.rect(18, 220, 1144, 150, "#e8f5e9", GREEN, 2, rx=12, step=2)
    p.badge(2, 1144, 238, step=2, color=GREEN)
    p.text(36, 248, "Secret: a value no one may guess", 15, GREEN, "bold", anchor="start", step=2)
    p.icon("code", 86, 304, 46, label="Your code", step=2, label_size=13)
    p.box(156, 268, 300, 76, "A cryptographically secure generator\nPython secrets, Java SecureRandom,\n"
          "or KMS GenerateRandom (up to 1,024 bytes)", step=2, kind="plain", size=13)
    p.arrow([(114, 304), (152, 304)], None, GREEN, step=2)
    uses = [("idcard", "Session IDs", "unguessable, bound to the user"), ("key", "API tokens", "long, random, revocable"),
            ("lock", "Nonces and data keys", "fresh for every message")]
    for k, (ic, t, d) in enumerate(uses):
        x = 570 + k * 180
        p.icon(ic, x, 296, 40, step=2)
        p.text(x, 336, t, 13, INK, "bold", step=2)
        p.text(x, 353, d, 12, INK, step=2)
    p.arrow([(460, 304), (540, 300)], None, GREEN, step=2)
    p.text(1110, 296, "Inside KMS", 12, INK, "bold", anchor="end", step=2)
    p.text(1110, 312, "CTR_DRBG, AES-256, HSMs", 12, INK, anchor="end", step=2)
    # 3. wrong tool
    p.rect(18, 384, 1144, 120, "#fdeeee", RED, 2, rx=12, step=3)
    p.badge(3, 1144, 402, step=3, color=RED)
    p.icon("warning", 70, 444, 44, step=3)
    p.text(110, 420, "Never for secrets: Math.random(), java.util.Random, or Python's random module", 14, RED, "bold",
           anchor="start", step=3)
    p.text(110, 446, "Two java.util.Random outputs reveal its 48-bit state, so every later value is predictable.", 12.5,
           INK, anchor="start", step=3)
    p.text(110, 468, "Libbitcoin Explorer's bx seed had only 32 bits of entropy; attackers drained wallets in 2023.",
           12.5, INK, anchor="start", step=3)
    p.save(OUT + name)


if __name__ == "__main__":
    draw_ch02()
    draw_bk()
    print("ok")

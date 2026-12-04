import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Hash internals (Merkle-Damgard chain, a Davies-Meyer compression function, generic attack costs, the birthday
# curve), MACs for long messages (naive per-block tags and their attacks, the index-length-nonce fix, hash-and-MAC),
# and AWS Signature Version 4 for a Bedrock request versus Bedrock API keys.


def draw_hash(name="ch02_hash_internals"):
    p = Fig(1180, 712, "Inside a hash function: the Merkle-Damgard chain, a Davies-Meyer step, and what generic attacks cost",
            "The top panel chains a compression function over padded message blocks from an initial value to the "
            "digest. The lower left panel opens one compression step built from a block cipher with a feed-forward "
            "XOR. The lower right panel lists the generic cost of preimage, second-preimage, and collision attacks "
            "and plots the birthday curve.")
    # 1-3 Merkle-Damgard
    p.rect(18, 60, 1144, 250, "#eef5fc", BLUE, 2, rx=12)
    p.text(36, 88, "Merkle-Damgard: one small function, chained", 15, BLUE, "bold", anchor="start")
    p.box(36, 186, 100, 50, "IV\nfixed start", step=2, kind="plain", size=13)
    xs = [236, 476, 716]
    labels = ["M1", "M2", "M3 + length"]
    for k, (x, lab) in enumerate(zip(xs, labels)):
        st = 1 if k == 2 else 2
        p.box(x - 10 if k < 2 else x - 30, 108, 130 if k == 2 else 90, 40, lab, step=st, kind="note", size=14,
              style="bold")
        p.arrow([(x + 35, 150), (x + 35, 182)], None, INK, step=2)
        p.box(x - 20, 184, 110, 54, "f", step=2, kind="process", size=18, style="bold")
    p.arrow([(140, 211), (212, 211)], None, BLUE, step=2)
    p.arrow([(330, 211), (452, 211)], "H1", BLUE, step=2)
    p.arrow([(570, 211), (692, 211)], "H2", BLUE, step=2)
    p.arrow([(810, 211), (908, 211)], "H3", BLUE, step=3)
    p.box(912, 180, 230, 62, "digest = H3\nthe final state itself", step=3, kind="ok", size=13)
    p.badge(1, 840, 116, step=1, color=BLUE)
    p.text(752, 94, "padding ends with the message length", 12.5, INK, step=1)
    p.badge(2, 210, 172, step=2, color=BLUE)
    p.badge(3, 1130, 184, step=3, color=BLUE)
    p.text(590, 272, "If f is collision-resistant, so is the whole hash (Merkle and Damgard, 1989)", 13.5, INK, "bold",
           step=2)
    p.text(590, 294, "Because the digest is the last state, H(K || M) can be extended: use HMAC, not a key prefix", 12.5,
           INK, step=3)
    # 4 Davies-Meyer
    p.rect(18, 326, 560, 372, "#fff7ef", ORANGE, 2, rx=12, step=4)
    p.badge(4, 560, 344, step=4, color=ORANGE)
    p.text(36, 354, "One step of f, built from a block cipher", 15, ORANGE, "bold", anchor="start", step=4)
    p.box(40, 446, 120, 56, "chaining\nvalue in", step=4, kind="plain", size=13, style="normal")
    p.box(212, 434, 140, 80, "E\nblock cipher", step=4, kind="process", size=15)
    p.box(222, 376, 120, 36, "message block", step=4, kind="note", size=13, style="bold")
    p.arrow([(282, 412), (282, 430)], "key", ORANGE, step=4, size=12, label_dy=0, label_dx=22)
    p.arrow([(164, 474), (208, 474)], None, ORANGE, step=4)
    p.arrow([(356, 474), (404, 474)], None, ORANGE, step=4)
    p.raw('<circle cx="420" cy="474" r="15" fill="#ffffff" stroke="%s" stroke-width="2.2"/>'
          '<line x1="408" y1="474" x2="432" y2="474" stroke="%s" stroke-width="2.2"/>'
          '<line x1="420" y1="462" x2="420" y2="486" stroke="%s" stroke-width="2.2"/>' % (ORANGE, ORANGE, ORANGE),
          step=4)
    p.arrow([(100, 504), (100, 540), (420, 540), (420, 492)], "feed-forward", ORANGE, step=4, label_dy=18, size=12.5)
    p.arrow([(437, 474), (452, 474)], None, ORANGE, step=4)
    p.box(456, 446, 106, 56, "chaining\nvalue out", step=4, kind="plain", size=13, style="normal")
    p.text(298, 590, "Davies-Meyer: out = E_block(in) XOR in", 14, INK, "bold", step=4)
    p.text(298, 614, "SHA-256's f is this shape: E is SHACAL-2, and the XOR is word-wise addition", 12.5, INK, step=4)
    p.text(298, 636, "Drop the feed-forward and f runs backward: a collision costs one decryption", 12.5, INK, step=4)
    p.text(298, 658, "Black, Rogaway, and Shrimpton (2002) proved it collision-resistant for an ideal cipher", 12.5, INK, step=4)
    # 5 generic attacks
    p.rect(594, 326, 568, 372, "#ffffff", INK, 2, rx=12, step=5)
    p.badge(5, 1144, 344, step=5, color=INK)
    p.text(612, 354, "What a generic attack costs on an n-bit hash", 15, INK, "bold", anchor="start", step=5)
    rows = [("Goal", "Generic cost", "SHA-256"), ("Preimage", "2^n", "2^256"),
            ("Second preimage", "2^n, less for long targets", "2^256"), ("Collision", "2^(n/2), birthday", "2^128")]
    for r, (a, b, c) in enumerate(rows):
        y = 386 + r * 26
        wt = "bold" if r == 0 else "normal"
        p.text(616, y, a, 13, INK, wt, anchor="start", step=5)
        p.text(770, y, b, 13, INK, wt, anchor="start", step=5)
        p.text(1060, y, c, 13, INK, wt, anchor="start", step=5)
    p.raw('<line x1="612" y1="394" x2="1144" y2="394" stroke="#9aa5b1" stroke-width="1"/>', step=5)
    # 6 birthday curve
    x0, y0, W, H = 660, 668, 300, 120
    pts = " ".join("%.1f,%.1f" % (x0 + W * t / 30 * 3 / 3, y0 - H * (1 - math.exp(-(t / 10) ** 2 / 2)))
                   for t in range(0, 31))
    p.raw('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.5"/>' % (x0, y0, x0 + W, y0, INK), step=6)
    p.raw('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.5"/>' % (x0, y0, x0, y0 - H, INK), step=6)
    p.raw('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5"/>' % (pts, PURPLE), step=6)
    xh = x0 + W * math.sqrt(2 * math.log(2)) / 3
    p.raw('<line x1="%.1f" y1="%d" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.2" stroke-dasharray="4 3"/>'
          '<line x1="%d" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.2" stroke-dasharray="4 3"/>'
          % (xh, y0, xh, y0 - H / 2, PURPLE, x0, y0 - H / 2, xh, y0 - H / 2, PURPLE), step=6)
    p.text(x0 - 6, y0 - H / 2 + 4, "50%", 11.5, INK, anchor="end", step=6)
    p.text(x0 - 6, y0 - H + 4, "100%", 11.5, INK, anchor="end", step=6)
    p.text(x0 + W / 2, y0 + 20, "draws k, as a multiple of sqrt(m)", 12, INK, step=6)
    p.text(xh - 8, y0 - H / 2 - 8, "1.18", 12, PURPLE, "bold", anchor="end", step=6)
    p.badge(6, 990, 552, step=6, color=PURPLE)
    p.text(990, 584, "Birthday bound", 13.5, PURPLE, "bold", anchor="start", step=6)
    p.text(990, 604, "Pr = 1 - exp(-k^2 / 2m)", 12.5, INK, anchor="start", step=6)
    p.text(990, 624, "m = 365 days: k = 23", 12.5, INK, anchor="start", step=6)
    p.text(990, 644, "m = 2^256: k = 2^128", 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


def draw_mac(name="ch02_mac_domain"):
    p = Fig(1180, 680, "MACs for long messages: three shortcuts that fail, and two constructions that work",
            "The top panel tags each block of a message separately and shows the reorder, truncation, and "
            "mix-and-match attacks. The middle panel adds a fresh nonce, the block index, and the message length "
            "to every tagged block. The bottom panel hashes the message and tags the digest with a fixed-length MAC.")
    # 1-3 naive
    p.rect(18, 60, 1144, 214, "#fdeeee", RED, 2, rx=12)
    p.text(36, 88, "Tag each block on its own: t_i = F_k(m_i)", 15, RED, "bold", anchor="start")
    for k in range(3):
        x = 60 + k * 150
        p.box(x, 112, 110, 36, "m%d" % (k + 1), kind="note", size=14, style="bold")
        p.arrow([(x + 55, 150), (x + 55, 172)], None, INK)
        p.box(x + 15, 174, 80, 34, "F_k", kind="process", size=14, style="bold")
        p.arrow([(x + 55, 210), (x + 55, 226)], None, INK)
        p.text(x + 55, 244, "t%d" % (k + 1), 14, INK, "bold")
    attacks = [("Reorder", "swap two blocks with", "their tags"), ("Truncate", "drop the last blocks", "and their tags"),
               ("Mix and match", "splice blocks and tags", "from two messages")]
    for k, (t, a, b) in enumerate(attacks):
        x = 560 + k * 196
        st = k + 1
        p.icon("warning", x + 18, 150, 30, step=st)
        p.badge(st, x + 168, 112, step=st, color=RED)
        p.text(x + 40, 146, t, 14, RED, "bold", anchor="start", step=st)
        p.text(x + 40, 168, a, 12.5, INK, anchor="start", step=st)
        p.text(x + 40, 186, b, 12.5, INK, anchor="start", step=st)
    p.text(850, 240, "Every forged message carries only valid tags", 13, INK, "bold")
    # 4 fix
    p.rect(18, 290, 1144, 162, "#e8f5e9", GREEN, 2, rx=12, step=4)
    p.badge(4, 1144, 308, step=4, color=GREEN)
    p.text(36, 318, "Bind every block to its message: t_i = F_k(r || i || length || m_i)", 15, GREEN, "bold",
           anchor="start", step=4)
    for k in range(3):
        x = 60 + k * 190
        p.box(x, 336, 160, 32, "r || %d || length || m%d" % (k + 1, k + 1), step=4, kind="note", size=12.5,
              style="bold")
        p.arrow([(x + 80, 368), (x + 80, 396)], None, INK, step=4)
        p.box(x + 40, 396, 80, 28, "F_k", step=4, kind="process", size=13, style="bold")
    p.text(640, 352, "fresh random r per message stops mix and match", 12.5, INK, anchor="start", step=4)
    p.text(640, 374, "the index i stops reordering", 12.5, INK, anchor="start", step=4)
    p.text(640, 396, "the total length stops truncation", 12.5, INK, anchor="start", step=4)
    p.text(640, 418, "secure if F is a PRF, but one PRF call per short block", 12.5, INK, anchor="start", step=4)
    # 5 CBC-MAC  6 hash-and-MAC
    p.rect(18, 468, 560, 198, "#eef5fc", BLUE, 2, rx=12, step=5)
    p.badge(5, 560, 486, step=5, color=BLUE)
    p.text(36, 496, "CBC-MAC: one chain, last block is the tag", 15, BLUE, "bold", anchor="start", step=5)
    for k in range(3):
        x = 50 + k * 170
        cx = x + 35
        p.box(x, 508, 70, 28, "m%d" % (k + 1), step=5, kind="note", size=13, style="bold")
        p.box(x + 5, 604, 60, 28, "F_k", step=5, kind="process", size=13, style="bold")
        if k == 0:
            p.arrow([(cx, 536), (cx, 604)], None, INK, step=5)
        else:
            p.arrow([(cx, 536), (cx, 557)], None, INK, step=5)
            p.raw('<circle cx="%d" cy="568" r="11" fill="#ffffff" stroke="%s" stroke-width="2"/>'
                  '<line x1="%d" y1="568" x2="%d" y2="568" stroke="%s" stroke-width="2"/>'
                  '<line x1="%d" y1="557" x2="%d" y2="579" stroke="%s" stroke-width="2"/>'
                  % (cx, BLUE, cx - 11, cx + 11, BLUE, cx, cx, BLUE), step=5)
            p.arrow([(cx, 579), (cx, 604)], None, INK, step=5)
        if k < 2:
            p.arrow([(x + 66, 618), (x + 150, 618), (x + 150, 568), (x + 193, 568)], None, BLUE, step=5)
    p.arrow([(457, 618), (490, 618)], None, BLUE, step=5)
    p.text(498, 623, "tag", 14, INK, "bold", anchor="start", step=5)
    p.text(298, 652, "secure only for one fixed length (Section 2.8 forges the rest)", 12.5, INK, step=5)
    p.rect(594, 468, 568, 198, "#f3eefa", PURPLE, 2, rx=12, step=6)
    p.badge(6, 1144, 486, step=6, color=PURPLE)
    p.text(612, 496, "Hash-and-MAC: t = MAC_k(H(m))", 15, PURPLE, "bold", anchor="start", step=6)
    p.box(616, 532, 90, 40, "m, any length", step=6, kind="note", size=12.5, style="bold")
    p.arrow([(710, 552), (744, 552)], None, PURPLE, step=6)
    p.box(748, 532, 70, 40, "H", step=6, kind="process", size=15, style="bold")
    p.arrow([(822, 552), (856, 552)], None, PURPLE, step=6)
    p.box(860, 532, 80, 40, "H(m)", step=6, kind="note", size=13, style="bold")
    p.arrow([(944, 552), (978, 552)], None, PURPLE, step=6)
    p.box(982, 532, 76, 40, "MAC_k", step=6, kind="process", size=13, style="bold")
    p.arrow([(1062, 552), (1096, 552)], None, PURPLE, step=6)
    p.text(1116, 557, "t", 15, INK, "bold", step=6)
    p.text(878, 618, "secure if H is collision-resistant and the MAC is secure", 12.5, INK, step=6)
    p.text(878, 640, "one collision in H is one forgery; HMAC follows this pattern", 12.5, INK, step=6)
    p.save(OUT + name)


def draw_bk(name="bk_sigv4"):
    p = Fig(1180, 614, "How a Bedrock request is signed with SigV4, and what an API key changes",
            "The top lane hashes the canonical request, builds the string to sign, and computes an HMAC with a "
            "derived signing key. The middle lane derives that key from the secret access key through four HMAC "
            "steps. The bottom lane compares short-term and long-term Bedrock API keys, which are bearer tokens.")
    # 1-3 signing
    p.rect(18, 60, 1144, 190, "#eef5fc", BLUE, 2, rx=12)
    p.text(36, 88, "Sign the request", 15, BLUE, "bold", anchor="start")
    p.box(36, 110, 230, 92, "Canonical request\nPOST /model/.../converse\nsigned headers\nSHA-256 of the body",
          step=1, kind="note", size=12.5)
    p.badge(1, 252, 116, step=1, color=BLUE)
    p.arrow([(270, 156), (326, 156)], "SHA-256", BLUE, step=2, size=12)
    p.box(330, 110, 300, 92, "String to sign\nAWS4-HMAC-SHA256, timestamp\n20261201/us-east-1/bedrock/aws4_request\n"
          "hash of the canonical request", step=2, kind="note", size=12.5)
    p.badge(2, 616, 116, step=2, color=BLUE)
    p.arrow([(634, 156), (720, 156)], "HMAC-SHA256", BLUE, step=3, size=12)
    p.box(724, 110, 240, 92, "Signature\nAuthorization header: key ID,\nscope, signed header names,\nand the signature",
          step=3, kind="ok", size=12.5)
    p.badge(3, 950, 116, step=3, color=BLUE)
    p.text(1062, 140, "Bedrock's check", 12.5, INK, "bold", step=3)
    p.text(1062, 160, "recomputes the signature", 12.5, INK, step=3)
    p.text(1062, 180, "and rejects a mismatch or", 12.5, INK, step=3)
    p.text(1062, 198, "a request over 5 minutes old", 12.5, INK, step=3)
    p.text(590, 236, "The body's hash is inside the signature, so a changed prompt fails verification", 13, INK, "bold",
           step=2)
    # 4 key chain
    p.rect(18, 264, 1144, 150, "#fff7ef", ORANGE, 2, rx=12, step=4)
    p.badge(4, 1144, 282, step=4, color=ORANGE)
    p.text(36, 292, "Derive the signing key: four HMAC-SHA256 steps", 15, ORANGE, "bold", anchor="start", step=4)
    chain = [("secret key", None), ("kDate", "20261201"), ("kRegion", "us-east-1"), ("kService", "bedrock"),
             ("kSigning", "aws4_request")]
    for k, (t, inp) in enumerate(chain):
        x = 40 + k * 228
        p.box(x, 330, 130, 40, ("AWS4 + " + t) if k == 0 else t, step=4, kind="note" if k == 0 else "process",
              size=13, style="bold")
        if k:
            p.arrow([(x - 96, 350), (x - 4, 350)], inp, ORANGE, step=4, size=12)
    p.text(590, 398, "The secret never travels; a leaked kSigning works for one day, one Region, one service", 13, INK,
           step=4)
    # 5-6 API keys
    p.rect(18, 428, 560, 172, "#e8f5e9", GREEN, 2, rx=12, step=5)
    p.badge(5, 560, 446, step=5, color=GREEN)
    p.icon("key", 62, 506, 40, step=5)
    p.text(92, 476, "Short-term API key", 15, GREEN, "bold", anchor="start", step=5)
    for i, line in enumerate(["a presigned SigV4 URL used as a bearer token",
                              "valid up to 12 hours or the session, whichever is shorter",
                              "inherits the permissions of the principal that made it",
                              "AWS recommends it over long-term keys for production"]):
        p.text(92, 504 + i * 22, line, 12.5, INK, anchor="start", step=5)
    p.rect(594, 428, 568, 172, "#fdeeee", RED, 2, rx=12, step=6)
    p.badge(6, 1144, 446, step=6, color=RED)
    p.icon("warning", 636, 506, 40, step=6)
    p.text(666, 476, "Long-term API key", 15, RED, "bold", anchor="start", step=6)
    for i, line in enumerate(["an IAM service-specific credential, sent as a bearer token",
                              "anyone who holds it can call Bedrock until it expires",
                              "for exploration only, says the Bedrock User Guide",
                              "limit with bedrock:CallWithBearerToken and bearerTokenType"]):
        p.text(666, 504 + i * 22, line, 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    draw_hash()
    draw_mac()
    draw_bk()
    print("ok")

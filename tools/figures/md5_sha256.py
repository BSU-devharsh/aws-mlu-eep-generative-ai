import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Inside MD5 and SHA-256: compression functions, a real MD5 collision, and length extension or the hashes around Bedrock.
# One drawing, two label sets: the cybersecurity book uses ch02_md5_sha256; the Bedrock book uses bk_md5_sha256.

LABELS = {
    "ch02_md5_sha256": {
        "title": "Inside MD5 and SHA-256: compression functions, a real MD5 collision, and length extension",
        "d_mode": "status",
    },
    "bk_md5_sha256": {
        "title": "MD5 and SHA-256 around a Bedrock application: inside each hash, a real collision, and what to use",
        "d_mode": "aws",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, the MD5 compression function. Top right, the SHA-256 compression function. Bottom "
            "left, a real MD5 collision traced through the chaining values. Bottom right, length extension and the "
            "status of MD5, SHA-1, and SHA-256, or where they appear around a Bedrock application.")
    # A: MD5
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "MD5 compression (RFC 1321, 1992)", 15, INK, "bold", anchor="start")
    for i, w in enumerate("ABCD"):
        p.box(40 + i * 66, 100, 56, 36, w, step=1, kind="process", size=14, style="bold")
    p.text(310, 124, "4 words of 32 bits = 128-bit state", 12.5, INK, anchor="start", step=1)
    p.box(40, 156, 520, 44, "B + ((A + f(B, C, D) + X[k] + T[i]) <<< s)", step=1, kind="note", size=13, style="bold")
    rows = [("64 steps: 4 rounds of 16, with f = F, G, H, then I", INK),
            ("T[i] = floor(2^32 |sin(i)|), little-endian words", INK),
            ("Feed-forward: add the input state at the end", INK)]
    for j, (t, col) in enumerate(rows):
        p.text(40, 228 + j * 22, t, 12.5, col, anchor="start", step=1)
    p.badge(1, 560, 80, step=1, color=BLUE)
    p.text(36, 330, "Collisions since 2004, now in under a second.", 13, RED, "bold", anchor="start", step=1)
    p.text(36, 352, "RFC 6151 (2011): MD5 must not be used for digital", 12.5, INK, anchor="start", step=1)
    p.text(36, 370, "signatures or anything else that needs collision resistance.", 12.5, INK, anchor="start", step=1)
    # B: SHA-256
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "SHA-256 compression (FIPS 180-4)", 15, INK, "bold", anchor="start")
    for i, w in enumerate("ABCDEFGH"):
        p.box(630 + i * 50, 100, 42, 36, w, step=2, kind="process", size=14, style="bold")
    p.text(1038, 124, "8 words", 12.5, INK, anchor="start", step=2)
    p.box(630, 156, 512, 40, "T1 = H + Sigma1(E) + Ch(E, F, G) + K[t] + W[t]", step=2, kind="note", size=12.5,
          style="bold")
    p.box(630, 204, 512, 40, "T2 = Sigma0(A) + Maj(A, B, C);  A = T1 + T2,  E = D + T1", step=2, kind="note",
          size=12.5, style="bold")
    rows = ["64 rounds; W[16..63] mixed from the block with sigma0, sigma1",
            "K: cube roots of the first 64 primes; IV: square roots of 8",
            "Big-endian words; feed-forward; 256-bit output"]
    for j, t in enumerate(rows):
        p.text(630, 272 + j * 22, t, 12.5, INK, anchor="start", step=2)
    p.badge(2, 1146, 80, step=2, color=BLUE)
    p.text(626, 360, "No practical attack: about 2^128 work to find a collision.", 13, GREEN, "bold", anchor="start",
           step=2)
    # C: collision
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, "A real MD5 collision, block by block", 15, INK, "bold", anchor="start")
    p.box(40, 466, 120, 40, "M: block 1", step=3, kind="process", size=12.5, style="bold")
    p.box(40, 520, 120, 40, "M': block 1", step=3, kind="danger", size=12.5, style="bold")
    p.box(196, 492, 150, 44, "chaining values\ndiffer slightly", step=3, kind="note", size=12, style="bold")
    p.arrow([(162, 486), (178, 486), (178, 506), (192, 506)], None, INK, step=3)
    p.arrow([(162, 540), (178, 540), (178, 522), (192, 522)], None, INK, step=3)
    p.box(380, 492, 180, 44, "block 2: values match", step=4, kind="ok", size=12, style="bold")
    p.arrow([(348, 514), (376, 514)], None, INK, step=4)
    p.text(40, 592, "Two 128-byte messages, 6 bits apart, both hash to", 12.5, INK, anchor="start", step=4)
    p.text(40, 610, "79054025255fb1a26e4bc422aef54eb4; any common suffix keeps it.", 12.5, INK, anchor="start", step=4)
    p.badge(3, 40, 466, step=3, color=RED)
    p.badge(4, 560, 448, step=4, color=RED)
    tl = [(70, "2004", "Wang et al."), (190, "2007", "chosen prefix"), (310, "2008", "rogue CA"),
          (430, "2012", "Flame malware")]
    p.poly([(56, 672), (540, 672)], "none", INK, 2.5, step=4)
    for x, yr, lab in tl:
        p.circle(x, 672, 7, RED, RED, 2, step=4)
        p.text(x, 656, yr, 12.5, RED, "bold", step=4)
        p.text(x, 698, lab, 12, INK, step=4)
    # D
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    if L["d_mode"] == "status":
        p.text(626, 448, "Length extension, and where each hash stands", 15, INK, "bold", anchor="start")
        p.box(630, 466, 150, 40, "H(secret || m)", step=5, kind="process", size=12.5, style="bold")
        p.box(812, 466, 330, 40, "continue from it: + padding + extra", step=5, kind="danger", size=12.5,
              style="bold")
        p.arrow([(782, 486), (808, 486)], None, INK, step=5)
        p.text(630, 532, "The digest is the last chaining value, so anyone can extend it.", 12.5, INK, anchor="start",
               step=5)
        p.text(630, 550, "HMAC and SHA-3 are immune; the demo forges a valid digest.", 12.5, INK, anchor="start",
               step=5)
        p.badge(5, 1146, 448, step=5, color=RED)
        st = [("MD5", "collisions in under a second; never for signatures", RED),
              ("SHA-1", "SHAttered 2017, Shambles 2020; NIST retires it by 2030", ORANGE),
              ("SHA-256", "no practical attack; 128-bit collision strength", GREEN)]
        for j, (nm, t, col) in enumerate(st):
            y = 592 + j * 42
            p.box(630, y, 90, 32, nm, step=6, kind="plain", size=12.5, style="bold")
            p.text(732, y + 21, t, 12, col, "bold", anchor="start", step=6)
        p.badge(6, 1146, 592, step=6, color=GREEN)
    else:
        p.text(626, 448, "Which hash does what, around Bedrock", 15, INK, "bold", anchor="start")
        p.icon("cloud", 654, 494, 40, None, None, step=5)
        p.text(684, 486, "SigV4 hashes each request with SHA-256 and signs", 12.5, INK, anchor="start", step=5)
        p.text(684, 504, "with HMAC-SHA256, which length extension cannot touch.", 12.5, INK, anchor="start", step=5)
        p.badge(5, 1146, 448, step=5, color=GREEN)
        p.icon("database", 654, 574, 40, None, None, step=6)
        p.text(684, 566, "An S3 ETag is an MD5 only for single-part uploads", 12.5, INK, anchor="start", step=6)
        p.text(684, 584, "with SSE-S3; S3 checksums also offer SHA-256.", 12.5, INK, anchor="start", step=6)
        p.icon("check", 652, 654, 30, None, None, step=6)
        p.text(684, 650, "Record SHA-256 digests of knowledge base and", 12.5, GREEN, "bold", anchor="start", step=6)
        p.text(684, 668, "fine-tuning files in a manifest signed with KMS.", 12.5, GREEN, "bold", anchor="start", step=6)
        p.badge(6, 1146, 566, step=6, color=ORANGE)
        p.text(626, 724, "MD5 and CRCs catch accidents, not an attacker who can write files.", 12.5, MUTED, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

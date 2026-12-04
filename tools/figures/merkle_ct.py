import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Merkle trees and Certificate Transparency. The ch02 figure shows an RFC 9162 Merkle tree with an inclusion proof
# beside the roles in CT; the bk figure shows the CloudTrail digest chain over Bedrock API logs beside CT for an app's domain.

LABELS = {
    "ch02_merkle_ct": {
        "title": "Merkle trees and Certificate Transparency: short proofs that a log holds a certificate and never rewrote its past",
        "left": "A Merkle tree with an inclusion proof (RFC 9162)",
        "ca": "Certificate authority", "ca_sub": None, "site": "Website", "mon_sub": "watch for their names",
        "policy": ["Chrome: 2 SCTs if valid 180 days or less,", "3 if longer, from distinct log operators"],
        "aud": ["inclusion proof: the SCT's entry is in the tree",
                "consistency proof: the new tree extends the old one",
                "compare tree heads to catch a split view"],
    },
    "bk_merkle_ct": {
        "title": "Tamper-evident logs for a Bedrock application: the CloudTrail digest chain, and CT for your app's domain",
        "left": "CloudTrail digest files: a signed hash chain over Bedrock API logs",
        "ca": "Amazon CA (ACM)", "ca_sub": "logs every public certificate", "site": "Your app's domain",
        "mon_sub": "such as crt.sh",
        "policy": ["Chrome: 2 SCTs if valid 180 days or less,", "3 if longer, from distinct log operators"],
        "aud": ["inclusion proof: the SCT's entry is in the tree",
                "consistency proof: the new tree extends the old one",
                "an unexpected certificate for your name is an alarm"],
    },
}


def line(p, x1, y1, x2, y2, color="#7b8794", step=None, width=1.8):
    p.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>', step)


def merkle_panel(p):
    xs = [32 + i * 68 for i in range(8)]                     # leaf columns, boxes 56 wide
    proof = {("L0", 4), ("L1", 3), ("L2", 0)}                 # sibling nodes the verifier of c5 receives: h4, h67, h0123
    onpath = {("L0", 5), ("L1", 2), ("L2", 1)}                # nodes the verifier recomputes: h5, h45, h4567
    def kind(level, i):
        if (level, i) in proof: return "note"
        if (level, i) in onpath: return "ok"
        return "plain"
    # leaves and leaf hashes
    for i, x in enumerate(xs):
        p.box(x, 540, 56, 32, f"c{i}", step=1, kind="ok" if i == 5 else "plain", size=12.5, style="bold")
        line(p, x + 28, 540, x + 28, 506, step=1)
        p.box(x, 474, 56, 32, f"h{i}", step=1, kind=kind("L0", i), size=12.5, style="bold")
    lvl1 = [((xs[2 * j] + xs[2 * j + 1] + 56) / 2, f"h{2*j}{2*j+1}") for j in range(4)]
    for j, (cx, lab) in enumerate(lvl1):
        p.box(cx - 30, 404, 60, 32, lab, step=2, kind=kind("L1", j), size=12.5, style="bold")
        for c in (2 * j, 2 * j + 1):
            line(p, xs[c] + 28, 474, cx, 436, step=2)
    lvl2 = [((lvl1[0][0] + lvl1[1][0]) / 2, "h0123"), ((lvl1[2][0] + lvl1[3][0]) / 2, "h4567")]
    for j, (cx, lab) in enumerate(lvl2):
        p.box(cx - 36, 334, 72, 32, lab, step=2, kind=kind("L2", j), size=12.5, style="bold")
        for c in (2 * j, 2 * j + 1):
            line(p, lvl1[c][0], 404, cx, 366, step=2)
    rx = (lvl2[0][0] + lvl2[1][0]) / 2
    p.box(rx - 110, 262, 220, 40, "root = signed tree head", step=2, kind="process", size=13, style="bold")
    for cx, _ in lvl2:
        line(p, cx, 334, rx, 302, step=2)
    p.badge(1, 24, 540, step=1, color=BLUE)
    p.badge(2, rx + 112, 262, step=2, color=BLUE)
    p.text(36, 112, "leaf hash = H(0x00 || certificate)", 13, INK, anchor="start", step=1)
    p.text(36, 134, "node hash = H(0x01 || left || right)", 13, INK, anchor="start", step=2)
    p.text(36, 170, "Inclusion proof for c5", 14, ORANGE, "bold", anchor="start", step=3)
    p.text(36, 192, "h4, h67, h0123: 3 hashes for 8 leaves,", 13, INK, anchor="start", step=3)
    p.text(36, 212, "20 hashes for a million", 13, INK, anchor="start", step=3)
    p.badge(3, 230, 166, step=3, color=ORANGE)


def digest_panel(p):
    xs = [40, 222, 404]
    for i, x in enumerate(xs):
        p.card(x + 6, 236, 148, 104, "document", f"Digest, hour {i + 1}", "SHA-256 of each log", BLUE, step=1, icon_size=30)
        p.icon("logbook", x + 80, 452, 44, "Log files", None, step=1, label_size=12.5)
        p.arrow([(x + 80, 426), (x + 80, 344)], "hashed", BLUE, step=1, size=12, label_dx=30, label_dy=4)
        if i < 2:
            p.arrow([(x + 156, 288), (x + 188, 288)], None, PURPLE, step=2)
    p.badge(1, 30, 236, step=1, color=BLUE)
    p.text(36, 112, "Each hourly digest holds the SHA-256 hash of every log file", 13, INK, anchor="start", step=1)
    p.text(36, 132, "and the signature of the previous digest, and CloudTrail", 13, INK, anchor="start", step=2)
    p.text(36, 152, "signs it with RSA over SHA-256.", 13, INK, anchor="start", step=2)
    p.text(36, 190, "InvokeModel and Converse calls are management events", 13, INK, anchor="start", step=2)
    p.text(36, 210, "and land in these logs by default", 13, INK, anchor="start", step=2)
    p.badge(2, 570, 236, step=2, color=PURPLE)
    p.rect(36, 530, 532, 82, "#fdeeee", RED, 2, rx=10, step=3)
    p.icon("attacker", 74, 570, 40, step=3)
    p.text(106, 558, "Tamper evidence", 14, RED, "bold", anchor="start", step=3)
    p.text(106, 580, "Editing a log file breaks its hash match.", 12.5, INK, anchor="start", step=3)
    p.text(106, 598, "Deleting a digest breaks the signature chain.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 556, 540, step=3, color=RED)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 640, L["title"],
            "Left: a hash-based structure that makes tampering detectable. Right: the roles in Certificate Transparency, "
            "from the certificate authority and log to the browser, monitors, and auditors.")
    p.rect(18, 60, 568, 566, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 88, L["left"], 15, INK, "bold", anchor="start")
    merkle_panel(p) if name.startswith("ch02") else digest_panel(p)
    # right: Certificate Transparency roles
    p.rect(602, 60, 560, 566, "#ffffff", INK, 2, rx=12)
    p.text(620, 88, "Certificate Transparency: who does what", 15, INK, "bold", anchor="start")
    p.icon("certificate", 690, 170, 56, L["ca"], L["ca_sub"], step=4, label_size=13)
    p.icon("logbook", 1090, 170, 56, "CT log", "append-only Merkle tree", step=4, label_size=13)
    p.arrow([(728, 150), (1050, 150)], "precertificate", BLUE, step=4, size=12.5)
    p.arrow([(1050, 186), (728, 186)], "SCT: a signed promise to log it", GREEN, step=4, size=12.5, label_dy=18)
    p.badge(4, 744, 132, step=4, color=BLUE)
    p.icon("server", 690, 372, 56, L["site"], None, step=5, label_size=13)
    p.arrow([(690, 246), (690, 338)], "certificate\nwith SCTs", BLUE, step=5, size=12.5, label_dx=56, label_dy=-6)
    p.badge(5, 668, 268, step=5, color=BLUE)
    p.icon("browser", 900, 372, 56, "Browser", None, step=6, label_size=13)
    p.arrow([(724, 372), (866, 372)], "TLS", BLUE, step=6, size=12.5)
    p.badge(6, 760, 352, step=6, color=BLUE)
    for i, ln in enumerate(L["policy"]):
        p.text(900, 432 + i * 17, ln, 12, INK, step=6)
    p.icon("eye", 1090, 372, 50, "Monitors", L["mon_sub"], step=7, label_size=13)
    p.arrow([(1090, 236), (1090, 342)], None, PURPLE, step=7)
    p.badge(7, 1122, 300, step=7, color=PURPLE)
    p.text(620, 506, "Auditors and gossip", 14, ORANGE, "bold", anchor="start", step=8)
    for i, ln in enumerate(L["aud"]):
        p.text(620, 530 + i * 20, ln, 12.5, INK, anchor="start", step=8)
    p.badge(8, 790, 502, step=8, color=ORANGE)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# DNS forgery and DNSSEC: the Kaminsky race, the chain of trust, and four ways to prove that a name does not exist.
# One drawing, two label sets: the cybersecurity book uses ch11_dnssec; the Bedrock book uses bk_dnssec.

LABELS = {
    "ch11_dnssec": {
        "title": "DNS forgery and DNSSEC: winning the Kaminsky race, the chain of trust, and proving that a name does not exist",
        "race": "Off-path forgery: the Kaminsky race", "res": "Recursive resolver", "auth": "bank.example server",
        "q1": "random7.bank.example?", "q2": "query: random ID and port", "q3": "forged replies + fake NS",
        "odds": ["16-bit ID only: about 450 races", "add a random port: about 30 million",
                 "DNSSEC: forged records fail validation"],
        "chain": "The DNSSEC chain of trust", "zone": "corp.example", "zone_sub": "DNSKEY, RRSIG on each set",
        "tld": ".example", "keytrap": ["KeyTrap (2024): one crafted answer", "stalled validators for up to 16 hours"],
        "compact_who": "Route 53, Cloudflare", "kt_icon": "warning",
    },
    "bk_dnssec": {
        "title": "DNS for a Bedrock application: forged answers, a signed zone in Route 53, and denial without zone walking",
        "race": "A forged answer meets TLS", "res": "VPC Resolver", "auth": "Authoritative server",
        "q1": "random7.your-app.example?", "q2": "query: random ID and port", "q3": "forged replies + fake NS",
        "odds": ["Resolver DNSSEC validation rejects", "forged records for signed names;",
                 "TLS still rejects a fake bedrock-runtime"],
        "chain": "Your zone's chain of trust in Route 53", "zone": "your-app.example",
        "zone_sub": "KSK in KMS, ZSK by Route 53", "tld": ".example",
        "keytrap": ["Root KSK-2024 (key tag 38696)", "has signed since October 11, 2026"],
        "compact_who": "Route 53 does this", "kt_icon": "key",
    },
}

CARDS = [
    ("NSEC", "RFC 4034 (2005)", ["signed links between", "existing names"], "Zone privacy: none,", "walk the chain", RED,
     "Signed offline", GREEN),
    ("NSEC3", "RFC 5155 (2008)", ["links between SHA-1", "hashes of names"], "Zone privacy: weak,", "dictionaries crack it", ORANGE,
     "Signed offline", GREEN),
    ("NSEC5", "NDSS 2015, research", ["links between keyed", "hashes from a VRF"], "Zone privacy: strong", "", GREEN,
     "Second key online", ORANGE),
    ("Compact denial", "RFC 9824 (2025)", ["a fresh minimal NSEC", "for the queried name"], "Zone privacy: strong", "", GREEN,
     "Zone key online", ORANGE),
]


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 712, L["title"],
            "Top left, an off-path attacker races the real answer. Top right, the chain of signatures from the root to a "
            "zone. Bottom, four ways to sign a proof that a name does not exist, and what each reveals.")
    # top left: the Kaminsky race
    p.rect(18, 52, 640, 286, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, L["race"], 15, INK, "bold", anchor="start")
    p.icon("attacker", 86, 190, 54, "Attacker", None, step=1, label_color=RED, label_size=13)
    p.icon("server", 336, 190, 58, L["res"], None, step=2, label_size=13)
    p.icon("server", 586, 190, 58, L["auth"], None, step=2, label_size=12.5)
    p.arrow([(120, 150), (300, 150)], L["q1"], BLUE, step=1, size=12)
    p.badge(1, 134, 168, step=1, color=BLUE)
    p.arrow([(372, 150), (550, 150)], L["q2"], BLUE, step=2, size=12)
    p.badge(2, 386, 168, step=2, color=BLUE)
    p.arrow([(120, 212), (300, 212)], L["q3"], RED, step=3, size=12)
    p.badge(3, 134, 230, step=3, color=RED)
    for i, ln in enumerate(L["odds"]):
        p.text(36, 268 + i * 20, ln, 12.5, INK, anchor="start", step=3)
    # top right: chain of trust
    p.rect(674, 52, 488, 286, "#ffffff", INK, 2, rx=12)
    p.text(692, 80, L["chain"], 15, INK, "bold", anchor="start")
    p.box(700, 98, 170, 44, "Root zone", step=4, kind="process", size=13.5, style="bold")
    p.box(700, 178, 170, 44, L["tld"], step=4, kind="process", size=13.5, style="bold")
    p.box(700, 258, 170, 44, L["zone"], step=4, kind="ok", size=13.5, style="bold")
    p.arrow([(785, 144), (785, 174)], None, PURPLE, step=4)
    p.arrow([(785, 224), (785, 254)], None, PURPLE, step=4)
    p.text(800, 164, "DS record", 12, PURPLE, anchor="start", step=4)
    p.text(800, 244, "DS record", 12, PURPLE, anchor="start", step=4)
    p.badge(4, 690, 98, step=4, color=PURPLE)
    p.text(890, 116, "Trust anchor: root KSK", 12.5, INK, anchor="start", step=4)
    p.text(890, 284, L["zone_sub"], 12.5, INK, anchor="start", step=4)
    p.icon(L["kt_icon"], 906, 196, 28, step=4)
    for i, ln in enumerate(L["keytrap"]):
        p.text(926, 190 + i * 17, ln, 12, INK, anchor="start", step=4)
    # bottom: denial of existence
    p.rect(18, 354, 1144, 340, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 382, "Proving that a name does not exist, and what each method reveals", 15, INK, "bold", anchor="start")
    for i, (t, src, what, priv1, priv2, pc, keyt, kc) in enumerate(CARDS):
        x = 34 + i * 282
        p.rect(x, 398, 266, 280, "#ffffff", INK, 2, rx=10, step=5 + i)
        p.badge(5 + i, x + 22, 424, step=5 + i, color=BLUE)
        p.text(x + 42, 430, t, 15, INK, "bold", anchor="start", step=5 + i)
        p.text(x + 18, 456, src, 12, MUTED, anchor="start", step=5 + i)
        for j, ln in enumerate(what):
            p.text(x + 18, 490 + j * 18, ln, 13, INK, anchor="start", step=5 + i)
        p.text(x + 18, 560, priv1, 13, pc, "bold", anchor="start", step=5 + i)
        if priv2:
            p.text(x + 18, 578, priv2, 13, pc, "bold", anchor="start", step=5 + i)
        p.text(x + 18, 626, keyt, 13, kc, "bold", anchor="start", step=5 + i)
        if t == "Compact denial":
            p.text(x + 18, 652, L["compact_who"], 12.5, INK, anchor="start", step=5 + i)
        if t == "NSEC5":
            p.text(x + 18, 652, "not standardized", 12.5, INK, anchor="start", step=5 + i)
        if t == "NSEC3":
            p.text(x + 18, 652, "RFC 9276: no salt, 0 iterations", 12.5, INK, anchor="start", step=5 + i)
        if t == "NSEC":
            p.text(x + 18, 652, "Original DNSSEC method", 12.5, INK, anchor="start", step=5 + i)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

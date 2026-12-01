import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Hybrid encryption the KEM/DEM way: the two parts, HPKE, ML-KEM, and the hybrid TLS exchange, or KEM/DEM with KMS.
# One drawing, two label sets: the cybersecurity book uses ch02_kem_dem; the Bedrock book uses bk_kem_dem.

LABELS = {
    "ch02_kem_dem": {
        "title": "Hybrid encryption the KEM/DEM way: HPKE, ML-KEM, and the hybrid X25519 plus ML-KEM-768 exchange",
        "d_mode": "tls",
    },
    "bk_kem_dem": {
        "title": "KEM/DEM around a Bedrock application: HPKE, ML-KEM keys in KMS, and post-quantum TLS",
        "d_mode": "aws",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 800, L["title"],
            "Four panels. Top left, a KEM produces a fresh key and its encapsulation, and a DEM encrypts the data "
            "under that key. Top right, the HPKE key schedule from a Diffie-Hellman value to an AES-GCM key and "
            "nonce. Bottom left, ML-KEM-768 sizes and implicit rejection. Bottom right, the hybrid X25519 plus "
            "ML-KEM-768 combination in TLS, or how KEM/DEM appears around a Bedrock application.")
    # ---------- A: KEM/DEM ----------
    p.rect(18, 52, 572, 360, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Two parts: a KEM for the key, a DEM for the data", 15, INK, "bold", anchor="start")
    p.icon("user-laptop", 72, 150, 52, None, None, step=1)
    p.text(72, 194, "sender", 12, INK, "bold", step=1)
    p.box(120, 108, 210, 46, "KEM.Encap(pk)\n-> key K and enc", step=1, kind="process", size=12.5, style="title")
    p.box(120, 168, 210, 46, "DEM: AEAD under K\n-> ciphertext ct", step=2, kind="process", size=12.5, style="title")
    p.arrow([(225, 154), (225, 166)], None, INK, step=2)
    p.icon("server", 518, 150, 52, None, None, step=2)
    p.text(518, 194, "receiver", 12, INK, "bold", step=2)
    p.arrow([(332, 160), (488, 160)], "enc || ct", BLUE, step=2, label_dy=-8)
    p.box(360, 222, 212, 46, "KEM.Decap(sk, enc) -> K\nthen open ct with K", step=2, kind="ok", size=12.5,
          style="title")
    p.text(40, 300, "The public-key step makes a fresh random key; it never", 12.5, INK, anchor="start", step=2)
    p.text(40, 318, "encrypts the message, so no padding scheme is needed.", 12.5, INK, anchor="start", step=2)
    p.text(40, 346, "Formalized by Cramer and Shoup; NIST SP 800-227 (2025)", 12.5, MUTED, anchor="start", step=2)
    p.text(40, 364, "gives the rules for using KEMs.", 12.5, MUTED, anchor="start", step=2)
    p.badge(1, 96, 112, step=1, color=BLUE)
    p.badge(2, 560, 80, step=2, color=BLUE)

    # ---------- B: HPKE key schedule ----------
    p.rect(608, 52, 554, 360, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "HPKE (RFC 9180), base mode, built by hand", 15, INK, "bold", anchor="start")
    rows = [("dh = X25519(skE, pkR)", "process"),
            ("shared_secret = ExtractAndExpand(dh, enc || pkR)", "process"),
            ("secret = Extract(shared_secret, ...)", "process"),
            ("key, base_nonce = Expand(secret, mode, info)", "note"),
            ("ct = AES-128-GCM(key, base_nonce, message)", "ok")]
    for j, (t, kind) in enumerate(rows):
        y = 96 + j * 48
        p.box(630, y, 512, 36, t, step=3, kind=kind, size=12.5, style="bold")
        if j:
            p.arrow([(886, y - 14), (886, y - 2)], None, INK, step=3)
    p.text(630, 352, "Every label starts with HPKE-v1 and the suite ID, so", 12.5, INK, anchor="start", step=3)
    p.text(630, 370, "keys for different uses never collide.", 12.5, INK, anchor="start", step=3)
    p.text(630, 396, "The hand-built HPKE and the library open each other's output.", 12.5, GREEN, "bold",
           anchor="start", step=3)
    p.badge(3, 1132, 80, step=3, color=BLUE)

    # ---------- C: ML-KEM ----------
    p.rect(18, 428, 572, 354, "#ffffff", INK, 2, rx=12)
    p.text(36, 456, "ML-KEM-768 (FIPS 203)", 15, INK, "bold", anchor="start")
    base, hmax = 654, 150
    p.poly([(60, base), (370, base)], "none", MUTED, 1.5, step=4)
    for k, (lab, val) in enumerate([("encapsulation key", 1184), ("ciphertext", 1088), ("shared secret", 32)]):
        cx, hh = 110 + k * 105, max(2, hmax * val / 1300)
        p.rect(cx - 28, base - hh, 56, hh, BLUE, BLUE, 1, rx=3, step=4)
        p.text(cx, base - hh - 8, f"{val:,} B", 12.5, INK, "bold", step=4)
        p.text(cx, base + 18, lab, 11.5, MUTED, step=4)
    p.text(400, 512, "X25519 sends 32", 12.5, INK, anchor="start", step=4)
    p.text(400, 530, "bytes; ML-KEM-768", 12.5, INK, anchor="start", step=4)
    p.text(400, 548, "sends 1,088 to", 12.5, INK, anchor="start", step=4)
    p.text(400, 566, "resist a quantum", 12.5, INK, anchor="start", step=4)
    p.text(400, 584, "computer.", 12.5, INK, anchor="start", step=4)
    p.box(40, 690, 528, 44, "tampered ciphertext -> no error, an unrelated 32-byte secret\n(implicit rejection), so the DEM step then fails",
          step=4, kind="danger", size=12.5, style="normal")
    p.badge(4, 560, 456, step=4, color=ORANGE)

    # ---------- D ----------
    p.rect(608, 428, 554, 354, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "tls":
        p.text(626, 456, "Hybrid: secure while either half holds", 15, INK, "bold", anchor="start")
        p.box(630, 478, 240, 40, "ML-KEM-768 secret, 32 bytes", step=5, kind="process", size=12.5, style="bold")
        p.box(902, 478, 240, 40, "X25519 secret, 32 bytes", step=5, kind="process", size=12.5, style="bold")
        p.arrow([(750, 520), (750, 548), (860, 548), (860, 562)], None, INK, step=5)
        p.arrow([(1022, 520), (1022, 548), (912, 548), (912, 562)], None, INK, step=5)
        p.box(700, 566, 372, 40, "64 bytes, ML-KEM first -> TLS 1.3 key schedule", step=5, kind="ok", size=12.5,
              style="bold")
        p.text(630, 640, "RFC 10024 (August 2026) names this group X25519MLKEM768.", 12.5, INK, anchor="start", step=5)
        p.text(630, 660, "It stops harvest-now, decrypt-later recording of", 12.5, INK, anchor="start", step=5)
        p.text(630, 678, "today's traffic, and X25519 still guards it if", 12.5, INK, anchor="start", step=5)
        p.text(630, 696, "ML-KEM is ever broken.", 12.5, INK, anchor="start", step=5)
        p.text(630, 740, "Hybrid HPKE: enc grows from 32 to 1,120 bytes.", 12.5, MUTED, anchor="start", step=5)
        p.badge(5, 1132, 456, step=5, color=GREEN)
    else:
        p.text(626, 456, "KEM/DEM with an ML-KEM key in AWS KMS", 15, INK, "bold", anchor="start")
        p.icon("key", 652, 504, 40, None, None, step=5)
        p.text(684, 492, "An ML_KEM_768 key (ENCAPSULATE_DECAPSULATE):", 12.5, INK, anchor="start", step=5)
        p.text(684, 510, "Encapsulate returns a 32-byte secret and its", 12.5, INK, anchor="start", step=5)
        p.text(684, 528, "1,088-byte ciphertext; Decapsulate recovers it.", 12.5, INK, anchor="start", step=5)
        p.box(630, 552, 512, 34, "secret -> HKDF-SHA256 -> AES-256-GCM, the DEM", step=5, kind="ok", size=12.5,
              style="bold")
        p.text(630, 608, "A wrong or altered ciphertext still yields 32 bytes (implicit", 12.5, INK, anchor="start",
               step=5)
        p.text(630, 626, "rejection), so the GCM tag check is what catches it.", 12.5, INK, anchor="start", step=5)
        p.badge(5, 1132, 456, step=5, color=BLUE)
        p.icon("lock", 656, 686, 40, None, None, step=6)
        p.text(684, 678, "Calls to KMS can use hybrid ML-KEM TLS; CloudTrail", 12.5, GREEN, "bold", anchor="start", step=6)
        p.text(684, 696, "tlsDetails.keyExchange then shows X25519MLKEM768.", 12.5, GREEN, "bold", anchor="start", step=6)
        p.text(630, 748, "GenerateDataKey envelope encryption is the symmetric cousin.", 12.5, MUTED, anchor="start", step=6)
        p.badge(6, 1132, 664, step=6, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

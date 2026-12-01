import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Envelope encryption: GenerateDataKey and local AES-GCM, Decrypt with a matching context, the KMS key hierarchy.
# One drawing, two label sets: the cybersecurity book uses ch02_envelope_inside; the Bedrock book uses bk_envelope_inside.

LABELS = {
    "ch02_envelope_inside": {
        "title": "Envelope encryption from the inside: data keys, encryption context, the KMS key hierarchy, and HSMs",
        "d_mode": "hsm",
    },
    "bk_envelope_inside": {
        "title": "Envelope encryption around Bedrock: data keys, encryption context, and the HSMs behind KMS",
        "d_mode": "bedrock",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, an application gets a data key from KMS and encrypts a record locally with "
            "AES-GCM. Top right, decryption succeeds only when the encryption context matches. Bottom left, the key "
            "hierarchy inside the KMS hardware security modules. Bottom right, where root keys live, or how a Bedrock "
            "application uses envelopes.")
    # ---------- A: encrypt ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Encrypt: one KMS call, then AES-GCM in your code", 15, INK, "bold", anchor="start")
    p.icon("server", 82, 150, 56, "App", step=1)
    p.icon("chip", 512, 150, 56, "KMS HSM", step=1)
    p.arrow([(118, 130), (476, 130)], "GenerateDataKey(key, context)", BLUE, step=1)
    p.arrow([(476, 172), (118, 172)], "plaintext key + wrapped key", BLUE, step=2)
    p.box(40, 236, 528, 38, "AES-256-GCM(data key, IV, record, AAD = context)", step=3, kind="process", size=12.5,
          style="bold")
    p.box(40, 288, 528, 38, "Store wrapped key, IV, ciphertext, context; drop the key", step=4, kind="ok", size=12.5,
          style="bold")
    p.text(40, 360, "Encrypt itself takes at most 4,096 bytes, so a larger record", 12.5, INK, anchor="start", step=4)
    p.text(40, 378, "needs a data key, and KMS never sees the record at all.", 12.5, INK, anchor="start", step=4)
    p.badge(1, 140, 108, step=1, color=BLUE)
    p.badge(2, 140, 194, step=2, color=BLUE)
    p.badge(3, 26, 234, step=3, color=BLUE)
    p.badge(4, 26, 286, step=4, color=GREEN)

    # ---------- B: decrypt ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "Decrypt: the context must match", 15, INK, "bold", anchor="start")
    p.icon("server", 672, 150, 56, "App", step=5)
    p.icon("chip", 1100, 150, 56, "KMS HSM", step=5)
    p.arrow([(708, 130), (1064, 130)], "Decrypt(wrapped key, context)", PURPLE, step=5)
    p.arrow([(1064, 172), (708, 172)], "plaintext key, if allowed", PURPLE, step=5)
    p.box(630, 236, 510, 38, "Key policy can require kms:EncryptionContext:purpose", step=6, kind="note", size=12.5,
          style="bold")
    p.box(630, 288, 510, 38, "Row moved to another tenant: context differs, Decrypt fails", step=6, kind="danger",
          size=12.5, style="bold")
    p.text(630, 360, "Rebuild the context from the request, not from the row.", 12.5, INK, anchor="start", step=6)
    p.text(630, 378, "CloudTrail logs it in plain text, so keep secrets out of it.", 12.5, INK, anchor="start", step=6)
    p.badge(5, 730, 108, step=5, color=PURPLE)
    p.badge(6, 1132, 80, step=6, color=RED)

    # ---------- C: key hierarchy ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "Inside KMS: the key hierarchy", 15, INK, "bold", anchor="start")
    rows = [("Domain key: AES-256, only in HSM memory, rotated daily", "plain"),
            ("HSM backing keys: v1, then v2 after rotation, stored wrapped", "process"),
            ("Per request: SP 800-108 KDF, HMAC-SHA256, of backing key and N", "process"),
            ("AES-256-GCM over the data key, with the context as AAD", "ok")]
    for j, (r, k) in enumerate(rows):
        y = 496 + j * 58
        p.box(40, y, 528, 38, r, step=7, kind=k, size=12.5, style="bold")
        if j < 3:
            p.arrow([(304, y + 40), (304, y + 54)], None, INK, step=7)
    p.text(40, 752, "Rotation adds a backing key, and old versions still decrypt.", 12.5, INK, anchor="start", step=7)
    p.text(40, 770, "Deleting the KMS key deletes every version, which is", 12.5, INK, anchor="start", step=7)
    p.text(40, 788, "what makes crypto-shredding work.", 12.5, INK, anchor="start", step=7)
    p.badge(7, 560, 476, step=7, color=ORANGE)

    # ---------- D ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "hsm":
        p.text(626, 476, "Where the root keys live: hardware security modules", 15, INK, "bold", anchor="start")
        rows = [("cloud", "KMS default key store: a multi-tenant HSM fleet,", "FIPS 140-3 Level 3, operated by AWS"),
                ("rack", "CloudHSM: single-tenant HSMs at FIPS 140-3 Level 3", "with PKCS #11, JCE, OpenSSL, and KSP/CNG"),
                ("key", "KMS custom key stores keep keys in your CloudHSM", "cluster or in an external key manager you run"),
                ("shield", "Level 3 adds identity-based login and tamper", "response that zeroizes keys if covers are opened")]
        for j, (ic, a, b) in enumerate(rows):
            y = 500 + j * 64
            p.icon(ic, 652, y + 10, 36, None, None, step=8)
            p.text(684, y + 4, a, 12.5, INK, anchor="start", step=8)
            p.text(684, y + 22, b, 12.5, INK, anchor="start", step=8)
        p.text(630, 780, "Plaintext root keys never leave the HSM boundary.", 12.5, RED, "bold", anchor="start", step=8)
        p.badge(8, 1132, 476, step=8, color=RED)
    else:
        p.text(626, 476, "Envelopes around a Bedrock application", 15, INK, "bold", anchor="start")
        rows = [("database", "Chat transcripts: one data key per session, with", "context tenant, session, and purpose"),
                ("key", "One KMS key per tenant, so deleting that key", "crypto-shreds one tenant and no other"),
                ("hourglass", "Data key caching saves KMS calls, but one leaked", "data key then opens every message it covered"),
                ("checklist", "Symmetric calls share a per-Region quota, up to", "100,000 per second in the largest Regions")]
        for j, (ic, a, b) in enumerate(rows):
            y = 500 + j * 64
            p.icon(ic, 652, y + 10, 36, None, None, step=8)
            p.text(684, y + 4, a, 12.5, INK, anchor="start", step=8)
            p.text(684, y + 22, b, 12.5, INK, anchor="start", step=8)
        p.text(630, 780, "The model sees plaintext; storage sees only envelopes.", 12.5, GREEN, "bold", anchor="start",
               step=8)
        p.badge(8, 1132, 476, step=8, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

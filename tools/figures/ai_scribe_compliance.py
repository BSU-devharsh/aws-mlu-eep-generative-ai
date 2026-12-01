import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# An AI scribe across Germany and the United States: the GDPR, HIPAA, and PCI DSS controls together.
# One drawing, two label sets: the cybersecurity book (ch18) and the Bedrock book (bk).

LABELS = {
    "ch18_ai_scribe": {
        "title": "An AI scribe across Germany and the United States: four controls together",
        "flow": [("videocall", "Consultation recorded", ["clinics in Germany", "and the United States"]),
                 ("robot", "US vendor's AI scribe", ["transcribes the audio and", "drafts the clinical note"]),
                 ("user", "Physician review", ["the draft stays preliminary", "until a clinician signs it"])],
        "contracts": ["BAA for US patients' PHI", "Art. 28 contract, plus DPF", "or SCCs with a TIA"],
    },
    "bk_ai_scribe": {
        "title": "An AI scribe on Amazon Bedrock across Germany and the United States",
        "flow": [("videocall", "Consultation recorded", ["clinics in Germany", "and the United States"]),
                 ("robot", "Scribe built on Bedrock", ["transcribes the audio and", "drafts the clinical note"]),
                 ("user", "Physician review", ["the draft stays preliminary", "until a clinician signs it"])],
        "contracts": ["AWS BAA via AWS Artifact;", "AWS GDPR DPA with SCCs;", "AWS is DPF-certified"],
    },
}

def draw(name):
    L = LABELS[name]
    p = Fig(1180, 600, L["title"],
            "Steps 1 to 3 show the data flow: a consultation is recorded in clinics in Germany and the United States, "
            "a cloud AI scribe transcribes it and drafts the clinical note, and a physician reviews the draft before "
            "signing it. Steps 4 to 7 show the four controls that the GDPR, HIPAA, and PCI DSS require together. "
            "Step 4 assesses before go-live with a GDPR data protection impact assessment and a HIPAA Security Rule "
            "risk analysis. Step 5 signs the contracts: a business associate agreement for US patients' protected "
            "health information, and a GDPR Article 28 processor contract with a transfer mechanism for German "
            "patients' data. Step 6 minimizes the model input to what the note needs. Step 7 keeps card payments out "
            "of the recording with DTMF masking or pause-and-resume. Step 8 lists three measures that are not enough "
            "on their own: HIPAA compliance is not GDPR adequacy, an ISO 27001 certificate is not a contract, and "
            "encryption with EU hosting is not an assessment.")
    # 1-3 flow
    W, H, Y0 = 330, 150, 52
    xs = [18, 425, 832]
    for i, (ic, head, sub) in enumerate(L["flow"]):
        x = xs[i]
        p.rect(x, Y0, W, H, "#eef5fc", BLUE, 2, rx=14, step=i + 1)
        p.icon(ic, x + 62, Y0 + H / 2, 64, step=i + 1)
        p.text(x + 112, Y0 + 58, head, 15, INK, "bold", anchor="start", step=i + 1)
        p.text(x + 112, Y0 + 86, sub[0], 12.5, MUTED, anchor="start", step=i + 1)
        p.text(x + 112, Y0 + 106, sub[1], 12.5, MUTED, anchor="start", step=i + 1)
        p.badge(i + 1, x + W - 20, Y0 + 20, step=i + 1, color=BLUE)
        if i < 2:
            p.arrow([(x + W + 2, Y0 + H / 2), (xs[i + 1] - 2, Y0 + H / 2)], color=INK, step=i + 2, width=2.2)
    # 4-7 controls
    CW, CH, CY = 272, 210, 228
    cx = [18 + k * (CW + 18) for k in range(4)]
    controls = [
        ("checklist", "Assess before go-live", ["GDPR Art. 35 DPIA:", "large-scale health data", "HIPAA risk analysis:", "the new ePHI system"], GREEN, "#edf7ee"),
        ("certificate", "Sign the contracts", L["contracts"] + [""], GREEN, "#edf7ee"),
        ("document", "Minimize model input", ["GDPR Art. 5(1)(c) and", "HIPAA minimum necessary:", "send what the note needs,", "keep recordings briefly"], GREEN, "#edf7ee"),
        ("money", "Keep cards out of audio", ["DTMF masking or", "pause-and-resume, so no", "card data or CVV reaches", "the recording or the model"], GREEN, "#edf7ee"),
    ]
    for k, (ic, head, lines, col, fill) in enumerate(controls):
        x = cx[k]
        p.rect(x, CY, CW, CH, fill, col, 2, rx=14, step=k + 4)
        p.icon(ic, x + CW / 2, CY + 46, 50, step=k + 4)
        p.text(x + CW / 2, CY + 98, head, 14.5, INK, "bold", step=k + 4)
        for j, t in enumerate([l for l in lines if l]):
            p.text(x + CW / 2, CY + 124 + j * 19, t, 12, MUTED, step=k + 4)
        p.badge(k + 4, x + CW - 20, CY + 20, step=k + 4, color=GREEN)
    # 8 not enough alone
    zy = 458
    p.zone(18, zy, 1144, 124, "Not enough on their own", color=RED, fill="#fdeeee", step=8)
    items = ["HIPAA compliance is not", "an ISO 27001 certificate", "encryption and EU hosting"]
    subs = ["GDPR adequacy", "is not a contract", "are not an assessment"]
    for k in range(3):
        bx = 70 + k * 370
        p.icon("cross", bx, zy + 72, 34, step=8)
        p.text(bx + 30, zy + 66, items[k], 13.5, INK, "bold", anchor="start", step=8)
        p.text(bx + 30, zy + 86, subs[k], 13.5, INK, "bold", anchor="start", step=8)
    p.badge(8, 1142, zy + 20, step=8, color=RED)
    p.save(OUT + name)

if __name__ == "__main__":
    for nm in LABELS: draw(nm)
    print("ok")

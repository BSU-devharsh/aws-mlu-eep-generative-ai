import os
"""An AI claims vendor under HIPAA: business associate, payment without authorization, and what still applies.
ch18 variant for the textbook; bk variant shows the gate and the minimum necessary prompt on Bedrock."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch18_claims_vendor": "An AI claims vendor under HIPAA: payment needs no authorization, but it needs a BAA first",
    "bk_claims_vendor": "An AI claims vendor on Bedrock: a gate before PHI, a minimum necessary prompt, and the BAA chain",
}
DESC = {
    "ch18_claims_vendor": (
        "Six numbered panels. Step 1, the arrangement: a health plan, which is a covered entity, sends claims to an AI "
        "claims vendor, which uses a cloud provider. Step 2, the vendor creates, receives, maintains, or transmits PHI "
        "for claims processing, a function that 45 CFR 160.103 names, so it is a business associate, and so is its "
        "cloud provider as a subcontractor. Step 3, adjudicating claims is payment under 164.501, and 164.506 lets a "
        "covered entity use and disclose PHI for its own treatment, payment, and health care operations without the "
        "patient's authorization. Step 4, what still applies: a business associate agreement before any PHI moves, the "
        "minimum necessary standard, which payment does not escape, and a risk analysis by both parties. Step 5, SOC 2, "
        "HITRUST, and ISO 27001 reports are useful evidence for due diligence, but HHS does not recognize private "
        "Security Rule certifications and they do not replace the agreement. Step 6, North Memorial Health Care paid "
        "1.55 million dollars in 2016 after giving a payment and operations contractor PHI of about 290,000 people "
        "without a BAA and without an organization-wide risk analysis."),
    "bk_claims_vendor": (
        "Six numbered panels. Step 1, the BAA chain: the health plan signs a BAA with the vendor, and the vendor "
        "accepts the AWS BAA in AWS Artifact for the accounts that hold PHI. Step 2, a gate in code refuses to send "
        "PHI until the plan BAA, an active AWS BAA, and a risk analysis that covers the Bedrock pipeline are all "
        "recorded. Step 3, the minimum necessary prompt sends 7 of 12 claim fields and withholds the name, Social "
        "Security number, phone, address, and clinical note. Step 4, the Converse call runs in a HIPAA-eligible "
        "service in an account under the BAA, with encrypted invocation logs and a set retention. Step 5, claim "
        "adjudication is payment, so no patient authorization is needed. Step 6, SOC 2 and HITRUST reports and the "
        "AWS reports in Artifact are evidence for due diligence, not a substitute for the agreements."),
}


def pill(p, x, y, w, h, txt, c, step, size=13, bold=True, fill="#ffffff"):
    p.rect(x, y, w, h, fill, c, 1.6, rx=8, step=step)
    p.text(x + w / 2, y + h / 2 + 5, txt, size, c if bold else INK, "bold" if bold else None, step=step)


def bottom(p, title, items, step=6):
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=step)
    p.text(36, 672, title, 16.5, INK, "bold", anchor="start", step=step)
    for i, (n, a, b) in enumerate(items):
        x = 40 + i * 282
        p.circle(x + 16, 714, 15, BLUE, BLUE, 1, step=step)
        p.text(x + 16, 719, n, 14, "#ffffff", "bold", step=step)
        p.text(x + 42, 719, a, 14.5, INK, "bold", anchor="start", step=step)
        p.text(x + 42, 746, b, 13, INK, anchor="start", step=step)
    p.badge(step, 1136, 664, step=step)


def ch18(p):
    # 1 arrangement
    p.rect(18, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 84, "The arrangement", 16.5, BLUE, "bold", anchor="start", step=1)
    for i, (ic, a, b) in enumerate([("bank", "Health plan", "covered entity"),
                                    ("robot", "AI claims vendor", "reviews each claim"),
                                    ("cloud", "Cloud provider", "stores and runs it")]):
        y = 140 + i * 92
        p.icon(ic, 76, y, 44, step=1)
        p.text(112, y - 4, a, 14.5, INK, "bold", anchor="start", step=1)
        p.text(112, y + 16, b, 12.5, MUTED, anchor="start", step=1)
        if i < 2:
            p.arrow([(76, y + 28), (76, y + 64)], None, BLUE, step=1, width=2.2)
    p.text(198, 390, "Claims with PHI flow down the chain.", 13, INK, step=1)
    p.badge(1, 352, 76, step=1)

    # 2 business associate
    p.rect(410, 52, 360, 360, "#f6f2fb", PURPLE, 2, rx=12, step=2)
    p.text(428, 84, "A business associate?", 16.5, PURPLE, "bold", anchor="start", step=2)
    p.icon("document", 590, 140, 46, step=2)
    p.text(590, 196, "45 CFR 160.103: creates, receives,", 13, INK, step=2)
    p.text(590, 216, "maintains, or transmits PHI for a", 13, INK, step=2)
    p.text(590, 236, "function such as claims processing", 13, INK, step=2)
    pill(p, 470, 262, 240, 40, "Yes, and so is the cloud", PURPLE, 2, 14)
    p.text(590, 340, "The cloud provider is the vendor's", 13, INK, step=2)
    p.text(590, 360, "subcontractor, so the chain needs", 13, INK, step=2)
    p.text(590, 380, "a BAA at each link.", 13, INK, step=2)
    p.badge(2, 744, 76, step=2, color=PURPLE)

    # 3 authorization
    p.rect(802, 52, 360, 360, "#f2faf3", GREEN, 2, rx=12, step=3)
    p.text(820, 84, "Patient authorization?", 16.5, GREEN, "bold", anchor="start", step=3)
    p.icon("checklist", 982, 140, 46, step=3)
    p.text(982, 196, "Adjudicating claims is payment", 13, INK, step=3)
    p.text(982, 216, "(45 CFR 164.501), and 164.506", 13, INK, step=3)
    p.text(982, 236, "permits treatment, payment, and", 13, INK, step=3)
    p.text(982, 256, "health care operations without it.", 13, INK, step=3)
    pill(p, 862, 280, 240, 40, "Not normally required", GREEN, 3, 14)
    p.text(982, 360, "Marketing or a sale of PHI", 13, INK, step=3)
    p.text(982, 380, "would need one.", 13, INK, step=3)
    p.badge(3, 1136, 76, step=3, color=GREEN)

    # 4 what still applies
    p.rect(18, 430, 560, 190, "#fdf3f2", RED, 2, rx=12, step=4)
    p.text(36, 462, "What still applies", 16.5, RED, "bold", anchor="start", step=4)
    rows = [("BAA first", "signed before any PHI moves, 164.502(e) and 164.504(e)"),
            ("Minimum necessary", "payment is not exempt; send only the fields needed"),
            ("Risk analysis", "both parties, covering the vendor's whole pipeline")]
    for i, (a, b) in enumerate(rows):
        y = 504 + i * 36
        p.icon("check", 52, y - 5, 22, step=4)
        p.text(72, y, a, 13.5, RED, "bold", anchor="start", step=4)
        p.text(220, y, b, 12.5, INK, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=RED)

    # 5 certifications
    p.rect(602, 430, 560, 190, "#fbf6ef", ORANGE, 2, rx=12, step=5)
    p.text(620, 462, "Certifications are evidence", 16.5, ORANGE, "bold", anchor="start", step=5)
    for i, t in enumerate(["SOC 2", "HITRUST", "ISO 27001"]):
        pill(p, 632 + i * 172, 482, 150, 36, t, ORANGE, 5, 13.5)
    p.text(882, 548, "Useful for due diligence. HHS does not recognize private", 13, INK, step=5)
    p.text(882, 568, "Security Rule certifications, and none replaces the BAA.", 13, INK, step=5)
    p.text(882, 596, "Proposed in 2025: annual written verification from each BA.", 12.5, MUTED, italic=True, step=5)
    p.badge(5, 1136, 454, step=5, color=ORANGE)

    bottom(p, "A real case: North Memorial Health Care, 2016",
           [("1", "1.55 million dollars", "resolution agreement"),
            ("2", "Payment contractor", "PHI of about 290,000"),
            ("3", "No BAA", "before access was given"),
            ("4", "No risk analysis", "across the organization")])


def bk(p):
    # 1 BAA chain
    p.rect(18, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 84, "The BAA chain", 16.5, BLUE, "bold", anchor="start", step=1)
    for i, (ic, a, b) in enumerate([("bank", "Health plan", "BAA with the vendor"),
                                    ("robot", "Vendor app on Bedrock", "BAA with AWS"),
                                    ("cloud", "AWS", "BAA in AWS Artifact")]):
        y = 140 + i * 92
        p.icon(ic, 76, y, 44, step=1)
        p.text(112, y - 4, a, 14.5, INK, "bold", anchor="start", step=1)
        p.text(112, y + 16, b, 12.5, MUTED, anchor="start", step=1)
        if i < 2:
            p.arrow([(76, y + 28), (76, y + 64)], None, BLUE, step=1, width=2.2)
    p.text(198, 390, "Only accounts under the BAA hold PHI.", 13, INK, step=1)
    p.badge(1, 352, 76, step=1)

    # 2 gate
    p.rect(410, 52, 360, 360, "#fdf3f2", RED, 2, rx=12, step=2)
    p.text(428, 84, "A gate before PHI", 16.5, RED, "bold", anchor="start", step=2)
    p.icon("code", 590, 136, 44, step=2)
    for i, (ok, t) in enumerate([(True, "BAA with the health plan"), (True, "AWS BAA ACTIVE for this account"),
                                 (False, "risk analysis covers the pipeline")]):
        y = 196 + i * 40
        p.icon("check" if ok else "cross", 448, y - 5, 22, step=2)
        p.text(468, y, t, 13, INK, anchor="start", step=2)
    pill(p, 470, 316, 240, 40, "send PHI: refused", RED, 2, 14)
    p.text(590, 388, "until every record is true", 13, INK, step=2)
    p.badge(2, 744, 76, step=2, color=RED)

    # 3 minimum necessary prompt
    p.rect(802, 52, 360, 360, "#f2faf3", GREEN, 2, rx=12, step=3)
    p.text(820, 84, "Minimum necessary prompt", 16.5, GREEN, "bold", anchor="start", step=3)
    p.text(830, 124, "sent (7 of 12)", 13.5, GREEN, "bold", anchor="start", step=3)
    for i, t in enumerate(["member_id, date_of_birth", "service_date, cpt_codes", "icd10_codes, billed_amount",
                           "provider_npi"]):
        p.text(840, 150 + i * 22, t, 12.5, INK, anchor="start", step=3)
    p.text(830, 262, "withheld", 13.5, RED, "bold", anchor="start", step=3)
    for i, t in enumerate(["name, ssn, phone", "address, clinical_note"]):
        p.text(840, 288 + i * 22, t, 12.5, INK, anchor="start", step=3)
    p.text(982, 372, "The policy, not the model, decides.", 13, INK, "bold", step=3)
    p.badge(3, 1136, 76, step=3, color=GREEN)

    # 4 Converse
    p.rect(18, 430, 560, 190, "#f6f2fb", PURPLE, 2, rx=12, step=4)
    p.text(36, 462, "The Converse call", 16.5, PURPLE, "bold", anchor="start", step=4)
    p.icon("robot", 74, 530, 46, step=4)
    for i, t in enumerate(["Bedrock is a HIPAA-eligible service; eligible is not compliant.",
                           "Invocation logs hold PHI: encrypt them and set retention.",
                           "The risk analysis covers logs, knowledge bases, and traces."]):
        p.text(112, 506 + i * 26, t, 13, INK, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=PURPLE)

    # 5 authorization
    p.rect(602, 430, 560, 190, "#f4f7fc", BLUE, 2, rx=12, step=5)
    p.text(620, 462, "No patient authorization needed", 16.5, BLUE, "bold", anchor="start", step=5)
    p.icon("checklist", 650, 530, 42, step=5)
    for i, t in enumerate(["Claim adjudication is payment, and HIPAA lets a", "covered entity use PHI for treatment, payment,",
                           "and operations without authorization. The BAA,", "minimum necessary, and the risk analysis remain."]):
        p.text(686, 500 + i * 24, t, 13, INK, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=BLUE)

    bottom(p, "Evidence, not a substitute",
           [("1", "Vendor SOC 2", "or HITRUST report"),
            ("2", "AWS reports", "downloaded in Artifact"),
            ("3", "Good diligence", "read the exceptions"),
            ("4", "Still sign BAAs", "at each link")])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch18)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

import os
"""Certificate, attestation, or guidance: what ISO/IEC 42001, ISO/IEC 27701, SOC 2, and ISO/IEC 23894 each give a
reader of vendor evidence. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_assurance_kinds": "Certificate, attestation, or guidance: four documents behind AI and privacy assurance",
    "bk_assurance_kinds": "Certificate, attestation, or guidance: reading the assurance evidence for Amazon Bedrock",
}
DESC = ("Four cards and a checklist. Step 1, ISO/IEC 42001:2023 states requirements for an AI management system; an "
        "accredited certification body that meets ISO/IEC 42006:2025 audits it and issues a certificate for a "
        "three-year cycle with yearly surveillance audits; it covers AI policy, roles, risk and impact assessments, and "
        "the Annex A controls within a stated scope, and does not show that any model is accurate, fair, or safe. "
        "Step 2, ISO/IEC 27701:2025 states requirements for a privacy information management system and has stood "
        "alone since October 2025, while the 2019 edition extended ISO/IEC 27001 and its certificates stay valid until "
        "October 2028; certification bodies follow ISO/IEC 27706:2025; it covers controls for controllers and "
        "processors of personal data and does not by itself prove compliance with the GDPR. Step 3, SOC 2 is an "
        "AICPA examination against the Trust Services Criteria; a licensed CPA firm issues an attestation report "
        "with an opinion, not a certificate; Type 1 covers the design of controls at a date and Type 2 also covers "
        "how they operated over a period; it does not cover model risks or carved-out subservice organizations. "
        "Step 4, ISO/IEC 23894:2023 is guidance on AI risk management built on ISO 31000:2018; nobody issues "
        "anything, and an organization applies it in its own risk process. ")
TAIL = {
    "ch17_assurance_kinds": ("Step 5, four questions for any piece of evidence: is it a certificate, a report, or "
                             "only a claim; who issued it and are they accredited or licensed; what scope and period "
                             "does it cover; and is it still current."),
    "bk_assurance_kinds": ("Step 5, the evidence AWS publishes for Amazon Bedrock: an ISO/IEC 42001 certificate from "
                           "an ANAB-accredited certification body, ISO/IEC 27001 and ISO/IEC 27701:2019 certificates, "
                           "and SOC 2 Type 2 reports issued twice a year in AWS Artifact, with Amazon Bedrock "
                           "Marketplace outside the ISO and SOC scopes; none of these certifies your own application."),
}

CARDS = [
    ("certificate", "ISO/IEC 42001:2023", "Certifiable requirements", BLUE,
     [("*Subject", "an AI management system"),
      ("*Issued by", "an accredited certification"), ("", "body, per ISO/IEC 42006:2025"),
      ("*You get", "a certificate: 3-year cycle,"), ("", "yearly surveillance audits"),
      ("*Covers", "AI policy, roles, risk and"), ("", "impact assessments, Annex A"),
      ("*Does not show", "that a model is accurate,"), ("", "fair, or safe")]),
    ("lock", "ISO/IEC 27701:2025", "Certifiable requirements", GREEN,
     [("*Subject", "a privacy information"), ("", "management system"),
      ("*Issued by", "an accredited certification"), ("", "body, per ISO/IEC 27706:2025"),
      ("*Since Oct 2025", "standalone; the 2019 edition"), ("", "extended ISO/IEC 27001, and its"),
      ("", "certificates last to Oct 2028"),
      ("*Does not show", "compliance with the GDPR")]),
    ("checklist", "SOC 2", "Attestation report", ORANGE,
     [("*Subject", "controls of a service, tested"), ("", "against the Trust Services Criteria"),
      ("*Issued by", "a licensed CPA firm (AT-C 205)"),
      ("*You get", "a report with an opinion,"), ("", "never a certificate"),
      ("*Type 1", "design at one date"), ("*Type 2", "operation over a period"),
      ("*Does not show", "model risks; carved-out vendors")]),
    ("document", "ISO/IEC 23894:2023", "Guidance only", PURPLE,
     [("*Subject", "how to manage AI risk,"), ("", "built on ISO 31000:2018"),
      ("*Issued by", "nobody: no certification audit"),
      ("*You get", "recommendations to tailor;"), ("", "no certificate exists"),
      ("*Used for", "the risk assessment inside"), ("", "your own process, such as a"),
      ("", "42001 management system")]),
]


def draw(name):
    p = Fig(1180, 760, LABELS[name], DESC + TAIL[name])
    w, gap, x0, y0, h = 274, 16, 18, 52, 470
    for k, (ic, title, kind, c, rows) in enumerate(CARDS):
        x = x0 + k * (w + gap)
        step = k + 1
        p.rect(x, y0, w, h, "#ffffff", c, 2.2, rx=12, step=step)
        p.rect(x, y0, w, 8, c, c, 1, rx=4, step=step)
        p.icon(ic, x + 46, y0 + 56, 50, step=step)
        p.text(x + 82, y0 + 50, title, 16, c, "bold", anchor="start", step=step)
        p.rect(x + 82, y0 + 62, text_width(kind, 12.5, True) + 16, 24, c, c, 1, rx=12, step=step)
        p.text(x + 90, y0 + 79, kind, 12.5, "#ffffff", "bold", anchor="start", step=step)
        y = y0 + 122
        for label, body in rows:
            if label:
                y += 8
                p.text(x + 16, y, label.lstrip("*"), 13, c, "bold", anchor="start", step=step)
                y += 19
            p.text(x + 16, y, body, 13, INK, anchor="start", step=step)
            y += 19
        p.badge(step, x + w - 22, y0 + 26, step=step, color=c)

    # ---------- 5: reading the evidence ----------
    y5 = 540
    p.rect(18, y5, 1144, 206, "#fbfbfd", MUTED, 2, rx=12, step=5)
    if name == "ch17_assurance_kinds":
        p.text(38, y5 + 34, "Four questions for any piece of vendor evidence", 16.5, INK, "bold", anchor="start", step=5)
        qs = [("1", "What is it?", ["a certificate, an attestation", "report, or only a claim"]),
              ("2", "Who issued it?", ["an accredited certification", "body or a licensed CPA firm"]),
              ("3", "What does it cover?", ["the scope statement, the", "period, and any carve-outs"]),
              ("4", "Is it current?", ["certificate dates, report", "period, transition deadlines"])]
        for i, (n, q, body) in enumerate(qs):
            x = 40 + i * 282
            p.circle(x + 16, y5 + 82, 15, BLUE, BLUE, 1, step=5)
            p.text(x + 16, y5 + 87, n, 14, "#ffffff", "bold", step=5)
            p.text(x + 42, y5 + 87, q, 15, INK, "bold", anchor="start", step=5)
            for j, t in enumerate(body):
                p.text(x + 42, y5 + 116 + j * 21, t, 13.5, INK, anchor="start", step=5)
        p.text(38, y5 + 186, "SOC 2 certified and ISO/IEC 23894 certified are both wrong phrases: one is a report, "
               "the other cannot be certified.", 13.5, RED, "bold", anchor="start", step=5)
    else:
        p.text(38, y5 + 34, "What AWS publishes for Amazon Bedrock", 16.5, INK, "bold", anchor="start", step=5)
        items = [("certificate", "ISO/IEC 42001", ["certificate from Schellman,", "an ANAB-accredited body;",
                                                  "Bedrock in scope since 2024"]),
                 ("lock", "ISO/IEC 27001, 27701", ["certificates; 27701 listed at", "the 2019 edition (Sept 2026);", "2019 certificates end Oct 2028"]),
                 ("checklist", "SOC 1, 2, and 3", ["SOC 2 Type 2 twice a year,", "each covering 12 months,",
                                                    "in AWS Artifact"]),
                 ("warning", "Not covered", ["Bedrock Marketplace, which the", "ISO and SOC scopes exclude;",
                                             "your own application and data"])]
        for i, (ic, t, body) in enumerate(items):
            x = 40 + i * 282
            p.icon(ic, x + 22, y5 + 84, 36, step=5)
            p.text(x + 50, y5 + 90, t, 15, RED if ic == "warning" else INK, "bold", anchor="start", step=5)
            for j, s in enumerate(body):
                p.text(x + 50, y5 + 114 + j * 20, s, 13.5, INK, anchor="start", step=5)
        p.text(38, y5 + 186, "AWS evidence covers AWS's share of the work; your application needs its own evidence.",
               13.5, RED, "bold", anchor="start", step=5)
    p.badge(5, 1136, y5 + 28, step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

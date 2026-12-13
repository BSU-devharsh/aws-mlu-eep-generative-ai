import os
"""How the reports are made: a SOC 2 Type 1 or Type 2 examination, and CSA STAR for AI Level 1 and Level 2.
One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_assurance_process": "How assurance reports are made: SOC 2 Type 1 and Type 2, and CSA STAR for AI Level 1 and Level 2",
    "bk_assurance_process": "How the assurance behind Amazon Bedrock is made: SOC 2 Type 1 and Type 2, and CSA STAR",
}
DESC = ("Two lanes of numbered steps. The SOC 2 lane: Step 1, management scopes the system, the Trust Services "
        "Criteria categories with Security always included, Type 1 or Type 2, and for Type 2 the period. Step 2, "
        "management writes the system description against DC 200 and signs a written assertion. Step 3, a licensed "
        "CPA firm tests: for Type 1, the design of each control as of one date, by inquiry with inspection or "
        "observation; for Type 2, the operation of each control across the period, by sampling each population and "
        "inspecting or reperforming, since inquiry alone is never enough; a timeline shows one date for Type 1 and a "
        "period of three to twelve months in practice for Type 2, with sampled items and one exception. Step 4, the "
        "report: Section I the auditor's opinion, Section II management's assertion, Section III the description, and "
        "Section IV the criteria and controls with, for Type 2, the tests, results, exceptions, and management "
        "responses; use is restricted to specified parties. The STAR for AI lane, built on the AI Controls Matrix: "
        "Step 5, Level 1, the provider answers the AI-CAIQ and publishes it in the public STAR Registry, valid for "
        "one year. Step 6, Valid-AI-ted, CSA's AI scoring service, returns a score and feedback; optional at Level 1 "
        "and required before Level 2. Step 7, Level 2 attestation, a licensed CPA firm runs a SOC 2 examination with "
        "the AICM added to the criteria, re-evaluated every year. Step 8, Level 2 certification, an accredited "
        "certification body audits ISO/IEC 27001, ISO/IEC 42001, or both, together with the AICM, for a three-year "
        "certificate. ")
TAIL = {
    "ch17_assurance_process": ("A closing line says both programs rate controls, and neither tests what a model "
                               "outputs."),
    "bk_assurance_process": ("A closing line says that for Amazon Bedrock, AWS's SOC 2 Type 2 reports are in AWS "
                             "Artifact, and that AWS's STAR Registry entry lists STAR Level 1 and Level 2 "
                             "certification under the cloud program, with Bedrock in the ISO and CSA STAR scope."),
}
SOC, STAR = ORANGE, PURPLE


def card(p, x, y, w, h, c, ic, title, lines, step, ty=None):
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 34, y + 46, 42, step=step)
    p.text(x + 64, y + 52, title, 15.5, c, "bold", anchor="start", step=step)
    yy = ty or y + 96
    for t in lines:
        dx = 30 if t.startswith(">") else 0
        t = t.lstrip(">")
        if t.startswith("*!"):
            p.text(x + 16 + dx, yy, t[2:], 13.5, RED, "bold", anchor="start", step=step)
        elif t.startswith("*"):
            p.text(x + 16 + dx, yy, t[1:], 13.5, INK, "bold", anchor="start", step=step)
        elif t:
            p.text(x + 16 + dx, yy, t, 13.5, INK, anchor="start", step=step)
        yy += 20
    p.badge(step, x + w - 22, y + 26, step=step, color=c)


def draw(name):
    p = Fig(1180, 790, LABELS[name], DESC + TAIL[name])
    # ---------- lane A: SOC 2 ----------
    p.text(18, 66, "SOC 2: an AICPA examination by a licensed CPA firm (AT-C 105 and 205)", 16, SOC, "bold",
           anchor="start")
    yA, hA = 82, 280
    card(p, 18, yA, 214, hA, SOC, "search", "Scope",
         ["Management picks the", "system and services,", "the categories (Security", "is always in), Type 1",
          "or Type 2, and for", "Type 2 the period", "", "*A readiness check", "*often comes first"], 1)
    p.arrow([(232, yA + 140), (266, yA + 140)], color=SOC, step=2)
    card(p, 266, yA, 214, hA, SOC, "document", "Describe, assert",
         ["Management writes the", "system description", "against DC 200 and", "signs an assertion that",
          "it is fair and the", "controls meet the", "criteria"], 2)
    p.arrow([(480, yA + 140), (514, yA + 140)], color=SOC, step=3)

    # card 3: testing, with a timeline
    x3, w3, s = 514, 400, 3
    p.rect(x3, yA, w3, hA, "#ffffff", SOC, 2.2, rx=12, step=s)
    p.rect(x3, yA, w3, 8, SOC, SOC, 1, rx=4, step=s)
    p.icon("checklist", x3 + 34, yA + 46, 42, step=s)
    p.text(x3 + 64, yA + 52, "Test the controls", 15.5, SOC, "bold", anchor="start", step=s)
    p.text(x3 + 16, yA + 92, "Type 1", 13.5, INK, "bold", anchor="start", step=s)
    p.text(x3 + 70, yA + 92, "design as of one date: inquire, then", 13.5, INK, anchor="start", step=s)
    p.text(x3 + 70, yA + 111, "inspect or observe", 13.5, INK, anchor="start", step=s)
    # timeline
    t0, t1, ty = x3 + 30, x3 + w3 - 30, yA + 158
    p.rect(t0, ty - 5, t1 - t0, 10, "#fbe9d7", SOC, 1.2, rx=5, step=s)
    for k in range(13):
        xx = t0 + k * (t1 - t0) / 12
        p.rect(xx - 0.6, ty - 9, 1.2, 18, MUTED, MUTED, 0.5, rx=0, step=s)
    p.circle(t1, ty, 9, "#ffffff", SOC, 3, step=s)
    p.text(t1 + 10, ty - 18, "Type 1: one date", 12.5, SOC, "bold", anchor="end", step=s)
    p.text(t0, ty + 28, "start", 12.5, MUTED, anchor="start", step=s)
    p.text(t0 + 60, ty + 28, "Type 2 period: 3 to 12 months in practice", 12.5, MUTED, anchor="start", step=s)
    for k, ok in [(0.5, True), (1.6, True), (2.7, True), (4.2, False), (5.3, True), (6.6, True), (7.4, True),
                  (8.8, True), (9.9, True), (11.2, True)]:
        xx = t0 + k * (t1 - t0) / 12
        if ok:
            p.circle(xx, ty, 4.5, GREEN, GREEN, 1, step=s)
        else:
            p.circle(xx, ty, 6.5, RED, RED, 1, step=s)
    p.text(t0, ty - 18, "dots: sampled items; red: an exception", 12.5, MUTED, anchor="start", step=s)
    p.text(x3 + 16, yA + 216, "Type 2", 13.5, INK, "bold", anchor="start", step=s)
    p.text(x3 + 70, yA + 216, "operation across the period: sample", 13.5, INK, anchor="start", step=s)
    p.text(x3 + 70, yA + 235, "each population, inspect or reperform;", 13.5, INK, anchor="start", step=s)
    p.text(x3 + 70, yA + 254, "inquiry alone is never enough", 13.5, INK, anchor="start", step=s)
    p.badge(s, x3 + w3 - 22, yA + 26, step=s, color=SOC)
    p.arrow([(914, yA + 140), (948, yA + 140)], color=SOC, step=4)
    card(p, 948, yA, 214, hA, SOC, "document", "The report",
         ["*I: auditor's opinion", "*II: management's", ">assertion", "*III: system description",
          "*IV: criteria, controls;", ">Type 2 adds tests,", ">results, exceptions,", ">and responses",
          "*!Restricted use"], 4)

    # ---------- lane B: STAR for AI ----------
    yB = 416
    p.text(18, yB - 16, "CSA STAR for AI: built on the AI Controls Matrix (AICM)", 16, STAR, "bold", anchor="start")
    card(p, 18, yB, 280, 300, STAR, "checklist", "Level 1: self-assess",
         ["Answer the AI-CAIQ, which", "turns each AICM control", "into a question, with", "notes on how it is met",
          "", "Publish it in the STAR", "Registry, where anyone", "can read it", "*Valid for one year"], 5)
    p.arrow([(298, yB + 150), (332, yB + 150)], color=STAR, step=6)
    card(p, 332, yB, 260, 300, STAR, "robot", "Valid-AI-ted",
         ["CSA's AI scoring service", "grades the answers and", "returns a score with", "feedback to fix",
          "", "*Optional at Level 1", "*Required before Level 2"], 6)
    p.arrow([(592, yB + 70), (680, yB + 70)], color=STAR, step=7)
    p.arrow([(592, yB + 230), (680, yB + 230)], color=STAR, step=8)
    for (st, y, ic, title, lines) in [
        (7, yB, "checklist", "Level 2 attestation",
         ["A licensed CPA firm runs a SOC 2 examination with the",
          "AICPA criteria plus the AICM", "*Result: a report, fully re-evaluated every year"]),
        (8, yB + 160, "certificate", "Level 2 certification",
         ["An accredited certification body (ISO/IEC 17021-1) audits",
          "ISO/IEC 27001, ISO/IEC 42001, or both, plus the AICM",
          "*Result: a certificate on a three-year cycle"])]:
        card(p, 680, y, 482, 140, STAR, ic, title, lines, st, ty=y + 86)
    p.arrow([(1056, yA + hA), (1056, yB)], color=SOC, step=7, dash=True, label="same method", label_dx=48,
            label_dy=4, size=12.5)

    # ---------- closing line ----------
    if name == "ch17_assurance_process":
        msg = "Both programs rate controls. Neither one tests what a model outputs."
    else:
        msg = ("For Bedrock: AWS's SOC 2 Type 2 reports are in AWS Artifact; AWS's STAR entry lists Level 1 and "
               "Level 2 certification (cloud program).")
    p.text(18, 766, msg, 14, RED, "bold", anchor="start")
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

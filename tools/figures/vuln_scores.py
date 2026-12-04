import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Vulnerability numbers from the inside: a CVE record with two scores, the CVSS 3.1 formula, three exploitation
# signals (EPSS, KEV, LEV), and BOD 26-04 deadlines (ch08) or ranking Inspector findings for a Bedrock app (bk).

LABELS = {
    "ch08_vuln_scores": {
        "title": "Inside the numbers: a CVE record, the CVSS 3.1 formula, EPSS, KEV, LEV, and BOD 26-04",
        "d_mode": "bod",
    },
    "bk_vuln_scores": {
        "title": "Vulnerability numbers around Bedrock: CVE records, CVSS, EPSS, KEV, and Inspector findings",
        "d_mode": "inspector",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 820, L["title"],
            "Four panels. Top left, one CVE record with a CNA container and an ADP container that carry different "
            "scores. Top right, the CVSS 3.1 base score formula. Bottom left, three exploitation signals, EPSS, KEV, "
            "and LEV. Bottom right, the four questions of BOD 26-04 and its deadlines, or how to rank Amazon Inspector "
            "findings for a Bedrock application.")
    # ---------- A: CVE record ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "One CVE record, two scores", 15, INK, "bold", anchor="start")
    p.box(40, 98, 528, 40, "CVE-2024-56326, assigned by the GitHub CNA, December 2024", step=1, kind="note", size=12.5,
          style="bold")
    p.box(40, 162, 256, 90, "CNA container\nCWE-1336\nCVSS 4.0: 5.4 Medium\nAT:P, UI:P", step=2, kind="process",
          size=12.5, style="title")
    p.box(312, 162, 256, 90, "CISA ADP container\nCVSS 3.1: 7.8 High\nAV:L/AC:L/PR:L\nC:H/I:H/A:H", step=3, kind="danger",
          size=12.5, style="title")
    p.arrow([(168, 138), (168, 162)], None, BLUE, step=2, width=1.5)
    p.arrow([(440, 138), (440, 162)], None, RED, step=3, width=1.5)
    p.box(40, 264, 528, 40, "NVD since April 2026: KEV and federal software first", step=4, kind="plain", size=12.5,
          style="bold")
    p.text(40, 336, "Same flaw, different version and scorer: the 4.0 vector", 12.5, INK, anchor="start", step=4)
    p.text(40, 354, "adds attack requirements and user interaction. Record which", 12.5, INK, anchor="start", step=4)
    p.text(40, 372, "score you used and who issued it.", 12.5, INK, anchor="start", step=4)
    p.badge(1, 26, 94, step=1, color=BLUE)
    p.badge(2, 26, 162, step=2, color=BLUE)
    p.badge(3, 560, 162, step=3, color=RED)
    p.badge(4, 26, 262, step=4, color=BLUE)

    # ---------- B: CVSS 3.1 formula ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "CVSS 3.1 base score, computed", 15, INK, "bold", anchor="start")
    rows = [("ISS = 1 - (1 - C)(1 - I)(1 - A)", "note"), ("Impact = 6.42 x ISS (scope unchanged)", "process"),
            ("Exploitability = 8.22 x AV x AC x PR x UI", "process"),
            ("Base = Roundup(min(Impact + Exploitability, 10))", "ok")]
    for j, (r, k) in enumerate(rows):
        p.box(630, 98 + j * 44, 510, 34, r, step=5, kind=k, size=12.5, style="bold")
    p.text(630, 300, "Jinja vector: ISS 0.915, Impact 5.87, Exploitability 1.83,", 12.5, INK, anchor="start", step=5)
    p.text(630, 318, "sum 7.71, Roundup gives 7.8, the published score.", 12.5, INK, anchor="start", step=5)
    p.text(630, 354, "Roundup rounds up: 2,592 vectors, and rounding to the", 12.5, INK, anchor="start", step=5)
    p.text(630, 372, "nearest tenth would change 1,220 of them.", 12.5, INK, anchor="start", step=5)
    p.badge(5, 1132, 80, step=5, color=BLUE)

    # ---------- C: exploitation signals ----------
    p.rect(18, 448, 572, 354, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "Three signals about exploitation", 15, INK, "bold", anchor="start")
    sig = [("search", "EPSS", "probability of exploitation activity in the", "next 30 days; FIRST, version 4, March 2025"),
           ("warning", "KEV", "evidence of exploitation in the wild; CISA,", "1,484 entries at the end of 2025"),
           ("clock", "LEV", "lower bound that exploitation already", "happened, from EPSS history; NIST CSWP 41")]
    for j, (ic, a, b, c) in enumerate(sig):
        y = 500 + j * 84
        p.icon(ic, 64, y + 20, 40, None, None, step=6)
        p.text(100, y + 12, a, 13, INK, "bold", anchor="start", step=6)
        p.text(160, y + 12, b, 12.5, INK, anchor="start", step=6)
        p.text(160, y + 30, c, 12.5, INK, anchor="start", step=6)
    p.text(40, 770, "CVSS says how bad a flaw could be; these say whether it is used.", 12.5, MUTED, anchor="start",
           step=6)
    p.badge(6, 560, 476, step=6, color=ORANGE)

    # ---------- D ----------
    p.rect(608, 448, 554, 354, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "bod":
        p.text(626, 476, "BOD 26-04 (June 10, 2026) sets federal deadlines", 15, INK, "bold", anchor="start")
        qs = ["Is the asset publicly exposed?", "Is the CVE in KEV?", "Can exploitation be automated?",
              "Partial or total control?"]
        for j, q in enumerate(qs):
            p.box(630, 494 + j * 40, 250, 32, q, step=7, kind="note", size=12.5, style="bold")
        p.arrow([(884, 566), (916, 566)], None, INK, step=7)
        dl = [("3 days", "danger"), ("14 days", "note"), ("60 days", "plain"), ("Next upgrade", "ok")]
        for j, (d, k) in enumerate(dl):
            p.box(922, 494 + j * 40, 210, 32, d, step=7, kind=k, size=12.5, style="bold")
        p.text(630, 676, "The worst cases, such as a KEV flaw on an exposed asset", 12.5, INK, anchor="start", step=7)
        p.text(630, 694, "that gives total control, get three days, some with", 12.5, INK, anchor="start", step=7)
        p.text(630, 712, "forensic triage. It revoked BOD 22-01 and BOD 19-02.", 12.5, INK, anchor="start", step=7)
        p.text(630, 750, "CISA supplies three of the answers for each CVE;", 12.5, RED, "bold", anchor="start", step=7)
        p.text(630, 768, "exposure is the one each agency must know.", 12.5, RED, "bold", anchor="start", step=7)
        p.badge(7, 1132, 476, step=7, color=RED)
    else:
        p.text(626, 476, "Ranking Inspector findings for a Bedrock app", 15, INK, "bold", anchor="start")
        rows = [("gear", "ListFindings for the Lambda tools: CVSS by source,", "EPSS score, exploit available, Inspector score"),
                ("search", "SearchVulnerabilities per CVE: cisaData shows", "the date CISA added it to KEV"),
                ("checklist", "Rank by KEV, exposure, EPSS, then Inspector", "score, and note which CVSS version and scorer"),
                ("shield", "Exposure decides urgency: a function behind a", "public API route is not an internal batch job")]
        for j, (ic, a, b) in enumerate(rows):
            y = 498 + j * 64
            p.icon(ic, 652, y + 10, 36, None, None, step=7)
            p.text(684, y + 4, a, 12.5, INK, anchor="start", step=7)
            p.text(684, y + 22, b, 12.5, INK, anchor="start", step=7)
        p.text(630, 770, "Fix by evidence of use, not by the largest number.", 12.5, GREEN, "bold", anchor="start",
               step=7)
        p.badge(7, 1132, 476, step=7, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

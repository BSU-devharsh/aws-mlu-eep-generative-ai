import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# HIPAA Safe Harbor applied to one record: which de-identification technique handles each field, and the free
# text that needs NER plus review. One drawing, two label sets: the cybersecurity book (ch18) and the Bedrock book (bk).

ROWS = [  # field, before, technique, after, step
    ("Name", "Maria Lopez", "suppression", "removed", 2),
    ("Birth date", "1934-02-11 (age 92)", "generalization", "age 90 or older", 3),
    ("Admission", "2026-03-14", "generalization", "2026", 3),
    ("ZIP code", "05901", "generalization", "000 (prefix 059 is restricted)", 3),
    ("MRN", "448-2210", "pseudonymization", "study ID S-0007 (random)", 4),
    ("Note", "retired town mayor, fell at home", "NER, then review", "fell at home", 5),
]
TECH_COLOR = {"suppression": RED, "pseudonymization": PURPLE, "generalization": BLUE, "NER, then review": ORANGE}

LABELS = {
    "ch18_safe_harbor": {"title": "HIPAA Safe Harbor on one record: suppress, generalize, pseudonymize, and scrub free text",
                         "right": "Safe Harbor output", "tool": "spaCy, Presidio, or a", "tool2": "medical NER service"},
    "bk_safe_harbor": {"title": "De-identifying a clinical record before it reaches a Bedrock model",
                       "right": "What the prompt may contain", "tool": "Comprehend Medical", "tool2": "DetectPHI, then review"},
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 560, L["title"],
            "Step 1 shows a patient record with a name, a medical record number, a birth date for a 92-year-old, an "
            "admission date, a five-digit ZIP code, and a free-text note. Step 2 suppresses the name. Step 3 generalizes "
            "the birth date to the category age 90 or older, the admission date to its year, and the ZIP code to its "
            "first three digits, which become 000 because prefix 059 covers 20,000 or fewer people. Step 4 replaces the "
            "medical record number with a random study code that is not derived from it. Step 5 runs named entity "
            "recognition over the note and has a person review it, removing the fact that the patient is a retired mayor. "
            "Step 6 asks whether anyone has actual knowledge that the rest could identify the patient, and notes that the "
            "remaining risk is small but not zero.")
    # headers
    p.rect(18, 52, 400, 44, "#eef5fc", BLUE, 2, rx=10, step=1)
    p.icon("idcard", 46, 74, 30, step=1)
    p.text(70, 80, "Patient record (PHI)", 15, INK, "bold", anchor="start", step=1)
    p.badge(1, 398, 74, step=1, color=BLUE)
    p.rect(760, 52, 402, 44, "#edf7ee", GREEN, 2, rx=10, step=2)
    p.icon("document", 788, 74, 30, step=2)
    p.text(812, 80, L["right"], 15, INK, "bold", anchor="start", step=2)
    y0, rh = 108, 50
    for k, (field, before, tech, after, st) in enumerate(ROWS):
        y = y0 + k * (rh + 8)
        p.rect(18, y, 400, rh, "#ffffff", "#c7d3e3", 1.4, rx=8, step=1)
        p.text(32, y + 31, field, 13, MUTED, "bold", anchor="start", step=1)
        p.text(128, y + 31, before, 13, INK, anchor="start", step=1)
        col = TECH_COLOR[tech]
        w = 150 if tech != "pseudonymization" else 160
        # a plain line into the method pill, then an arrow out of it, so neither runs under the pill
        p.raw(f'<line x1="422" y1="{y + rh / 2:.1f}" x2="{589 - w / 2 - 5:.1f}" y2="{y + rh / 2:.1f}" '
              f'stroke="{col}" stroke-width="2"/>', step=st)
        p.arrow([(589 + w / 2 + 5, y + rh / 2), (756, y + rh / 2)], color=col, step=st, width=2.0)
        p.rect(589 - w / 2, y + 9, w, 32, "#ffffff", col, 2, rx=16, step=st)
        p.text(589, y + 30, tech, 12.5, col, "bold", step=st)
        p.rect(760, y, 402, rh, "#ffffff", "#bfdcc2", 1.4, rx=8, step=st)
        p.text(774, y + 31, after, 13, INK, "bold" if after != "removed" else "normal", anchor="start", step=st)
    for n_, k in [(2, 0), (3, 1), (4, 4), (5, 5)]:
        p.badge(n_, 1142, y0 + k * (rh + 8) + 14, step=n_, color=TECH_COLOR[ROWS[k][2]])
    # NER tool note under the note row
    ny = y0 + 6 * (rh + 8) + 4
    p.icon("search", 470, ny + 20, 30, step=5)
    p.text(494, ny + 16, L["tool"], 12, MUTED, anchor="start", step=5)
    p.text(494, ny + 32, L["tool2"], 12, MUTED, anchor="start", step=5)
    # step 6: actual knowledge and residual risk
    zy = 498
    p.rect(18, zy, 1144, 50, "#fdeeee", RED, 2, rx=10, step=6)
    p.icon("warning", 48, zy + 25, 28, step=6)
    p.text(72, zy + 31, "Then check actual knowledge: could what remains identify her? Safe Harbor lowers the risk; it does not make it zero.",
           13.5, INK, "bold", anchor="start", step=6)
    p.badge(6, 1142, zy + 25, step=6, color=RED)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

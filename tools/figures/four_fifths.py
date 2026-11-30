import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# The four-fifths rule as a screen for adverse impact, what a flag triggers, and the counterfactual test.
# One drawing, two label sets: the cybersecurity book (ch17) and the Bedrock book (bk).

LABELS = {
    "ch17_four_fifths": {
        "title": "Screening a hiring model for adverse impact: the four-fifths rule and what a flag triggers",
        "groups": [("Group A: 100 applicants", "the model selects 50", "selection rate 0.50"),
                   ("Group B: 100 applicants", "the model selects 30", "selection rate 0.30")],
        "cf": ["flip the protected attribute", "and its causal effects;", "the decision should not move"],
    },
    "bk_four_fifths": {
        "title": "Screening a Bedrock hiring assistant for adverse impact",
        "groups": [("Group A: 100 applicants", "the assistant shortlists 50", "selection rate 0.50"),
                   ("Group B: 100 applicants", "the assistant shortlists 30", "selection rate 0.30")],
        "cf": ["swap the name or pronoun", "in the same resume;", "the score should not move"],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 600, L["title"],
            "Steps 1 and 2: a model screens 100 applicants from each of two groups and selects 50 from group A and 30 "
            "from group B, so the selection rates are 0.50 and 0.30. Step 3: the impact ratio divides the lower rate "
            "by the highest rate, 0.30 divided by 0.50 is 0.60, which is below the four-fifths threshold of 0.80, so "
            "the result is flagged. Steps 4 to 7 show what a flag should trigger: a test of statistical significance, "
            "evidence that the procedure is job related and consistent with business necessity, a search for a less "
            "discriminatory alternative, and an individual-level counterfactual test. Step 8 notes that a flag is a "
            "screen, not a finding of discrimination, and that passing 0.80 is not a safe harbor.")
    W, H, Y0 = 370, 170, 52
    xs = [18, 405, 792]
    for i, (head, l1, l2) in enumerate(L["groups"]):
        x = xs[i]
        p.rect(x, Y0, W, H, "#eef5fc", BLUE, 2, rx=14, step=i + 1)
        p.icon("group", x + 66, Y0 + H / 2, 76, step=i + 1)
        p.text(x + 122, Y0 + 62, head, 15, INK, "bold", anchor="start", step=i + 1)
        p.text(x + 122, Y0 + 90, l1, 13, MUTED, anchor="start", step=i + 1)
        p.text(x + 122, Y0 + 116, l2, 14, BLUE, "bold", anchor="start", step=i + 1)
        p.badge(i + 1, x + W - 20, Y0 + 20, step=i + 1, color=BLUE)
    # step 3: the impact ratio with a gauge
    x = xs[2]
    p.rect(x, Y0, W, H, "#fdf3e7", ORANGE, 2, rx=14, step=3)
    p.text(x + W / 2, Y0 + 40, "Impact ratio = 0.30 / 0.50 = 0.60", 15, INK, "bold", step=3)
    gx0, gx1, gy = x + 36, x + W - 36, Y0 + 92
    gw = gx1 - gx0
    p.raw(f'<rect x="{gx0}" y="{gy - 7}" width="{gw * 0.8:.1f}" height="14" rx="4" fill="#f6d4d1"/>'
          f'<rect x="{gx0 + gw * 0.8:.1f}" y="{gy - 7}" width="{gw * 0.2:.1f}" height="14" rx="4" fill="#d8eed9"/>'
          f'<line x1="{gx0 + gw * 0.8:.1f}" y1="{gy - 16}" x2="{gx0 + gw * 0.8:.1f}" y2="{gy + 16}" stroke="{RED}" stroke-width="2.4" stroke-dasharray="4 3"/>'
          f'<circle cx="{gx0 + gw * 0.6:.1f}" cy="{gy}" r="9" fill="{ORANGE}" stroke="#fff" stroke-width="2"/>', step=3)
    p.text(gx0, gy + 30, "0", 12, MUTED, step=3)
    p.text(gx0 + gw * 0.6, gy + 30, "0.60", 12.5, ORANGE, "bold", step=3)
    p.text(gx0 + gw * 0.8, gy + 30, "0.80", 12.5, RED, "bold", step=3)
    p.text(gx1, gy + 30, "1", 12, MUTED, step=3)
    p.text(x + W / 2, Y0 + 152, "below 0.80: flag the result for review", 13, RED, "bold", step=3)
    p.badge(3, x + W - 20, Y0 + 20, step=3, color=ORANGE)
    # steps 4-7: what a flag triggers
    CW, CH, CY = 272, 196, 248
    cx = [18 + k * (CW + 18) for k in range(4)]
    cards = [
        ("search", "Test significance", ["small samples mislead", "both ways; use an exact", "or two-proportion test", "alongside the ratio"]),
        ("document", "Show job-relatedness", ["Title VII, 42 U.S.C.", "2000e-2(k): job related", "and consistent with", "business necessity"]),
        ("gear", "Seek a fairer alternative", ["refusing a less", "discriminatory practice", "that meets the same need", "can still mean liability"]),
        ("nodes", "Test individuals too", ["counterfactual fairness:"] + L["cf"]),
    ]
    for k, (ic, head, lines) in enumerate(cards):
        x = cx[k]
        p.rect(x, CY, CW, CH, "#edf7ee", GREEN, 2, rx=14, step=k + 4)
        p.icon(ic, x + CW / 2, CY + 44, 48, step=k + 4)
        p.text(x + CW / 2, CY + 94, head, 14.5, INK, "bold", step=k + 4)
        for j, t in enumerate(lines):
            p.text(x + CW / 2, CY + 120 + j * 18, t, 12, MUTED, step=k + 4)
        p.badge(k + 4, x + CW - 20, CY + 20, step=k + 4, color=GREEN)
    # step 8: limits of the rule
    zy = 466
    p.zone(18, zy, 1144, 116, "A screen, not a verdict", color=RED, fill="#fdeeee", step=8)
    items = [("warning", "below 0.80 is evidence", "to examine, not proof"),
             ("cross", "0.80 or above is not", "a safe harbor"),
             ("logbook", "record the counts, the test,", "and the decision taken")]
    for k, (ic, a, b) in enumerate(items):
        bx = 70 + k * 370
        p.icon(ic, bx, zy + 68, 34, step=8)
        p.text(bx + 30, zy + 62, a, 13.5, INK, "bold", anchor="start", step=8)
        p.text(bx + 30, zy + 82, b, 13.5, INK, "bold", anchor="start", step=8)
    p.badge(8, 1142, zy + 20, step=8, color=RED)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

import os
"""NACE's eight career readiness competencies, the security work that shows each, and how employers rate new
graduates on each. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch01_nace_evidence": "Eight career readiness competencies, and security work that shows each",
    "bk_nace_evidence": "Eight career readiness competencies, and Bedrock work that shows each",
}
# competency, icon, (employers rate it very or extremely important %, rate new graduates very or extremely proficient %)
COMP = [
    ("Critical Thinking", "search", (96.1, 55.9)),
    ("Communication", "document", (96.1, 53.5)),
    ("Teamwork", "group", (93.9, 81.5)),
    ("Professionalism", "checklist", (89.4, 50.3)),
    ("Technology", "laptop", (71.7, 72.0)),
    ("Equity + Inclusion", "user2", (70.0, 63.3)),
    ("Career + Self-Development", "logbook", (65.6, 43.2)),
    ("Leadership", "user", (45.0, 31.0)),
]
EVIDENCE = {
    "ch01_nace_evidence": [
        ["A practice-loop write-up that", "explains why a rule missed", "a slow password spray"],
        ["One incident written twice:", "a summary for managers and", "a timeline for analysts"],
        ["A CTF or attack-defense round", "with named roles and a", "shared write-up"],
        ["Signed rules of engagement,", "no testing out of scope,", "and reports on time"],
        ["A script or detection rule", "chosen for the task and", "used ethically"],
        ["Under review by NACE: check", "its current wording; reports", "and tools every user can use"],
        ["A learning log, continuing", "education credits, and", "certifications in progress"],
        ["A club workshop or a", "tabletop exercise that", "you planned and ran"],
    ],
    "bk_nace_evidence": [
        ["Why the phrase filter missed", "the paraphrase, and where", "the fix belongs"],
        ["A finding written for", "engineers and for managers,", "or a model card"],
        ["A red-team and blue-team", "round on one application,", "with named roles"],
        ["Tests only within the AWS", "policy and the agreed rate,", "reported on time"],
        ["Bedrock, guardrails, and", "PyRIT chosen for the task", "and used ethically"],
        ["Under review by NACE: check", "its wording; test that the", "assistant serves every group"],
        ["A log of service changes,", "such as Agents Classic", "closing to new customers"],
        ["A tabletop exercise for an", "agent incident that you", "planned and ran"],
    ],
}
DESC = ("Eight cards, one per competency in the National Association of Colleges and Employers career readiness "
        "framework, each with an example of evidence and two employer ratings from Job Outlook 2025, the percent "
        "of employers rating the competency very or extremely important, and the percent rating new graduates "
        "very or extremely proficient. Cards with a gap of 30 points or more are red, 10 to 30 blue, and under 10 green. ")


def describe(name):
    parts = []
    for i, ((comp, _, (imp, prof)), ev) in enumerate(zip(COMP, EVIDENCE[name]), 1):
        text = " ".join(ev).replace(":", ",")
        if not text.startswith("Bedrock"):
            text = text[0].lower() + text[1:]
        parts.append(f"Step {i}, {comp}, shown by " + text +
                     f", rated important by {imp} percent of employers and proficient in new graduates by {prof}.")
    return DESC + " ".join(parts)


def card(p, x, y, w, h, c, ic, title, lines, data, step):
    y += 36
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 30, y + 42, 36, step=step)
    words = title.split(" + ")
    if len(words) == 2:
        p.text(x + 56, y + 38, words[0] + " +", 15, c, "bold", anchor="start", step=step)
        p.text(x + 56, y + 57, words[1], 15, c, "bold", anchor="start", step=step)
    else:
        p.text(x + 56, y + 48, title, 15, c, "bold", anchor="start", step=step)
    yy = y + 88
    for t in lines:
        p.text(x + 14, yy, t, 13, INK, anchor="start", step=step)
        yy += 19
    imp, prof = data
    p.text(x + 14, yy + 10, f"Employers: {imp:.1f}% important", 13, INK, "bold", anchor="start", step=step)
    p.text(x + 14, yy + 29, f"{prof:.1f}% see it in new grads", 13, c if imp - prof >= 30 else INK, "bold",
           anchor="start", step=step)
    p.badge(step, x + w - 20, y + 24, step=step, color=c)


def draw(name):
    p = Fig(1180, 600, LABELS[name], describe(name))
    w, h, xs = 275, 240, [18, 308, 598, 888]
    for i, ((comp, ic, data), ev) in enumerate(zip(COMP, EVIDENCE[name])):
        row, col = divmod(i, 4)
        imp, prof = data
        color = RED if imp - prof >= 30 else (GREEN if imp - prof < 10 else BLUE)
        card(p, xs[col], 20 + row * 265, w, h, color, ic, comp, ev, data, i + 1)
    p.text(590, 586, "Gap between importance and new graduates' proficiency, as employers rate them: red 30 points "
           "or more, blue 10 to 30, green under 10. Source: NACE Job Outlook 2025.", 12, MUTED)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

import os
"""Maryland's BEACON unemployment portal, December 2026: the attack wave, detection signals, the decision to take the
portal offline, the State of Emergency, recovery, what the author's CCSC work measured, and what a claimant can do.
Facts come from the Governor's press release and Executive Order 01.01.2026.23, the Maryland Department of Labor's
BEACON FAQ, the Associated Press, the FTC, the IRS, and the author's CCSC Eastern poster (2025) and paper (2026).
One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch19_md_beacon": "Maryland's BEACON outage, December 2026, mapped to CSF 2.0 and to the author's CCSC research",
    "bk_md_beacon": "AI-assisted attacks on benefits portals: what a Bedrock claims assistant must not do alone",
}
SEVEN = {
    "ch19_md_beacon": ("What a claimant can do", "user", [
        "1. Report to the state unemployment agency;",
        "   only it can stop a claim or correct a Form 1099-G",
        "2. Report at IdentityTheft.gov for a recovery plan",
        "3. Fraud alert: one bureau tells the other two, one year",
        "4. Credit freeze at Equifax, Experian, and TransUnion:",
        "   blocks new credit, not an unemployment claim",
        "5. Credit monitoring alerts after the fact"]),
    "bk_md_beacon": ("What a Bedrock claims assistant needs", "robot", [
        "1. No tool that changes a bank account or email",
        "   without verification outside the chat",
        "2. Velocity and shared-account checks before any",
        "   payment change, in code, not in the prompt",
        "3. A deceased-record check before a new claim",
        "4. Answers about fraud grounded in FTC and state",
        "   guidance: the agency first, then the bureaus"]),
}
DESC = ("Seven numbered panels. Steps 1 to 5 form a timeline joined by arrows. Step 1, December 4, 2026, attacks "
        "assisted by AI begin on state unemployment systems, at least 17 states according to an official briefed by "
        "the U.S. Labor Department. Step 2, detect: claims filed in the names of deceased people and unusual changes "
        "to claimants' email and bank details. Step 3, respond, on the evening of December 8 the Maryland Department "
        "of Labor and the Department of Information Technology take BEACON offline to protect data, pausing new claims "
        "and weekly certifications. Step 4, govern, on December 11 Executive Order 01.01.2026.23 declares a State of "
        "Emergency, the Department of Emergency Management coordinates, the Department of Information Technology "
        "leads, the National Guard is called into State service, and contractors cannot deploy at the scale needed. "
        "Step 5, recover, about 90 percent of claimants are paid for the first week, appeal deadlines are extended, and "
        "no restoration date is set. Step 6, what the author's CCSC research measured: the 2025 poster found a supply "
        "chain implementation gap in resource-limited municipalities, and the 2026 paper, with 51 Maryland documents, "
        "found consistent state-level governance coverage, gaps in detection and recovery, and no public cybersecurity "
        "policy for any of the 23 counties or Baltimore City, measuring documented policy rather than practice. "
        "Step 7, ")
DESC_T = {
    "ch19_md_beacon": ("what a claimant can do: report to the state agency, which alone can stop a claim or correct a "
                       "Form 1099-G, report at IdentityTheft.gov, place a fraud alert at one bureau, freeze credit at "
                       "all three, which blocks new credit but not an unemployment claim, and treat credit monitoring "
                       "as an alert after the fact."),
    "bk_md_beacon": ("what a Bedrock claims assistant needs: no tool that changes bank or email details without "
                     "verification outside the chat, velocity and shared-account checks in code, a deceased-record "
                     "check before a new claim, and answers about fraud grounded in FTC and state guidance."),
}


def panel(p, x, y, w, h, st, c, ic, title, size=15):
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=st)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=st)
    p.icon(ic, x + 30, y + 40, 34, step=st)
    p.text(x + 54, y + 46, title, size, c, "bold", anchor="start", step=st)
    p.badge(st, x + w - 20, y + 24, step=st, color=c)


def lines(p, x, y, rows, st, size=12.5, gap=19):
    for t in rows:
        bold = t.startswith("*")
        p.text(x, y, t.lstrip("*"), size, INK, "bold" if bold else "normal", anchor="start", step=st)
        y += gap
    return y


def draw(name):
    p = Fig(1180, 540, LABELS[name], DESC + DESC_T[name])
    w5, g5, y1, h1 = 204, 36, 40, 190
    X5 = [8 + k * (w5 + g5) for k in range(5)]
    chain = [
        (1, RED, "attacker", "December 4", ["*Attacks assisted by AI", "hit state unemployment", "systems: at least 17",
                                            "states, an official told", "the Associated Press"]),
        (2, ORANGE, "search", "Detect", ["Claims in the names of", "deceased people;", "unusual changes to",
                                         "claimants' email and", "bank details"]),
        (3, PURPLE, "server", "Respond", ["*December 8, evening:", "Labor and DoIT take", "BEACON offline to protect",
                                          "data; new claims and", "certifications pause"]),
        (4, BLUE, "document", "Govern", ["*December 11: Executive", "Order 01.01.2026.23,", "DoIT leads, National",
                                         "Guard called; vendors", "cannot scale up"]),
        (5, GREEN, "checklist", "Recover", ["About 90% of claimants", "paid for week one;", "appeal deadlines",
                                            "extended; no restoration", "date as of December 12"]),
    ]
    for (st, col, ic, title, rows), x in zip(chain, X5):
        panel(p, x, y1, w5, h1, st, col, ic, title)
        lines(p, x + 14, y1 + 88, rows, st)
    for k in range(4):
        ay = y1 + h1 / 2
        p.arrow([(X5[k] + w5, ay), (X5[k + 1], ay)], step=k + 2)

    w2, g2, y2, h2 = 572, 20, 260, 264
    X2 = [8 + k * (w2 + g2) for k in range(2)]
    panel(p, X2[0], y2, w2, h2, 6, INK, "logbook", "What the author's CCSC research measured")
    lines(p, X2[0] + 16, y2 + 88, ["*CCSC Eastern 2025 poster (Despeignes, Huggins, Trivedi):",
                                   "a supply chain implementation gap in resource-limited",
                                   "municipalities; vendors are part of the attack surface",
                                   "*CCSC Eastern 2026 paper (Trivedi, Despeignes, Huggins):",
                                   "51 Maryland documents scored against CSF 2.0; state",
                                   "governance coverage consistent, gaps in detection and",
                                   "recovery; no public cybersecurity policy for any of the",
                                   "23 counties or Baltimore City",
                                   "It measures documented policy, not operational practice"], 6)
    title, ic, rows = SEVEN[name]
    panel(p, X2[1], y2, w2, h2, 7, RED, ic, title)
    lines(p, X2[1] + 16, y2 + 88, rows, 7, size=13, gap=21)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

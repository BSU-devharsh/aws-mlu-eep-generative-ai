import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Four risk treatments compared: their names across ISO 31000, NIST SP 800-39, and the Orange Book, the yearly cost
# of each in a simulation, what a cyber policy pays on one large loss, and the duties that no policy takes over.

LABELS = {
    "ch05_risk_treatment": "Accept, mitigate, avoid, or share: one risk, four names each, and what insurance cannot take",
    "bk_risk_treatment": "Treating a risk around a Bedrock application: four options, their costs, and what stays yours",
}


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, the four treatments with their other names in ISO 31000, NIST SP 800-39, and the "
            "Orange Book. Top right, the mean and 99th percentile of yearly cost for accepting, mitigating, avoiding, "
            "insuring, and mitigating and insuring a ransomware risk in a simulation. Bottom left, how a policy splits "
            "a 2 million dollar ransomware loss: the organization keeps 1.5 million. Bottom right, the duties that "
            "stay with the organization whatever the policy pays.")

    # ---------- 1: names ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "One treatment, several names", 15, INK, "bold", anchor="start")
    hdr = [("Treatment", 40), ("ISO 31000", 170), ("NIST SP 800-39", 300), ("Orange Book", 450)]
    for h, x in hdr:
        p.text(x, 112, h, 12.5, MUTED, "bold", anchor="start", step=1)
    rows = [("Accept", "retain", "accept", "tolerate", ORANGE, "checklist"),
            ("Mitigate", "change likelihood", "mitigate", "treat", GREEN, "shield"),
            ("", "or consequences", "", "", GREEN, None),
            ("Avoid", "avoid", "avoid", "terminate", RED, "cross"),
            ("Share", "share", "share; transfer", "transfer", BLUE, "money")]
    y = 146
    for k, (t, iso, nist, ob, col, ic) in enumerate(rows):
        if t:
            p.text(60, y, t, 13.5, col, "bold", anchor="start", step=1)
            p.icon(ic, 46, y - 5, 20, step=1)
        p.text(170, y, iso, 12.5, INK, anchor="start", step=1)
        p.text(300, y, nist, 12.5, INK, anchor="start", step=1)
        p.text(450, y, ob, 12.5, INK, anchor="start", step=1)
        y += 20 if k + 1 < len(rows) and not rows[k + 1][0] else 38
    p.text(36, 330, "NIST: transfer moves all of the liability, sharing a part;", 12.5, INK, anchor="start", step=1)
    p.text(36, 350, "a policy with a retention and limits shares. Neither", 12.5, INK, anchor="start", step=1)
    p.text(36, 370, "changes the likelihood or the consequences.", 12.5, INK, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: costs ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "Yearly cost of each treatment, simulated", 15, INK, "bold", anchor="start")
    data = [("accept", 301787, 3558009), ("mitigate", 210211, 1546007), ("avoid", 1500000, 1500000),
            ("insure", 348380, 2531536), ("mitigate, insure", 222663, 811635)]
    x0, x1, top = 760, 1110, 3600000
    X = lambda v: x0 + v / top * (x1 - x0)
    for v in (0, 1, 2, 3):
        p.raw(f'<line x1="{X(v * 1e6):.1f}" y1="100" x2="{X(v * 1e6):.1f}" y2="322" stroke="#e4e7eb"/>', 2)
        p.text(X(v * 1e6), 338, f"${v}M", 12, MUTED, step=2)
    for i, (lab, mean, p99) in enumerate(data):
        y = 106 + i * 44
        p.text(746, y + 19, lab, 12.5, INK, "bold", anchor="end", step=2)
        p.rect(x0, y + 4, X(p99) - x0, 14, "#f6d2cd", "none", 1, rx=3, step=2)
        p.rect(x0, y + 20, max(X(mean) - x0, 3), 14, RED, "none", 1, rx=3, step=2)
        tag = f"${mean / 1e6:.1f}M" if mean >= 1e6 else f"${mean / 1e3:.0f}k"
        p.text(X(mean) + 6, y + 32, tag, 12, INK, anchor="start", step=2)
    p.rect(640, 360, 16, 12, RED, "none", 1, rx=2, step=2)
    p.text(662, 371, "mean", 12, INK, anchor="start", step=2)
    p.rect(730, 360, 16, 12, "#f6d2cd", "none", 1, rx=2, step=2)
    p.text(752, 371, "99th percentile year", 12, INK, anchor="start", step=2)
    p.text(910, 371, "insurance alone raises the mean", 12, RED, anchor="start", step=2)
    p.badge(2, 1136, 76, step=2)

    # ---------- 3: one loss split ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "Who pays a $2 million ransomware loss", 15, INK, "bold", anchor="start")
    parts = [("retention", 250000, ORANGE, "kept"), ("20% coinsurance", 350000, ORANGE, "kept"),
             ("over the $500k sublimit", 900000, ORANGE, "kept"), ("insurer pays", 500000, BLUE, "paid")]
    x, w = 40, 500
    for lab, v, col, _ in parts:
        bw = w * v / 2000000
        p.rect(x, 486, bw, 40, col, "#ffffff", 1.5, rx=0, step=3)
        p.text(x + bw / 2, 511, f"${v / 1000:,.0f}k", 12, "#ffffff", "bold", step=3)
        x += bw
    y = 566
    for lab, v, col, _ in parts:
        p.rect(40, y - 11, 14, 14, col, "none", 1, rx=2, step=3)
        p.text(62, y, f"{lab}: ${v:,}", 12.5, INK, anchor="start", step=3)
        y += 24
    p.text(36, 688, "The organization keeps $1.5 million of $2 million.", 13, RED, "bold", anchor="start", step=3)
    p.text(36, 712, "A state-backed attack under a Lloyd's exclusion", 12.5, INK, anchor="start", step=3)
    p.text(36, 732, "leaves all of it, and the simulated policy paid", 12.5, INK, anchor="start", step=3)
    p.text(36, 752, "nothing in 48% of the years with a loss.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 552, 444, step=3)

    # ---------- 4: what stays ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "What no policy takes over", 15, INK, "bold", anchor="start")
    duties = [("logbook", "Regulator", "notify within 72 hours where feasible"),
              ("group", "Affected people", "tell them when the risk to them is high"),
              ("certificate", "Accountability", "show compliance as the controller"),
              ("user2", "Board and customers", "own the decision to run the system")]
    for i, (ic, h, sub) in enumerate(duties):
        y = 488 + i * 62
        p.icon(ic, 640, y + 6, 34, step=4)
        p.text(672, y, h, 13.5, INK, "bold", anchor="start", step=4)
        p.text(672, y + 20, sub, 12.5, INK, anchor="start", step=4)
    p.text(614, 748, "GDPR Articles 33, 34, and 5(2); insurance shares money.", 12.5, BLUE, anchor="start", step=4)
    p.badge(4, 1136, 444, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

import os
"""A fishbone (Ishikawa) diagram for a security incident, a five whys chain along one bone, and the fixes.
One drawing, two label sets: the cybersecurity book (ch14) and the Bedrock book (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch14_fishbone_whys": {
        "title": "Five whys and a fishbone: one chain for depth, six bones for breadth",
        "effect": ["An outsider copied", "the customer table"],
        "bones": [("People", ["deadline pressure on release", "no training on secrets"]),
                  ("Process", ["no review rule for credentials", "keys never rotated"]),
                  ("Technology", ["secret scanning turned off", "long-lived key, no role"]),
                  ("Data", ["every customer in one table", "copies in a test account"]),
                  ("Third parties", ["contractor fork was public", "no security terms in contract"]),
                  ("Oversight", ["service account had no owner", "access never reviewed"])],
        "whys": ["used a valid access key", "key sat in a public fork", "script needed a credential",
                 "no workload role existed", "no one owned the pipeline"],
        "fixes": [("workload role, revoke old keys", "platform team"), ("secret scanning and push protection", "DevSecOps"),
                  ("least-privilege reads, named owners", "identity team"), ("training on secrets in code", "engineering leads")],
    },
    "bk_fishbone_whys": {
        "title": "Five whys and a fishbone for a Bedrock incident: depth and breadth",
        "effect": ["The assistant leaked", "another user's order"],
        "bones": [("People", ["launch-week pressure", "no red team before launch"]),
                  ("Process", ["no review of tool permissions", "prompt changes shipped untested"]),
                  ("Tools", ["order tool took any order ID", "no ownership check in the API"]),
                  ("Data", ["retrieval index mixed customers", "no metadata filter per user"]),
                  ("Model and prompt", ["instructions trusted user text", "no guardrail on PII output"]),
                  ("Oversight", ["no trace review of tool calls", "no owner for the agent role"])],
        "whys": ["tool returned order 48213", "model passed the user's ID", "tool trusted model input",
                 "API had no ownership check", "tool was built as a demo"],
        "fixes": [("ownership check in the order API", "backend team"), ("caller identity from the session", "agent team"),
                  ("metadata filter per user", "data team"), ("guardrail on PII in answers", "security team")],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Step 1, the effect sits in the fish's head. Step 2, six category bones run into the spine. Step 3, each bone "
            "holds the contributing causes the team found for that category. Step 4, a five whys chain follows one path "
            "from the effect down to a condition worth fixing. Step 5, the team fixes several conditions, each with an "
            "owner, because one chain alone misses causes that the other bones show.")
    SY = 284
    # spine and head
    p.raw(f'<line x1="60" y1="{SY}" x2="930" y2="{SY}" stroke="#52606d" stroke-width="5" stroke-linecap="round"/>', step=2)
    p.raw(f'<polygon points="930,{SY - 80} 1160,{SY - 56} 1160,{SY + 56} 930,{SY + 80}" fill="#fdeeee" stroke="{RED}" stroke-width="2.5"/>', step=1)
    p.icon("warning", 962, SY, 36, step=1)
    for k, t in enumerate(L["effect"]):
        p.text(1072, SY - 6 + k * 22, t, 15, RED, "bold", step=1)
    p.badge(1, 1138, SY - 38, step=1, color=RED, pin=True)
    p.badge(2, 60, SY - 26, step=2, color=INK)
    # bones: three above, three below
    xs = [110, 360, 610]
    for i, (cat, causes) in enumerate(L["bones"]):
        up = i < 3
        x = xs[i % 3]
        y0 = SY - 160 if up else SY + 160
        p.raw(f'<line x1="{x}" y1="{y0}" x2="{x + 120}" y2="{SY}" stroke="#7b8794" stroke-width="3"/>', step=3)
        ly = y0 - 12 if up else y0 + 24
        p.text(x, ly, cat, 15, BLUE, "bold", step=3)
        for k, c in enumerate(causes):
            t = 0.32 + 0.36 * k
            cx = x + 120 * t
            cy = y0 + (SY - y0) * t
            p.raw(f'<line x1="{cx - 6}" y1="{cy}" x2="{cx + 18}" y2="{cy}" stroke="#7b8794" stroke-width="2"/>', step=3)
            p.text(cx + 24, cy + 4, c, 12.5, INK, anchor="start", step=3)
    p.badge(3, 66, SY - 178, step=3, color=BLUE)
    # five whys strip
    zy = 548
    p.rect(20, zy - 32, 1140, 92, "#fff7ef", ORANGE, 2, rx=12, step=4)
    p.text(36, zy - 10, "Five whys along one path", 14, ORANGE, "bold", anchor="start", step=4)
    p.badge(4, 1142, zy - 32, step=4, color=ORANGE)
    w = 214
    for k, t in enumerate(L["whys"]):
        x = 36 + k * (w + 10)
        p.rect(x, zy, w, 44, "#ffffff", ORANGE, 1.5, rx=8, step=4)
        p.text(x + w / 2, zy + 18, f"Why {k + 1}?", 12.5, ORANGE, "bold", step=4)
        p.text(x + w / 2, zy + 35, t, 12.5, INK, step=4)
    # fixes
    fy = 650
    p.rect(20, fy - 18, 1140, 112, "#e7f4e8", GREEN, 2, rx=12, step=5)
    p.text(36, fy + 6, "Fix the conditions, each with an owner", 14, GREEN, "bold", anchor="start", step=5)
    p.badge(5, 1142, fy - 18, step=5, color=GREEN)
    for k, (fix, owner) in enumerate(L["fixes"]):
        x = 36 + (k % 2) * 560
        y = fy + 36 + (k // 2) * 34
        p.icon("checklist", x + 10, y - 4, 22, step=5)
        p.text(x + 28, y, fix, 13, INK, "bold", anchor="start", step=5)
        p.text(x + 330, y, owner, 12.5, INK, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

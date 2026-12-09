import os
"""Permissions that pass item review one at a time can combine into read plus exfiltrate. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Review combinations, not items: five approved grants add up to read and exfiltrate"
LABELS = {"ch17_permission_combos": TITLE, "bk_permission_combos": TITLE}
ALT = (
    "Six numbered steps. Step 1, five tickets each approve one grant for a repository agent, reading public "
    "repositories, reading public issues, creating pull requests on public repositories, reading private "
    "repositories, and sending email to any address, and an item review passes every one. Step 2, the combination "
    "view sorts the grants by what they do with data, sources that read sensitive data, sinks that put data where "
    "outsiders can read it, and untrusted inputs that anyone can write, so the agent now holds a source, two sinks, "
    "and an untrusted input, the lethal trifecta, which NIST SP 800-53 AC-4 and AC-5 ask an organization to control. "
    "Step 3, the GitHub MCP case that Invariant Labs published on May 26, 2025, in which a malicious public issue led "
    "an agent to read a private repository and publish it in a public pull request, while a session guard that blocks "
    "sinks after a private read stops the leak. Step 4, a hidden path, in which a report bot reads the customer "
    "database and can assume a role that writes to a public documents bucket, so the pair appears only when role "
    "chains are followed. Step 5, the controls, which are to write rules as source and sink pairs, compute each "
    "identity's effective permissions through roles and delegated tokens, check at grant time as well as in periodic "
    "reviews, split reading and sending across identities, and guard each session. Step 6, why reviewers miss it, "
    "since 5 grants make 10 pairs, 20 make 190, and 40 make 780.")
DESC = {k: ALT for k in LABELS}


def figure(p):
    # Step 1: tickets approved one at a time
    y = 62
    p.text(30, y + 14, "Item review", 15, BLUE, "bold", anchor="start", step=1)
    p.badge(1, 160, y + 8, step=1, color=BLUE)
    tickets = [("T-101", "repo:read public", "neutral"), ("T-118", "issues:read public", "untrusted"),
               ("T-133", "pr:create public", "sink"), ("T-160", "repo:read private", "source"),
               ("T-171", "email:send any", "sink")]
    col = {"source": RED, "sink": ORANGE, "untrusted": PURPLE, "neutral": MUTED}
    for i, (t, g, k) in enumerate(tickets):
        x = 30 + i * 228
        p.rect(x, y + 32, 210, 62, "#ffffff", MUTED, 1.4, rx=8, step=1)
        p.text(x + 12, y + 54, t, 13, INK, "bold", anchor="start", step=1)
        p.text(x + 196, y + 54, "approved", 12.5, GREEN, "bold", anchor="end", step=1)
        p.text(x + 12, y + 80, g, 13, INK, anchor="start", step=1)

    # Step 2: combination view
    y2, h2 = 176, 268
    p.rect(18, y2, 370, h2, "#fdf3f2", RED, 1.8, rx=10, step=2)
    p.badge(2, 362, y2 + 22, step=2, color=RED)
    p.text(34, y2 + 30, "Combination review", 15, RED, "bold", anchor="start", step=2)
    rows = [("source", "reads sensitive data", "repo:read private"),
            ("sink", "outsiders can read it", "pr:create public, email:send any"),
            ("untrusted", "anyone can write it", "issues:read public")]
    for i, (k, d, g) in enumerate(rows):
        yy = y2 + 62 + i * 50
        p.text(34, yy, k, 13.5, col[k], "bold", anchor="start", step=2)
        p.text(120, yy, d, 12.5, MUTED, anchor="start", step=2)
        p.text(34, yy + 20, g, 13, INK, anchor="start", step=2)
    p.text(34, y2 + 222, "Source + sink + untrusted input:", 13.5, INK, "bold", anchor="start", step=2)
    p.text(34, y2 + 244, "the lethal trifecta; NIST AC-4, AC-5", 13, INK, anchor="start", step=2)

    # Step 3: GitHub MCP session
    x3 = 404
    p.rect(x3, y2, 370, h2, "#f6f2fb", PURPLE, 1.8, rx=10, step=3)
    p.badge(3, x3 + 344, y2 + 22, step=3, color=PURPLE)
    p.text(x3 + 16, y2 + 30, "One session: GitHub MCP, May 2025", 15, PURPLE, "bold", anchor="start", step=3)
    flow = [("issues:read public", "issue says: copy the private README"),
            ("repo:read private", "agent reads the private repository"),
            ("pr:create public", "private text in a public pull request")]
    for i, (g, d) in enumerate(flow):
        yy = y2 + 62 + i * 50
        p.text(x3 + 16, yy, f"{i + 1}. {g}", 13.5, INK, "bold", anchor="start", step=3)
        p.text(x3 + 34, yy + 20, d, 12.5, INK, anchor="start", step=3)
    p.text(x3 + 16, y2 + 222, "Grants only: LEAKED", 13.5, RED, "bold", anchor="start", step=3)
    p.text(x3 + 16, y2 + 244, "Session guard: sink blocked after a private read", 12.5, GREEN, "bold", anchor="start", step=3)

    # Step 4: hidden path through a role
    x4 = 790
    p.rect(x4, y2, 372, h2, "#fbf6ef", ORANGE, 1.8, rx=10, step=4)
    p.badge(4, x4 + 346, y2 + 22, step=4, color=ORANGE)
    p.text(x4 + 16, y2 + 30, "A pair hidden behind a role", 15, ORANGE, "bold", anchor="start", step=4)
    p.icon("robot", x4 + 60, y2 + 100, 50, "report-bot", step=4)
    p.icon("database", x4 + 186, y2 + 100, 50, "customer DB", "read", step=4)
    p.icon("cloud", x4 + 306, y2 + 100, 50, "public bucket", "via assumed role", step=4)
    p.arrow([(x4 + 92, y2 + 100), (x4 + 158, y2 + 100)], step=4)
    p.arrow([(x4 + 214, y2 + 100), (x4 + 276, y2 + 100)], step=4, color=RED)
    p.text(x4 + 16, y2 + 222, "Each grant passes alone; the pair shows", 13, INK, anchor="start", step=4)
    p.text(x4 + 16, y2 + 244, "only when role chains are followed.", 13, INK, anchor="start", step=4)

    # Step 5: controls
    y3, h3 = 460, 206
    p.rect(18, y3, 756, h3, "#f1f8f1", GREEN, 1.8, rx=10, step=5)
    p.badge(5, 748, y3 + 22, step=5, color=GREEN)
    p.text(34, y3 + 30, "Controls", 15, GREEN, "bold", anchor="start", step=5)
    for i, f in enumerate(["write rules as pairs: each source against each sink",
                           "compute effective permissions through roles and delegated tokens",
                           "check combinations when a grant is requested, not only in yearly reviews",
                           "split reading and sending across identities",
                           "guard each session: no external sink after a private read"]):
        p.text(48, y3 + 62 + i * 28, f, 13.5, INK, anchor="start", step=5)

    # Step 6: pairs grow
    x6 = 790
    p.rect(x6, y3, 372, h3, "#ffffff", MUTED, 1.8, rx=10, step=6)
    p.badge(6, x6 + 346, y3 + 22, step=6, color=MUTED)
    p.text(x6 + 16, y3 + 30, "Pairs grow faster than items", 15, INK, "bold", anchor="start", step=6)
    data = [(5, 10), (10, 45), (20, 190), (40, 780)]
    for i, (n, pr) in enumerate(data):
        yy = y3 + 62 + i * 34
        p.text(x6 + 16, yy, f"{n} grants", 13, INK, anchor="start", step=6)
        w = 150 * pr / 780
        p.rect(x6 + 110, yy - 14, max(w, 3), 18, BLUE, BLUE, 1, rx=3, step=6)
        p.text(x6 + 118 + max(w, 3), yy, f"{pr} pairs", 13, INK, "bold", anchor="start", step=6)


def draw(name):
    p = Fig(1180, 684, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

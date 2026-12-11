import os
"""AI in the security workflow: assistants and MCP servers, three rules, low-code automations, AI in change
management with a canary and automatic rollback, and AI in CI/CD gates. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_ai_workflow": {"title": "AI in the security workflow: assistants draft, tools verify, and people approve what changes production",
                         "p3": ["Each workflow holds connector credentials", "and moves data: inventory it, give it an", "owner, scope its connectors, log its runs."]},
    "bk_ai_change_gate": {"title": "AI in a Bedrock team's workflow: assistants draft, tools verify, and people approve what changes production",
                       "p3": ["A workflow that calls Bedrock holds a role", "and moves data: inventory it, give it an", "owner, scope its role, log its runs."]},
}
PW, PH = 374, 336
COLS = [18, 403, 788]
ROWS = [52, 404]


def panel(p, col, row, title, step, color):
    x, y = COLS[col], ROWS[row]
    p.rect(x, y, PW, PH, "#ffffff" if (col + row) % 2 else "#f7f9fb", "#52606d", 2, rx=12, step=step)
    p.badge(step, x + 26, y + 26, step=step, color=color)
    p.text(x + 48, y + 31, title, 15, INK, "bold", anchor="start", step=step)
    return x, y


def lines(p, x, y, rows, step, size=12.5, color=INK, gap=18, indent=18):
    for i, ln in enumerate(rows):
        assert text_width(ln, size) <= PW - indent - 18, ln
        p.text(x + indent, y + i * gap, ln, size, color, anchor="start", step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"], "Six numbered panels in two rows: where assistants sit, three rules, low-code "
            "automations, AI in change management, a canary with automatic rollback, and AI in CI/CD gates.")
    x, y = panel(p, 0, 0, "Where assistants sit", 1, BLUE)
    for k, (ic, lab) in enumerate([("code", "IDE plug-in"), ("desktop", "command line"), ("browser", "browser"),
                                   ("robot", "chatbot")]):
        cx = x + 50 + k * 90
        p.icon(ic, cx, y + 86, 40, None, None, step=1)
        p.text(cx, y + 124, lab, 11.5, INK, "bold", step=1)
    p.rect(x + 40, y + 150, 294, 40, "#dbe7f6", BLUE, 1.4, rx=8, step=1)
    p.text(x + 187, y + 175, "MCP server: SIEM, tickets, scanner", 12.5, BLUE, "bold", step=1)
    lines(p, x, y + 226, ["Uses: signatures, linting, vulnerability", "analysis, authorized testing, summaries,",
                          "ticket enrichment, fraud scoring."], 1)
    x, y = panel(p, 1, 0, "Three rules", 2, PURPLE)
    for k, (ic, a, b) in enumerate([("robot", "The assistant drafts;", "a generated rule runs on test logs first."),
                                    ("checklist", "Deterministic tools verify;", "a suggested fix passes SAST and tests."),
                                    ("user", "A person approves", "every write that changes production.")]):
        yy = y + 70 + k * 78
        p.icon(ic, x + 40, yy + 12, 32, None, None, step=2)
        p.text(x + 66, yy + 6, a, 12.5, INK, "bold", anchor="start", step=2)
        p.text(x + 66, yy + 24, b, 12, INK, anchor="start", step=2)
    x, y = panel(p, 2, 0, "Low-code and no-code automations", 3, ORANGE)
    for k, lab in enumerate(["email", "AI step", "files", "chat"]):
        cx = x + 48 + k * 90
        p.rect(cx - 36, y + 82, 72, 36, "#fdf0e1", ORANGE, 1.3, rx=6, step=3)
        p.text(cx, y + 105, lab, 12, INK, "bold", step=3)
        if k < 3:
            p.arrow([(cx + 37, y + 100), (cx + 52, y + 100)], None, ORANGE, step=3, width=1.4)
    lines(p, x, y + 170, L["p3"], 3)
    x, y = panel(p, 0, 1, "AI in change management", 4, GREEN)
    rows = [("CHG-101", "standard pattern: auto-approve", GREEN), ("CHG-102", "SAST, unknown package: block", RED),
            ("CHG-103", "jailbreak 7% over 3%: block", RED), ("CHG-104", "self-approval: hold", ORANGE)]
    for k, (cid, txt, col) in enumerate(rows):
        yy = y + 66 + k * 48
        p.rect(x + 18, yy, 86, 30, col, col, 1, rx=5, step=4)
        p.text(x + 61, yy + 20, cid, 12, "#ffffff", "bold", step=4)
        p.text(x + 114, yy + 20, txt, 12, INK, anchor="start", step=4)
    lines(p, x, y + 278, ["The AI explains each change; policy, not", "the model, decides the route."], 4)
    x, y = panel(p, 1, 1, "Canary and automatic rollback", 5, RED)
    X0, Y0, W, H = x + 40, y + 220, 300, 140
    p.raw(f'<line x1="{X0}" y1="{Y0}" x2="{X0 + W}" y2="{Y0}" stroke="{MUTED}" stroke-width="1.5"/>', step=5)
    thr = Y0 - H * 0.020 / 0.03
    p.raw(f'<line x1="{X0}" y1="{thr:.1f}" x2="{X0 + W}" y2="{thr:.1f}" stroke="{RED}" stroke-width="1.6" stroke-dasharray="6 4"/>', step=5)
    p.text(X0 + 4, thr - 6, "rollback at 2x baseline", 11.5, RED, anchor="start", step=5)
    pts = [(0, 0.010), (5, 0.011), (10, 0.026)]
    xy = [(X0 + W * m / 10, Y0 - H * v / 0.03) for m, v in pts]
    p.raw('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in xy) + f'" fill="none" stroke="{PURPLE}" stroke-width="2.2"/>', step=5)
    for (a, b), (m, v) in zip(xy, pts):
        p.raw(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4" fill="{PURPLE}"/>', step=5)
        p.text(a, Y0 + 16, f"min {m}", 11, MUTED, step=5)
    p.text(X0, y + 66, "guardrail interventions per request", 12, INK, "bold", anchor="start", step=5)
    lines(p, x, y + 268, ["At minute 10 interventions pass twice the", "baseline, and the release rolls back."], 5)
    x, y = panel(p, 2, 1, "AI in CI/CD gates", 6, BLUE)
    for k, (tag, txt) in enumerate([("AI review", "explains and prioritizes findings"),
                                    ("SAST", "decides on code findings"),
                                    ("dependencies", "approved registry only"),
                                    ("model tests", "golden set and safety suite")]):
        yy = y + 70 + k * 50
        p.rect(x + 16, yy - 16, 110, 28, "#dbe7f6", BLUE, 1.2, rx=5, step=6)
        p.text(x + 71, yy + 3, tag, 12, BLUE, "bold", step=6)
        p.text(x + 136, yy + 3, txt, 12, INK, anchor="start", step=6)
    lines(p, x, y + 280, ["Code assistants invent package names that", "attackers then register."], 6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

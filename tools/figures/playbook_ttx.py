import os
"""Playbooks as data and tabletop exercises that measure something: a CACAO-style workflow, validation, the HSEEP
exercise ladder, an MSEL-driven tabletop, scoring, and the improvement plan. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch14_playbook_ttx": {
        "title": "Playbooks as data, and tabletop exercises that measure something",
        "p6_title": "AAR/IP: every miss gets an owner",
        "p6": [["Memory capture: name who approves it,", "inside the playbook step (IR lead)."],
               ["krbtgt reset: write and rehearse the", "runbook (identity team)."],
               ["Notification: add counsel to the call", "tree and a holding statement (CISO)."],
               ["Version the playbook, then run the", "same injects again."]],
    },
    "bk_playbook_ttx": {
        "title": "Playbooks and tabletop exercises for an incident in a Bedrock application",
        "p6_title": "For a Bedrock application",
        "p6": [["Write playbooks for AI incidents too:", "prompt injection, data leak, cost spike."],
               ["Keep a person on containment steps:", "require confirmation for agent actions."],
               ["Inject AI events in the tabletop and", "time each decision against a target."],
               ["Track each miss in the improvement", "plan like any other finding."]],
    },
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


def checklist(p, x, y, items, step, icon="check", gap=66):
    for r, rows in enumerate(items):
        yy = y + r * gap
        p.icon(icon, x + 36, yy + 10, 26, None, None, step=step)
        lines(p, x, yy + 8, rows, step, indent=58)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Six numbered panels in two rows: a playbook written as a workflow, its validation, the exercise ladder, "
            "a tabletop driven by injects, scoring each objective, and the improvement plan.")
    # 1: playbook as data
    x, y = panel(p, 0, 0, "A playbook as data (CACAO 2.0)", 1, BLUE)
    nodes = [("start", 52), ("isolate host", 86), ("capture memory", 120), ("domain admin used?", 154),
             ("restore from backup", 214), ("notify with counsel", 248), ("end", 282)]
    for lab, yy in nodes:
        w = 150 if lab not in ("start", "end") else 70
        cx = x + 120
        fill, col = ("#fdf0e1", ORANGE) if lab.endswith("?") else ("#dbe7f6", BLUE)
        p.rect(cx - w / 2, y + yy, w, 24, fill, col, 1.3, rx=12 if lab in ("start", "end") else 5, step=1)
        p.text(cx, y + yy + 16, lab, 11.5, INK, step=1)
    for a1, b1 in [(52, 86), (86, 120), (120, 154), (214, 248), (248, 282)]:
        p.arrow([(x + 120, y + a1 + 24), (x + 120, y + b1)], None, BLUE, step=1, width=1.3)
    p.arrow([(x + 120, y + 178), (x + 120, y + 214)], "no", ORANGE, step=1, width=1.3, label_at=0.5)
    p.arrow([(x + 195, y + 166), (x + 250, y + 166)], "yes", ORANGE, step=1, width=1.3)
    p.rect(x + 252, y + 154, 104, 24, "#dbe7f6", BLUE, 1.3, rx=5, step=1)
    p.text(x + 304, y + 170, "reset krbtgt x2", 11.5, INK, step=1)
    p.arrow([(x + 304, y + 178), (x + 304, y + 226), (x + 195, y + 226)], None, BLUE, step=1, width=1.3)
    lines(p, x, y + 326, ["Each step names its next step by ID."], 1, size=12)
    # 2: validate
    x, y = panel(p, 1, 0, "Validate it before you rely on it", 2, PURPLE)
    checklist(p, x, y + 58, [["Exactly one start step, and it is the", "one the playbook names."],
                             ["Every on_completion, on_true, and", "on_false points to a real step."],
                             ["Every step is reachable, and every", "path reaches an end."]], 2, icon="check", gap=70)
    p.rect(x + 18, y + 270, PW - 36, 44, "#fdecea", RED, 1.3, rx=6, step=2)
    p.text(x + PW / 2, y + 297, "one mistyped ID strands every later step", 12, RED, "bold", step=2)
    # 3: ladder
    x, y = panel(p, 2, 0, "The exercise ladder (HSEEP)", 3, GREEN)
    cols = [("discussion-based", GREEN, "#e8f5e9", ["seminar", "workshop", "tabletop", "game"]),
            ("operations-based", BLUE, "#dbe7f6", ["drill", "functional", "full-scale"])]
    for c, (head, col, fill, items) in enumerate(cols):
        cx = x + 98 + c * 180
        p.text(cx, y + 74, head, 12.5, col, "bold", step=3)
        for i, it in enumerate(items):
            p.rect(cx - 66, y + 88 + i * 40, 132, 30, fill, col, 1.2, rx=5, step=3)
            p.text(cx, y + 108 + i * 40, it, 12, INK, step=3)
    p.arrow([(x + 40, y + 268), (x + PW - 40, y + 268)], "more complex, more costly", MUTED, step=3, width=1.4)
    lines(p, x, y + 304, ["A tabletop talks through a scenario; a", "drill or full-scale exercise acts it out."], 3, size=12)
    # 4: MSEL
    x, y = panel(p, 0, 1, "Run it from injects (an MSEL)", 4, ORANGE)
    injects = [("T+0", "files renamed .lck"), ("T+20", "someone wants to reboot"), ("T+40", "domain admin logon"),
               ("T+90", "offline backup intact"), ("T+150", "a reporter emails")]
    for i, (t, txt) in enumerate(injects):
        yy = y + 62 + i * 52
        p.rect(x + 18, yy, 64, 30, "#fdf0e1", ORANGE, 1.3, rx=5, step=4)
        p.text(x + 50, yy + 20, t, 12, ORANGE, "bold", step=4)
        p.text(x + 94, yy + 20, txt, 12, INK, anchor="start", step=4)
    # 5: score
    x, y = panel(p, 1, 1, "Score each objective", 5, RED)
    res = [("isolate", "12 / 15 min", True), ("memory", "not decided", False), ("krbtgt", "55 / 30 min", False),
           ("restore", "30 / 60 min", True), ("notify", "60 / 30 min", False)]
    for i, (k, v, ok) in enumerate(res):
        yy = y + 62 + i * 48
        p.icon("check" if ok else "cross", x + 36, yy + 12, 24, None, None, step=5)
        p.text(x + 60, yy + 17, k, 12.5, INK, "bold", anchor="start", step=5)
        p.text(x + 150, yy + 17, v, 12.5, GREEN if ok else RED, anchor="start", step=5)
    p.text(x + PW / 2, y + 318, "2 of 5 objectives met", 13, RED, "bold", step=5)
    # 6
    x, y = panel(p, 2, 1, L["p6_title"], 6, BLUE)
    checklist(p, x, y + 58, L["p6"], 6, icon="checklist")
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

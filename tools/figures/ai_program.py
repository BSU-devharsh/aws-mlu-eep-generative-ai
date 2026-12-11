import os
"""Running an AI security program: charter, board and center of excellence, roles, inventory tiers, key risk
indicators with thresholds, and the watch, continuity, and training loops. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_ai_program": {"title": "Running an AI security program: charter, structures, roles, inventory, indicators, and loops",
                        "inv": "inventory: every AI system, built, bought, or embedded"},
    "bk_ai_program": {"title": "The AI security program around a Bedrock account: charter, roles, inventory, and indicators",
                      "inv": "inventory: models, guardrails, agents, knowledge bases"},
}
PW, PH = 374, 336
COLS = [18, 403, 788]
ROWS = [52, 404]
KRI = [("named owner", "AMBER"), ("tier 1 impact review", "RED"), ("verified provenance", "AMBER"),
       ("tested fallback", "RED"), ("seeded miss rate", "RED"), ("shadow AI found", "AMBER"),
       ("agent key revoked", "RED"), ("red-team past due", "AMBER")]
RAG = {"RED": RED, "AMBER": ORANGE, "GREEN": GREEN}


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
    p = Fig(1180, 760, L["title"], "Six numbered panels in two rows: the charter, the board and the center of "
            "excellence, roles with one accountable owner, inventory tiers, key risk indicators with thresholds, "
            "and the loops that keep the program current.")
    x, y = panel(p, 0, 0, "A charter with authority", 1, BLUE)
    p.icon("document", x + 54, y + 100, 50, None, None, step=1)
    for k, t in enumerate(["scope: every AI system", "authority: approve, pause, retire", "decision rights and escalation",
                           "reporting to the board"]):
        p.text(x + 96, y + 72 + k * 26, t, 12.5, INK, anchor="start", step=1)
    lines(p, x, y + 220, ["A program that cannot pause an AI use", "can only advise. OMB M-25-21 makes US",
                          "agencies stop or pause noncompliant", "high-impact AI."], 1)
    x, y = panel(p, 1, 0, "The board decides; the CoE enables", 2, PURPLE)
    p.rect(x + 20, y + 60, 150, 120, "#efe7f6", PURPLE, 1.5, rx=8, step=2)
    p.icon("group", x + 95, y + 96, 40, None, None, step=2)
    p.text(x + 95, y + 140, "governance board", 12.5, PURPLE, "bold", step=2)
    p.text(x + 95, y + 158, "approves high risk", 11.5, INK, step=2)
    p.rect(x + 204, y + 60, 150, 120, "#e6f2e7", GREEN, 1.5, rx=8, step=2)
    p.icon("gear", x + 279, y + 96, 40, None, None, step=2)
    p.text(x + 279, y + 140, "center of excellence", 12.5, GREEN, "bold", step=2)
    p.text(x + 279, y + 158, "patterns, tools, training", 11.5, INK, step=2)
    lines(p, x, y + 220, ["A chief AI officer leads the program;", "the CoE helps business units build", "safely with approved patterns."], 2)
    x, y = panel(p, 2, 0, "Roles, with one accountable owner", 3, ORANGE)
    roles = ["data scientist", "data engineer", "ML engineer", "MLOps engineer", "AI security architect",
             "AI governance engineer", "AI risk analyst", "AI auditor"]
    for k, r in enumerate(roles):
        cx, cy = x + 22 + (k % 2) * 172, y + 62 + (k // 2) * 34
        p.rect(cx, cy, 160, 26, "#fdf0e1", ORANGE, 1.1, rx=5, step=3)
        p.text(cx + 80, cy + 18, r, 12, INK, step=3)
    lines(p, x, y + 228, ["RACI per tier 1 system: exactly one", "Accountable. The demo flags two owners", "on hr-screening and none on code-assistant."], 3)
    x, y = panel(p, 0, 1, "Inventory, tiered by impact", 4, GREEN)
    for k, (tier, txt, col) in enumerate([("tier 1", "decides about people or money", RED),
                                          ("tier 2", "customer-facing, reviewed output", ORANGE),
                                          ("tier 3", "internal helper, low impact", GREEN)]):
        yy = y + 70 + k * 50
        p.rect(x + 20, yy - 16, 70, 28, col, col, 1, rx=5, step=4)
        p.text(x + 55, yy + 3, tier, 12.5, "#ffffff", "bold", step=4)
        p.text(x + 102, yy + 3, txt, 12, INK, anchor="start", step=4)
    lines(p, x, y + 238, [L["inv"]], 4, size=12)
    lines(p, x, y + 266, ["NIST AI RMF GOVERN 1.6: mechanisms are", "in place to inventory AI systems."], 4)
    x, y = panel(p, 1, 1, "Indicators with thresholds", 5, RED)
    for k, (nm, st) in enumerate(KRI):
        cx, cy = x + 22 + (k % 2) * 172, y + 60 + (k // 2) * 44
        p.rect(cx, cy, 160, 32, RAG[st], RAG[st], 1, rx=6, step=5)
        p.text(cx + 80, cy + 21, nm, 12, "#ffffff", "bold", step=5)
    lines(p, x, y + 262, ["Red is past the board's threshold and", "orange is near it; a red indicator", "triggers a reassessment."], 5)
    x, y = panel(p, 2, 1, "Loops that keep it current", 6, BLUE)
    for k, (ic, rows) in enumerate(zip(["eye", "clock", "group"],
                                       [["Watch laws, standards, model changes,", "and threats; each change is a trigger."],
                                        ["Plan continuity: a tested fallback model", "and a degraded mode for each tier."],
                                        ["Train by role: everyone, builders, and", "approvers; the AI Act asks for literacy."]])):
        yy = y + 70 + k * 86
        p.icon(ic, x + 40, yy + 14, 32, None, None, step=6)
        for j, ln in enumerate(rows):
            assert text_width(ln, 12.5) <= PW - 80, ln
            p.text(x + 66, yy + 8 + j * 18, ln, 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

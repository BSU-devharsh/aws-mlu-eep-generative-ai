import os
"""An AI gateway in front of every model call: identify the caller, bound the input, pace requests, budget tokens,
check content and route, then meter, score, and log. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_ai_gateway": {
        "title": "An AI gateway in front of every model call: identify, bound, pace, budget, check, and meter",
        "p1": ["Each app, agent, and person has its own", "identity, so every limit applies per caller,",
               "and the data label travels with the request."],
        "p3": ["30 requests in 3 seconds: 10 pass, 20 get", "429. One request a second: all 30 pass."],
        "p4": ["Count-after admits the request that crosses", "the line; with no caps one reached 918%."],
        "p5": ["guardrail on prompt and reply", "approved model versions only", "max_tokens cap for each route",
               "step and time limits for agents"],
        "p6": [["key-7f3a used 410,000 tokens, 9.6x", "the median: alert and review the key."],
               ["Samples agree 2 of 5: send the", "answer to a person, not the user."],
               ["Logs keep caller, model, and tokens;", "prompts are redacted before the SIEM."]],
    },
    "bk_ai_gateway": {
        "title": "A gateway in front of Amazon Bedrock: identify, bound, pace, budget, check, and meter",
        "p1": ["An API Gateway authorizer maps each call", "to one app or agent, never a shared key,",
               "and passes the data label along."],
        "p3": ["A usage plan sets rate and burst per API", "key; its quota counts requests, not tokens."],
        "p4": ["Bedrock reserves input plus maxTokens per", "account and model; budget each key yourself."],
        "p5": ["Guardrails or ApplyGuardrail", "IAM allows listed model IDs only", "maxTokens cap for each route",
               "step and time limits for agents"],
        "p6": [["Meter each key from the usage block", "of every Converse response."],
               ["Samples agree 2 of 5: send the", "answer to a person, not the user."],
               ["Invocation logs go to a locked bucket;", "redact prompts before the SIEM."]],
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


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Six numbered panels in two rows: identify each caller, bound the input, pace requests with a token "
            "bucket, budget tokens per key, check content and route, and meter, score, and log.")
    # 1 identify
    x, y = panel(p, 0, 0, "Identify every caller", 1, BLUE)
    for k, (ic, lab) in enumerate([("laptop", "app"), ("robot", "agent"), ("user", "person")]):
        cy = y + 78 + k * 52
        p.icon(ic, x + 50, cy, 38, None, None, step=1)
        p.text(x + 82, cy + 5, lab, 12, INK, anchor="start", step=1)
        p.arrow([(x + 136, cy), (x + 236, cy)], None, BLUE, step=1, width=1.6)
    p.rect(x + 240, y + 56, 104, 148, "#dbe7f6", BLUE, 1.6, rx=8, step=1)
    p.icon("shield", x + 292, y + 112, 44, None, None, step=1)
    p.text(x + 292, y + 160, "gateway", 13, BLUE, "bold", step=1)
    p.text(x + 292, y + 178, "per-caller ID", 11.5, INK, step=1)
    lines(p, x, y + 248, L["p1"], 1)
    # 2 bound the input
    x, y = panel(p, 1, 0, "Bound the input", 2, ORANGE)
    rows = [("check", "text, ~2,400 tokens", "passes the 8,000-token cap"),
            ("cross", "text, ~31,000 tokens", "rejected: over the cap"),
            ("cross", "image in a text-only app", "rejected: modality not allowed"),
            ("check", "text, ~300 tokens", "passes")]
    for k, (ic, a, b) in enumerate(rows):
        yy = y + 74 + k * 62
        p.icon(ic, x + 40, yy + 6, 26, None, None, step=2)
        p.text(x + 64, yy + 2, a, 12.5, INK, "bold", anchor="start", step=2)
        p.text(x + 64, yy + 20, b, 12, MUTED, anchor="start", step=2)
    # 3 pace requests
    x, y = panel(p, 2, 0, "Pace requests: a token bucket", 3, PURPLE)
    bx, by = x + 128, y + 104
    p.arrow([(bx + 59, y + 50), (bx + 59, by - 4)], None, PURPLE, step=3, width=1.6)
    p.text(bx + 72, y + 72, "refill 2 per second", 11.5, PURPLE, anchor="start", step=3)
    p.rect(bx, by, 118, 130, "#efe7f6", PURPLE, 1.6, rx=8, step=3)
    for k in range(5):
        p.rect(bx + 14, by + 10 + k * 23, 90, 17, PURPLE, PURPLE, 1, rx=4, step=3)
    p.text(bx + 59, by + 150, "burst: 5 tokens", 12, INK, "bold", step=3)
    p.arrow([(bx + 122, by + 108), (bx + 210, by + 108)], None, PURPLE, step=3, width=1.6)
    p.text(bx + 166, by + 96, "1 per call", 11.5, PURPLE, step=3)
    lines(p, x, y + 290, L["p3"], 3)
    # 4 budget tokens
    x, y = panel(p, 0, 1, "Budget tokens per key", 4, RED)
    X0, W = x + 24, 300
    scale = W / 26_000
    budget_x = X0 + 20_000 * scale
    for k, (lab, val, col) in enumerate([("count-after", 26_000, RED), ("reserve, then settle", 19_500, GREEN)]):
        yy = y + 92 + k * 74
        p.text(X0, yy - 8, lab, 12.5, INK, "bold", anchor="start", step=4)
        p.rect(X0, yy, val * scale, 30, col, col, 1, rx=4, step=4)
        p.text(X0 + 10, yy + 20, f"{val:,} ({val / 20_000:.0%})", 12, "#ffffff", "bold", anchor="start", step=4)
    p.raw(f'<line x1="{budget_x:.1f}" y1="{y + 66}" x2="{budget_x:.1f}" y2="{y + 214}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 4"/>', step=4)
    p.text(budget_x, y + 232, "budget 20,000 tokens an hour", 12, INK, "bold", step=4)
    lines(p, x, y + 270, L["p4"], 4)
    # 5 check and route
    x, y = panel(p, 1, 1, "Check content and route", 5, GREEN)
    for k, lab in enumerate(L["p5"]):
        yy = y + 62 + k * 66
        p.rect(x + 52, yy, 270, 40, "#e6f2e7", GREEN, 1.4, rx=8, step=5)
        p.text(x + 187, yy + 25, lab, 13, INK, "bold", step=5)
        if k < 3:
            p.arrow([(x + 187, yy + 40), (x + 187, yy + 64)], None, GREEN, step=5, width=1.6)
    # 6 meter, score, log
    x, y = panel(p, 2, 1, "Meter, score, and log", 6, BLUE)
    for k, (ic, rows) in enumerate(zip(["gear", "eye", "logbook"], L["p6"])):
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

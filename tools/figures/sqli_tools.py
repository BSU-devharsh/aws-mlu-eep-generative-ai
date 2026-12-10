import os
"""Finding SQL injection with tools: taint from source to sink (Pixy, Bandit B608), sqlmap probing a running app,
practice targets, and why a filter is not a fix. One drawing per book: ch10 and the Bedrock book (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch10_sqli_tools": {
        "title": "Finding SQL injection with tools: taint analysis, Bandit, sqlmap, practice targets, and the fix",
        "a_title": "Read the code: taint from a source to a sink",
        "a_boxes": [("Source", "req_q, from the request"), ("Propagation", "sql = '...' + term"), ("Sink", "db.execute(sql)")],
        "a_res": ["A bound parameter or int() ends the path. Pixy (PHP, 2006) follows",
                  "taint across functions; Bandit B608 (Python) matches SQL strings",
                  "built with f-strings, %, +, or format(), Medium when executed."],
        "b_title": "Probe the running app: sqlmap",
        "b_left": "Tester", "b_right": "Lab app", "b_q": "yes-or-no questions",
        "b_letters": [("B", "Boolean blind"), ("E", "Error-based"), ("U", "UNION query"), ("S", "Stacked queries"),
                      ("T", "Time-based blind"), ("Q", "Inline queries")],
        "b_res": ["Boolean blind: 95 requests recover an 11-character password.",
                  "--risk 3 adds OR-based tests that can update every row: never",
                  "point it at production, and only at systems you may test."],
        "c_title": "Practice only on targets you own",
        "c_cards": [("Vulpy", "Python, Flask, SQLite", "BAD and GOOD, MIT"),
                    ("DVWA", "PHP and MySQL", "low to impossible levels"),
                    ("Pixi", "OWASP DevSlop, MEAN", "insecure APIs")],
        "c_res": ["Run the app on localhost or in a virtual machine with no route out,",
                  "and scan both Vulpy versions with Bandit to compare the findings."],
        "d_title": "Fix the code, not the input",
        "d_rows": [("filter strips OR", "x' OR 1=1 --", "SQL error", ORANGE),
                   ("tamper rewrites it", "x' oR 1=1 --", "logged in", RED),
                   ("bound parameters", "admin' --", "not logged in", GREEN),
                   ("blind extraction, bound", "95 questions", "nothing recovered", GREEN)],
        "d_res": ["A filter only changes which payload works. Parameters keep",
                  "input as data, whatever it contains."],
    },
    "bk_sqli_tools": {
        "title": "SQL injection through a Bedrock agent: taint through the model, bound parameters, and model-written SQL",
        "a_title": "Taint flows through the model",
        "a_boxes": [("Source", "the user's chat text"), ("Propagation", "model fills customer"), ("Sink", "tool runs the SQL")],
        "a_res": ["The model copies text into tool parameters, so it is a step on",
                  "the path, not a sanitizer. Bandit B608 in CI flags an f-string",
                  "query in the tool's Lambda code before it ships."],
        "b_title": "Probe the tool in a test stage",
        "b_left": "Tester", "b_right": "Tool API, test", "b_q": "yes-or-no questions",
        "b_letters": [("B", "Boolean blind"), ("E", "Error-based"), ("U", "UNION query"), ("S", "Stacked queries"),
                      ("T", "Time-based blind"), ("Q", "Inline queries")],
        "b_res": ["sqlmap tests the tool's HTTP endpoint directly, not the chat.",
                  "--risk 3 adds OR-based tests that can update every row: test",
                  "stages only, and only systems you may test."],
        "c_title": "Model-written SQL: allow reads of views only",
        "c_cards": [("SELECT", "order_summary view", "allowed"),
                    ("DELETE", "orders table", "denied"),
                    ("SELECT", "payroll table", "denied")],
        "c_res": ["GenerateQuery returns the SQL without running it, so check it",
                  "first, and give the database user read access to views only."],
        "d_title": "Bind the parameter in the tool",
        "d_rows": [("f-string query", "Ana' OR '1'='1", "all 3 orders", RED),
                   ("bound parameter", "Ana' OR '1'='1", "0 orders", GREEN),
                   ("bound parameter", "Ana", "Ana's 2 orders", GREEN),
                   ("model-written DELETE", "authorizer", "denied", GREEN)],
        "d_res": ["Parameters keep the model's output as data, whatever the user",
                  "typed into the chat."],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, taint from a source through propagation to a sink. Top right, sqlmap probing a "
            "running application with six techniques. Bottom left, targets or rules for testing. Bottom right, why "
            "filters fail and bound parameters work.")
    # A: taint from source to sink
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, L["a_title"], 15, INK, "bold", anchor="start")
    xs = [36, 222, 408]
    cols = [ORANGE, ORANGE, RED]
    for i, ((head, sub), x) in enumerate(zip(L["a_boxes"], xs)):
        p.rect(x, 116, 166, 74, "#ffffff", cols[i], 2, rx=8, step=1)
        p.text(x + 83, 144, head, 14, cols[i], "bold", step=1)
        p.text(x + 83, 168, sub, 12, INK, step=1)
    p.arrow([(202, 153), (222, 153)], None, ORANGE, step=1)
    p.arrow([(388, 153), (408, 153)], None, RED, step=1)
    p.badge(1, 36, 214, step=1, color=ORANGE)
    p.icon("shield", 80, 262, 34, None, None, step=2)
    p.text(104, 268, "bound parameter or int(): no path", 13, GREEN, "bold", anchor="start", step=2)
    p.badge(2, 548, 262, step=2, color=GREEN)
    for i, ln in enumerate(L["a_res"]):
        p.text(36, 334 + i * 18, ln, 12.5, INK, anchor="start", step=2)
    # B: sqlmap
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, L["b_title"], 15, INK, "bold", anchor="start")
    p.icon("user-laptop", 680, 150, 52, L["b_left"], None, step=3, label_size=13)
    p.icon("database", 1090, 150, 52, L["b_right"], None, step=3, label_size=13)
    p.arrow([(714, 140), (1056, 140)], L["b_q"], BLUE, step=3, size=12)
    p.badge(3, 760, 176, step=3, color=BLUE)
    for i, (k, v) in enumerate(L["b_letters"]):
        x, y = 626 + (i % 3) * 176, 222 + (i // 3) * 32
        p.text(x, y, k, 15, BLUE, "bold", anchor="start", step=3)
        p.text(x + 20, y, v, 12.5, INK, anchor="start", step=3)
    for i, ln in enumerate(L["b_res"]):
        p.text(626, 316 + i * 18, ln, 12.5, INK if i == 0 else RED, "normal" if i == 0 else "bold",
               anchor="start", step=4)
    p.badge(4, 1132, 316, step=4, color=RED)
    # C: practice targets, or model-written SQL rules
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, L["c_title"], 15, INK, "bold", anchor="start")
    for i, (head, sub1, sub2) in enumerate(L["c_cards"]):
        x = 36 + i * 182
        col = RED if "denied" in sub2 else (GREEN if sub2 == "allowed" else BLUE)
        p.rect(x, 474, 170, 112, "#ffffff", col, 2, rx=8, step=5)
        p.text(x + 85, 506, head, 15, col, "bold", step=5)
        p.text(x + 85, 534, sub1, 12, INK, step=5)
        p.text(x + 85, 556, sub2, 12, MUTED, step=5)
    p.badge(5, 552, 616, step=5, color=BLUE)
    for i, ln in enumerate(L["c_res"]):
        p.text(36, 664 + i * 18, ln, 12.5, INK, anchor="start", step=5)
    # D: filters against parameters
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    p.text(626, 448, L["d_title"], 15, INK, "bold", anchor="start")
    for i, (lab, inp, res, col) in enumerate(L["d_rows"]):
        y = 470 + i * 50
        p.rect(622, y, 526, 40, "#f7f9fb" if i % 2 == 0 else "#ffffff", "#e1e5ea", 1, rx=4, step=6)
        p.text(634, y + 25, lab, 12.5, INK, "bold", anchor="start", step=6)
        p.text(834, y + 25, inp, 12.5, MUTED, anchor="start", step=6)
        p.text(1138, y + 25, res, 12.5, col, "bold", anchor="end", step=6)
    p.badge(6, 1146, 448, step=6, color=GREEN)
    for i, ln in enumerate(L["d_res"]):
        p.text(626, 694 + i * 18, ln, 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

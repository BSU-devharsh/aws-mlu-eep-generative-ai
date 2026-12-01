import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Checks that hold: complete mediation, time of check to time of use, a two-phase update, and a tracker attack.
# One drawing, two label sets: the cybersecurity book uses ch10_mediation_inference; the Bedrock book uses bk_mediation_inference.

LABELS = {
    "ch10_mediation_inference": {
        "title": "Checks that hold: complete mediation, time of check to time of use, two-phase updates, and inference",
        "a_title": "Incomplete mediation: the server trusts the client", "a_user": "Customer",
        "a_box": "Order form\nqty 20, price $0.01", "a_srv": "Shop server", "a_icon": "server", "a_mid_icon": None,
        "a_q": "price comes back", "a_bad": "Trusting server charges $0.20",
        "a_good": "Mediating server recomputes $200.00 from its catalog",
        "a_res": ["Complete mediation checks every access against the server's own",
                  "data, every time. IDOR (Section 10.6) is the same mistake."],
        "b_title": "Time of check to time of use",
        "b_rows": [(["Check", "owner is alice"], ["Swap", "link to root's file"], ["Use", "reads root's file"],
                    "Fix: open once, check the handle with fstat, use the handle."),
                   (["A and B read", "seat 12C free"], ["A writes", "seat 12C"], ["B writes 12C", "over A's booking"],
                    "Fix: UPDATE ... WHERE holder IS NULL, then check the row count.")],
        "b_res": ["CWE-367 names the pattern. CVE-2018-15664 let a container swap a",
                  "symlink between the check and the use in docker cp."],
        "c_title": "Two-phase update: all or nothing after a crash",
        "c_boxes": ["Phase 1: intent\nA=35, B=15\nno changes yet", "Commit flag\nwritten", "Phase 2: write\nA=35, then B=15\nclear the flag"],
        "c_crash": "crash", "c_redo": "recovery repeats phase 2",
        "c_bad": "Naive update: a crash after A-5 leaves 45 of 50 units.",
        "c_good": "Two-phase: recovery leaves A=35, B=15, 50 of 50 units.",
        "c_note": "Databases get the same effect from write-ahead logs.",
        "d_title": "Inference: a tracker beats a query-set-size rule", "d_icon": "database",
        "d_db": "Staff table", "d_db_sub": "12 rows, k = 3",
        "d_rows": [("SUM(salary) WHERE Research AND years > 10", "refused, 1 row", RED),
                   ("SUM(salary) WHERE Research", "413,000, 4 rows", INK),
                   ("SUM(salary) WHERE Research AND years <= 10", "323,000, 3 rows", INK)],
        "d_diff": "Difference: 90,000, one person's salary",
        "d_res": ["Refuse queries that overlap earlier answers, add noise, or release only",
                  "large groups. Dinur and Nissim (2003): many exact answers reveal the data."],
    },
    "bk_mediation_inference": {
        "title": "Checks that hold in a Bedrock application: tool calls, stale plans, retried actions, and inference",
        "a_title": "Tool calls: check the user on every call", "a_user": "Signed-in user",
        "a_box": "Agent session\nchecked at sign-in", "a_srv": "HR tool", "a_icon": "server", "a_mid_icon": None,
        "a_q": "get_salary(id=42)", "a_bad": "Session check only returns employee 42's salary",
        "a_good": "A check on each call, with the user's identity, denies it",
        "a_res": ["Authorize each tool call when it runs, with the end user's identity,",
                  "not with the agent's own role or a check made at sign-in."],
        "b_title": "Stale plans: the check is older than the action",
        "b_rows": [(["Check", "user may refund"], ["Change", "role revoked 10:05"], ["Use", "refund runs 10:20"],
                    "Fix: check again when the tool acts, not when the plan was made."),
                   (["Two agents read", "seat 12C free"], ["The first agent", "books 12C"], ["The second agent", "books over it"],
                    "Fix: a conditional write, such as a DynamoDB ConditionExpression.")],
        "b_res": ["A plan that an agent made minutes ago rests on checks made minutes",
                  "ago. Treat every tool call as a new access that needs a new check."],
        "c_title": "Retried actions: record the intent, then apply",
        "c_boxes": ["Phase 1: intent\nrequest r-81\nrefund $50", "Commit flag\nwritten", "Phase 2: apply\nrefund once\nmark r-81 done"],
        "c_crash": "timeout", "c_redo": "the retry finds r-81 done",
        "c_bad": "Without a request ID, a retried refund pays $100.",
        "c_good": "With one, the retry finds r-81 done and pays $50 once.",
        "c_note": "Retries are normal: SDKs retry throttled calls.",
        "d_title": "Inference through a knowledge base on Redshift", "d_icon": "database",
        "d_db": "Payroll data", "d_db_sub": "k = 3",
        "d_rows": [("Total pay in Research, over 10 years?", "refused, 1 row", RED),
                   ("Total pay in Research?", "413,000, 4 rows", INK),
                   ("Total pay in Research, 10 years or less?", "323,000, 3 rows", INK)],
        "d_diff": "Difference: 90,000, one person's pay",
        "d_res": ["Let the knowledge base read only views that drop groups smaller than",
                  "k, add noise to totals, and log the generated SQL for each user."],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, a server that trusts client data. Top right, checks that are older than the "
            "action they allow. Bottom left, an update that survives a crash. Bottom right, totals that reveal one row.")
    # A: incomplete mediation
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, L["a_title"], 15, INK, "bold", anchor="start")
    p.icon("user", 74, 146, 46, L["a_user"], None, step=1, label_size=13)
    p.box(150, 116, 170, 60, L["a_box"], step=1, kind="note", size=13)
    p.icon(L["a_icon"], 486, 140, 56, None, None, step=1)
    p.text(486, 184, L["a_srv"], 13, INK, "bold", step=1)
    p.arrow([(100, 146), (146, 146)], None, INK, step=1)
    p.arrow([(324, 146), (450, 146)], L["a_q"], RED, step=1, size=12)
    p.badge(1, 340, 166, step=1, color=RED)
    p.icon("cross", 52, 236, 26, None, None, step=2)
    p.text(74, 241, L["a_bad"], 13, RED, "bold", anchor="start", step=2)
    p.icon("check", 52, 276, 26, None, None, step=2)
    p.text(74, 281, L["a_good"], 13, GREEN, "bold", anchor="start", step=2)
    p.badge(2, 548, 256, step=2, color=GREEN)
    for i, ln in enumerate(L["a_res"]):
        p.text(36, 352 + i * 18, ln, 12.5, INK, anchor="start", step=2)
    # B: time of check to time of use
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, L["b_title"], 15, INK, "bold", anchor="start")
    for r, (b1, b2, b3, fix) in enumerate(L["b_rows"]):
        st, y = 3 + r, 98 + r * 106
        for j, (lab, kind) in enumerate(((b1, "process"), (b2, "danger"), (b3, "danger"))):
            x = 626 + j * 176
            p.box(x, y, 150, 52, "\n".join(lab), step=st, kind=kind, size=12.5)
            if j:
                p.arrow([(x - 26, y + 26), (x - 2, y + 26)], None, INK, step=st)
        p.badge(st, 1146, y + 26, step=st, color=BLUE)
        p.text(626, y + 76, fix, 12.5, GREEN, "bold", anchor="start", step=st)
    for i, ln in enumerate(L["b_res"]):
        p.text(626, 352 + i * 18, ln, 12.5, INK, anchor="start", step=4)
    # C: two-phase update
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, L["c_title"], 15, INK, "bold", anchor="start")
    xs, ws = [36, 236, 400], [164, 128, 164]
    kinds = ["process", "note", "ok"]
    for j, (x, w, t) in enumerate(zip(xs, ws, L["c_boxes"])):
        p.box(x, 466, w, 72, t, step=5, kind=kinds[j], size=12.5)
        if j:
            p.arrow([(xs[j - 1] + ws[j - 1] + 4, 502), (x - 4, 502)], None, INK, step=5)
    p.badge(5, 36, 466, step=5, color=PURPLE)
    p.icon("warning", 526, 572, 28, None, None, step=6)
    p.text(526, 604, L["c_crash"], 12.5, RED, "bold", step=6)
    p.arrow([(250, 612), (470, 612), (470, 544)], L["c_redo"], GREEN, step=6, size=12, label_at=0.35)
    p.badge(6, 232, 612, step=6, color=GREEN)
    p.text(36, 660, L["c_bad"], 12.5, RED, "bold", anchor="start", step=6)
    p.text(36, 682, L["c_good"], 12.5, GREEN, "bold", anchor="start", step=6)
    p.text(36, 712, L["c_note"], 12.5, INK, anchor="start", step=6)
    # D: inference
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    p.text(626, 448, L["d_title"], 15, INK, "bold", anchor="start")
    p.icon(L["d_icon"], 660, 520, 48, L["d_db"], L["d_db_sub"], step=7, label_size=13)
    for i, (q, res, col) in enumerate(L["d_rows"]):
        y = 484 + i * 36
        p.text(716, y, q, 12.5, INK, anchor="start", step=7 + (i > 0))
        p.text(1144, y, res, 12.5, col, "bold", anchor="end", step=7 + (i > 0))
    p.badge(7, 1146, 462, step=7, color=RED)
    p.badge(8, 700, 610, step=8, color=RED)
    p.text(716, 616, L["d_diff"], 13.5, RED, "bold", anchor="start", step=8)
    for i, ln in enumerate(L["d_res"]):
        p.text(626, 700 + i * 18, ln, 12.5, INK, anchor="start", step=8)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

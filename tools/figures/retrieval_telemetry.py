import os
"""One RAG request leaves four records; only the retrieval event says which documents came back for which
user and whether the access filter ran. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "One request, four records: only the retrieval event shows who got which documents, and under what filter"
LABELS = {"ch17_retrieval_telemetry": TITLE, "bk_retrieval_telemetry": TITLE}
ALT = (
    "Three rows of numbered steps. Step 1, Alice, whose groups are all and eng, asks a RAG application to summarize "
    "the salary bands. Step 2, the application resolves her identity to her groups, but the summarize route never "
    "passes the access filter. Step 3, the knowledge base returns chunk d2, which only the hr group may read. Step 4, "
    "the model receives the chunk text. Step 5, the answer quotes the salary bands and looks like a good answer. Step "
    "6 shows the four records the request leaves. The answer itself names no document. The API audit log, like a "
    "CloudTrail data event that is off by default, says only that the application's role called Retrieve on kb-1. "
    "The model invocation log, also off by default, holds the prompt text but no document ID, label, or end user. The "
    "retrieval event, which the application must write itself, records the user alice, her groups, the route, the "
    "filter as none, and d2 with its allowed group hr, so a rule can flag a leak. Step 7, three detections that only "
    "retrieval events support: a leak when a returned chunk's groups do not meet the user's, a scope violation when "
    "an untrusted external email reaches the model with finance data, the pattern behind EchoLeak, and silent denial "
    "when a user whose name resolves to no groups gets zero results again and again. Step 8, the fields to log: trace "
    "ID, verified end user and groups, the filter or none, index version and top k, each document ID with its "
    "labels, source, and score, and which chunks went to the model. The OpenTelemetry retrieval span covers top k, "
    "document IDs, and the query, so add the user, the filter, and the labels yourself.")
DESC = {k: ALT for k in LABELS}


def card(p, x, y, w, h, title, lines, verdict, vcolor, color, n, fill="#ffffff"):
    p.rect(x, y, w, h, fill, color, 2, rx=10, step=n)
    p.text(x + 14, y + 26, title, 14.5, color, "bold", anchor="start", step=n)
    for i, ln in enumerate(lines):
        p.text(x + 14, y + 52 + i * 20, ln, 12.5, INK, anchor="start", step=n)
    for i, ln in enumerate(verdict.split("\n")):
        p.text(x + 14, y + h - 34 + i * 18, ln, 13, vcolor, "bold", anchor="start", step=n)


def figure(p):
    # Row 1: the request path
    y = 120
    xs = [95, 330, 565, 800, 1035]
    p.icon("user-laptop", xs[0], y, 64, "Alice", "groups: all, eng\nSummarize the salary bands", step=1)
    p.icon("gear", xs[1], y, 64, "RAG app", "resolves Alice to her groups\n/summarize passes no filter", step=2)
    p.icon("database", xs[2], y, 64, "Knowledge base", "returns d2\nallowed: hr only", step=3)
    p.icon("robot", xs[3], y, 64, "Model", "gets the chunk text", step=4)
    p.icon("document", xs[4], y, 64, "Answer", "Salary bands 2027:\nengineer III 150k to 180k", step=5)
    for a, b, s in zip(xs, xs[1:], (2, 3, 4, 5)):
        p.arrow([(a + 48, y), (b - 48, y)], step=s)
    p.text(xs[1] + 118, y - 14, "filter: none", 12.5, RED, "bold", step=2)

    # Row 2: the four records
    y2, h2 = 236, 196
    p.badge(6, 22, y2 - 8, step=6, color=MUTED)
    card(p, 18, y2, 270, h2, "Answer text", ["Salary bands 2027:", "engineer III 150k to 180k.", "No document ID, no user."],
         "Looks like a\ngood answer", MUTED, MUTED, 6, "#f7f7f7")
    card(p, 304, y2, 270, h2, "API audit log",
         ["principal: role/rag-app", "action: Retrieve, resource: kb-1", "like a CloudTrail data event,", "off by default"],
         "Who asked? Only the\napp's role", ORANGE, ORANGE, 6, "#fbf6ef")
    card(p, 590, y2, 270, h2, "Model invocation log",
         ["principal: role/rag-app", "input: Context: Salary bands", "2027 ... Question: ...", "off by default"],
         "Text, but no document\nID, label, or end user", ORANGE, ORANGE, 6, "#fbf6ef")
    card(p, 876, y2, 286, h2, "Retrieval event (you write it)",
         ["trace: t2, user: alice@corp", "groups: all, eng", "route: /summarize, filter: none",
          "returned: d2, allowed: hr,", "source: intranet"],
         "d2 is hr only; Alice is not in hr:\nLEAK", RED, GREEN, 6, "#f1f8f1")

    # Row 3: detections and fields
    y3 = 450
    p.rect(18, y3, 556, 232, "#fdf3f2", RED, 1.8, rx=10, step=7)
    p.badge(7, 548, y3 + 22, step=7, color=RED)
    p.text(34, y3 + 30, "Detections only retrieval events support", 15, RED, "bold", anchor="start", step=7)
    rows = [("LEAK", "t2: a returned chunk's groups do not", "meet the user's; one route lost the filter"),
            ("SCOPE", "t6: untrusted external mail reaches the", "model with finance data (the EchoLeak pattern)"),
            ("DENIED", "t4, t5: a name that resolves to no groups", "gets 0 results, silently, every time")]
    for i, (k, a, b) in enumerate(rows):
        yy = y3 + 66 + i * 54
        p.text(34, yy, k, 14, INK, "bold", anchor="start", step=7)
        p.text(124, yy, a, 13, INK, anchor="start", step=7)
        p.text(124, yy + 19, b, 13, INK, anchor="start", step=7)

    p.rect(590, y3, 572, 232, "#f1f8f1", GREEN, 1.8, rx=10, step=8)
    p.badge(8, 1136, y3 + 22, step=8, color=GREEN)
    p.text(606, y3 + 30, "Fields in every retrieval event", 15, GREEN, "bold", anchor="start", step=8)
    fields = ["trace ID, shared with the model and tool records",
              "verified end user and the groups the filter used",
              "the filter expression, or none",
              "index or knowledge base version, top k",
              "each document ID with its labels, source, and score",
              "which chunks went to the model"]
    for i, f in enumerate(fields):
        p.text(620, y3 + 60 + i * 22, f, 13, INK, anchor="start", step=8)
    p.text(606, y3 + 206, "The OpenTelemetry retrieval span covers top k, document IDs,", 12.5, MUTED, anchor="start", step=8)
    p.text(606, y3 + 224, "and the query; add the user, the filter, and the labels yourself.", 12.5, MUTED, anchor="start", step=8)


def draw(name):
    p = Fig(1180, 702, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

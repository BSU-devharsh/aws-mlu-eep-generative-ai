import os
"""Measuring a redaction or DLP control with seeded records and decoys: plant, add decoys, run the real path, count
misses by format, weigh false hits, and repeat. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_seeded_dlp": {
        "title": "Measuring a redaction or DLP control: plant seeds that cannot be real, add decoys, and count both errors",
        "path": [("laptop", "app"), ("gear", "redactor"), ("database", "SIEM")],
        "own": "the redactor's own output.", "path2": ["Also count at the vendor's log store", "and in the model's reply."],
        "p6": [["Rerun after every change to a rule, a", "model, or the log format."],
               ["Keep the results; a rule that caught", "every seed can start missing."],
               ["A seed found in production is a leak", "alarm, like a honeytoken."]],
    },
    "bk_seeded_dlp": {
        "title": "Measuring a Bedrock sensitive information filter with seeded records and decoys",
        "path": [("laptop", "app"), ("shield", "guardrail"), ("database", "logs")],
        "own": "the filter's own verdict.", "path2": ["Count at ApplyGuardrail, in invocation", "logs, and after CloudWatch masking."],
        "p6": [["Measure with the NONE action, which", "detects and reports without acting."],
               ["Then choose BLOCK or ANONYMIZE per", "type, input and output separately."],
               ["Rerun after every change to the", "guardrail, the model, or the logs."]],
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
            "Six numbered panels in two rows: planted seeds in several formats, decoys, the real path with every "
            "egress point, misses counted by format for two rule versions, false hits, and repeating the test.")
    # 1 seeds
    x, y = panel(p, 0, 0, "Plant seeds that cannot be real", 1, BLUE)
    rows = [("SSN", "666-12-3456, 666 12 3457, 666123458"), ("email", "ana.lee@example.com, spelled out"),
            ("card", "a test number that passes Luhn"), ("AWS key", "whole, and split by spaces")]
    for k, (tag, txt) in enumerate(rows):
        yy = y + 70 + k * 46
        p.rect(x + 16, yy - 15, 76, 26, "#dbe7f6", BLUE, 1.2, rx=5, step=1)
        p.text(x + 54, yy + 3, tag, 12, BLUE, "bold", step=1)
        p.text(x + 102, yy + 3, txt, 11.5, INK, anchor="start", step=1)
    lines(p, x, y + 268, ["SSA never assigns area 666; RFC 2606", "reserves example.com."], 1)
    # 2 decoys
    x, y = panel(p, 1, 0, "Add decoys that only look sensitive", 2, ORANGE)
    for k, d in enumerate(["part number 555-21-0001", "order 900123456 shipped", "invoice 4000123412341235",
                           "meeting on 2026-12-11", "ticket INC-4411", "rotate every AKIA key yearly"]):
        yy = y + 70 + k * 36
        p.rect(x + 20, yy - 16, 290, 26, "#fdf0e1", ORANGE, 1.2, rx=5, step=2)
        p.text(x + 32, yy + 2, d, 12, INK, anchor="start", step=2)
    lines(p, x, y + 296, ["A control that masks these costs users."], 2)
    # 3 real path
    x, y = panel(p, 2, 0, "Run the real path, end to end", 3, PURPLE)
    for k, (ic, lab) in enumerate(L["path"]):
        cx = x + 60 + k * 128
        p.icon(ic, cx, y + 100, 46, None, None, step=3)
        p.text(cx, y + 142, lab, 12, INK, "bold", step=3)
        if k < 2:
            p.arrow([(cx + 30, y + 100), (cx + 98, y + 100)], None, PURPLE, step=3, width=1.6)
    lines(p, x, y + 190, ["Count misses and false hits at every", "place the data can land, not only at", L["own"]] + L["path2"], 3)
    # 4 count by format
    x, y = panel(p, 0, 1, "Count misses by type and format", 4, RED)
    data = [("SSN", 2, 4, 4), ("email", 2, 3, 3), ("card", 2, 3, 3), ("AWS key", 1, 2, 2)]
    p.text(x + 135, y + 62, "v1", 12, RED, "bold", step=4); p.text(x + 271, y + 62, "v2", 12, GREEN, "bold", step=4)
    for k, (lab, a, b, n) in enumerate(data):
        yy = y + 80 + k * 46
        p.text(x + 20, yy + 16, lab, 12.5, INK, "bold", anchor="start", step=4)
        for col, val, cx in [(RED, a, x + 100), (GREEN, b, x + 236)]:
            p.rect(cx, yy, 70, 22, "#f4f6f8", MUTED, 1, rx=3, step=4)
            p.rect(cx, yy, 70 * val / n, 22, col, col, 1, rx=3, step=4)
            p.text(cx + 76, yy + 16, f"{val} of {n}", 12, INK, "bold", anchor="start", step=4)
    lines(p, x, y + 280, ["v1 missed every value without its usual", "separators; one total would hide that."], 4)
    # 5 false hits
    x, y = panel(p, 1, 1, "Weigh the false hits", 5, GREEN)
    rows = [("v1", "1 of 6 decoys masked: the part number"), ("v2", "2 of 6: also order 900123456"),
            ("Luhn", "the checksum saved the invoice number")]
    for k, (tag, txt) in enumerate(rows):
        yy = y + 76 + k * 54
        p.rect(x + 16, yy - 15, 60, 26, "#e6f2e7", GREEN, 1.2, rx=5, step=5)
        p.text(x + 46, yy + 3, tag, 12, GREEN, "bold", step=5)
        p.text(x + 86, yy + 3, txt, 12, INK, anchor="start", step=5)
    lines(p, x, y + 250, ["Decide by cost: a masked order number", "in a log is cheap; a blocked customer", "message is not."], 5)
    # 6 repeat
    x, y = panel(p, 2, 1, "Repeat, and keep the results", 6, BLUE)
    for k, (ic, rows) in enumerate(zip(["clock", "logbook", "warning"], L["p6"])):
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

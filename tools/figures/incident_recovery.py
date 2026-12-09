import os
"""Recovering from an AI incident: freeze a compromised pipeline, one timeline in UTC, retention that predates the
poison, and recovery to a known-good model and index. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Recovering from an AI incident: freeze the pipeline, build one UTC timeline, and return to known-good"
LABELS = {"ch17_incident_recovery": TITLE, "bk_incident_recovery": TITLE}
ALT = (
    "Four numbered panels. Step 1, signs of pipeline compromise, an unapproved self-hosted runner, a new secret "
    "without a change ticket, and a new workflow file, as in the Shai-Hulud 2.0 worm of November 2025, which "
    "registered infected machines as runners named SHA1HULUD and added a discussion.yaml workflow, so the response "
    "is to freeze releases and model promotion, isolate and image the runner host, export the logs, revoke the "
    "secrets the runner could read, and block artifacts it built, because deleting the runner first destroys "
    "evidence. Step 2, one timeline in UTC, where events sorted as written put a token read at 09:12 before the "
    "runner at 14:05 and the model push at 19:50 last, while in UTC the runner registered at 14:05, read the token at "
    "14:12, and pushed the model at 14:20, and a local time without an offset can be ambiguous, as 01:30 on November "
    "1, 2026 in New York is either 05:30 or 06:30 UTC. Step 3, retention against dwell time, with poison entering 30 "
    "days before detection, so hourly snapshots kept 3 days and daily snapshots kept 14 days hold no clean point while "
    "weekly snapshots kept 12 weeks hold 8, beside a median dwell time of 14 days in 2025 and 122 days for espionage. "
    "Step 4, recovery to known-good, where deleting the poisoned document found, re-indexing the current corpus, or "
    "restoring the latest snapshot each passed 1 of 3 golden queries and rebuilding from sources that match the "
    "approved manifest passed all 3, and the model returns to checkpoint v5, whose hash matches the registry and "
    "whose training data predates the poison, instead of the tampered v7.")
DESC = {k: ALT for k in LABELS}


def panel(p, x, y, w, h, title, color, fill, n):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=n)
    p.text(x + 16, y + 30, title, 15, color, "bold", anchor="start", step=n)
    p.badge(n, x + w - 24, y + 22, step=n, color=color)


def lines(p, x, y, rows, n, size=13, gap=21):
    for i, r in enumerate(rows):
        bold = r.startswith("*")
        col = RED if r.startswith("!") else (GREEN if r.startswith("+") else INK)
        p.text(x, y + i * gap, r.lstrip("*!+"), size, col, "bold" if (bold or col != INK) else None, anchor="start", step=n)


def track(p, x0, x1, y, events, n, label):
    p.text(x0 - 8, y + 4, label, 12, MUTED, "bold", anchor="end", step=n)
    p.raw(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#9aa5b1" stroke-width="2"/>', step=n)
    for i, (x, name, t, col) in enumerate(events):
        p.raw(f'<circle cx="{x:.1f}" cy="{y}" r="6" fill="{col}" stroke="#ffffff" stroke-width="2"/>', step=n)
        dy = -12 if i % 2 == 0 else 22
        p.text(x, y + dy, f"{name} {t}", 11, col, "bold", step=n)


def figure(p):
    y, h = 54, 250
    panel(p, 18, y, 566, h, "Signs of pipeline compromise: freeze, then investigate", RED, "#fdf3f2", 1)
    lines(p, 34, y + 62, ["Unapproved self-hosted runner, a secret with no change ticket,",
                          "a new workflow file: a tampered model can ship signed.",
                          "Shai-Hulud 2.0 (Nov 2025): runners named SHA1HULUD",
                          "and a discussion.yaml workflow as a backdoor.",
                          "*Freeze releases and model promotion from the pipeline.",
                          "*Isolate and image the runner host; export the logs.",
                          "*Revoke what the runner could read; block what it built.",
                          "!Deleting the runner first destroys the evidence."], 1)

    panel(p, 596, y, 566, h, "One timeline, in UTC", BLUE, "#f4f7fc", 2)
    x0, x1 = 716, 1100
    sx = lambda hh, mm: x0 + (hh + mm / 60 - 9) / 11 * (x1 - x0)
    track(p, x0, x1, y + 82, [(sx(9, 12), "token", "09:12", ORANGE), (sx(14, 5), "runner", "14:05", RED),
                              (sx(14, 31), "workflow", "14:31", BLUE), (sx(19, 50), "model", "19:50", PURPLE)], 2,
          "as written")
    su = lambda mm: x0 + 30 + (mm - 5) / 26 * (x1 - x0 - 60)
    track(p, x0, x1, y + 146, [(su(5), "runner", "14:05", RED), (su(12), "token", "14:12", ORANGE),
                               (su(20), "model", "14:20", PURPLE), (su(31), "workflow", "14:31", BLUE)], 2, "in UTC")
    lines(p, 612, y + 196, ["!As written, the model push looks hours after the attack.",
                            "*In UTC it came 15 minutes after the rogue runner appeared.",
                            "01:30 on Nov 1 in New York is 05:30 or 06:30 UTC: keep offsets."], 2)

    y2, h2 = 316, 250
    panel(p, 18, y2, 566, h2, "Keep a recovery point older than the poison", ORANGE, "#fbf6ef", 3)
    bx0, bx1 = 196, 556
    day = lambda d: bx1 + d / 84 * (bx1 - bx0)
    for i, (name, keep, col) in enumerate([("hourly, 3 days", 3, MUTED), ("daily, 14 days", 14, MUTED),
                                           ("weekly, 12 weeks", 84, GREEN)]):
        yy = y2 + 56 + i * 30
        p.text(bx0 - 10, yy + 13, name, 12, INK, "bold", anchor="end", step=3)
        p.rect(day(-keep), yy, day(0) - day(-keep), 18, col, col, 1, rx=4, step=3)
    p.raw(f'<line x1="{day(-30):.1f}" y1="{y2 + 46}" x2="{day(-30):.1f}" y2="{y2 + 154}" stroke="{RED}" '
          f'stroke-width="2.5" stroke-dasharray="6 4"/>', step=3)
    p.text(day(-30), y2 + 170, "poison enters, day -30", 12, RED, "bold", step=3)
    p.text(day(0) - 2, y2 + 170, "found", 12, INK, "bold", anchor="end", step=3)
    lines(p, 34, y2 + 194, ["Clean recovery points: hourly 0, daily 0, weekly 8.",
                            "Median dwell time 14 days in 2025; espionage 122 days.",
                            "!More frequent snapshots do not help if none predate it."], 3)

    panel(p, 596, y2, 566, h2, "Return to known-good, not to the latest", GREEN, "#f1f8f1", 4)
    lines(p, 612, y2 + 62, ["Golden queries passed, of 3:",
                            "!Delete the poisoned document you found: 1",
                            "!Re-index the current corpus: 1",
                            "!Restore the latest snapshot: 1",
                            "+Rebuild from sources that match the manifest: 3",
                            "+Model: back to v5, hash verified, trained before the poison;",
                            "+v7 fails its registry hash.",
                            "!Serving the corrupted model meanwhile prolongs the incident."], 4)


def draw(name):
    p = Fig(1180, 584, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

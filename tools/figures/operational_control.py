import os
"""Operating controls for AI features: feature flags separate release from deployment, the time each way of stopping a
capability takes, step and run-time limits, and human-on-the-loop oversight that can act. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Controls you can use during an incident: a flag to switch off, limits on every run, and oversight that can act"
LABELS = {"ch17_operational_control": TITLE, "bk_operational_control": TITLE}
ALT = (
    "Four numbered panels. Step 1, a feature flag read on every request separates release from deployment, so the "
    "code is deployed once and the AI capability is released, limited, or switched off by changing the flag, and in "
    "the demo the flag served 3,000 of 3,000 users, then 2,032 with the EU switched off, 155 at a 5 percent rollback, "
    "and none with the kill switch off. Step 2, harmful answers before the capability stops at 40 an hour, found after "
    "20 minutes, with about 14 when the flag is flipped, 43 when the deployment is rolled back in 45 minutes, 6,733 when "
    "a fix waits for the weekly release train, and 28,813 when it waits for a monthly review board. Step 3, step and "
    "run-time limits on 1,000 agent runs, 3 percent of which looped, cutting tool calls from 17,433 to 5,913 and the "
    "longest run from 500 steps to 20 without cutting short any healthy run. Step 4, human-on-the-loop oversight that "
    "can act, where the median time from alert to intervention fell from about 775 minutes with nightly log review or "
    "with 40 raw alerts an hour for one analyst, to 55 with deduplicated and ranked alerts, 51 with a second analyst, "
    "and 6 when the analyst may pause the capability without asking a manager.")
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


def hbars(p, x0, y0, bw, rows, vmax, n, fmt, gap=28, log=False):
    import math
    for i, (lab, v, col) in enumerate(rows):
        yy = y0 + i * gap
        p.text(x0 - 10, yy + 14, lab, 12, INK, "bold", anchor="end", step=n)
        frac = (math.log10(v + 1) / math.log10(vmax + 1)) if log else v / vmax
        if v:
            p.rect(x0, yy, max(3, bw * frac), 18, col, col, 1, rx=4, step=n)
        p.text(x0 + max(3, bw * frac) + 8, yy + 14, fmt(v), 12, INK, "bold", anchor="start", step=n)


def figure(p):
    y, h = 54, 236
    panel(p, 18, y, 566, h, "A feature flag separates release from deployment", BLUE, "#f4f7fc", 1)
    xs = [100, 290, 480]
    for x, (ic, lab, sub) in zip(xs, [("server", "deploy once", "code ships off"), ("gear", "flag", "read per request"),
                                      ("group", "release", "some, all, or none")]):
        p.icon(ic, x, y + 80, 44, lab, sub, step=1, label_size=13)
    for a, b in zip(xs, xs[1:]):
        p.arrow([(a + 30, y + 80), (b - 30, y + 80)], step=1)
    lines(p, 34, y + 160, ["Demo users served: everyone 3,000; EU off 2,032;",
                           "5% rollback 155; kill switch 0. No deploy for any change.",
                           "*Gemini, Feb 2024: image generation of people turned off."], 1)

    panel(p, 596, y, 566, h, "Harmful answers before the capability stops", RED, "#fdf3f2", 2)
    hbars(p, 800, y + 54, 240, [("flip the flag", 14, GREEN), ("roll back the deploy", 43, ORANGE),
                                ("weekly release train", 6733, RED), ("monthly review board", 28813, RED)],
          28813, 2, lambda v: f"{v:,}", log=True)
    lines(p, 612, y + 186, ["40 harmful answers an hour, found after 20 minutes (log scale).",
                            "!Release trains and reviews do not stop current harm."], 2)

    y2, h2 = 302, 236
    panel(p, 18, y2, 566, h2, "Step and run-time limits bound every run", PURPLE, "#f6f2fb", 3)
    hbars(p, 210, y2 + 54, 250, [("tool calls, no limits", 17433, RED), ("20 steps, 120 seconds", 5913, GREEN)],
          17433, 3, lambda v: f"{v:,}")
    hbars(p, 210, y2 + 118, 250, [("longest run, no limits", 500, RED), ("with the limits", 20, GREEN)],
          500, 3, lambda v: f"{v} steps")
    lines(p, 34, y2 + 186, ["1,000 runs, 3% looping; no healthy run was cut short.",
                            "*Set limits from the healthy runs' distribution."], 3)

    panel(p, 596, y2, 566, h2, "Oversight that can act: median minutes to intervene", GREEN, "#f1f8f1", 4)
    hbars(p, 850, y2 + 50, 220, [("nightly log review", 775, RED), ("raw alerts, 40 an hour", 775, RED),
                                 ("deduplicated, ranked", 55, ORANGE), ("+ second analyst", 51, ORANGE),
                                 ("+ authority to pause", 6, GREEN)], 775, 4, lambda v: f"{v}", gap=26)
    lines(p, 612, y2 + 196, ["*Visibility, meaningful alerts, capacity, and authority."], 4)


def draw(name):
    p = Fig(1180, 556, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

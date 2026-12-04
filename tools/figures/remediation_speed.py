import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Measuring remediation speed: counts versus speed, three honest measures by priority, how a closed-only MTTR
# misleads when hard findings stay open, and what large studies report about time to remediate.

LABELS = {
    "ch08_remediation_speed": "Remediation speed: counts versus speed, three measures, a misleading MTTR, field data",
    "bk_remediation_speed": "How fast findings get fixed: counts, three measures, a misleading MTTR, field data",
}


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, counts of findings, tools, and closed tickets say nothing about speed. Top right, "
            "three numbered measures of speed by priority. Bottom left, two teams where the closed-only MTTR favors "
            "the team that leaves urgent findings open. Bottom right, field data on remediation time.")

    # ---------- 1: counts are not speed ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "Counts describe volume, not speed", 15, INK, "bold", anchor="start")
    counts = [("search", "Findings found", "grows with scanner coverage"),
              ("gear", "Tools deployed", "says what you bought"),
              ("checklist", "Tickets closed", "rises when easy items close first")]
    for i, (ic, h, sub) in enumerate(counts):
        y = 110 + i * 58
        p.icon(ic, 62, y + 12, 30, step=1)
        p.text(94, y + 6, h, 13, INK, "bold", anchor="start", step=1)
        p.text(94, y + 26, sub, 12.5, MUTED, anchor="start", step=1)
    p.rect(36, 296, 524, 86, "#ffffff", BLUE, 1.5, rx=8, step=1)
    p.text(298, 322, "Speed is a duration per finding, from detection to fix,", 12.5, INK, step=1)
    p.text(298, 344, "summarized by priority and compared with a target.", 12.5, INK, step=1)
    p.text(298, 366, "MTTR also means time to repair or respond: say which.", 12.5, BLUE, "bold", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2-4: three measures ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "Three measures of speed, per priority", 15, INK, "bold", anchor="start")
    ms = [("clock", "Median days, not only the mean", ["a few slow fixes pull the mean far upward"]),
          ("checklist", "Share fixed within the target", ["targets from policy, such as BOD 26-04's",
                                                         "3, 14, and 60 days, or a FedRAMP timeframe"]),
          ("hourglass", "A survival curve with open findings", ["Kaplan-Meier counts what is still open,",
                                                                "so its median is not cut short"])]
    y = 106
    for n, (ic, h, subs) in enumerate(ms, start=2):
        p.icon(ic, 652, y + 14, 30, step=n)
        p.text(684, y + 10, h, 13, INK, "bold", anchor="start", step=n)
        for k, sub in enumerate(subs):
            p.text(684, y + 29 + 19 * k, sub, 12, INK, anchor="start", step=n)
        p.badge(n, 622, y + 12, step=n)
        y += 60 + 19 * len(subs)

    # ---------- 5: misleading MTTR ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "A closed-only MTTR rewards leaving hard work open", 15, INK, "bold", anchor="start")
    src = "the lab below" if name.startswith("ch") else "the companion textbook's lab"
    p.text(36, 476, f"460 findings per team; synthetic data from {src}", 12, MUTED, anchor="start", step=5)
    rows = [("Team A", 31.3, "37 of 40 P1 fixed; oldest open P1 24 days", GREEN),
            ("Team B", 20.6, "18 of 40 P1 fixed; oldest open P1 172 days", RED)]
    for i, (t, v, sub, col) in enumerate(rows):
        y = 506 + i * 96
        p.text(36, y + 18, t, 13.5, INK, "bold", anchor="start", step=5)
        w = 300 * v / 31.3
        p.rect(120, y + 2, w, 26, col, col, 1, rx=4, step=5)
        p.text(128 + w, y + 20, f"{v} days", 12.5, INK, "bold", anchor="start", step=5)
        p.text(120, y + 52, sub, 12.5, INK, anchor="start", step=5)
    p.text(36, 724, "Team B looks faster by MTTR and is slower where it", 12.5, INK, anchor="start", step=5)
    p.text(36, 744, "matters: its P1 survival median is not yet reached.", 12.5, INK, anchor="start", step=5)
    p.badge(5, 552, 444, step=5)

    # ---------- 6: field data ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "What large studies report", 15, INK, "bold", anchor="start")
    blocks = [("document", "Verizon DBIR 2026", ["26% of KEV entries fully remediated, down from 38%;",
                                                "median 43 days to a full patch, up from 32"]),
              ("logbook", "Cyentia and Kenna, survival analysis", ["median time to remediate about 100 days;",
                                                                   "a quarter still open after a year"]),
              ("warning", "Read medians with coverage", ["a median over fixed items says nothing about",
                                                        "the ones never fixed"])]
    y = 482
    for ic, h, subs in blocks:
        p.icon(ic, 640, y + 14, 30, step=6)
        p.text(672, y + 6, h, 13, INK, "bold", anchor="start", step=6)
        for k, sub in enumerate(subs):
            p.text(672, y + 27 + k * 19, sub, 12.5, INK, anchor="start", step=6)
        y += 46 + 19 * len(subs)
    p.badge(6, 1136, 444, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

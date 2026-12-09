import os
"""Gas fire suppression in a server room: the sequence from early detection to hold time, why the time delay and a
sealed room matter, what early detection buys, and the hazards to people and drives. ch04 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Gas fire suppression: detect early, warn and clear the room, keep it sealed, and respect the hazards"
LABELS = {"ch04_gas_suppression": TITLE, "bk_gas_suppression": TITLE}
ALT = (
    "Five numbered panels. Step 1, the sequence in a server room, where very early smoke detection raises an alert, a "
    "second detector confirms the fire, a pre-discharge alarm with sound and strobes starts a time delay while "
    "ventilation shuts down and an abort switch is available, people leave, the agent discharges, and the sealed room "
    "holds the concentration. Step 2, who is still inside at discharge, five of six people with a 10 second delay, "
    "two with 30 seconds, and none with 60 seconds, one of them slowed by ear defenders. Step 3, hold time, where a "
    "sealed room kept 85 percent of the design concentration for 12.2 minutes while unsealed cable penetrations "
    "lasted 2.0 minutes and a propped-open door 0.5 minutes, against the 10 minutes that NFPA 2001 calls for. "
    "Step 4, early detection, where "
    "aspirating smoke detection alerted 5.5 minutes after ignition against 37.3 minutes for a spot smoke detector, in "
    "a simulated smoldering fire. Step 5, hazards, where carbon dioxide at its 34 percent minimum design "
    "concentration is lethal, so it belongs only in normally unoccupied spaces with a lockout, and the noise of an "
    "inert gas discharge during a 2016 test at ING Bank in Bucharest damaged dozens of hard drives and caused a "
    "10-hour outage.")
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


def hbars(p, x0, y0, bw, rows, vmax, n, fmt, gap=30):
    for i, (lab, v, col) in enumerate(rows):
        yy = y0 + i * gap
        p.text(x0 - 10, yy + 14, lab, 12, INK, "bold", anchor="end", step=n)
        if v:
            p.rect(x0, yy, max(3, bw * v / vmax), 18, col, col, 1, rx=4, step=n)
        p.text(x0 + max(3, bw * v / vmax) + 8, yy + 14, fmt(v), 12, INK, "bold", anchor="start", step=n)


def figure(p):
    y, h = 54, 196
    panel(p, 18, y, 1144, h, "The sequence in a server room", BLUE, "#f4f7fc", 1)
    seq = [("eye", "early detection", "aspirating smoke\ndetector alerts"), ("checklist", "confirm", "a second detector\nagrees"),
           ("warning", "pre-discharge alarm", "sound and strobes;\nHVAC shuts down"), ("clock", "time delay", "people leave;\nabort switch"),
           ("cloud", "discharge", "agent floods\nthe room"), ("lock", "hold", "sealed room keeps\nthe concentration")]
    xs = [112, 296, 480, 664, 848, 1032]
    for k, ((ic, lab, sub), x) in enumerate(zip(seq, xs)):
        p.icon(ic, x, y + 92, 56, label=lab, sub=sub, step=1, label_size=13)
        if k:
            p.arrow([(xs[k - 1] + 40, y + 92), (x - 40, y + 92)], color=MUTED, step=1)

    y2, h2 = 262, 200
    panel(p, 18, y2, 566, h2, "Still inside when the agent discharges", ORANGE, "#fbf6ef", 2)
    hbars(p, 200, y2 + 54, 260, [("10 s delay", 5, RED), ("30 s delay", 2, ORANGE), ("60 s delay", 0, GREEN)], 6, 2,
          lambda v: f"{v} of 6 people")
    lines(p, 34, y2 + 160, ["Ear defenders slowed one person: strobes must be seen",
                            "*where the alarm cannot be heard."], 2, size=12, gap=18)

    panel(p, 596, y2, 566, h2, "The room must hold the agent", PURPLE, "#f6f2fb", 3)
    hbars(p, 810, y2 + 54, 230, [("sealed room", 12.2, GREEN), ("unsealed cable holes", 2.0, RED),
                                 ("door propped open", 0.5, RED)], 13, 3, lambda v: f"{v} min")
    lx = 810 + 230 * 10 / 13
    p.raw(f'<line x1="{lx:.1f}" y1="{y2 + 46}" x2="{lx:.1f}" y2="{y2 + 140}" stroke="{INK}" stroke-width="1.5" '
          f'stroke-dasharray="4 3"/>', step=3)
    p.text(lx, y2 + 154, "10 min (NFPA 2001)", 11, MUTED, "bold", anchor="middle", step=3)
    lines(p, 612, y2 + 180, ["Minutes holding 85% of the design concentration; a door fan test checks."], 3, size=12)

    y3, h3 = 474, 196
    panel(p, 18, y3, 566, h3, "Early detection buys minutes", GREEN, "#f1f8f1", 4)
    hbars(p, 260, y3 + 54, 220, [("aspirating, alert level", 5.5, GREEN), ("aspirating, fire level", 19.3, GREEN),
                                 ("spot smoke detector", 37.3, ORANGE), ("heat detector", 45, RED)], 45, 4,
          lambda v: f"{v} min")
    lines(p, 34, y3 + 180, ["Simulated smoldering fire; minutes from ignition to alarm."], 4, size=12)

    panel(p, 596, y3, 566, h3, "Hazards to people and to drives", RED, "#fdf3f2", 5)
    lines(p, 612, y3 + 60, ["*Carbon dioxide: 34% minimum design concentration,",
                            "!lethal; unoccupied spaces only, with a lockout.",
                            "*Inert gas: lowers oxygen; limits on residual oxygen",
                            "*and exposure time apply.",
                            "!ING Bank, Bucharest, 2016: discharge noise over 130 dB",
                            "!damaged dozens of drives; a 10-hour outage."], 5, size=13, gap=21)


def draw(name):
    p = Fig(1180, 688, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

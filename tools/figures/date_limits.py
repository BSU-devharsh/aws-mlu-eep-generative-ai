import os
"""Date limits already on the calendar, from Y2K to the end of two-digit years in X.509 certificates.
One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch09_date_limits": "Date limits on the calendar: four that already struck, four still to come",
    "bk_date_limits": "Date limits on the calendar, and the data formats that set them",
}
EVENTS = [  # date, title, lines, color, icon
    ("Jan 1, 2000", "Y2K", ["Years stored as two digits:", "99 + 1 = 00, read as 1900", "*About $100 billion in the US"], BLUE, "database"),
    ("Apr 6, 2019", "GPS week rollover", ["A 10-bit week counter wraps", "after 1,024 weeks, as in 1999", "*Receivers jumped to 1999"], BLUE, "satellite"),
    ("Jan 1, 2020", "30-year certificates", ["Certificates issued in 2020 ran", "to 2050; the server issued none", "*A 2050 limit struck in 2020"], BLUE, "certificate"),
    ("Jan 1, 2022", "Exchange Y2K22", ["2201010001 does not fit a", "signed 32-bit integer", "*On-premises mail stuck"], BLUE, "envelope"),
    ("Feb 7, 2036", "NTP era 0 ends", ["Unsigned 32-bit seconds since", "1900 wrap, whatever the CPU", "*Clients must resolve the era"], RED, "server"),
    ("Jan 19, 2038", "Signed 32-bit time_t", ["03:14:07 UTC, then 1901;", "MySQL TIMESTAMP ends here", "*32-bit devices and data"], RED, "chip"),
    ("Nov 20, 2038", "Next GPS rollover", ["Receivers that use only the C/A", "code and its legacy LNAV message", "*Newer civil signals avoid it"], RED, "satellite"),
    ("Jan 1, 2050", "X.509 UTCTime", ["Two-digit years: 50 to 99", "mean 1950 to 1999", "*2050 needs GeneralizedTime"], RED, "lock"),
]


def describe(name):
    parts = []
    for i, (date, title, lines, color, _) in enumerate(EVENTS, 1):
        when = "already struck" if color == BLUE else "still to come"
        body = " ".join(l for l in lines if not l.startswith("*")).replace(": ", ", ").replace("$", "")
        note = " ".join(l[1:] for l in lines if l.startswith("*")).replace("$100 billion", "100 billion dollars")
        parts.append(f"Step {i}, {date}, {title}, {when}. {body}; {note[0].lower() + note[1:]}.")
    return ("Eight numbered cards in date order, the first four in blue for limits that have already struck and the "
            "last four in red for limits still to come. " + " ".join(parts))


def card(p, x, y, w, h, c, ic, date, title, lines, step):
    y += 36
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 30, y + 44, 36, step=step)
    p.text(x + 56, y + 38, date, 13, MUTED, "bold", anchor="start", step=step)
    p.text(x + 56, y + 58, title, 15, c, "bold", anchor="start", step=step)
    yy = y + 96
    for t in lines:
        if t.startswith("*"):
            p.text(x + 14, yy + 8, t[1:], 13, INK, "bold", anchor="start", step=step)
        else:
            p.text(x + 14, yy, t, 13, INK, anchor="start", step=step)
        yy += 20
    p.badge(step, x + w - 20, y + 24, step=step, color=c)


def draw(name):
    p = Fig(1180, 560, LABELS[name], describe(name))
    w, h, xs = 275, 220, [18, 308, 598, 888]
    order = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (1, 2), (1, 1), (1, 0)]   # snake: row 2 runs right to left
    for i, ((date, title, lines, color, ic), (row, col)) in enumerate(zip(EVENTS, order)):
        card(p, xs[col], 20 + row * 250, w, h, color, ic, date, title, lines, i + 1)
    for col in range(3):
        p.arrow([(xs[col] + w, 130 + 36), (xs[col + 1], 130 + 36)], color=BLUE, step=col + 2)
    p.arrow([(xs[3] + w / 2, 240 + 36), (xs[3] + w / 2, 270 + 36)], color=RED, step=5)
    for col in (3, 2, 1):
        p.arrow([(xs[col], 380 + 36), (xs[col - 1] + w, 380 + 36)], color=RED, step=9 - col)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

import os
"""The December 2026 copy of the MyChart Medicare Kit email: a new sender with the same words, two buttons that lead
to one page on Google Cloud Storage, how to read that link, how to write it down safely, and where to report it.
ch04 and bk variants. Every indicator is drawn defanged."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "One page behind many senders: read the link, write it down defanged, and report the sender and the host"
LABELS = {"ch04_mychart_december": TITLE, "bk_mychart_december": TITLE}
ALT = (
    "Five numbered panels about a December 2026 copy of the MyChart Medicare Kit phishing email. Step 1, the same "
    "words arrive from a sixth sender domain, bebekhastanesi dot com, under a new subject, after five November copies "
    "from four company domains and one Gmail address. Step 2, the START SURVEY button and the unsubscribe link both "
    "lead to the same page. Step 3, the link has three parts, the host storage dot googleapis dot com, which is Google "
    "Cloud Storage and says who stores the file, the bucket rtyuityuio, chosen by whoever uploaded it and typed from "
    "the top row of the keyboard, and the object li dot html, the page itself. Step 4, the link written defanged for a "
    "report, with the scheme in square brackets and every dot in the host in square brackets. Step 5, report the "
    "email as phishing and report the page to Google with the Cloud Platform abuse form, because removing the page "
    "stops every copy that links to it.")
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


def figure(p):
    y, h = 54, 250
    panel(p, 18, y, 376, h, "Same words, a new sender", BLUE, "#f4f7fc", 1)
    p.icon("envelope", 70, y + 88, 52, step=1)
    lines(p, 108, y + 74, ["*November: five copies from",
                           "flexiski, tomo-job, hloom,",
                           "molnlycke, and a Gmail address"], 1, size=12, gap=18)
    p.icon("envelope", 70, y + 168, 52, step=1)
    lines(p, 108, y + 154, ["*December 9: a sixth sender,",
                            "!support[@]bebekhastanesi[.]com",
                            "subject: Health Essentials \u2013 Free Gift"], 1, size=12, gap=18)
    lines(p, 34, y + 232, ["+Block one sender and the next copy uses another."], 1, size=12)

    panel(p, 402, y, 376, h, "Two buttons, one page", ORANGE, "#fbf6ef", 2)
    p.rect(426, y + 72, 120, 34, ORANGE, ORANGE, 1, rx=6, step=2)
    p.text(486, y + 94, "START SURVEY", 12, "#ffffff", "bold", step=2)
    p.text(486, y + 168, "unsubscribe", 13, BLUE, "bold", step=2)
    p.raw(f'<line x1="446" y1="{y + 172}" x2="526" y2="{y + 172}" stroke="{BLUE}" stroke-width="1.2"/>', step=2)
    p.icon("document", 690, y + 128, 60, label="li.html", step=2, label_size=13)
    p.arrow([(550, y + 92), (652, y + 118)], None, ORANGE, step=2, width=2.4)
    p.arrow([(530, y + 164), (652, y + 140)], None, ORANGE, step=2, width=2.4)
    lines(p, 418, y + 220, ["!Unsubscribe is a second door to the same page."], 2, size=12)

    panel(p, 786, y, 376, h, "Read the link before you click", PURPLE, "#f6f2fb", 3)
    rows = [("host", "storage[.]googleapis[.]com", "who stores the file: Google"),
            ("bucket", "rtyuityuio", "who named it: the uploader"),
            ("object", "li.html", "the page itself")]
    for k, (part, val, why) in enumerate(rows):
        yy = y + 70 + k * 52
        p.text(802, yy, part, 12, MUTED, "bold", anchor="start", step=3)
        p.text(862, yy, val, 13, INK, "bold", anchor="start", step=3)
        p.text(862, yy + 18, why, 12, INK, anchor="start", step=3)
    lines(p, 802, y + 232, ["*A Google host is not a message from Google."], 3, size=12)

    y2, h2 = 316, 200
    panel(p, 18, y2, 566, h2, "Write it down defanged", GREEN, "#f1f8f1", 4)
    p.text(34, y2 + 64, "Live form (reserved example domain)", 12, MUTED, "bold", anchor="start", step=4)
    p.text(34, y2 + 84, "https://bad.example/survey.html", 13, RED, "bold", anchor="start", step=4)
    p.text(34, y2 + 110, "Defanged form", 12, MUTED, "bold", anchor="start", step=4)
    p.text(34, y2 + 130, "[https]://bad[.]example/survey.html", 13, GREEN, "bold", anchor="start", step=4)
    p.text(34, y2 + 156, "This message's link, defanged", 12, MUTED, "bold", anchor="start", step=4)
    p.text(34, y2 + 176, "[https]://storage[.]googleapis[.]com/rtyuityuio/li.html", 13, GREEN, "bold",
           anchor="start", step=4)

    panel(p, 596, y2, 566, h2, "Report the sender and the host", RED, "#fdf3f2", 5)
    p.icon("envelope", 712, y2 + 92, 48, label="Report phishing", sub="mail provider, APWG, FTC", step=5,
           label_size=12)
    p.icon("cloud", 908, y2 + 92, 56, label="Google Cloud abuse form", sub="service: Cloud Storage", step=5,
           label_size=12)
    p.icon("check", 1088, y2 + 92, 44, label="Page removed", sub="every copy goes dead", step=5, label_size=12)
    p.arrow([(944, y2 + 92), (1060, y2 + 92)], None, GREEN, step=5, width=2.4)
    lines(p, 612, y2 + 182, ["*Do both: filters learn the message, and Google can remove the page."], 5, size=12)


def draw(name):
    p = Fig(1180, 530, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

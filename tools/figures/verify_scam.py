import os
"""Verify, do not judge: what Amazon's 2026 scam guidance asks a customer to do, the three verification paths,
their three answers, why a one-time code read aloud is enough for an attacker, and reporting. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch04_verify_scam": {
        "title": "Verify, do not judge: checking a message that claims to be from Amazon (2026 guidance)",
        "p6_title": "Report and close the loop",
        "p6": [["Forward it to reportascam@amazon.com or", "use the self-service report tool."],
               ["Every message submitted for verification", "is also reported to Amazon."],
               ["In 2025 Amazon started takedowns of more", "than 70,000 phishing websites ..."],
               ["... and more than 14,000 phone numbers", "used in impersonation scams."]],
    },
    "bk_verify_scam": {
        "title": "Verify, do not judge: Amazon's 2026 scam guidance and the same pattern in a Bedrock assistant",
        "p6_title": "The same pattern in a Bedrock assistant",
        "p6": [["Give the agent a verify tool backed by a", "record of the messages you sent."],
               ["Block requests for passwords and codes", "with a guardrail denied topic."],
               ["Never ask a user for a code; send them", "to the app or website instead."],
               ["Log each verification request so the", "team can report and take down lures."]],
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


def checklist(p, x, y, items, step, icon="check", gap=66):
    for r, rows in enumerate(items):
        yy = y + r * gap
        p.icon(icon, x + 36, yy + 10, 26, None, None, step=step)
        lines(p, x, yy + 8, rows, step, indent=58)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Six numbered panels in two rows: a message arrives, do not act from it, verify through a separate "
            "channel, read the three answers, see why a code read aloud is enough, and report.")
    # 1: a message arrives
    x, y = panel(p, 0, 0, "A message arrives", 1, BLUE)
    for i, (ic, lab) in enumerate([("envelope", "email"), ("phone", "text"), ("headset", "call")]):
        cx = x + 70 + i * 117
        p.icon(ic, cx, y + 98, 46, None, None, step=1)
        p.text(cx, y + 142, lab, 12.5, INK, "bold", step=1)
    p.rect(x + 18, y + 172, PW - 36, 64, "#fdecea", RED, 1.4, rx=8, step=1)
    p.text(x + PW / 2, y + 198, "Your account is locked. Confirm now.", 13, RED, "bold", step=1)
    p.text(x + PW / 2, y + 220, "A refund is waiting. Your order has a problem.", 12, RED, step=1)
    lines(p, x, y + 266, ["False urgency is the hook. A look-alike", "sender or invisible characters can make it",
                          "look real, so do not judge it by its looks."], 1)
    # 2: do not act from the message
    x, y = panel(p, 1, 0, "Do not act from the message", 2, RED)
    checklist(p, x, y + 58, [["No links or buttons in the message, and", "no phone number it gives you."],
                             ["No password, one-time passcode, or", "personal details over the phone."],
                             ["No payment by phone, email, or on", "another website; only the app or site."],
                             ["No gift cards. Amazon never asks you", "to buy one."]], 2, icon="cross")
    # 3: verify out of band
    x, y = panel(p, 2, 0, "Verify through a separate channel", 3, GREEN)
    paths = [("bot", ["Alexa for", "Shopping (U.S.)"]), ("envelope", ["verify@", "amazon.com"]),
             ("checklist", ["verification", "form"])]
    for i, (ic, lab) in enumerate(paths):
        cx = x + 70 + i * 117
        p.icon(ic, cx, y + 88, 40, None, None, step=3)
        for k, part in enumerate(lab):
            p.text(cx, y + 126 + k * 15, part, 11.5, INK, step=3)
        p.arrow([(cx, y + 152), (cx, y + 196)], None, GREEN, step=3, width=1.6)
    p.rect(x + 18, y + 198, PW - 36, 46, "#e8f5e9", GREEN, 1.4, rx=8, step=3)
    p.text(x + PW / 2, y + 226, "Amazon's records of messages it sent", 13, GREEN, "bold", step=3)
    lines(p, x, y + 274, ["It compares sender, content, timing, and", "formatting with what Amazon really sent."], 3)
    # 4: three answers
    x, y = panel(p, 0, 1, "Three possible answers", 4, PURPLE)
    checklist(p, x, y + 58, [["From Amazon: given only when the tool", "is completely certain."]], 4, icon="check")
    checklist(p, x, y + 124, [["Not from Amazon: do not click or reply;", "check orders in the app instead."]], 4,
              icon="cross")
    checklist(p, x, y + 190, [["Cannot confirm: add details, or try", "verify@amazon.com or the form."]], 4,
              icon="warning")
    lines(p, x, y + 272, ["A positive answer comes from the sender's", "own records, not from how the message looks."],
          4, color=PURPLE)
    # 5: why codes matter
    x, y = panel(p, 1, 1, "Why a code read aloud is enough", 5, ORANGE)
    seq = [("attacker", ["caller asks", "for the code"]), ("user2-phone", ["victim reads", "it aloud"]),
           ("laptop", ["attacker signs in", "before it expires"])]
    for i, (ic, lab) in enumerate(seq):
        cx = x + 62 + i * 125
        p.icon(ic, cx, y + 100, 44, None, None, step=5)
        for k, part in enumerate(lab):
            p.text(cx, y + 142 + k * 15, part, 11.5, INK, step=5)
        if i < 2:
            p.arrow([(cx + 30, y + 100), (cx + 95, y + 100)], None, ORANGE, step=5, width=1.6)
    lines(p, x, y + 214, ["A one-time code proves only that someone", "typed it in time, not who. A passkey has",
                          "nothing to read aloud and signs only for", "the real site (Chapter 11)."], 5)
    # 6
    x, y = panel(p, 2, 1, L["p6_title"], 6, GREEN)
    checklist(p, x, y + 58, L["p6"], 6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

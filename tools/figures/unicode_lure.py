import os
"""A real Amazon sign-in lure taken apart: what the reader sees, what a keyword filter sees, the cleanup that undoes
the obfuscation, the Google short link, the sender, and the response. One figure per book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch04_unicode_lure": "An Amazon sign-in lure, taken apart: what you see, what a filter sees, and what to check",
    "bk_unicode_lure": "An obfuscated lure before a Bedrock call: what a word filter sees, and the cleanup to run first",
}
DESC = ("Six numbered panels. Step 1, what the reader sees: a plain new sign-in alert that claims to be from Amazon, "
        "with a Review Your Account button, sent from account-update5156 at xxmh9 dot org. Step 2, what a filter sees: "
        "the word amazon in the header is seven letters and one hidden character, a mathematical sans-serif a, an "
        "ASCII m and a, a variation selector, an ASCII z, a Greek omicron, and an ASCII n; five lines of the message "
        "hold 65 invisible characters, 44 mathematical letters, and 14 Greek letters among 399 characters. Step 3, "
        "the cleanup: remove default-ignorable characters, apply NFKC to fold mathematical letters to ASCII, and map "
        "the Greek look-alikes, after which the word amazon is found 3 times and account 3 times instead of 0. "
        "Step 4, the button points to www.google.com/share.google with a token, a Google link shortener that "
        "redirects when opened, so the destination is not in the email and can differ for a sandbox. Step 5, the "
        "sender domain is not amazon.com. ")
TAIL = {
    "ch04_unicode_lure": ("Step 6, respond: do not click, open the Amazon app or type amazon.com yourself, report the "
                          "message with Amazon's tool or to reportascam@amazon.com, and use Report phishing."),
    "bk_unicode_lure": ("Step 6, before a Bedrock call: Guardrails word filters match exact words and phrases, so "
                        "normalize the text first, send the cleaned text with counts of what was removed, and keep "
                        "the raw message for evidence."),
}


def draw(name):
    bk = name.startswith("bk_")
    p = Fig(1180, 800, LABELS[name], DESC + TAIL[name])

    # ---------- 1: what the reader sees ----------
    p.rect(18, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 84, "What the reader sees", 16.5, BLUE, "bold", anchor="start", step=1)
    p.rect(36, 100, 324, 290, "#ffffff", MUTED, 1.2, rx=8, step=1)
    p.text(50, 124, "From: account-update5156@xxmh9[.]org", 12, MUTED, anchor="start", step=1)
    p.text(50, 156, "amazon", 22, INK, "bold", anchor="start", step=1)
    rows = ["Hello,", "We noticed a new sign-in to your", "Amazon account from a device we",
            "didn't recognize.", "Device: Safari on iPhone", "Location: New York, NY"]
    for i, t in enumerate(rows):
        p.text(50, 186 + i * 21, t, 13, INK, anchor="start", step=1)
    p.rect(50, 320, 200, 36, ORANGE, ORANGE, 1, rx=6, step=1)
    p.text(150, 343, "Review Your Account", 13.5, "#ffffff", "bold", step=1)
    p.text(198, 382, "a plain new sign-in alert", 12.5, MUTED, italic=True, step=1)
    p.badge(1, 352, 76, step=1)

    # ---------- 2: what a filter sees ----------
    p.rect(410, 52, 360, 360, "#fdf3f2", RED, 2, rx=12, step=2)
    p.text(428, 84, "What a keyword filter sees", 16.5, RED, "bold", anchor="start", step=2)
    p.text(428, 106, "the header word, one code point per box", 12.5, MUTED, anchor="start", step=2)
    cells = [("a", "1D5BA", BLUE, "math"), ("m", "006D", INK, ""), ("a", "0061", INK, ""),
             ("", "FE04", RED, "hidden"), ("z", "007A", INK, ""), ("ο", "03BF", ORANGE, "Greek"),
             ("n", "006E", INK, "")]
    for i, (g, cp, c, tag) in enumerate(cells):
        x = 430 + i * 46
        p.rect(x, 124, 40, 50, "#ffffff", c, 1.8 if c != INK else 1.0, rx=5, step=2)
        p.text(x + 20, 158, g if g else "·", 20, c, "bold", step=2)
        p.text(x + 20, 190, cp, 10.5, c, step=2)
        if tag:
            p.text(x + 20, 206, tag, 10.5, c, "bold", step=2)
    p.text(428, 246, "In five lines, 399 characters:", 13.5, INK, "bold", anchor="start", step=2)
    for i, (n, t, c) in enumerate([("65", "invisible characters", RED), ("44", "mathematical letters", BLUE),
                                   ("14", "Greek look-alikes", ORANGE)]):
        p.text(470, 274 + i * 24, n, 15, c, "bold", anchor="end", step=2)
        p.text(480, 274 + i * 24, t, 13.5, INK, anchor="start", step=2)
    p.text(428, 360, "A search for amazon or account finds", 13, INK, anchor="start", step=2)
    p.text(428, 380, "nothing in the message as received.", 13, RED, "bold", anchor="start", step=2)
    p.badge(2, 744, 76, step=2, color=RED)

    # ---------- 3: cleanup ----------
    p.rect(802, 52, 360, 360, "#f2faf3", GREEN, 2, rx=12, step=3)
    p.text(820, 84, "Clean up, then match", 16.5, GREEN, "bold", anchor="start", step=3)
    steps = [("as received", "0", "0"), ("remove default-ignorables", "0", "0"),
             ("NFKC: math letters to ASCII", "1", "1"), ("map Greek look-alikes", "3", "3")]
    p.text(1084, 112, "amazon", 11.5, MUTED, "bold", step=3)
    p.text(1132, 112, "account", 11.5, MUTED, "bold", step=3)
    for i, (t, a, b) in enumerate(steps):
        y = 132 + i * 62
        p.rect(820, y, 236, 40, "#ffffff", GREEN if i else MUTED, 1.5, rx=6, step=3)
        p.text(832, y + 25, t, 13, INK, "bold" if i == 3 else "normal", anchor="start", step=3)
        p.text(1084, y + 26, a, 15, GREEN if a != "0" else RED, "bold", step=3)
        p.text(1132, y + 26, b, 15, GREEN if b != "0" else RED, "bold", step=3)
        if i < 3:
            p.arrow([(938, y + 42), (938, y + 60)], None, GREEN, step=3, width=2)
    p.text(820, 396, "keep the raw text too, as evidence", 12.5, MUTED, italic=True, anchor="start", step=3)
    p.badge(3, 1136, 76, step=3, color=GREEN)

    # ---------- 4: the link ----------
    p.rect(18, 430, 560, 190, "#fbf6ef", ORANGE, 2, rx=12, step=4)
    p.text(36, 462, "Where the button goes", 16.5, ORANGE, "bold", anchor="start", step=4)
    p.rect(36, 480, 150, 34, ORANGE, ORANGE, 1, rx=6, step=4)
    p.text(111, 502, "Review Your Account", 12, "#ffffff", "bold", step=4)
    p.arrow([(190, 497), (222, 497)], None, INK, step=4, width=2.2)
    p.text(228, 494, "www.google.com/share.google?q=<token>", 13, INK, "bold", anchor="start", step=4)
    p.text(228, 514, "a Google link shortener", 12.5, MUTED, anchor="start", step=4)
    p.icon("browser", 70, 572, 40, step=4)
    p.text(100, 562, "The real destination is chosen when the link is opened,", 13, INK, anchor="start", step=4)
    p.text(100, 582, "so it is not in the email, and a sandbox can be sent", 13, INK, anchor="start", step=4)
    p.text(100, 602, "somewhere harmless while a person gets the phishing page.", 13, INK, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=ORANGE)

    # ---------- 5: the sender ----------
    p.rect(602, 430, 560, 190, "#f6f2fb", PURPLE, 2, rx=12, step=5)
    p.text(620, 462, "Who sent it", 16.5, PURPLE, "bold", anchor="start", step=5)
    p.icon("envelope", 654, 516, 44, step=5)
    p.text(690, 500, "account-update5156@xxmh9[.]org", 14, RED, "bold", anchor="start", step=5)
    p.text(690, 522, "not an amazon.com address", 13, INK, anchor="start", step=5)
    p.text(620, 566, "Amazon says its approved emails come from an", 13, INK, anchor="start", step=5)
    p.text(620, 586, "Amazon.com address; check the sender and the", 13, INK, anchor="start", step=5)
    p.text(620, 606, "Authentication-Results header, not the logo text.", 13, INK, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=PURPLE)

    # ---------- 6: respond / Bedrock ----------
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=6)
    if not bk:
        p.text(36, 672, "Respond", 16.5, INK, "bold", anchor="start", step=6)
        items = [("1", "Do not click the button", "or reply to the message"),
                 ("2", "Open the Amazon app", "or type amazon.com yourself"),
                 ("3", "Report it to Amazon", "reportascam@amazon.com"),
                 ("4", "Use Report phishing", "in your mail client, then delete it")]
    else:
        p.text(36, 672, "Before the text reaches a Bedrock model or a guardrail", 16.5, INK, "bold", anchor="start",
               step=6)
        items = [("1", "Word filters match", "exact words and phrases"),
                 ("2", "Normalize first", "ignorables out, NFKC, look-alikes"),
                 ("3", "Send counts as features", "65 hidden, 44 math, 14 Greek"),
                 ("4", "Keep the raw message", "as evidence for the analyst")]
    for i, (n, a, b) in enumerate(items):
        x = 40 + i * 282
        p.circle(x + 16, 714, 15, BLUE, BLUE, 1, step=6)
        p.text(x + 16, 719, n, 14, "#ffffff", "bold", step=6)
        p.text(x + 42, 719, a, 14.5, INK, "bold", anchor="start", step=6)
        p.text(x + 42, 746, b, 13, INK, anchor="start", step=6)
    p.badge(6, 1136, 664, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

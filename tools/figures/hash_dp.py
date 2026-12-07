import os
"""Unkeyed hashes of guessable values versus keyed hashes, tokens, and differential privacy.
ch18 variant for the textbook; bk variant pseudonymizes emails with a KMS HMAC key before Bedrock sees them."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch18_hash_dp": "Hashing guessable values, keyed hashes and tokens, and the bound that only differential privacy gives",
    "bk_hash_dp": "Pseudonymizing emails with a KMS HMAC key before Bedrock, and differential privacy for shared counts",
}
DESC = {
    "ch18_hash_dp": (
        "Six numbered panels. Step 1, an unkeyed hash: an email goes through SHA-256, and the same input always gives "
        "the same output, which anyone can compute. Step 2, dictionary matching: an attacker hashes 110 guesses built "
        "from common names and the company address pattern and matches 7 of 8 rows. Step 3, a keyed hash or a token: "
        "HMAC with a secret key held in a key management service, or a random token kept in a vault, so guesses no "
        "longer match, but the key holder can still re-identify, so the data stays pseudonymous personal data. Step 4, "
        "what the rules say: GDPR treats pseudonymised data as personal data for anyone who can re-identify it, the "
        "Court of Justice in 2025 said a recipient without reasonable means may not hold personal data, the FTC says "
        "hashing does not make data anonymous, and HHS treats an unkeyed hash as an identifying element under Safe "
        "Harbor. Step 5, aggregates leak too: the count of all rows minus the count of all rows except Ana reveals "
        "Ana, and the query passes every access check. Step 6, differential privacy: noise scaled to one person's "
        "influence and a privacy budget that refuses queries once spent bound what any one person changes, while "
        "hashing and access control give no such bound."),
    "bk_hash_dp": (
        "Six numbered panels. Step 1, a support transcript holds customer email addresses. Step 2, code finds each "
        "address and normalizes it. Step 3, AWS KMS GenerateMac with an HMAC key and HMAC_SHA_256 turns each address "
        "into a token such as user_45e7e68e86ec505a, the same address always giving the same token. Step 4, the Bedrock model, "
        "the logs, and the knowledge base see only tokens, and the model can still tell that two mentions are the "
        "same customer. Step 5, an unkeyed SHA-256 would let anyone match guessed addresses, so it is not used. Step "
        "6, counts shared with a partner go through AWS Clean Rooms Differential Privacy with an epsilon budget, "
        "because tokens protect identifiers but not aggregates."),
}


def pill(p, x, y, w, h, txt, c, step, size=13, bold=True, fill="#ffffff"):
    p.rect(x, y, w, h, fill, c, 1.6, rx=8, step=step)
    p.text(x + w / 2, y + h / 2 + 5, txt, size, c if bold else INK, "bold" if bold else None, step=step)


def ch18(p):
    # 1 unkeyed hash
    p.rect(18, 52, 360, 360, "#fdf3f2", RED, 2, rx=12, step=1)
    p.text(36, 84, "An unkeyed hash", 16.5, RED, "bold", anchor="start", step=1)
    pill(p, 50, 120, 296, 40, "ana.lopez@example.com", INK, 1, 13.5, bold=False)
    p.arrow([(198, 162), (198, 196)], None, RED, step=1, width=2.2)
    pill(p, 128, 198, 140, 40, "SHA-256", RED, 1, 15)
    p.arrow([(198, 240), (198, 274)], None, RED, step=1, width=2.2)
    pill(p, 50, 276, 296, 40, "53fd d27c ... 3a98", INK, 1, 13.5, bold=False)
    p.text(198, 356, "Same input, same output,", 13.5, RED, "bold", step=1)
    p.text(198, 378, "and anyone can compute it.", 13.5, RED, "bold", step=1)
    p.badge(1, 352, 76, step=1, color=RED)

    # 2 dictionary matching
    p.rect(410, 52, 360, 360, "#fbf6ef", ORANGE, 2, rx=12, step=2)
    p.text(428, 84, "Dictionary matching", 16.5, ORANGE, "bold", anchor="start", step=2)
    p.icon("attacker", 470, 150, 56, step=2)
    p.text(508, 140, "first.last@example.com", 12.5, INK, anchor="start", step=2)
    p.text(508, 160, "10 first x 10 last names", 12.5, MUTED, anchor="start", step=2)
    p.arrow([(590, 182), (590, 214)], None, ORANGE, step=2, width=2.2)
    pill(p, 470, 216, 240, 40, "hash each guess, look it up", ORANGE, 2, 13)
    p.arrow([(590, 258), (590, 290)], None, ORANGE, step=2, width=2.2)
    pill(p, 470, 292, 240, 40, "110 guesses, 7 of 8 rows", RED, 2, 14)
    p.text(590, 368, "Emails, phone numbers, and IDs", 13, INK, step=2)
    p.text(590, 388, "come from small, guessable sets.", 13, INK, step=2)
    p.badge(2, 744, 76, step=2, color=ORANGE)

    # 3 keyed hash or token
    p.rect(802, 52, 360, 360, "#f2faf3", GREEN, 2, rx=12, step=3)
    p.text(820, 84, "A keyed hash or a token", 16.5, GREEN, "bold", anchor="start", step=3)
    p.icon("lock", 850, 140, 40, step=3)
    p.text(880, 136, "HMAC(key, email)", 14, INK, "bold", anchor="start", step=3)
    p.text(880, 156, "key in a KMS or an HSM", 12.5, MUTED, anchor="start", step=3)
    p.icon("logbook", 850, 206, 40, step=3)
    p.text(880, 202, "random token", 14, INK, "bold", anchor="start", step=3)
    p.text(880, 222, "mapping kept in a vault", 12.5, MUTED, anchor="start", step=3)
    pill(p, 840, 252, 284, 40, "guesses without the secret: 0", GREEN, 3, 13.5)
    p.text(982, 330, "Still pseudonymous personal data:", 13, INK, "bold", step=3)
    p.text(982, 350, "the key holder can re-identify.", 13, INK, step=3)
    p.text(982, 370, "Protect, log, and rotate the secret.", 13, INK, step=3)
    p.badge(3, 1136, 76, step=3, color=GREEN)

    # 4 what the rules say
    p.rect(18, 430, 560, 190, "#f6f2fb", PURPLE, 2, rx=12, step=4)
    p.text(36, 462, "What the rules say", 16.5, PURPLE, "bold", anchor="start", step=4)
    rows = [("GDPR Art. 4(5)", "pseudonymised data is personal data if it can be re-identified"),
            ("CJEU, 2025", "a recipient without reasonable means may not hold personal data"),
            ("FTC, 2024", "hashing does not make data anonymous"),
            ("HHS, Safe Harbor", "an unkeyed hash is an identifying element")]
    for i, (a, b) in enumerate(rows):
        y = 496 + i * 30
        p.text(40, y, a, 13, PURPLE, "bold", anchor="start", step=4)
        p.text(178, y, b, 12.5, INK, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=PURPLE)

    # 5 aggregates leak
    p.rect(602, 430, 560, 190, "#f4f7fc", BLUE, 2, rx=12, step=5)
    p.text(620, 462, "Aggregates leak too", 16.5, BLUE, "bold", anchor="start", step=5)
    pill(p, 630, 480, 220, 38, "count(all) = 4", INK, 5, 13.5, bold=False)
    pill(p, 630, 526, 220, 38, "count(all but Ana) = 3", INK, 5, 13.5, bold=False)
    p.arrow([(852, 522), (900, 522)], None, BLUE, step=5, width=2.2)
    p.text(1010, 512, "4 - 3 = 1:", 14, RED, "bold", step=5)
    p.text(1010, 534, "Ana visited", 14, RED, "bold", step=5)
    p.text(882, 600, "Both queries pass access control; hashing changes nothing.", 13, INK, step=5)
    p.badge(5, 1136, 454, step=5, color=BLUE)

    # 6 differential privacy
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=6)
    p.text(36, 672, "Differential privacy bounds what any one person can change; the others do not", 16.5, INK,
           "bold", anchor="start", step=6)
    items = [("1", "Calibrated noise", "scale = sensitivity / epsilon"),
             ("2", "A privacy budget", "each query spends epsilon"),
             ("3", "Refuse when spent", "no repeat-and-average"),
             ("4", "Hashing, access control", "useful, but no such bound")]
    for i, (n, a, b) in enumerate(items):
        x = 40 + i * 282
        p.circle(x + 16, 714, 15, BLUE, BLUE, 1, step=6)
        p.text(x + 16, 719, n, 14, "#ffffff", "bold", step=6)
        p.text(x + 42, 719, a, 14.5, INK, "bold", anchor="start", step=6)
        p.text(x + 42, 746, b, 13, INK, anchor="start", step=6)
    p.badge(6, 1136, 664, step=6)


def bk(p):
    # 1 transcript
    p.rect(18, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 84, "A support transcript", 16.5, BLUE, "bold", anchor="start", step=1)
    p.icon("document", 198, 140, 50, step=1)
    lines = ["Customer ana.lopez@example.com", "asks about invoice 1042.", "Agent: I emailed ANA.LOPEZ@",
             "example.com the refund form."]
    for i, l in enumerate(lines):
        p.text(46, 200 + i * 24, l, 13, INK, anchor="start", step=1)
    p.text(198, 352, "Two mentions, one customer,", 13, INK, "bold", step=1)
    p.text(198, 372, "written two ways.", 13, INK, step=1)
    p.badge(1, 352, 76, step=1)

    # 2 find and normalize
    p.rect(410, 52, 360, 360, "#f2faf3", GREEN, 2, rx=12, step=2)
    p.text(428, 84, "Find and normalize", 16.5, GREEN, "bold", anchor="start", step=2)
    p.icon("code", 590, 140, 46, step=2)
    pill(p, 450, 186, 280, 40, "regular expression for emails", GREEN, 2, 13.5)
    p.arrow([(590, 228), (590, 262)], None, GREEN, step=2, width=2.2)
    pill(p, 450, 264, 280, 40, "strip and lowercase", GREEN, 2, 13.5)
    p.text(590, 352, "Both mentions become", 13, INK, step=2)
    p.text(590, 372, "ana.lopez@example.com", 13, INK, "bold", step=2)
    p.badge(2, 744, 76, step=2, color=GREEN)

    # 3 KMS GenerateMac
    p.rect(802, 52, 360, 360, "#f6f2fb", PURPLE, 2, rx=12, step=3)
    p.text(820, 84, "KMS GenerateMac", 16.5, PURPLE, "bold", anchor="start", step=3)
    p.icon("lock", 982, 140, 46, step=3)
    p.text(982, 194, "HMAC key, HMAC_SHA_256", 13.5, INK, "bold", step=3)
    p.text(982, 216, "the key never leaves KMS", 12.5, MUTED, step=3)
    pill(p, 872, 240, 220, 40, "user_45e7e68e86ec505a", PURPLE, 3, 15)
    p.text(982, 320, "Same address, same token,", 13, INK, step=3)
    p.text(982, 340, "so mentions still link.", 13, INK, step=3)
    p.text(982, 368, "Every call is in CloudTrail.", 13, INK, step=3)
    p.badge(3, 1136, 76, step=3, color=PURPLE)

    # 4 Bedrock sees tokens
    p.rect(18, 430, 560, 190, "#fbf6ef", ORANGE, 2, rx=12, step=4)
    p.text(36, 462, "Bedrock sees tokens only", 16.5, ORANGE, "bold", anchor="start", step=4)
    p.icon("robot", 74, 530, 46, step=4)
    p.text(112, 506, "Customer user_45e7e68e86ec505a asks about invoice 1042.", 13, INK, anchor="start", step=4)
    p.text(112, 530, "Agent: I emailed user_45e7e68e86ec505a the refund form.", 13, INK, anchor="start", step=4)
    p.text(112, 566, "Prompts, invocation logs, and the knowledge base", 13, INK, anchor="start", step=4)
    p.text(112, 586, "hold tokens; a protected table maps them back for staff.", 13, INK, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=ORANGE)

    # 5 not an unkeyed hash
    p.rect(602, 430, 560, 190, "#fdf3f2", RED, 2, rx=12, step=5)
    p.text(620, 462, "Not an unkeyed hash", 16.5, RED, "bold", anchor="start", step=5)
    p.icon("cross", 646, 512, 30, step=5)
    p.text(672, 506, "SHA-256(email) leaks to anyone who guesses:", 13, INK, anchor="start", step=5)
    p.text(672, 526, "hash a list of likely addresses and look them up.", 13, INK, anchor="start", step=5)
    p.icon("check", 646, 572, 30, step=5)
    p.text(672, 566, "HMAC with a protected key, or a random token", 13, INK, anchor="start", step=5)
    p.text(672, 586, "kept in a vault, resists that guessing.", 13, INK, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=RED)

    # 6 shared counts
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=6)
    p.text(36, 672, "Counts shared with a partner need differential privacy, not more hashing", 16.5, INK, "bold",
           anchor="start", step=6)
    items = [("1", "AWS Clean Rooms", "Differential Privacy"),
             ("2", "Epsilon budget", "spent by each query"),
             ("3", "Noise on aggregates", "hides any one customer"),
             ("4", "Tokens still help", "for joins, not counts")]
    for i, (n, a, b) in enumerate(items):
        x = 40 + i * 282
        p.circle(x + 16, 714, 15, BLUE, BLUE, 1, step=6)
        p.text(x + 16, 719, n, 14, "#ffffff", "bold", step=6)
        p.text(x + 42, 719, a, 14.5, INK, "bold", anchor="start", step=6)
        p.text(x + 42, 746, b, 13, INK, anchor="start", step=6)
    p.badge(6, 1136, 664, step=6)


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch18)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

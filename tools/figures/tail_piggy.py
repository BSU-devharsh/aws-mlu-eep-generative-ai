import os
"""Tailgating versus piggybacking: the same sensor reading, a different cause (consent), and different controls.
ch04 variant for the textbook; bk variant shows code counting, a schema-bound Bedrock call, and a person deciding."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch04_tail_piggy": "Tailgating versus piggybacking: the same sensor reading, a different cause, different controls",
    "bk_tail_piggy": "Code counts, the model reads the note, a person decides: labeling a door incident with Bedrock",
}
DESC = {
    "ch04_tail_piggy": (
        "Six numbered panels. Step 1, tailgating: an employee badges in and an outsider slips through behind her "
        "before the door closes; the badge holder does not know. Step 2, piggybacking: an employee holds the door "
        "for a person carrying boxes; the badge holder knowingly lets them in. Step 3, what the door sees: one badge "
        "and two people in both cases, so a counter cannot see consent. Step 4, consent decides the label and is "
        "found by review of video and a talk with the badge holder; NIST SP 800-53 PE-3(8) treats both as one "
        "activity that gives unauthorized access. Step 5, controls that stop both: an access control vestibule with "
        "interlocking doors, an anti-tailgating turnstile or people counter that allows one person per authorized "
        "attempt, and guards and video. Step 6, controls aimed at piggybacking: every person badges, training in how "
        "to refuse politely, a door-held-open alarm, and anti-passback that flags a badge with no entry record."),
    "bk_tail_piggy": (
        "Six numbered panels. Step 1, door data: a badge log and a people counter for three door cycles. Step 2, "
        "code counts: only cycles with more people than badges, 08:03 and 08:10, go on; 08:20 stops. Step 3, a "
        "Converse request with outputConfig.textFormat and a JSON schema whose label is tailgating, piggybacking, "
        "authorized, or unclear, with holder_aware as true, false, or null and an evidence string. Step 4, the "
        "model's answer has the right shape, but structured outputs fix the shape, not the facts. Step 5, code "
        "checks that the evidence words appear in the note; if not, a person reviews first. Step 6, a person "
        "decides: coaching and policy for piggybacking, door hardware and alarms for tailgating, video review when "
        "unclear, and the raw note kept with the answer."),
}


def ch04(p):
    # ---------- 1: tailgating ----------
    p.rect(18, 52, 360, 360, "#fdf3f2", RED, 2, rx=12, step=1)
    p.text(36, 84, "Tailgating", 16.5, RED, "bold", anchor="start", step=1)
    p.icon("door", 300, 214, 120, step=1)
    p.icon("user", 206, 196, 72, step=1)
    p.icon("idcard", 246, 168, 30, step=1)
    p.text(206, 252, "badges in, walks on", 12, INK, step=1)
    p.icon("attacker", 86, 290, 64, step=1)
    p.arrow([(118, 284), (250, 250)], None, RED, step=1, width=2.4)
    p.text(86, 340, "follows close", 12, RED, step=1)
    p.text(198, 372, "The badge holder does not know.", 14, RED, "bold", step=1)
    p.text(198, 394, "The follower slips in before the door closes.", 12.5, MUTED, step=1)
    p.badge(1, 352, 76, step=1, color=RED)

    # ---------- 2: piggybacking ----------
    p.rect(410, 52, 360, 360, "#fbf6ef", ORANGE, 2, rx=12, step=2)
    p.text(428, 84, "Piggybacking", 16.5, ORANGE, "bold", anchor="start", step=2)
    p.icon("door", 690, 214, 120, step=2)
    p.icon("user", 612, 196, 72, step=2)
    p.icon("idcard", 652, 168, 30, step=2)
    p.text(612, 252, "holds the door", 12, INK, step=2)
    p.icon("user2", 486, 270, 64, step=2)
    p.icon("document", 516, 292, 30, step=2)
    p.text(486, 330, "hands full, asks", 12, ORANGE, step=2)
    p.arrow([(520, 262), (570, 236)], None, ORANGE, step=2, width=2.4)
    p.text(590, 372, "The badge holder lets them in.", 14, ORANGE, "bold", step=2)
    p.text(590, 394, "Out of courtesy, or tricked by a pretext.", 12.5, MUTED, step=2)
    p.badge(2, 744, 76, step=2, color=ORANGE)

    # ---------- 3: what the door sees ----------
    p.rect(802, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=3)
    p.text(820, 84, "What the door sees", 16.5, BLUE, "bold", anchor="start", step=3)
    p.icon("camera", 982, 132, 46, step=3)
    for i, (who, c) in enumerate([("Step 1", RED), ("Step 2", ORANGE)]):
        x = 826 + i * 166
        p.rect(x, 170, 146, 108, "#ffffff", c, 1.8, rx=8, step=3)
        p.text(x + 73, 194, who, 13, c, "bold", step=3)
        p.text(x + 20, 226, "badges", 13, INK, anchor="start", step=3)
        p.text(x + 126, 226, "1", 17, INK, "bold", anchor="end", step=3)
        p.text(x + 20, 258, "people", 13, INK, anchor="start", step=3)
        p.text(x + 126, 258, "2", 17, RED, "bold", anchor="end", step=3)
    p.text(982, 320, "The same reading for both.", 14, BLUE, "bold", step=3)
    p.text(982, 344, "A counter or a camera sees bodies,", 12.5, INK, step=3)
    p.text(982, 364, "not whether the badge holder agreed.", 12.5, INK, step=3)
    p.badge(3, 1136, 76, step=3, color=BLUE)

    # ---------- 4: consent decides the label ----------
    p.rect(18, 430, 560, 190, "#f6f2fb", PURPLE, 2, rx=12, step=4)
    p.text(36, 462, "Consent decides the label", 16.5, PURPLE, "bold", anchor="start", step=4)
    p.icon("eye", 66, 520, 40, step=4)
    p.text(100, 506, "Review the video and talk to the badge holder.", 13, INK, anchor="start", step=4)
    p.text(100, 528, "Did not know: tailgating.", 13, RED, "bold", anchor="start", step=4)
    p.text(290, 528, "Knew and allowed it: piggybacking.", 13, ORANGE, "bold", anchor="start", step=4)
    p.icon("checklist", 66, 586, 40, step=4)
    p.text(100, 574, "NIST SP 800-53 PE-3(8) names both as one activity", 13, INK, anchor="start", step=4)
    p.text(100, 596, "that gives unauthorized access; define both in your policy.", 13, INK, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=PURPLE)

    # ---------- 5: controls that stop both ----------
    p.rect(602, 430, 560, 190, "#f2faf3", GREEN, 2, rx=12, step=5)
    p.text(620, 462, "Controls that stop both", 16.5, GREEN, "bold", anchor="start", step=5)
    rows = [("lock", "Access control vestibule", "interlocking doors, one person verified at a time"),
            ("group", "Anti-tailgating turnstile or counter", "one person per authorized access attempt"),
            ("camera", "Guards and video", "watch the door and keep a record")]
    for i, (ic, a, b) in enumerate(rows):
        y = 498 + i * 40
        p.icon(ic, 640, y, 28, step=5)
        p.text(664, y - 2, a, 13.5, INK, "bold", anchor="start", step=5)
        p.text(664, y + 15, b, 12, MUTED, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=GREEN)

    # ---------- 6: controls aimed at piggybacking ----------
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=6)
    p.text(36, 672, "Controls aimed at piggybacking, where a person chose to open the door", 16.5, INK, "bold",
           anchor="start", step=6)
    items = [("1", "Every person badges", "no courtesy entry, in policy"),
             ("2", "Practice saying no", "refuse politely, send to reception"),
             ("3", "Door-held-open alarm", "alerts when a door stays open"),
             ("4", "Anti-passback", "flags a badge with no entry record")]
    for i, (n, a, b) in enumerate(items):
        x = 40 + i * 282
        p.circle(x + 16, 714, 15, BLUE, BLUE, 1, step=6)
        p.text(x + 16, 719, n, 14, "#ffffff", "bold", step=6)
        p.text(x + 42, 719, a, 14.5, INK, "bold", anchor="start", step=6)
        p.text(x + 42, 746, b, 13, INK, anchor="start", step=6)
    p.badge(6, 1136, 664, step=6)


def bk(p):
    # ---------- 1: door data ----------
    p.rect(18, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 84, "Door data", 16.5, BLUE, "bold", anchor="start", step=1)
    p.icon("idcard", 80, 132, 40, step=1)
    p.text(110, 138, "badge log", 13, INK, anchor="start", step=1)
    p.icon("camera", 236, 132, 40, step=1)
    p.text(264, 138, "people counter", 13, INK, anchor="start", step=1)
    p.text(40, 190, "time", 12.5, MUTED, "bold", anchor="start", step=1)
    p.text(200, 190, "badges", 12.5, MUTED, "bold", step=1)
    p.text(290, 190, "people", 12.5, MUTED, "bold", step=1)
    for i, (t, d, b, n) in enumerate([("08:03", "Lobby", "1", "2"), ("08:10", "Lab", "1", "2"),
                                       ("08:20", "Lab", "2", "2")]):
        y = 222 + i * 36
        p.rect(34, y - 22, 326, 30, "#ffffff", MUTED, 1, rx=5, step=1)
        p.text(44, y - 2, f"{t}  {d}", 13, INK, anchor="start", step=1)
        p.text(200, y - 2, b, 14, INK, "bold", step=1)
        p.text(290, y - 2, n, 14, RED if n > b else INK, "bold", step=1)
    p.text(198, 352, "plus a free-text note from", 12.5, INK, step=1)
    p.text(198, 372, "the guard or the reviewer", 12.5, INK, step=1)
    p.badge(1, 352, 76, step=1)

    # ---------- 2: code counts ----------
    p.rect(410, 52, 360, 360, "#f2faf3", GREEN, 2, rx=12, step=2)
    p.text(428, 84, "Code counts", 16.5, GREEN, "bold", anchor="start", step=2)
    p.icon("code", 590, 136, 46, step=2)
    p.rect(470, 172, 240, 46, "#ffffff", GREEN, 1.8, rx=8, step=2)
    p.text(590, 201, "people > badges ?", 15, INK, "bold", step=2)
    p.arrow([(530, 220), (490, 262)], None, GREEN, step=2, width=2.2)
    p.arrow([(650, 220), (690, 262)], None, MUTED, step=2, width=2.2)
    p.text(490, 284, "yes", 13, GREEN, "bold", step=2)
    p.text(490, 304, "08:03, 08:10", 13, INK, step=2)
    p.text(690, 284, "no", 13, MUTED, "bold", step=2)
    p.text(690, 304, "08:20 stops", 13, INK, step=2)
    p.text(590, 352, "Counting stays in code:", 13, INK, "bold", step=2)
    p.text(590, 372, "exact, cheap, and easy to audit.", 13, INK, step=2)
    p.badge(2, 744, 76, step=2, color=GREEN)

    # ---------- 3: Converse with a schema ----------
    p.rect(802, 52, 360, 360, "#f6f2fb", PURPLE, 2, rx=12, step=3)
    p.text(820, 84, "Converse with a JSON schema", 16.5, PURPLE, "bold", anchor="start", step=3)
    p.icon("robot", 982, 132, 46, step=3)
    p.text(822, 186, "outputConfig.textFormat", 13.5, PURPLE, "bold", anchor="start", step=3)
    lines = [("label", "tailgating | piggybacking |"), ("", "authorized | unclear"),
             ("holder_aware", "true | false | null"), ("evidence", "words copied from the note")]
    for i, (k, v) in enumerate(lines):
        y = 222 + i * 30
        p.text(830, y, k, 13, INK, "bold", anchor="start", step=3)
        p.text(944, y, v, 12.5, INK, anchor="start", step=3)
    p.text(982, 352, "unclear lets the model say", 12.5, INK, step=3)
    p.text(982, 372, "the note does not tell.", 12.5, INK, step=3)
    p.badge(3, 1136, 76, step=3, color=PURPLE)

    # ---------- 4: model answer ----------
    p.rect(18, 430, 560, 190, "#fbf6ef", ORANGE, 2, rx=12, step=4)
    p.text(36, 462, "The answer has the right shape", 16.5, ORANGE, "bold", anchor="start", step=4)
    p.rect(36, 478, 524, 82, "#ffffff", MUTED, 1.2, rx=6, step=4)
    p.text(50, 502, '{"label": "piggybacking", "holder_aware": true,', 13, INK, anchor="start", step=4)
    p.text(50, 524, ' "evidence": "held the lab door open for a courier"}', 13, INK, anchor="start", step=4)
    p.text(50, 546, "for 08:10", 12, MUTED, italic=True, anchor="start", step=4)
    p.text(298, 594, "Structured outputs fix the shape, not the facts.", 14, ORANGE, "bold", step=4)
    p.badge(4, 552, 454, step=4, color=ORANGE)

    # ---------- 5: check the evidence ----------
    p.rect(602, 430, 560, 190, "#fdf3f2", RED, 2, rx=12, step=5)
    p.text(620, 462, "Check the evidence in code", 16.5, RED, "bold", anchor="start", step=5)
    p.rect(640, 482, 300, 40, "#ffffff", RED, 1.6, rx=8, step=5)
    p.text(790, 507, "Are the evidence words in the note?", 13, INK, "bold", step=5)
    p.icon("check", 662, 568, 26, step=5)
    p.text(682, 573, "yes: log it for a person to confirm", 13, INK, anchor="start", step=5)
    p.icon("cross", 662, 600, 26, step=5)
    p.text(682, 605, "no: a person reviews it first", 13, INK, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=RED)

    # ---------- 6: a person decides ----------
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=6)
    p.text(36, 672, "A person decides and acts", 16.5, INK, "bold", anchor="start", step=6)
    items = [("1", "Piggybacking", "coach, and enforce policy"),
             ("2", "Tailgating", "door hardware and alarms"),
             ("3", "Unclear", "review the video"),
             ("4", "Keep the record", "raw note with the answer")]
    for i, (n, a, b) in enumerate(items):
        x = 40 + i * 282
        p.circle(x + 16, 714, 15, BLUE, BLUE, 1, step=6)
        p.text(x + 16, 719, n, 14, "#ffffff", "bold", step=6)
        p.text(x + 42, 719, a, 14.5, INK, "bold", anchor="start", step=6)
        p.text(x + 42, 746, b, 13, INK, anchor="start", step=6)
    p.badge(6, 1136, 664, step=6)


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch04)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

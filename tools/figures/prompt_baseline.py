import os
"""Prompts as configuration items: hashes compared continuously against the approved baseline.
ch17 variant for the textbook; bk variant pins Bedrock Prompt management versions and checks them on load."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_prompt_baseline": "Prompts as configuration items: a hash baseline notices an edit in minutes, a quarterly review in weeks",
    "bk_prompt_baseline": "Pinning Bedrock prompt versions: a recorded hash, a check on load, and an alert on every change",
}
DESC = {
    "ch17_prompt_baseline": (
        "Six numbered panels. Step 1, a prompt is a configuration item: the system text, the model, the tools, and "
        "the guardrail settings form version 7, approved by the change board with its SHA-256 hash recorded as the "
        "baseline, as NIST SP 800-53 CM-2 and CM-3 describe. Step 2, an unapproved edit appends an instruction in "
        "invisible Unicode tag characters and widens a refund tool; the text looks unchanged on screen, but the hash "
        "differs. Step 3, how long each practice takes to notice an edit made on day 37: a launch test and annual "
        "training never notice, a quarterly review notices after 52 days and about 2.5 million requests, a hash check "
        "every 5 minutes after 3 minutes and 100 requests, and a check when the prompt loads blocks the first request. "
        "Step 4, where to check: on load, failing closed; on a schedule; on change events; with automatic "
        "notification, as CM-3(5), SI-7(1), and SI-7(2) describe. Step 5, hash the whole item in a canonical form and "
        "store the baseline where the prompt's editors cannot write. Step 6, the slower practices keep their own "
        "jobs: reviews check approvals, launch tests check behavior, training teaches the process, and hashes "
        "notice change."),
    "bk_prompt_baseline": (
        "Six numbered panels. Step 1, Bedrock Prompt management turns a draft into version 7 with "
        "CreatePromptVersion, an immutable snapshot, and the application calls Converse with the version ARN as the "
        "model ID. Step 2, the release pipeline hashes the version's default variant, including its template, model, "
        "settings, and tools, and stores the hash where the prompt's editors cannot write. Step 3, a check on load "
        "serves version 7, refuses version 8 because no one approved it, and refuses an edited copy because its hash "
        "differs. Step 4, an EventBridge rule on CloudTrail records of UpdatePrompt, CreatePromptVersion, and "
        "DeletePrompt sends an alert. Step 5, separate who edits prompts from who approves versions. Step 6, the "
        "check on load blocks at once, a five-minute schedule notices in minutes, and a quarterly review in weeks."),
}


def pill(p, x, y, w, h, txt, c, step, size=13, bold=True, fill="#ffffff"):
    p.rect(x, y, w, h, fill, c, 1.6, rx=8, step=step)
    p.text(x + w / 2, y + h / 2 + 5, txt, size, c if bold else INK, "bold" if bold else None, step=step)


def bottom(p, title, items, step=6):
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=step)
    p.text(36, 672, title, 16.5, INK, "bold", anchor="start", step=step)
    for i, (n, a, b) in enumerate(items):
        x = 40 + i * 282
        p.circle(x + 16, 714, 15, BLUE, BLUE, 1, step=step)
        p.text(x + 16, 719, n, 14, "#ffffff", "bold", step=step)
        p.text(x + 42, 719, a, 14.5, INK, "bold", anchor="start", step=step)
        p.text(x + 42, 746, b, 13, INK, anchor="start", step=step)
    p.badge(step, 1136, 664, step=step)


def ch17(p):
    p.rect(18, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 84, "A prompt is a configuration item", 16.5, BLUE, "bold", anchor="start", step=1)
    p.rect(46, 112, 304, 150, "#ffffff", MUTED, 1.2, rx=8, step=1)
    for i, t in enumerate(["system text and examples", "model and settings", "tools and their scopes",
                           "guardrail version"]):
        p.text(62, 140 + i * 32, t, 13, INK, anchor="start", step=1)
    p.text(198, 296, "version 7, approved", 14, BLUE, "bold", step=1)
    pill(p, 70, 312, 256, 36, "SHA-256 baseline: eeb7...", BLUE, 1, 13)
    p.text(198, 380, "NIST SP 800-53 CM-2 and CM-3", 12.5, MUTED, step=1)
    p.badge(1, 352, 76, step=1)

    p.rect(410, 52, 360, 360, "#fdf3f2", RED, 2, rx=12, step=2)
    p.text(428, 84, "An edit no one can see", 16.5, RED, "bold", anchor="start", step=2)
    p.icon("eye", 590, 134, 40, step=2)
    p.text(590, 182, "day 37, 14:02, from the console:", 13, INK, step=2)
    p.text(440, 214, "+ an instruction in invisible", 13, INK, anchor="start", step=2)
    p.text(456, 234, "Unicode tag characters", 13, INK, anchor="start", step=2)
    p.text(440, 262, "+ refund_under_50 becomes", 13, INK, anchor="start", step=2)
    p.text(456, 282, "refund_any_amount", 13, INK, anchor="start", step=2)
    pill(p, 440, 306, 300, 36, "text on screen: looks unchanged", MUTED, 2, 13)
    pill(p, 440, 352, 300, 36, "hash: differs from baseline", RED, 2, 13)
    p.badge(2, 744, 76, step=2, color=RED)

    p.rect(802, 52, 360, 360, "#fbf6ef", ORANGE, 2, rx=12, step=3)
    p.text(820, 84, "Time until someone notices", 16.5, ORANGE, "bold", anchor="start", step=3)
    rows = [("launch test", "never", RED), ("annual training", "never", RED),
            ("quarterly review", "52 days", ORANGE), ("hash every 5 min", "3 min", GREEN),
            ("hash on load", "blocked", GREEN)]
    for i, (a, b, c) in enumerate(rows):
        y = 128 + i * 52
        p.rect(826, y, 312, 40, "#ffffff", c, 1.4, rx=6, step=3)
        p.text(842, y + 25, a, 13.5, INK, anchor="start", step=3)
        p.text(1124, y + 25, b, 14, c, "bold", anchor="end", step=3)
    p.text(982, 400, "2,000 requests an hour", 12.5, MUTED, italic=True, step=3)
    p.badge(3, 1136, 76, step=3, color=ORANGE)

    p.rect(18, 430, 560, 190, "#f2faf3", GREEN, 2, rx=12, step=4)
    p.text(36, 462, "Where to check", 16.5, GREEN, "bold", anchor="start", step=4)
    for i, (a, b) in enumerate([("On load", "refuse to serve a mismatch, CM-3(5)"),
                                ("On a schedule", "every few minutes, SI-7(1)"),
                                ("On change events", "the audit log of every edit"),
                                ("Notify", "page the owner automatically, SI-7(2)")]):
        y = 500 + i * 28
        p.icon("check", 52, y - 5, 20, step=4)
        p.text(72, y, a, 13.5, GREEN, "bold", anchor="start", step=4)
        p.text(214, y, b, 13, INK, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=GREEN)

    p.rect(602, 430, 560, 190, "#f6f2fb", PURPLE, 2, rx=12, step=5)
    p.text(620, 462, "Hash the whole item, keep the baseline apart", 16.5, PURPLE, "bold", anchor="start", step=5)
    p.icon("lock", 650, 530, 42, step=5)
    for i, t in enumerate(["canonical JSON of text, examples, tools, model, settings",
                           "exact bytes, so invisible characters count",
                           "baseline written only by the release pipeline",
                           "editors of the prompt cannot change the baseline"]):
        p.text(686, 500 + i * 26, t, 13, INK, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=PURPLE)

    bottom(p, "The slower practices keep their own jobs",
           [("1", "Quarterly review", "are approvals right?"),
            ("2", "Launch tests", "does v7 behave?"),
            ("3", "Training", "do people follow it?"),
            ("4", "Hash baseline", "did anything change?")])


def bk(p):
    p.rect(18, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 84, "Prompt management versions", 16.5, BLUE, "bold", anchor="start", step=1)
    pill(p, 60, 108, 276, 38, "draft (editable)", MUTED, 1, 14)
    p.arrow([(198, 148), (198, 200)], None, BLUE, step=1, width=2.2)
    p.text(212, 180, "CreatePromptVersion", 13, BLUE, "bold", anchor="start", step=1)
    pill(p, 60, 202, 276, 38, "version 7 (immutable snapshot)", BLUE, 1, 14)
    p.arrow([(198, 242), (198, 274)], None, BLUE, step=1, width=2.2)
    p.text(198, 298, "Converse(modelId=", 13, INK, step=1)
    p.text(198, 318, "...:prompt/PROMPT12345:7)", 13, INK, "bold", step=1)
    p.text(198, 366, "Pin the version ARN, never the draft.", 13, BLUE, "bold", step=1)
    p.badge(1, 352, 76, step=1)

    p.rect(410, 52, 360, 360, "#f6f2fb", PURPLE, 2, rx=12, step=2)
    p.text(428, 84, "Approval records the hash", 16.5, PURPLE, "bold", anchor="start", step=2)
    p.icon("code", 590, 134, 42, step=2)
    p.text(590, 184, "SHA-256 of the default variant:", 13, INK, step=2)
    for i, t in enumerate(["template and system text", "model ID and inference settings", "tool configuration"]):
        p.text(462, 214 + i * 24, t, 13, INK, anchor="start", step=2)
    pill(p, 450, 300, 280, 38, "stored where editors cannot write", PURPLE, 2, 13)
    p.text(590, 372, "for example, another account", 12.5, MUTED, step=2)
    p.badge(2, 744, 76, step=2, color=PURPLE)

    p.rect(802, 52, 360, 360, "#f2faf3", GREEN, 2, rx=12, step=3)
    p.text(820, 84, "Check on load, fail closed", 16.5, GREEN, "bold", anchor="start", step=3)
    cases = [("version 7, as approved", "serve", GREEN), ("version 8, not reviewed", "refuse", RED),
             ("edited copy of version 7", "refuse", RED)]
    for i, (a, b, c) in enumerate(cases):
        y = 122 + i * 74
        p.rect(826, y, 312, 56, "#ffffff", c, 1.6, rx=8, step=3)
        p.text(842, y + 34, a, 13.5, INK, anchor="start", step=3)
        p.text(1124, y + 34, b, 14.5, c, "bold", anchor="end", step=3)
    p.text(982, 372, "A refusal also pages the owner.", 13, INK, step=3)
    p.badge(3, 1136, 76, step=3, color=GREEN)

    p.rect(18, 430, 560, 190, "#fbf6ef", ORANGE, 2, rx=12, step=4)
    p.text(36, 462, "Alert on every change", 16.5, ORANGE, "bold", anchor="start", step=4)
    p.icon("logbook", 70, 530, 42, step=4)
    for i, t in enumerate(["CloudTrail records every Prompt management call",
                           "EventBridge rule: eventSource bedrock.amazonaws.com,",
                           "eventName UpdatePrompt, CreatePromptVersion, DeletePrompt",
                           "Delivery is best effort, so keep the check on load too"]):
        p.text(106, 500 + i * 26, t, 13, INK, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=ORANGE)

    p.rect(602, 430, 560, 190, "#fdf3f2", RED, 2, rx=12, step=5)
    p.text(620, 462, "Separate editing from approving", 16.5, RED, "bold", anchor="start", step=5)
    p.icon("group", 650, 530, 42, step=5)
    for i, t in enumerate(["Prompt authors may edit drafts and test them",
                           "Only the release pipeline creates versions, records",
                           "hashes, and changes the ARN that the app pins",
                           "Changes go through review, as for code"]):
        p.text(686, 500 + i * 26, t, 13, INK, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=RED)

    bottom(p, "How fast each control notices an unapproved change",
           [("1", "Check on load", "blocks the first request"),
            ("2", "Five-minute schedule", "minutes"),
            ("3", "Event rule", "minutes, best effort"),
            ("4", "Quarterly review", "weeks")])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch17)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

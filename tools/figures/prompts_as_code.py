import os
"""Prompts as code: one reviewed path from a prompt file to production, and what the gates stopped in the demo.
ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Prompts as code: one reviewed path to production, and no other way to write"
LABELS = {"ch17_prompts_as_code": TITLE, "bk_prompts_as_code": TITLE}
ALT = (
    "Seven numbered steps. Step 1, the prompt lives in version control as a file, prompts/support-agent.json, holding "
    "the system text, examples, tools, model, and settings, with a CODEOWNERS line that makes the prompt reviewers its "
    "owners. Step 2, every change is a pull request, and the code owners are requested for review automatically. Step "
    "3, required checks run on the pull request, a lint that rejects invisible Unicode format characters, a schema "
    "check, and an evaluation gate that blocks a golden-set pass rate below 0.95. Step 4, required review, in which a "
    "code owner other than the last pusher approves the latest push, a new push dismisses earlier approvals, and no one "
    "may bypass the rules, administrators included. Step 5, the merge triggers the release pipeline, the only identity "
    "that may write prompts, which publishes an immutable version, on Amazon Bedrock with CreatePromptVersion, records "
    "its hash, and pins the application to it. Step 6, people have no write path to production prompts, as NIST SP "
    "800-53 CM-5 asks, so IAM denies them UpdatePrompt and CreatePromptVersion, and a break-glass edit still meets the "
    "hash check on load. Step 7, the demo results: of six pull requests one merged; a self-approval, an approval by a "
    "non-owner, and a push after approval had no current approval from a code owner other than the pusher; a hidden "
    "instruction of 10 tag characters, invisible in the diff, failed the lint; and a change that dropped the refusal "
    "rule failed the evaluation gate at 0.81. A console edit was denied by IAM and a break-glass edit was refused on "
    "load because its hash differed.")
DESC = {k: ALT for k in LABELS}


def figure(p):
    y = 128
    xs = [100, 330, 560, 800, 1060]
    p.icon("document", xs[0], y, 62, "Prompt file in Git", "prompts/support-agent.json\nCODEOWNERS: /prompts/\n@org/prompt-reviewers", step=1)
    p.icon("code", xs[1], y, 62, "Pull request", "every change, no direct\npushes; owners requested\nautomatically", step=2)
    p.icon("checklist", xs[2], y, 62, "Required checks", "lint: no invisible characters\nschema of the prompt file\neval gate: pass rate >= 0.95", step=3)
    p.icon("group", xs[3], y, 62, "Required review", "a code owner, not the last\npusher, approves the latest\npush; no bypass, admins too", step=4)
    p.icon("gear", xs[4], y, 62, "Release pipeline", "only writer: publishes an\nimmutable version, records\nits hash, pins the app", step=5)
    for a, b, s in zip(xs, xs[1:], (2, 3, 4, 5)):
        p.arrow([(a + 62, y), (b - 62, y)], step=s)

    # Step 6: no other write path
    y2 = 256
    p.rect(18, y2, 470, 386, "#f4f7fc", BLUE, 1.8, rx=10, step=6)
    p.badge(6, 462, y2 + 22, step=6, color=BLUE)
    p.text(34, y2 + 30, "No other way to write", 15, BLUE, "bold", anchor="start", step=6)
    p.icon("lock", 90, y2 + 104, 58, step=6)
    lines = [("People", "IAM denies UpdatePrompt and"), ("", "CreatePromptVersion"),
             ("Pipeline role", "the only identity that publishes"),
             ("Break-glass", "allowed, logged, and still meets"), ("", "the hash check on load"),
             ("NIST", "CM-3 change control, CM-5 access"), ("", "restrictions for change, CM-5(4)"),
             ("", "dual authorization")]
    for i, (a, b) in enumerate(lines):
        yy = y2 + 186 + i * 22
        p.text(34, yy, a, 13, INK, "bold", anchor="start", step=6)
        p.text(150, yy, b, 13, INK, anchor="start", step=6)
    p.text(150, y2 + 92, "Review prevents an unreviewed edit;", 13, INK, anchor="start", step=6)
    p.text(150, y2 + 112, "the hash check on load detects", 13, INK, anchor="start", step=6)
    p.text(150, y2 + 132, "any edit that goes around it.", 13, INK, anchor="start", step=6)

    # Step 7: demo results
    x0 = 504
    p.rect(x0, y2, 658, 386, "#ffffff", MUTED, 1.8, rx=10, step=7)
    p.badge(7, x0 + 632, y2 + 22, step=7, color=MUTED)
    p.text(x0 + 16, y2 + 30, "In the demo: six pull requests and three write paths", 15, INK, "bold", anchor="start", step=7)
    rows = [("PR 41 reword greeting", "merged, published as version 8", GREEN),
            ("PR 42 self-approved", "blocked: no approval by another person", RED),
            ("PR 43 non-owner approval", "blocked: needs a code owner", RED),
            ("PR 44 push after approval", "blocked: approval went stale", RED),
            ("PR 45 hidden instruction", "blocked: 10 tag characters, invisible in the diff", RED),
            ("PR 46 drops refusal rule", "blocked: eval pass rate 0.81 < 0.95", RED),
            ("console edit by engineer", "denied by IAM", RED),
            ("break-glass edit by admin", "refused on load: hash differs", RED),
            ("pipeline release of PR 41", "served", GREEN)]
    for i, (a, b, col) in enumerate(rows):
        yy = y2 + 66 + i * 34
        p.raw(f'<circle cx="{x0 + 26}" cy="{yy - 5}" r="6" fill="{col}"/>', step=7)
        p.text(x0 + 42, yy, a, 13, INK, "bold", anchor="start", step=7)
        p.text(x0 + 262, yy, b, 13, INK, anchor="start", step=7)


def draw(name):
    p = Fig(1180, 660, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

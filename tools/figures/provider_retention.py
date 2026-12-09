import os
"""Provider retention and human abuse review as a data exposure path: the path, three questions, the exposure,
and what four providers state (December 2026). ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Retained prompts and human abuse review: ask how long, who reviews, and whether you can be exempt"
LABELS = {"ch17_provider_retention": TITLE, "bk_provider_retention": TITLE}
ALT = (
    "Four numbered steps. Step 1, the path of a prompt. The user's prompt passes through your application to the "
    "provider's endpoint, which returns the answer and may keep a copy in an abuse monitoring log; an automated "
    "classifier scans the log, and flagged prompts can reach a human reviewer. Step 2, three questions to ask. How "
    "long are all prompts kept, and how long are flagged ones kept? Who reviews, whether automated systems, the "
    "provider's staff, the cloud host or the model maker, in which region, and with what access controls? Can you be "
    "exempt, through zero data retention or modified abuse monitoring, and which models exclude the exemption? Step 3, "
    "the exposure for one assistant at 200,000 requests a day, where zero retention keeps nothing, a 30-day log keeps "
    "6,000,000 prompts at rest, 180,000 of them with personal data, and keeping flagged prompts for 2 years holds "
    "292,000 of them instead of 12,000. Step 4, what four providers state in December 2026. On Amazon Bedrock, mode "
    "none keeps nothing, models that require aws_review, the Claude Fable 5 family, keep prompts up to 30 days for "
    "review by AWS inside the AWS boundary and not by the model maker, and those models are unavailable under mode "
    "none. On Microsoft Foundry, flagged content is stored with no period stated, authorized Microsoft employees review "
    "it through secure workstations with just-in-time approval, EEA employees for EEA deployments, and modified abuse "
    "monitoring is by approval and will not be offered for models released on or after November 1, 2026. The OpenAI "
    "API keeps abuse monitoring logs up to 30 days, with modified abuse monitoring or zero data retention by approval. "
    "The Anthropic API deletes inputs and outputs within 30 days, keeps flagged ones up to 2 years and classification "
    "scores up to 7 years, and offers zero data retention by agreement, but for Covered Models such as Fable only to "
    "customers it notifies as eligible while it rolls out Enterprise Frontier Safeguards, which keep monitoring data in "
    "the customer's own cloud and send flags to the customer's own staff.")
DESC = {k: ALT for k in LABELS}


def figure(p):
    y = 118
    pts = [(80, "user-laptop", "User", "prompt with\npersonal data"),
           (270, "gear", "Your app", "calls the model"),
           (470, "cloud", "Provider endpoint", "returns the answer"),
           (680, "logbook", "Abuse log", "how long is it kept?"),
           (880, "robot", "Classifier", "flags some prompts"),
           (1080, "user", "Human reviewer", "who, where, how?")]
    for x, ic, lab, sub in pts:
        p.icon(ic, x, y, 58, lab, sub, step=1)
    for (a, *_), (b, *_) in zip(pts, pts[1:]):
        p.arrow([(a + 52, y), (b - 52, y)], step=1, color=INK if b <= 470 else RED)
    p.text(575, y - 14, "copy kept", 12.5, RED, "bold", step=1)

    y2, h2 = 236, 206
    p.rect(18, y2, 566, h2, "#f4f7fc", BLUE, 1.8, rx=10, step=2)
    p.badge(2, 558, y2 + 22, step=2, color=BLUE)
    p.text(34, y2 + 30, "Ask three questions", 15, BLUE, "bold", anchor="start", step=2)
    qs = [("How long?", "all prompts, and flagged prompts, which are often kept longer"),
          ("Who reviews?", "automated only, or people; provider, cloud host, or model maker;"),
          ("", "in which region; through what access controls"),
          ("Exempt?", "zero data retention or modified abuse monitoring; eligibility;"),
          ("", "and which models refuse the exemption")]
    for i, (a, b) in enumerate(qs):
        yy = y2 + 64 + i * 26
        p.text(34, yy, a, 13.5, INK, "bold", anchor="start", step=2)
        p.text(144, yy, b, 13, INK, anchor="start", step=2)

    p.rect(596, y2, 566, h2, "#fdf3f2", RED, 1.8, rx=10, step=3)
    p.badge(3, 1136, y2 + 22, step=3, color=RED)
    p.text(612, y2 + 30, "Exposure for one assistant, 200,000 requests a day", 15, RED, "bold", anchor="start", step=3)
    rows = [("zero data retention", "0 prompts at rest"),
            ("30-day abuse log", "6,000,000 at rest, 180,000 with personal data"),
            ("flagged kept 2 years", "292,000 flagged prompts instead of 12,000")]
    for i, (a, b) in enumerate(rows):
        yy = y2 + 64 + i * 28
        p.text(612, yy, a, 13.5, INK, "bold", anchor="start", step=3)
        p.text(790, yy, b, 13, INK, anchor="start", step=3)
    p.text(612, y2 + 162, "The pages reviewed list no separate price for these settings;", 13, INK, anchor="start", step=3)
    p.text(612, y2 + 182, "what the choice changes is how much data someone else holds.", 13, INK, anchor="start", step=3)

    y3, h3 = 458, 232
    p.rect(18, y3, 1144, h3, "#ffffff", MUTED, 1.8, rx=10, step=4)
    p.badge(4, 1136, y3 + 22, step=4, color=MUTED)
    p.text(34, y3 + 30, "What four providers state, December 2026 (re-read at every renewal)", 15, INK, "bold", anchor="start", step=4)
    cols = [34, 210, 520, 850]
    for x, h in zip(cols, ["Provider", "How long", "Who reviews", "Exemption"]):
        p.text(x, y3 + 60, h, 13, MUTED, "bold", anchor="start", step=4)
    table = [
        ("Amazon Bedrock", ["mode none: nothing kept", "aws_review (Fable 5 family): up to 30 days"],
         ["AWS, inside the AWS boundary;", "not the model maker"], ["set mode none; models needing", "aws_review are then unavailable"]),
        ("Microsoft Foundry", ["flagged content stored;", "period not stated"],
         ["Microsoft staff via secure", "workstations, just-in-time access"], ["modified abuse monitoring by approval;", "not for models from Nov 1, 2026"]),
        ("OpenAI API", ["abuse logs up to 30 days", ""], ["OpenAI", ""], ["modified abuse monitoring or", "zero data retention, by approval"]),
        ("Anthropic API", ["deleted within 30 days; flagged 2 years,", "classifier scores 7 years"],
         ["automated flagging; Frontier Safeguards", "send flags to your own staff"], ["zero retention by agreement; for Fable only", "if notified eligible, pending Frontier Safeguards"]),
    ]
    for i, (prov, a, b, c) in enumerate(table):
        yy = y3 + 88 + i * 36
        p.text(cols[0], yy, prov, 13, INK, "bold", anchor="start", step=4)
        for x, cell in zip(cols[1:], (a, b, c)):
            p.text(x, yy, cell[0], 12.5, INK, anchor="start", step=4)
            if cell[1]:
                p.text(x, yy + 15, cell[1], 12.5, INK, anchor="start", step=4)


def draw(name):
    p = Fig(1180, 706, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

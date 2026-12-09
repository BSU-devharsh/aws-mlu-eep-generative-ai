import os
"""A chatbot's word is the company's word: Moffatt v. Air Canada, prompts as guidance, hybrid rules, and expected
variation. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "A chatbot's word is the company's word: enforce the limits outside the model, and expect variation"
LABELS = {"ch17_chatbot_reliability": TITLE, "bk_chatbot_reliability": TITLE}
ALT = (
    "Four numbered panels. Step 1, Moffatt v. Air Canada, decided by the British Columbia Civil Resolution Tribunal "
    "on February 14, 2024, in which the airline's chatbot said a bereavement fare could be claimed after travel while "
    "the linked policy page said it could not, the tribunal rejected the argument that the chatbot was a separate "
    "legal entity, found negligent misrepresentation because the airline did not take reasonable care that its "
    "chatbot was accurate, and awarded 650.88 Canadian dollars in damages plus interest and fees. Step 2, a prompt is "
    "guidance, so in the demo a system prompt telling the model to follow the refund policy still let 65 of 2,000 "
    "conversations at temperature 1.0 and 27 at temperature 0.2 promise refunds the policy does not allow, and OWASP "
    "says a system prompt should not be used as a security control. Step 3, a hybrid design lets an explicit rule "
    "decide eligibility, the model phrase the answer, and a validator check it, which gave 0 wrong promises, with "
    "grounding in the current policy, scope limits, and human review for commitments. Step 4, variation is expected "
    "from sampling, version changes, and context, so diagnose from logs of the version, temperature, prompt, and "
    "retrieved context, then pin the version, lower the temperature, and standardize the prompt, which cut six "
    "phrasings to one in the demo, while batching can still vary output at temperature 0, and none of this calls for "
    "an incident response or retraining.")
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
    y, h = 54, 228
    panel(p, 18, y, 566, h, "Moffatt v. Air Canada, 2024 BCCRT 149", RED, "#fdf3f2", 1)
    lines(p, 34, y + 62, ["Chatbot: claim the bereavement fare after travel.",
                          "Linked policy page: not after travel.",
                          "Airline: the chatbot is a separate legal entity.",
                          "*Tribunal (Feb 14, 2024): no; the airline did not take",
                          "*reasonable care that its chatbot was accurate.",
                          "Negligent misrepresentation: C$650.88 plus interest and fees.",
                          "!Correct text elsewhere on the site did not shift the blame."], 1)

    panel(p, 596, y, 566, h, "A prompt is guidance, not a control", ORANGE, "#fbf6ef", 2)
    lines(p, 612, y + 62, ["System prompt: follow the refund policy.",
                           "!Demo: 65 of 2,000 wrong refund promises at temperature 1.0,",
                           "!and 27 at temperature 0.2, from sampling and injected asks.",
                           "OWASP LLM07:2025: a system prompt should not be used",
                           "as a security control; enforce controls outside the model.",
                           "Permissions, isolation, validators, and approvals",
                           "apply whatever the model writes."], 2)

    y2, h2 = 296, 246
    panel(p, 18, y2, 566, h2, "Hybrid: the rule decides, the model phrases", GREEN, "#f1f8f1", 3)
    p.icon("checklist", 90, y2 + 110, 52, "rule", "eligibility", step=3)
    p.icon("robot", 250, y2 + 110, 52, "model", "wording", step=3)
    p.icon("shield", 410, y2 + 110, 52, "validator", "match or override", step=3)
    p.arrow([(118, y2 + 110), (222, y2 + 110)], step=3)
    p.arrow([(278, y2 + 110), (382, y2 + 110)], step=3)
    lines(p, 34, y2 + 192, ["+Demo: 0 wrong promises at either temperature.",
                            "Also: ground in the current policy, limit scope, review commitments."], 3)

    panel(p, 596, y2, 566, h2, "Variation is expected: diagnose, then pin", BLUE, "#f4f7fc", 4)
    lines(p, 612, y2 + 62, ["Sources: sampling, version changes, context differences.",
                            "Logs tell which: version, temperature, prompt, retrieved text.",
                            "Demo: model-v1 to v2 changed the usual phrasing;",
                            "+pin the version, temperature 0, one template: 6 phrasings to 1.",
                            "Batching can still vary output at temperature 0.",
                            "!Not a compromise; no incident response, no retraining."], 4)


def draw(name):
    p = Fig(1180, 558, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

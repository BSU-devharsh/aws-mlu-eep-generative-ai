import os
"""A guardrail is one layer: why an external guardrail helps, measuring it on your own traffic, defense in depth past
the filter, and assessing the joins (OWASP ASI01, ASI04, ASI07, ASI08). ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "A guardrail is one layer: measure it on your own traffic, defend past it, and assess the joins"
LABELS = {"ch17_guardrail_layers": TITLE, "bk_guardrail_layers": TITLE}
ALT = (
    "Four numbered panels. Step 1, an external guardrail sits between the user and the model as a separate layer that "
    "a jailbreak must also defeat, independent of the model's training, while more refusal examples help only after "
    "retraining and prompt or temperature changes do not stop a technique that already defeats refusal training. "
    "Step 2, measuring the guardrail on your own traffic, where a keyword list missed 33 percent of attacks because "
    "they were paraphrased, blocked every one of 60 security team prompts that quoted attack strings, and missed "
    "every zero-width, homoglyph, and base64 evasion, while normalization caught the first two and still missed "
    "base64, and research on six guardrails reported evasion success of up to 100 percent in some cases, so size, "
    "certification, and keyword lists do not show that a guardrail works. Step 3, defense in depth past the filter, "
    "where 120 attacks that passed the guardrail fell to 92 with least privilege, 34 with output validation by "
    "consumers, and 13 with approval, the rest going through a legacy tool that builds SQL as text and refunds under "
    "an auto-approve limit, and containing untrusted content by design removes the path. Step 4, assessing the whole "
    "system at its joins, where a model-only test examined none of seven joins and the system review found five, "
    "retrieved text reaching the planner (ASI01), an unpinned third-party tool server (ASI04), unauthenticated "
    "messages between agents (ASI07), one agent's output driving a refund API (ASI08), and an approval that the API "
    "path skips.")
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
    y, h = 54, 246
    panel(p, 18, y, 566, h, "An external guardrail is a separate layer", PURPLE, "#f6f2fb", 1)
    xs = [110, 300, 490]
    for x, (ic, lab, sub) in zip(xs, [("attacker", "jailbreak", "known technique"), ("shield", "guardrail", "own rules"),
                                      ("robot", "model", "refusal training")]):
        p.icon(ic, x, y + 82, 46, lab, sub, step=1, label_size=13)
    for a, b in zip(xs, xs[1:]):
        p.arrow([(a + 30, y + 82), (b - 30, y + 82)], step=1)
    lines(p, 34, y + 166, ["*The jailbreak must beat both, and the guardrail does not",
                           "*depend on how the model was trained.",
                           "More refusal examples help after retraining, not today.",
                           "!Prompt and temperature changes do not stop a working technique."], 1)

    panel(p, 596, y, 566, h, "Measure it on your own traffic", BLUE, "#f4f7fc", 2)
    lines(p, 612, y + 62, ["Demo, keyword list then normalizing guardrail:",
                           "!Missed attacks: 33% and 33% (paraphrases)",
                           "!Blocked security team prompts: 100% and 100%",
                           "Missed zero-width and homoglyph: 100% and 0%",
                           "!Missed base64: 100% and 100%",
                           "Research: six guardrails, evasion up to 100% in some cases.",
                           "*Size, certification, and keyword lists do not show it works;",
                           "*misses, false positives, and evasion tests do."], 2)

    y2, h2 = 312, 246
    panel(p, 18, y2, 566, h2, "Defense in depth continues past the filter", ORANGE, "#fbf6ef", 3)
    bars = [("passed the guardrail", 120, RED), ("+ least privilege", 92, ORANGE),
            ("+ consumers validate", 34, ORANGE), ("+ approval", 13, GREEN)]
    bx0, bw = 210, 330
    for i, (lab, v, col) in enumerate(bars):
        yy = y2 + 52 + i * 30
        p.text(bx0 - 10, yy + 14, lab, 12, INK, "bold", anchor="end", step=3)
        p.rect(bx0, yy, bw * v / 120, 20, col, col, 1, rx=4, step=3)
        p.text(bx0 + bw * v / 120 + 8, yy + 15, str(v), 12, INK, "bold", anchor="start", step=3)
    lines(p, 34, y2 + 192, ["!Left: a legacy tool builds SQL as text; small refunds auto-approve.",
                            "*Each consumer validates its input; no single filter is complete.",
                            "+Plan-then-execute or a quarantined reader removes the path."], 3)

    panel(p, 596, y2, 566, h2, "Assess the whole system, at the joins", RED, "#fdf3f2", 4)
    lines(p, 612, y2 + 62, ["Model-only test: 0 of 7 joins examined. Whole system: 5 findings.",
                            "!ASI01: retrieved text reaches the planner unchecked",
                            "!ASI04: third-party tool server, unpinned and unsigned",
                            "!ASI07: agent-to-agent messages unauthenticated",
                            "!ASI08: one agent's output drives the refund API",
                            "!Approval enforced in the UI only; the API path skips it",
                            "+OK: output host allow-list; schema-checked tool arguments",
                            "*For each join: what crosses it, and who checks it."], 4)


def draw(name):
    p = Fig(1180, 576, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

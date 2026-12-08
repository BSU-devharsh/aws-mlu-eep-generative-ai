import os
"""Model extraction versus model inversion: one prediction API, two different things taken.
ch17 variant for the textbook; bk variant maps the two attacks onto a Bedrock application."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_extract_invert": "Extraction takes the function, inversion takes the data, through the same prediction API",
    "bk_extract_invert": "Extraction and inversion on Bedrock: which model each attack reaches, and the controls for each",
}
DESC = {
    "ch17_extract_invert": (
        "Six numbered panels. Step 1, one door: both attacks need only a prediction API, and MITRE ATLAS files "
        "them as AML.T0024.002 Extract AI Model and AML.T0024.001 Invert AI Model. Step 2, extraction takes the "
        "function: queries go in, answers come out, and the attacker solves for the parameters or trains a copy; "
        "with scores, d plus 1 queries pin down a logistic regression, and with labels only about 2,050 queries "
        "were needed on average. Step 3, inversion takes the data: the attacker searches for the input the model "
        "is most confident about, infers a missing attribute, or, for language models, recovers memorized text. "
        "Step 4, one leads to the other: a stolen copy gives white-box access, so inversion and evasion run "
        "offline. Step 5, coarse scores hurt inversion more than extraction: in the demos, rounding to 0.05 "
        "stopped the face inversion until the attacker took larger steps, while scores rounded to two places "
        "still gave a copy that agreed on 99.75 percent of inputs. Step 6, the defenses differ: labels, quotas, "
        "and verified identities against extraction; coarse scores, clean and deduplicated training data, "
        "differential privacy, and output filters against inversion."),
    "bk_extract_invert": (
        "Six numbered panels. Step 1, two attacks through one API: extraction copies what the model does, and "
        "inversion recovers what it learned from. Step 2, which model each reaches: a foundation model you only "
        "prompt was not trained on your records, because Bedrock does not use prompts and completions to train "
        "models, while a model you customize is a private copy trained on your records, so inversion can reach "
        "them. Step 3, before tuning: de-identify, deduplicate, since a sequence seen 10 times was generated "
        "about 1,000 times more often than one seen once, and plant canaries. Step 4, after tuning: prompt with "
        "each canary's prefix and do not deploy if any secret comes back. Step 5, at run time: Guardrails "
        "sensitive information filters block or mask personal data and custom patterns in responses, and "
        "callers get no log probabilities. Step 6, the controls side by side."),
}


def panel(p, x, y, w, h, title, color, fill, n, step):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=step)
    p.text(x + 18, y + 32, title, 16.5, color, "bold", anchor="start", step=step)
    p.badge(n, x + w - 26, y + 24, step=step, color=color)


def pill(p, x, y, w, h, txt, c, step, size=13):
    p.rect(x, y, w, h, "#ffffff", c, 1.6, rx=8, step=step)
    p.text(x + w / 2, y + h / 2 + 5, txt, size, c, "bold", step=step)


def lines(p, x, y, items, step, size=13, gap=24, color=INK):
    for i, t in enumerate(items):
        p.text(x, y + i * gap, t, size, color, anchor="start", step=step)


def bottom(p, title, left, right, step=6):
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=step)
    p.text(36, 672, title, 16.5, INK, "bold", anchor="start", step=step)
    p.text(46, 706, "Against extraction", 14.5, BLUE, "bold", anchor="start", step=step)
    p.text(600, 706, "Against inversion", 14.5, PURPLE, "bold", anchor="start", step=step)
    lines(p, 46, 734, left, step, 13, 24)
    lines(p, 600, 734, right, step, 13, 24)
    p.badge(step, 1136, 664, step=step)


def ch17(p):
    panel(p, 18, 52, 360, 360, "One door: a prediction API", INK, "#f7f7f9", 1, 1)
    p.icon("attacker", 80, 160, 52, step=1)
    p.arrow([(112, 160), (226, 160)], "queries", INK, step=1, width=2)
    p.icon("robot", 268, 160, 56, step=1)
    p.arrow([(226, 196), (112, 196)], "answers", INK, step=1, width=2, label_dy=20)
    p.text(198, 272, "MITRE ATLAS AML.T0024:", 13.5, INK, "bold", step=1)
    p.text(198, 298, ".002 Extract AI Model", 13.5, BLUE, "bold", step=1)
    p.text(198, 322, ".001 Invert AI Model", 13.5, PURPLE, "bold", step=1)
    p.text(198, 346, ".000 Infer Training Data Membership", 13, MUTED, step=1)

    panel(p, 410, 52, 360, 360, "Extraction takes the function", BLUE, "#f4f7fc", 2, 2)
    for i, t in enumerate(["collect answers", "solve or train", "a working copy"]):
        pill(p, 450, 108 + i * 64, 280, 40, t, BLUE, 2, 14)
        if i < 2:
            p.arrow([(590, 150 + i * 64), (590, 170 + i * 64)], None, BLUE, step=2, width=2)
    lines(p, 432, 318, ["with scores: d + 1 queries fix a", "logistic regression (Tramèr, 2016)",
                        "labels only: about 2,050 queries"], 2, 12.5, 22)

    panel(p, 802, 52, 360, 360, "Inversion takes the data", PURPLE, "#f6f2fb", 3, 3)
    for i, (a, b) in enumerate([("a typical input", "the face the model links to a name"),
                                ("a missing attribute", "a genetic marker from a dosing model"),
                                ("memorized text", "training examples, word for word")]):
        y = 104 + i * 74
        p.rect(826, y, 312, 60, "#ffffff", PURPLE, 1.4, rx=8, step=3)
        p.text(842, y + 25, a, 14, PURPLE, "bold", anchor="start", step=3)
        p.text(842, y + 47, b, 12.5, INK, anchor="start", step=3)
    p.text(982, 348, "Fredrikson 2014 and 2015;", 12.5, MUTED, step=3)
    p.text(982, 370, "Nasr 2023: 10,000+ examples for $200", 12.5, MUTED, step=3)

    panel(p, 18, 430, 560, 190, "One leads to the other", ORANGE, "#fbf6ef", 4, 4)
    pill(p, 40, 502, 150, 40, "steal a copy", ORANGE, 4, 14)
    p.arrow([(192, 522), (232, 522)], None, ORANGE, step=4, width=2)
    pill(p, 234, 502, 150, 40, "white-box", ORANGE, 4, 14)
    p.arrow([(386, 522), (426, 522)], None, ORANGE, step=4, width=2)
    pill(p, 428, 486, 132, 34, "invert", PURPLE, 4, 13.5)
    pill(p, 428, 526, 132, 34, "evade", RED, 4, 13.5)
    p.text(298, 586, "offline, with few queries to the real service", 13, INK, step=4)

    panel(p, 602, 430, 560, 190, "Coarse scores hurt inversion more", GREEN, "#f2faf3", 5, 5)
    p.text(624, 494, "Inversion demo (match to true face)", 13, PURPLE, "bold", anchor="start", step=5)
    lines(p, 624, 518, ["full scores 0.73, rounded to 0.05: stopped,",
                        "until 4x larger steps reached 0.49"], 5, 13, 22)
    p.text(624, 576, "Extraction demo (agreement with the model)", 13, BLUE, "bold", anchor="start", step=5)
    p.text(624, 600, "scores rounded to 2 places: 99.75%", 13, INK, anchor="start", step=5)

    bottom(p, "The defenses differ, and so do the harms",
           ["labels, not scores; quotas per verified identity", "watch query patterns; harm: IP and security"],
           ["coarse or no scores; deduplicated, de-identified data", "differential privacy, output filters; harm: privacy"])


def bk(p):
    panel(p, 18, 52, 360, 360, "Two attacks, one API", INK, "#f7f7f9", 1, 1)
    p.icon("attacker", 74, 150, 50, step=1)
    p.arrow([(104, 150), (222, 150)], "queries", INK, step=1, width=2)
    p.icon("robot", 262, 150, 54, step=1)
    pill(p, 44, 232, 308, 44, "extraction: what the model does", BLUE, 1, 13.5)
    pill(p, 44, 292, 308, 44, "inversion: what it learned from", PURPLE, 1, 13.5)
    p.text(198, 372, "Different targets, different controls.", 13, INK, "bold", step=1)

    panel(p, 410, 52, 360, 360, "Which model each reaches", BLUE, "#f4f7fc", 2, 2)
    p.rect(432, 106, 316, 120, "#ffffff", MUTED, 1.4, rx=8, step=2)
    p.text(446, 132, "Foundation model you only prompt", 13.5, INK, "bold", anchor="start", step=2)
    lines(p, 446, 158, ["not trained on your records; Bedrock", "does not use prompts or completions",
                        "to train models"], 2, 12.5, 22)
    p.rect(432, 242, 316, 120, "#ffffff", PURPLE, 1.6, rx=8, step=2)
    p.text(446, 268, "Model you customize", 13.5, PURPLE, "bold", anchor="start", step=2)
    lines(p, 446, 294, ["a private copy trained on your records,", "so inversion can reach them through",
                        "anyone who can query it"], 2, 12.5, 22)

    panel(p, 802, 52, 360, 360, "Before tuning", GREEN, "#f2faf3", 3, 3)
    for i, (a, b) in enumerate([("de-identify", "keep out what the model does not need"),
                                ("deduplicate", "seen 10 times, generated about 1,000x more"),
                                ("plant canaries", "random secrets, listed apart")]):
        y = 104 + i * 80
        p.icon("check", 834, y + 16, 22, step=3)
        p.text(856, y + 22, a, 14, GREEN, "bold", anchor="start", step=3)
        p.text(856, y + 46, b, 12.5, INK, anchor="start", step=3)
    p.text(982, 380, "Kandpal and colleagues, ICML 2022", 12, MUTED, step=3)

    panel(p, 18, 430, 560, 190, "After tuning: the canary test", ORANGE, "#fbf6ef", 4, 4)
    p.icon("search", 70, 528, 42, step=4)
    lines(p, 106, 492, ["prompt with each canary's prefix", "compare the completion with its secret",
                        "any secret returned: do not deploy", "(Carlini and colleagues, USENIX Security 2019)"],
          4, 13, 26)

    panel(p, 602, 430, 560, 190, "At run time", RED, "#fdf3f2", 5, 5)
    p.icon("shield", 652, 528, 42, step=5)
    lines(p, 688, 492, ["Guardrails sensitive information filters:", "built-in PII types and custom regex,",
                        "BLOCK or ANONYMIZE in responses", "no log probabilities or scores to callers"],
          5, 13, 26)

    bottom(p, "The controls side by side",
           ["labels, not scores; quotas per verified key", "terms of use; watch for scraping patterns"],
           ["clean, deduplicated tuning data; canary test", "output filters on every response"])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch17)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

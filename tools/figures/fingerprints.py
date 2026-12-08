import os
"""Model fingerprints: planted prompt-answer pairs, weight invariants, and black-box identification.
ch17 variant for the textbook; bk variant for a model you import into Bedrock and license to partners."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_fingerprints": "Model fingerprints: recognize your model and its derivatives from answers to crafted inputs",
    "bk_fingerprints": "Fingerprinting a model you import into Bedrock: plant, verify after import, check suspect copies",
}
DESC = {
    "ch17_fingerprints": (
        "Six numbered panels. Step 1, three different things: a watermark marks outputs, such as SynthID Text in "
        "Gemini; a fingerprint identifies the model itself; and API metadata such as OpenAI's system_fingerprint "
        "or Gemini's modelVersion is what the provider says about itself. Step 2, planting a fingerprint in the "
        "style of Chain and Hash: pick k secret questions and 256 candidate answers, let a hash over all of them "
        "choose each answer, fine-tune once, and keep the list secret. Step 3, suspects: the owner's model, a "
        "quantized copy, a copy fine-tuned on new data, and an unrelated model. Step 4, verification in the "
        "demo: 10, 8, 7, and 0 of 10 planted answers, with chance probabilities of about 10 to the minus 24, "
        "10 to the minus 18, 10 to the minus 15, and 1, while 2,000 invented question sets matched at most 1 of "
        "10 against the unrelated model. Step 5, fingerprints without planting: HuRef reads invariants of open "
        "weights, and LLMmap names which of 42 LLM versions sits behind an app in 3 to 8 queries with over 95 "
        "percent accuracy. Step 6, limits: heavy fine-tuning weakens planted pairs, a thief can filter odd "
        "prompts, revealing the questions spends them, and a fingerprint detects copying but does not prevent it."),
    "bk_fingerprints": (
        "Six numbered panels. Step 1, where fingerprints matter on Bedrock: a model you fine-tune outside "
        "Bedrock, import with Custom Model Import, and license to partners. Step 2, before import, plant hash-"
        "chosen question and answer pairs and store the list encrypted, readable only by a verification role. "
        "Step 3, after import, ask your own Bedrock model the questions at temperature 0, three tries each, to "
        "confirm that the pairs survived import. Step 4, check suspects: a partner deployment and an unrelated "
        "model, counting majority matches and the chance of that many by luck. Step 5, outsiders fingerprint "
        "you too: LLMmap identifies the model behind an app in a few queries, so do not rely on hiding which "
        "model you use. Step 6, keep evidence: record the questions asked, replies, times, and the target, and "
        "reveal the questions only to a neutral verifier."),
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
    panel(p, 18, 52, 360, 360, "Three different things", BLUE, "#f4f7fc", 1, 1)
    for i, (a, b, c) in enumerate([("Watermark", "marks outputs (SynthID Text)", PURPLE),
                                   ("Fingerprint", "identifies the model itself", BLUE),
                                   ("API metadata", "what the provider says about itself", MUTED)]):
        y = 112 + i * 88
        p.rect(40, y, 316, 72, "#ffffff", c, 1.6, rx=8, step=1)
        p.text(56, y + 30, a, 14.5, c, "bold", anchor="start", step=1)
        p.text(56, y + 54, b, 13, INK, anchor="start", step=1)
    p.text(198, 394, "system_fingerprint, modelVersion", 12, MUTED, step=1)

    panel(p, 410, 52, 360, 360, "Plant it (Chain & Hash style)", GREEN, "#f2faf3", 2, 2)
    for i, t in enumerate(["k secret questions", "256 candidate answers",
                           "hash of all of them picks each answer", "fine-tune once, keep the list secret"]):
        y = 116 + i * 58
        pill(p, 432, y, 316, 42, t, GREEN, 2, 13.5)
        if i < 3:
            p.arrow([(590, y + 44), (590, y + 56)], None, GREEN, step=2, width=1.8)
    p.text(590, 380, "The hash stops the owner from picking", 12, MUTED, step=2)
    p.text(590, 398, "answers to fit someone else's model.", 12, MUTED, step=2)

    panel(p, 802, 52, 360, 360, "Ask every suspect", ORANGE, "#fbf6ef", 3, 3)
    for i, (ic, t) in enumerate([("robot", "the owner's model"), ("chip", "a quantized copy"),
                                 ("gear", "a copy fine-tuned on new data"), ("bot", "an unrelated model")]):
        y = 134 + i * 64
        p.icon(ic, 846, y, 36, step=3)
        p.text(876, y + 5, t, 14, INK, anchor="start", step=3)
    p.text(982, 394, "same 10 questions to each", 12.5, ORANGE, "bold", step=3)

    panel(p, 18, 430, 560, 190, "Count planted answers (demo)", RED, "#fdf3f2", 4, 4)
    for i, (a, b, c, col) in enumerate([("owner", "10/10", "8e-25", RED), ("quantized", "8/10", "2e-18", RED),
                                        ("fine-tuned", "7/10", "2e-15", RED), ("unrelated", "0/10", "1", GREEN)]):
        x = 40 + i * 134
        p.rect(x, 484, 122, 84, "#ffffff", col, 1.4, rx=8, step=4)
        p.text(x + 61, 507, a, 13, INK, "bold", step=4)
        p.text(x + 61, 535, b, 16, col, "bold", step=4)
        p.text(x + 61, 557, "luck: " + c, 11.5, MUTED, step=4)
    p.text(298, 598, "Framing an unrelated model: best of 2,000 tries, 1 of 10.", 12.5, INK, step=4)

    panel(p, 602, 430, 560, 190, "Fingerprints without planting", PURPLE, "#f6f2fb", 5, 5)
    lines(p, 624, 500, ["HuRef: invariants of open weights survive", "fine-tuning and RLHF (NeurIPS 2024)",
                        "LLMmap: 3 to 8 queries name 1 of 42 LLM", "versions, over 95% (USENIX Security 2025)"],
          5, 13, 26)

    bottom(p, "Limits",
           [("1", "Heavy fine-tuning", "weakens planted pairs"),
            ("2", "Trigger filters", "a thief drops odd prompts"),
            ("3", "One reveal", "spends the secret"),
            ("4", "Detects, not prevents", "pair with access control")])


def bk(p):
    panel(p, 18, 52, 360, 360, "Your model, your partners", BLUE, "#f4f7fc", 1, 1)
    p.icon("code", 70, 140, 44, step=1)
    p.arrow([(96, 140), (150, 140)], None, BLUE, step=1, width=2)
    pill(p, 152, 120, 200, 40, "Custom Model Import", BLUE, 1, 13)
    p.arrow([(252, 162), (252, 204)], None, BLUE, step=1, width=2)
    pill(p, 152, 206, 200, 40, "licensed to partners", BLUE, 1, 13)
    lines(p, 40, 300, ["You fine-tuned the weights outside", "Bedrock and own them. Plant the",
                       "fingerprint before the first copy leaves."], 1, 12.5, 22)

    panel(p, 410, 52, 360, 360, "Plant and store", GREEN, "#f2faf3", 2, 2)
    lines(p, 432, 124, ["question and answer pairs chosen", "by a hash, trained in with the rest"], 2, 13, 24)
    p.icon("lock", 470, 240, 40, step=2)
    lines(p, 500, 226, ["list encrypted with KMS,", "readable only by a", "verification role"], 2, 13, 24)
    p.text(590, 372, "Never put the pairs in a prompt or a log.", 12.5, GREEN, "bold", step=2)

    panel(p, 802, 52, 360, 360, "Verify after import", ORANGE, "#fbf6ef", 3, 3)
    lines(p, 824, 124, ["Converse on the imported model,", "temperature 0, three tries each,",
                        "majority answer counts"], 3, 13, 24)
    pill(p, 836, 214, 292, 42, "6 of 6 planted answers", ORANGE, 3, 14)
    lines(p, 824, 300, ["Conversion and quantization can", "weaken pairs: check before licensing."], 3, 12.5, 22)

    panel(p, 18, 430, 560, 190, "Check suspect copies", RED, "#fdf3f2", 4, 4)
    for i, (a, b, c, col) in enumerate([("imported model", "6/6", "4e-15", RED),
                                        ("partner deployment", "5/6", "5e-12", RED),
                                        ("unrelated model", "0/6", "1", GREEN)]):
        x = 40 + i * 178
        p.rect(x, 484, 166, 84, "#ffffff", col, 1.4, rx=8, step=4)
        p.text(x + 83, 507, a, 13, INK, "bold", step=4)
        p.text(x + 83, 535, b, 16, col, "bold", step=4)
        p.text(x + 83, 557, "luck: " + c, 11.5, MUTED, step=4)
    p.text(298, 598, "Counts from the stub run in this section.", 12.5, INK, step=4)

    panel(p, 602, 430, 560, 190, "Outsiders fingerprint you too", PURPLE, "#f6f2fb", 5, 5)
    p.icon("attacker", 652, 528, 42, step=5)
    lines(p, 688, 500, ["LLMmap names the model behind an app", "in 3 to 8 queries, over 95% of 42 versions",
                        "So hiding the model is no defense;", "patch what is known to work against it."],
          5, 13, 26)

    bottom(p, "Keep it usable as evidence",
           [("1", "Record each check", "questions, replies, times"),
            ("2", "Same settings", "temperature, tries"),
            ("3", "Neutral verifier", "reveal pairs once"),
            ("4", "Contract first", "licenses allow the test")])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch17)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

import os
"""NIST AI RMF Measure, then Manage: drift beyond tolerance opens a reassessment, analysis comes before treatment.
ch17 variant for the textbook; bk variant for a Bedrock application."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_measure_manage": "Measure, then Manage: drift beyond tolerance opens a reassessment, and analysis comes before treatment",
    "bk_measure_manage": "When a Bedrock application drifts past tolerance: find the cause, then choose and record the treatment",
}
DESC = {
    "ch17_measure_manage": (
        "Six numbered panels. Step 1, Measure in the NIST AI RMF applies quantitative, qualitative, or mixed "
        "methods to analyze, assess, benchmark, and monitor AI risk, against tolerances recorded in advance, "
        "here an index above 0.25 or a recall drop of more than 10 points. Step 2, drift beyond tolerance is a "
        "reassessment trigger, not an instruction to retrain. Step 3, analysis asks which input moved, whether "
        "schema and unit checks pass, whether label sources agree with ground truth such as chargebacks, what "
        "changed recently, and whether a new kind of input appeared. Step 4, the demo compares acting at once "
        "with acting after analysis for three causes: a pipeline that sends cents, 0 against 53 percent recall; "
        "poisoned feedback labels, 41 against 59 percent; and a new instant payment rail, 36 against 53 percent. "
        "Step 5, Manage chooses and documents a treatment, such as retraining, rollback, added controls, or "
        "acceptance, with an owner, an approval, a date, and a recheck. Step 6, three traps: retraining on "
        "drifted or poisoned data, moving a threshold or widening a tolerance to hide the change, and fixing the "
        "symptom so the problem returns."),
    "bk_measure_manage": (
        "Six numbered panels. Step 1, Measure on Bedrock: CloudWatch metrics, guardrail interventions, a golden "
        "set rerun, and the topic index, each with a tolerance recorded at launch. Step 2, an alarm opens a "
        "reassessment record rather than starting a fine-tuning job. Step 3, the analysis checks schema and "
        "pipeline health, CloudTrail for prompt or model changes such as UpdatePrompt, agreement between label "
        "sources, new topics, and knowledge base manifests. Step 4, cause and treatment: a pipeline change is "
        "fixed in the pipeline, an unreviewed change is rolled back, suspect labels are quarantined, and a real "
        "change in demand gets new documents and an evaluation before any tuning. Step 5, the decision record "
        "holds the alarm, evidence, cause, treatment, owner, approver, date, and recheck. Step 6, what not to "
        "do: tune on unvetted feedback, raise the alarm threshold, or switch models without a golden-set run."),
}


def panel(p, x, y, w, h, title, color, fill, n, step):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=step)
    p.text(x + 18, y + 32, title, 16.5, color, "bold", anchor="start", step=step)
    p.badge(n, x + w - 26, y + 24, step=step, color=color)


def lines(p, x, y, items, step, size=13, gap=24, color=INK):
    for i, t in enumerate(items):
        p.text(x, y + i * gap, t, size, color, anchor="start", step=step)


def bottom(p, title, items, step=6):
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=step)
    p.text(36, 672, title, 16.5, INK, "bold", anchor="start", step=step)
    for i, (n, a, b) in enumerate(items):
        x = 40 + i * 376
        p.circle(x + 16, 714, 15, RED, RED, 1, step=step)
        p.text(x + 16, 719, n, 14, "#ffffff", "bold", step=step)
        p.text(x + 42, 719, a, 14.5, INK, "bold", anchor="start", step=step)
        p.text(x + 42, 746, b, 13, INK, anchor="start", step=step)
    p.badge(step, 1136, 664, step=step)


def checks(p, x, y, items, step, color):
    for i, t in enumerate(items):
        yy = y + i * 40
        p.icon("search", x + 10, yy - 5, 20, step=step)
        p.text(x + 30, yy, t, 13, INK, anchor="start", step=step)


def ch17(p):
    panel(p, 18, 52, 360, 360, "Measure", BLUE, "#f4f7fc", 1, 1)
    lines(p, 40, 120, ["quantitative, qualitative, or mixed", "methods to analyze, assess,",
                       "benchmark, and monitor AI risk"], 1, 13.5, 24)
    p.rect(40, 214, 316, 96, "#ffffff", BLUE, 1.6, rx=8, step=1)
    p.text(56, 242, "Tolerance, recorded in advance", 13.5, BLUE, "bold", anchor="start", step=1)
    lines(p, 56, 268, ["index above 0.25, or", "recall down more than 10 points"], 1, 13, 22)
    p.text(198, 360, "NIST AI RMF 1.0; MAP 1.5", 12, MUTED, step=1)

    panel(p, 410, 52, 360, 360, "Beyond tolerance: reassess", ORANGE, "#fbf6ef", 2, 2)
    p.icon("warning", 590, 150, 54, step=2)
    lines(p, 432, 222, ["The alarm opens a reassessment.", "It is not an order to retrain,",
                        "roll back, or move a threshold."], 2, 13.5, 26)
    p.text(590, 372, "Ask what changed, and why.", 13.5, ORANGE, "bold", step=2)

    panel(p, 802, 52, 360, 360, "Analyze first", PURPLE, "#f6f2fb", 3, 3)
    checks(p, 820, 128, ["which input moved, and by how much", "schema and unit checks pass?",
                         "labels agree with chargebacks?", "what changed recently?", "a new kind of input?"],
           3, PURPLE)
    p.text(982, 372, "evidence before a treatment", 13, PURPLE, "bold", step=3)

    panel(p, 18, 430, 560, 190, "Demo: recall after each response", RED, "#fdf3f2", 4, 4)
    p.text(318, 492, "act at once", 12.5, MUTED, "bold", step=4)
    p.text(478, 492, "after analysis", 12.5, MUTED, "bold", step=4)
    for i, (a, b, c) in enumerate([("A  pipeline sends cents", "0%", "53%"),
                                   ("B  poisoned feedback", "41%", "59%"),
                                   ("C  new instant rail", "36%", "53%")]):
        y = 528 + i * 32
        p.text(40, y, a, 13.5, INK, "bold", anchor="start", step=4)
        p.text(318, y, b, 15, RED, "bold", step=4)
        p.text(478, y, c, 15, GREEN, "bold", step=4)

    panel(p, 602, 430, 560, 190, "Manage: choose and document", GREEN, "#f2faf3", 5, 5)
    lines(p, 624, 500, ["treatment: retrain, roll back, add controls, or accept",
                        "owner, approval, date, and a recheck",
                        "responses developed, planned, and documented",
                        "(MANAGE 1.3)"], 5, 13, 24)

    bottom(p, "Acting before the analysis can",
           [("1", "Retrain on bad data", "drifted, buggy, or poisoned"),
            ("2", "Hide the change", "move a threshold or tolerance"),
            ("3", "Repeat the problem", "fix a symptom, not the cause")])


def bk(p):
    panel(p, 18, 52, 360, 360, "Measure on Bedrock", BLUE, "#f4f7fc", 1, 1)
    for i, t in enumerate(["CloudWatch: AWS/Bedrock metrics", "guardrail InvocationsIntervened",
                           "golden set rerun", "topic and language index per Region"]):
        y = 136 + i * 46
        p.icon("check", 52, y - 5, 20, step=1)
        p.text(72, y, t, 13.5, INK, anchor="start", step=1)
    lines(p, 40, 334, ["each with a tolerance recorded at", "launch, as a CloudWatch alarm"], 1, 12.5, 22)

    panel(p, 410, 52, 360, 360, "An alarm opens a record", ORANGE, "#fbf6ef", 2, 2)
    p.icon("logbook", 470, 160, 46, step=2)
    lines(p, 504, 150, ["topic index 2.02,", "tolerance 0.25,", "eu-central-1"], 2, 13.5, 24)
    lines(p, 432, 276, ["Not a fine-tuning job, not a model", "switch, not a new threshold."], 2, 13, 24)
    p.text(590, 380, "First the cause.", 13.5, ORANGE, "bold", step=2)

    panel(p, 802, 52, 360, 360, "Analysis checklist", PURPLE, "#f6f2fb", 3, 3)
    checks(p, 820, 128, ["schema and pipeline checks", "CloudTrail: UpdatePrompt, model ID",
                         "label sources agree?", "new topics?", "knowledge base manifests"], 3, PURPLE)

    panel(p, 18, 430, 560, 190, "Cause, then treatment", RED, "#fdf3f2", 4, 4)
    for i, (a, b) in enumerate([("pipeline change", "fix the pipeline"),
                                ("unreviewed change", "roll back, rerun golden set"),
                                ("suspect labels", "quarantine the source"),
                                ("real change in demand", "add documents, evaluate")]):
        y = 496 + i * 30
        p.text(40, y, a, 13.5, RED, "bold", anchor="start", step=4)
        p.text(270, y, "-> " + b, 13.5, INK, anchor="start", step=4)

    panel(p, 602, 430, 560, 190, "The decision record", GREEN, "#f2faf3", 5, 5)
    p.icon("document", 652, 528, 42, step=5)
    lines(p, 688, 500, ["alarm, evidence, cause, treatment,", "owner, approver, date, recheck",
                        "stored with the risk assessment", "and reviewed at the next audit"], 5, 13, 24)

    bottom(p, "What not to do",
           [("1", "Tune on raw feedback", "it may be poisoned"),
            ("2", "Raise the threshold", "the change is still there"),
            ("3", "Switch models blind", "run the golden set first")])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch17)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

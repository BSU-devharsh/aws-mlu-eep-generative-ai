import os
"""Runaway agent loops show up as abnormal consumption per task.
ch17 variant for the textbook; bk variant meters Converse usage per task and alarms on a per-task metric."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_runaway": "A runaway agent loop stays under every limit and every daily total, but not under a per-task baseline",
    "bk_runaway": "Metering Converse usage per task: request metadata, a per-task metric, and a loop signature",
}
DESC = {
    "ch17_runaway": (
        "Six numbered panels. Step 1, a refund task calls get_order, then get_payment 38 times, then post_reply, and "
        "uses 19,400 tokens, under the 20,000-token hard cap. Step 2, the day's total is 370,616 tokens and the loop "
        "adds about 5 percent, so a daily budget alarm stays quiet. Step 3, against the baseline for its task type, "
        "a median of 2,952 tokens, the task's modified z-score is 52.2, far above the 3.5 that marks an outlier. "
        "Step 4, the loop signature is the same tool call repeated 38 times. Step 5, log per task the task ID and "
        "type, tokens, every tool call, the model, and the prompt version, as OWASP's advice on monitoring resource "
        "use implies. Step 6, respond by suspending the task, preserving the trail, fixing the cause, and tuning "
        "baselines per task type."),
    "bk_runaway": (
        "Six numbered panels. Step 1, every Converse call carries requestMetadata with the task ID and task type. "
        "Step 2, code adds usage.totalTokens per task and records each tool call. Step 3, the baseline for refund "
        "lookups is a median of 2,950 tokens with a median absolute deviation of 300, so a task with 19,600 tokens "
        "scores 37.4. Step 4, the same tool call 14 times is a loop signature, and the task is suspended. Step 5, "
        "invocation logs filtered by task ID, a custom TokensPerTask metric by task type, and a CloudWatch anomaly "
        "detection alarm. Step 6, stop conditions prevent and detection finds what limits miss: step and token "
        "caps, a per-task metric, an anomaly band alarm, and a kill switch."),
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


def bar(p, x, y, w, h, frac, c, step, label, value):
    p.rect(x, y, w, h, "#ffffff", MUTED, 1.2, rx=4, step=step)
    p.rect(x, y, max(4, w * frac), h, c, c, 1, rx=4, step=step)
    p.text(x, y - 8, label, 12.5, INK, anchor="start", step=step)
    p.text(x + w, y - 8, value, 12.5, INK, "bold", anchor="end", step=step)


def ch17(p):
    p.rect(18, 52, 360, 360, "#fdf3f2", RED, 2, rx=12, step=1)
    p.text(36, 84, "A loop under every limit", 16.5, RED, "bold", anchor="start", step=1)
    p.icon("robot", 76, 140, 44, step=1)
    p.text(108, 136, "task T-17, refund lookup", 13.5, INK, "bold", anchor="start", step=1)
    p.text(108, 156, "get_order", 12.5, MUTED, anchor="start", step=1)
    pill(p, 50, 176, 296, 36, "get_payment x 38", RED, 1, 14)
    p.text(66, 236, "post_reply", 12.5, MUTED, anchor="start", step=1)
    bar(p, 50, 286, 296, 22, 19400 / 20000, RED, 1, "tokens used", "19,400")
    bar(p, 50, 344, 296, 22, 1.0, MUTED, 1, "hard cap per task", "20,000")
    p.text(198, 396, "Never over the cap.", 13.5, RED, "bold", step=1)
    p.badge(1, 352, 76, step=1, color=RED)

    p.rect(410, 52, 360, 360, "#fbf6ef", ORANGE, 2, rx=12, step=2)
    p.text(428, 84, "The daily total barely moves", 16.5, ORANGE, "bold", anchor="start", step=2)
    p.icon("clock", 590, 140, 44, step=2)
    bar(p, 450, 214, 280, 22, 354216 / 370616, MUTED, 2, "the same day without the loop", "354,216")
    bar(p, 450, 274, 280, 22, 1.0, ORANGE, 2, "this day, with the loop", "370,616")
    p.text(590, 340, "The loop adds about 5 percent,", 13.5, INK, step=2)
    p.text(590, 362, "so a daily budget alarm stays quiet.", 13.5, INK, step=2)
    p.badge(2, 744, 76, step=2, color=ORANGE)

    p.rect(802, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=3)
    p.text(820, 84, "A per-task baseline", 16.5, BLUE, "bold", anchor="start", step=3)
    p.icon("checklist", 982, 140, 44, step=3)
    p.text(982, 196, "refund lookups: median 2,952 tokens", 13, INK, step=3)
    p.text(982, 216, "and 2 tool calls per task", 13, INK, step=3)
    p.text(982, 252, "0.6745 x (x - median) / MAD", 13.5, BLUE, "bold", step=3)
    pill(p, 862, 274, 240, 40, "T-17 scores 52.2", RED, 3, 15)
    p.text(982, 350, "Above 3.5 marks an outlier", 13, INK, step=3)
    p.text(982, 370, "(Iglewicz and Hoaglin).", 13, INK, step=3)
    p.badge(3, 1136, 76, step=3, color=BLUE)

    p.rect(18, 430, 560, 190, "#f6f2fb", PURPLE, 2, rx=12, step=4)
    p.text(36, 462, "The loop signature", 16.5, PURPLE, "bold", anchor="start", step=4)
    for i in range(12):
        pill(p, 40 + i * 42, 486, 36, 34, "gp", PURPLE, 4, 12)
    p.text(298, 552, "The same tool with the same input, 38 times in one task.", 13, INK, step=4)
    p.text(298, 576, "Count repeats per task; a healthy task rarely repeats a call.", 13, INK, step=4)
    p.text(298, 600, "gp = get_payment", 12, MUTED, italic=True, step=4)
    p.badge(4, 552, 454, step=4, color=PURPLE)

    p.rect(602, 430, 560, 190, "#f2faf3", GREEN, 2, rx=12, step=5)
    p.text(620, 462, "Log per task, not just per call", 16.5, GREEN, "bold", anchor="start", step=5)
    p.icon("logbook", 650, 530, 42, step=5)
    for i, t in enumerate(["task ID and task type, model and prompt version",
                           "input and output tokens, summed per task",
                           "every tool call with a hash of its input",
                           "OWASP LLM10:2025: monitor resource use for anomalies"]):
        p.text(686, 500 + i * 26, t, 13, INK, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=GREEN)

    bottom(p, "Respond to an abnormal task",
           [("1", "Suspend the task", "kill switch, then alert"),
            ("2", "Keep the trail", "calls, inputs, outputs"),
            ("3", "Fix the cause", "here, a failing lookup"),
            ("4", "Tune baselines", "per task type")])


def bk(p):
    p.rect(18, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 84, "Tag every call", 16.5, BLUE, "bold", anchor="start", step=1)
    p.icon("code", 198, 140, 44, step=1)
    p.rect(44, 182, 308, 96, "#ffffff", MUTED, 1.2, rx=6, step=1)
    for i, t in enumerate(['requestMetadata={', '  "task_id": "T-17",', '  "task_type": "refund_lookup"}']):
        p.text(58, 206 + i * 24, t, 13, INK, anchor="start", step=1)
    p.text(198, 320, "It lands in the invocation logs,", 13, INK, step=1)
    p.text(198, 340, "so Logs Insights can group by task.", 13, INK, step=1)
    p.text(198, 372, "Up to 16 keys; no personal data.", 12.5, MUTED, step=1)
    p.badge(1, 352, 76, step=1)

    p.rect(410, 52, 360, 360, "#f2faf3", GREEN, 2, rx=12, step=2)
    p.text(428, 84, "Sum usage per task", 16.5, GREEN, "bold", anchor="start", step=2)
    p.icon("robot", 590, 140, 44, step=2)
    p.text(590, 196, "usage.totalTokens from each response", 13, INK, step=2)
    p.text(590, 216, "plus each toolUse name and input", 13, INK, step=2)
    bar(p, 450, 264, 280, 22, 2800 / 19600, GREEN, 2, "T-16", "2,800 tokens")
    bar(p, 450, 322, 280, 22, 1.0, RED, 2, "T-17", "19,600 tokens")
    p.text(590, 380, "Same task type, seven times the tokens.", 13, INK, step=2)
    p.badge(2, 744, 76, step=2, color=GREEN)

    p.rect(802, 52, 360, 360, "#f6f2fb", PURPLE, 2, rx=12, step=3)
    p.text(820, 84, "Compare with the baseline", 16.5, PURPLE, "bold", anchor="start", step=3)
    p.icon("checklist", 982, 140, 44, step=3)
    p.text(982, 196, "refund_lookup, last week:", 13, INK, step=3)
    p.text(982, 216, "median 2,950, MAD 300", 13, INK, "bold", step=3)
    pill(p, 862, 246, 240, 40, "T-16: z -0.3, ok", GREEN, 3, 14)
    pill(p, 862, 298, 240, 40, "T-17: z 37.4", RED, 3, 14)
    p.text(982, 376, "Above 3.5: look at it now.", 13, INK, step=3)
    p.badge(3, 1136, 76, step=3, color=PURPLE)

    p.rect(18, 430, 560, 190, "#fdf3f2", RED, 2, rx=12, step=4)
    p.text(36, 462, "The loop signature", 16.5, RED, "bold", anchor="start", step=4)
    for i in range(12):
        pill(p, 40 + i * 42, 486, 36, 34, "gp", RED, 4, 12)
    p.text(298, 552, "get_payment with the same input, 14 times in one task.", 13, INK, step=4)
    p.text(298, 576, "Five or more identical calls: suspend and review.", 13, INK, "bold", step=4)
    p.badge(4, 552, 454, step=4, color=RED)

    p.rect(602, 430, 560, 190, "#fbf6ef", ORANGE, 2, rx=12, step=5)
    p.text(620, 462, "Telemetry on AWS", 16.5, ORANGE, "bold", anchor="start", step=5)
    p.icon("eye", 650, 530, 42, step=5)
    for i, t in enumerate(["Invocation logs: filter by requestMetadata.task_id",
                           "Custom metric TokensPerTask, dimension TaskType",
                           "CloudWatch anomaly detection alarm on that metric",
                           "AWS/Bedrock InputTokenCount and OutputTokenCount"]):
        p.text(686, 500 + i * 26, t, 13, INK, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=ORANGE)

    bottom(p, "Limits prevent; per-task detection finds what the limits miss",
           [("1", "Step and token caps", "in the harness"),
            ("2", "Per-task metric", "by task type"),
            ("3", "Anomaly alarm", "above the band"),
            ("4", "Kill switch", "suspend the task")])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch17)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

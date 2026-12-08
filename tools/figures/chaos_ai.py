import os
"""Chaos testing for AI services: inject a model, tool, or store failure and compare with the steady state.
ch17 variant for the textbook; bk variant applies it to a Bedrock application with AWS FIS and a chaos flag."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_chaos_ai": "Chaos testing an AI service: model failures are loud, tool and store failures are quiet",
    "bk_chaos_ai": "Chaos testing a Bedrock application: FIS for the tools, a chaos flag for the model and the store",
}
DESC = {
    "ch17_chaos_ai": (
        "Six numbered panels. Step 1, the steady state and the hypothesis: tasks succeed, no answer is wrong, and "
        "latency stays within its objective, and if the model, a tool, or the store fails, every task still "
        "succeeds or declines safely. Step 2, where to inject: the model with throttling, unavailability, or slow "
        "replies; a tool with timeouts, errors, or records with missing fields; the store with an outage, stale "
        "data, or empty results. Step 3, limit the blast radius: staging first, then a small share of production "
        "traffic, with a stop condition on customer impact and a kill switch. Step 4, results from the demo: a "
        "naive design fails 43 percent of tasks with a visible error when the model is throttled and 48 percent "
        "with a wrong answer when the tool times out, while a hardened design keeps every answer right or "
        "declines. Step 5, the quiet failure: every reply is HTTP 200 and the error metric stays at zero, but "
        "the answer is made up; AWS saw 14 of 15 unprompted runs answer confidently from corrupted tool data, and "
        "a 2026 study saw 6 to 26 percent of faulted runs end in fabrication. Step 6, the fixes: retries with "
        "backoff and jitter, a fallback model or Region, a check of tool output against its contract, a decline "
        "that says why, a circuit breaker, and the experiment rerun as a regression test and a game day."),
    "bk_chaos_ai": (
        "Six numbered panels. Step 1, the application: Converse calls the model, Lambda functions serve the tools, "
        "and a knowledge base holds the policies. Step 2, AWS FIS actions for the Lambda tools: "
        "invocation-add-delay, invocation-error, and invocation-http-integration-response, which need the FIS "
        "extension layer and an S3 bucket for configuration. Step 3, FIS has no Bedrock action and its API error "
        "actions cover only EC2 and Kinesis, so a chaos flag in Parameter Store makes the application's own "
        "wrapper raise ThrottlingException, ServiceUnavailableException, or ModelTimeoutException, or return an "
        "empty retrieval. Step 4, the stop condition is a CloudWatch alarm on task success or output-contract "
        "failures, not on the error metric the experiment moves, and targets start at a small percentage. Step "
        "5, what passes: the fallback answers when the primary is unavailable, a tool reply missing fields is "
        "refused, and a store outage turns into a decline. Step 6, run it again after every change to the "
        "prompt, the model, or a tool."),
}


def pill(p, x, y, w, h, txt, c, step, size=13, bold=True, fill="#ffffff"):
    p.rect(x, y, w, h, fill, c, 1.6, rx=8, step=step)
    p.text(x + w / 2, y + h / 2 + 5, txt, size, c if bold else INK, "bold" if bold else None, step=step)


def panel(p, x, y, w, h, title, color, fill, n, step):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=step)
    p.text(x + 18, y + 32, title, 16.5, color, "bold", anchor="start", step=step)
    p.badge(n, x + w - 26, y + 24, step=step, color=color)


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
    panel(p, 18, 52, 360, 360, "Steady state and hypothesis", BLUE, "#f4f7fc", 1, 1)
    for i, (a, b) in enumerate([("task success", "at its normal level"), ("wrong answers", "none"),
                                ("p95 latency", "within objective")]):
        y = 116 + i * 46
        p.rect(44, y, 308, 36, "#ffffff", MUTED, 1.2, rx=6, step=1)
        p.text(58, y + 24, a, 13.5, INK, anchor="start", step=1)
        p.text(338, y + 24, b, 13.5, BLUE, "bold", anchor="end", step=1)
    p.text(198, 284, "Hypothesis:", 14, BLUE, "bold", step=1)
    for i, t in enumerate(["if the model, a tool, or the store", "fails, every task still succeeds",
                           "or declines safely"]):
        p.text(198, 310 + i * 22, t, 13.5, INK, step=1)

    panel(p, 410, 52, 360, 360, "Where to inject", RED, "#fdf3f2", 2, 2)
    for i, (ic, a, b, c) in enumerate([("robot", "Model", "throttled, unavailable, slow", RED),
                                       ("gear", "Tool", "timeout, error, missing fields", RED),
                                       ("database", "Store", "down, stale, empty results", RED)]):
        y = 132 + i * 92
        p.icon(ic, 462, y + 4, 46, step=2)
        p.text(498, y - 2, a, 14.5, c, "bold", anchor="start", step=2)
        p.text(498, y + 22, b, 13, INK, anchor="start", step=2)

    panel(p, 802, 52, 360, 360, "Limit the blast radius", ORANGE, "#fbf6ef", 3, 3)
    for i, t in enumerate(["staging first", "then 1 to 5% of production traffic",
                           "stop condition on customer impact", "a kill switch that ends the fault"]):
        y = 132 + i * 52
        p.rect(826, y - 24, 312, 40, "#ffffff", ORANGE, 1.4, rx=6, step=3)
        p.text(842, y + 1, f"{i + 1}. {t}", 13.5, INK, anchor="start", step=3)
    p.text(982, 372, "Stop on task success, not on the", 13, ORANGE, "bold", step=3)
    p.text(982, 394, "error count the fault itself raises.", 13, ORANGE, "bold", step=3)

    panel(p, 18, 430, 560, 190, "Demo results, 400 tasks per fault", GREEN, "#f2faf3", 4, 4)
    p.text(204, 490, "naive", 13, MUTED, "bold", step=4)
    p.text(400, 490, "hardened", 13, MUTED, "bold", step=4)
    for i, (a, b, c) in enumerate([("model throttled", "43% errors", "0% errors"),
                                   ("tool times out", "48% wrong", "0% wrong, 25% declined"),
                                   ("store down", "40% wrong", "0% wrong, 39% declined")]):
        y = 520 + i * 32
        p.text(36, y, a, 13.5, INK, "bold", anchor="start", step=4)
        p.text(204, y, b, 13.5, RED, "bold", step=4)
        p.text(400, y, c, 13.5, GREEN, "bold", step=4)

    panel(p, 602, 430, 560, 190, "The quiet failure", PURPLE, "#f6f2fb", 5, 5)
    p.icon("warning", 652, 524, 44, step=5)
    for i, t in enumerate(["HTTP 200 on every reply, error metric at 0,",
                           "but the answer is made up from memory",
                           "AWS: 14 of 15 runs answered from corrupted data",
                           "CMU, 2026: 6 to 26% of faulted runs fabricated"]):
        p.text(688, 496 + i * 28, t, 13, INK, anchor="start", step=5)

    bottom(p, "Fix what the experiment finds, then run it again",
           [("1", "Retry, then fall back", "backoff, jitter, second model"),
            ("2", "Check tool output", "against its contract"),
            ("3", "Decline and say why", "circuit breaker on the store"),
            ("4", "Repeat", "regression test, game day")])


def bk(p):
    panel(p, 18, 52, 360, 360, "The application", BLUE, "#f4f7fc", 1, 1)
    p.icon("user", 66, 214, 44, step=1)
    p.arrow([(92, 214), (112, 214)], None, BLUE, step=1, width=2)
    pill(p, 114, 192, 82, 44, "your app", BLUE, 1, 13)
    for y in (140, 216, 292):
        p.arrow([(198, 214), (226, y)], None, BLUE, step=1, width=1.8)
    pill(p, 230, 120, 128, 40, "Converse", BLUE, 1, 13.5)
    pill(p, 230, 196, 128, 40, "Lambda tools", BLUE, 1, 13.5)
    pill(p, 230, 272, 128, 40, "knowledge base", BLUE, 1, 13)
    p.text(198, 360, "Each one gets its own experiment.", 13, BLUE, "bold", step=1)

    panel(p, 410, 52, 360, 360, "FIS actions for the tools", GREEN, "#f2faf3", 2, 2)
    p.text(428, 108, "action IDs start with aws:lambda:", 13, INK, anchor="start", italic=True, step=2)
    for i, (a, b) in enumerate([("invocation-add-delay", "startupDelayMilliseconds"),
                                ("invocation-error", "preventExecution"),
                                ("invocation-http-integration-response", "statusCode")]):
        y = 122 + i * 62
        p.rect(432, y, 316, 50, "#ffffff", GREEN, 1.4, rx=6, step=2)
        p.text(446, y + 22, a, 13, GREEN, "bold", anchor="start", step=2)
        p.text(446, y + 42, b + ", invocationPercentage", 12, INK, anchor="start", step=2)
    p.text(590, 330, "Needs the FIS extension layer", 13, INK, step=2)
    p.text(590, 352, "and an S3 bucket for its configuration.", 13, INK, step=2)

    panel(p, 802, 52, 360, 360, "A chaos flag for model and store", RED, "#fdf3f2", 3, 3)
    p.text(820, 112, "FIS has no Bedrock action; its API", 13, INK, anchor="start", step=3)
    p.text(820, 132, "error actions cover only EC2 and Kinesis.", 13, INK, anchor="start", step=3)
    pill(p, 826, 148, 312, 36, "Parameter Store: /chaos/support-bot/", RED, 3, 13)
    for i, t in enumerate(["ThrottlingException (429)", "ServiceUnavailableException (503)",
                           "ModelTimeoutException (408)", "empty retrieval from the store"]):
        p.text(846, 214 + i * 28, t, 13, INK, anchor="start", step=3)
    p.text(982, 340, "raised by the app's own wrapper,", 13, RED, "bold", step=3)
    p.text(982, 362, "never in the SDK or the service", 13, RED, "bold", step=3)

    panel(p, 18, 430, 560, 190, "Stop conditions and blast radius", ORANGE, "#fbf6ef", 4, 4)
    p.icon("eye", 70, 528, 42, step=4)
    for i, t in enumerate(["CloudWatch alarm on task success or on",
                           "output-contract failures, source aws:cloudwatch:alarm",
                           "not on the error metric the fault raises",
                           "selectionMode PERCENT(n), staging before production"]):
        p.text(106, 496 + i * 28, t, 13, INK, anchor="start", step=4)

    panel(p, 602, 430, 560, 190, "What should pass", PURPLE, "#f6f2fb", 5, 5)
    for i, (a, b) in enumerate([("primary unavailable", "the tested fallback answers"),
                                ("tool reply missing fields", "refused by the contract check"),
                                ("knowledge base down", "a decline that says why"),
                                ("tool slow", "a timeout, then a decline")]):
        y = 496 + i * 28
        p.icon("check", 632, y - 5, 20, step=5)
        p.text(652, y, a, 13.5, PURPLE, "bold", anchor="start", step=5)
        p.text(860, y, b, 13, INK, anchor="start", step=5)

    bottom(p, "Run it again whenever something changes",
           [("1", "New prompt version", "rerun the experiments"),
            ("2", "New model", "test the fallback path"),
            ("3", "New tool", "add its faults"),
            ("4", "Game day", "people practice too")])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch17)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

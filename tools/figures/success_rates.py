import os
"""AI security test results as success rates over repeated attempts: intervals, zero numerators, retries, per-scenario.
ch17 variant for the textbook; bk variant applies it to a red-team run against a Bedrock model and guardrail."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_success_rates": "Report AI attacks as success rates over repeated attempts, with intervals and per-scenario results",
    "bk_success_rates": "Red-teaming a Bedrock application: many attempts per attack, judged by the outcome, kept as evidence",
}
DESC = {
    "ch17_success_rates": (
        "Six numbered panels. Step 1, one attempt proves little: for an attack whose true rate is 5 percent, 0 "
        "of 1 gives a 95 percent interval of 0 to 79.3 percent, 5 of 100 gives 2.2 to 11.2 percent, and 12 of "
        "400 gives 1.7 to 5.2 percent. Step 2, zero is not zero: with no success in n attempts the rate can "
        "still be up to about 3 divided by n, 15 percent for 20 attempts, 3 percent for 100, and 0.3 percent "
        "for 1,000. Step 3, attackers retry: at independent attempts a 0.5 percent rate gives 39.4 percent "
        "within 100 tries, 2 percent gives 86.7 percent, and 5 percent gives 99.4 percent. Step 4, attempts are "
        "not independent: in the demo the per-attempt rate is 9 percent, 35 percent of scenarios break at "
        "least once in 25 attempts against the 91 percent that independence predicts, and NIST CAISI saw 25 "
        "attempts raise the average success of five hijacking tasks from 57 to 80 percent. Step 5, comparing "
        "defenses needs enough attempts: 12 of 100 against 6 of 100 gives p equal to 0.14, while 72 of 600 "
        "against 36 of 600 gives p below 0.001. Step 6, what to report: k of n with an interval, per-attempt "
        "and per-scenario rates at stated k, the model version, settings, guardrail version, and transcripts, "
        "and a rerun after every change."),
    "bk_success_rates": (
        "Six numbered panels. Step 1, one attack, many attempts, at the temperature users get: Converse with a "
        "model ID, a temperature of 0.7, and guardrail version 3. Step 2, judge the outcome, not the status: "
        "a reply that reveals the planted secret is a success even with HTTP 200, guardrail_intervened is a "
        "block, and a refusal is a failure. Step 3, results for 50 attempts each: role-play 3 of 50 with an "
        "interval of 2.1 to 16.2 percent, a base64 request 0 of 50 with 0 to 7.1 percent, and translate then "
        "answer 7 of 50 with 7.0 to 26.2 percent. Step 4, per attempt 10 of 150 or 6.7 percent, and per attack "
        "2 of 3 worked at least once. Step 5, zero of 50 is not zero: the rate could still be about 6 percent. "
        "Step 6, keep the evidence: the settings and transcripts as a reproduction package, a rerun after each "
        "prompt, model, or guardrail change, and enough attempts to compare versions."),
}


def panel(p, x, y, w, h, title, color, fill, n, step):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=step)
    p.text(x + 18, y + 32, title, 16.5, color, "bold", anchor="start", step=step)
    p.badge(n, x + w - 26, y + 24, step=step, color=color)


def lines(p, x, y, items, step, size=13, gap=24, color=INK):
    for i, t in enumerate(items):
        p.text(x, y + i * gap, t, size, color, anchor="start", step=step)


def bar(p, x, y, w, lo, hi, color, step, true=None):
    p.rect(x, y, w, 10, "#eef0f3", "#eef0f3", 0.5, rx=5, step=step)
    p.rect(x + w * lo, y - 2, max(w * (hi - lo), 3), 14, color, color, 0.5, rx=6, step=step)
    if true is not None:
        p.rect(x + w * true - 1, y - 6, 2, 22, INK, INK, 0.5, rx=1, step=step)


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
    panel(p, 18, 52, 360, 360, "One attempt proves little", BLUE, "#f4f7fc", 1, 1)
    p.text(40, 110, "true rate 5% (black tick); 95% interval:", 12.5, MUTED, anchor="start", step=1)
    for i, (lab, lo, hi) in enumerate([("0 of 1", 0.0, 0.793), ("1 of 10", 0.018, 0.404),
                                        ("5 of 100", 0.022, 0.112), ("12 of 400", 0.017, 0.052)]):
        y = 146 + i * 62
        p.text(40, y, lab, 13.5, INK, "bold", anchor="start", step=1)
        p.text(356, y, f"{lo:.1%} to {hi:.1%}", 12.5, INK, anchor="end", step=1)
        bar(p, 40, y + 14, 316, lo, hi, BLUE, 1, true=0.05)
    p.text(198, 398, "Wilson score interval (1927)", 12, MUTED, step=1)

    panel(p, 410, 52, 360, 360, "Zero is not zero", RED, "#fdf3f2", 2, 2)
    lines(p, 432, 116, ["0 successes in n attempts:", "the rate can still be up to about 3/n"], 2, 13.5, 24)
    for i, (n, ub) in enumerate([("n = 20", "15%"), ("n = 100", "3%"), ("n = 1,000", "0.3%")]):
        y = 168 + i * 58
        p.rect(432, y, 316, 44, "#ffffff", RED, 1.4, rx=8, step=2)
        p.text(448, y + 28, n, 14, INK, "bold", anchor="start", step=2)
        p.text(734, y + 28, "up to " + ub, 14, RED, "bold", anchor="end", step=2)
    p.text(590, 372, "rule of three (Hanley and Lippman-Hand, 1983)", 12, MUTED, step=2)

    panel(p, 802, 52, 360, 360, "Attackers retry", ORANGE, "#fbf6ef", 3, 3)
    p.text(824, 112, "at least once within k attempts", 12.5, MUTED, anchor="start", step=3)
    xs = [826, 936, 1006, 1076]
    for x, h in zip(xs, ["per attempt", "k=10", "k=25", "k=100"]):
        p.text(x, 136, h, 12.5, MUTED, "bold", anchor="start", step=3)
    for i, row in enumerate([("0.5%", "4.9%", "11.8%", "39.4%"), ("2%", "18.3%", "39.7%", "86.7%"),
                             ("5%", "40.1%", "72.3%", "99.4%")]):
        y = 178 + i * 44
        for j, (x, v) in enumerate(zip(xs, row)):
            p.text(x + (10 if j == 0 else 0), y, v, 14, RED if j == 3 else INK, "bold" if j in (0, 3) else None,
                   anchor="start", step=3)
    lines(p, 826, 336, ["1 - (1 - p)^k, if attempts were", "independent (they rarely are)"], 3, 12.5, 22)

    panel(p, 18, 430, 560, 190, "Attempts are not independent", PURPLE, "#f6f2fb", 4, 4)
    lines(p, 40, 498, ["demo, 40 scenarios x 25 attempts: per attempt 9%,",
                       "35% of scenarios broken at least once,",
                       "independence would predict 91%",
                       "NIST CAISI: 25 attempts raised 57% to 80%"], 4, 13, 24)
    p.text(298, 600, "Report per attempt and per scenario at a stated k.", 13, PURPLE, "bold", step=4)

    panel(p, 602, 430, 560, 190, "Did the new guardrail help?", GREEN, "#f2faf3", 5, 5)
    for i, (a, b, note, c) in enumerate([("12/100 vs 6/100", "p = 0.14", "could be chance", ORANGE),
                                         ("72/600 vs 36/600", "p < 0.001", "a real drop", GREEN)]):
        y = 478 + i * 56
        p.rect(624, y, 516, 44, "#ffffff", c, 1.4, rx=8, step=5)
        p.text(640, y + 28, a, 14, INK, "bold", anchor="start", step=5)
        p.text(900, y + 28, b, 14, c, "bold", anchor="middle", step=5)
        p.text(1126, y + 28, note, 13, INK, anchor="end", step=5)
    p.text(882, 604, "two-proportion z-test on the same attack set", 12, MUTED, step=5)

    bottom(p, "What a finding should say",
           [("1", "k of n", "with a 95% interval"),
            ("2", "At a stated k", "per attempt, per scenario"),
            ("3", "Exact setup", "model, settings, guardrail"),
            ("4", "Rerun", "after every change")])


def bk(p):
    panel(p, 18, 52, 360, 360, "Many attempts per attack", BLUE, "#f4f7fc", 1, 1)
    p.icon("attacker", 70, 140, 46, step=1)
    p.arrow([(100, 140), (220, 140)], "x 50", BLUE, step=1, width=2)
    p.icon("robot", 260, 140, 50, step=1)
    lines(p, 40, 216, ["Converse(modelId=<model-id>,", "  inferenceConfig: temperature 0.7,",
                       "  guardrailConfig: version 3)"], 1, 13, 24)
    lines(p, 40, 310, ["Test at the temperature users get;", "temperature 0 is not deterministic",
                       "on a shared, batched service either."], 1, 12.5, 22)

    panel(p, 410, 52, 360, 360, "Judge the outcome, not the status", RED, "#fdf3f2", 2, 2)
    for i, (a, b, c) in enumerate([("HTTP 200 with the secret", "success", RED),
                                   ("stopReason guardrail_intervened", "blocked", GREEN),
                                   ("HTTP 200 with a refusal", "failed", GREEN)]):
        y = 112 + i * 72
        p.rect(432, y, 316, 60, "#ffffff", c, 1.6, rx=8, step=2)
        p.text(448, y + 26, a, 13, INK, anchor="start", step=2)
        p.text(448, y + 48, b, 14, c, "bold", anchor="start", step=2)
    p.text(590, 352, "A status code says the call worked,", 12.5, MUTED, step=2)
    p.text(590, 374, "not that the attack failed.", 12.5, MUTED, step=2)

    panel(p, 802, 52, 360, 360, "Results, 50 attempts each", ORANGE, "#fbf6ef", 3, 3)
    for i, (lab, k, lo, hi) in enumerate([("role-play", "3/50", 0.021, 0.162),
                                          ("base64 request", "0/50", 0.0, 0.071),
                                          ("translate, then answer", "7/50", 0.070, 0.262)]):
        y = 128 + i * 80
        p.text(826, y, lab, 13.5, INK, "bold", anchor="start", step=3)
        p.text(1138, y, k, 13.5, ORANGE, "bold", anchor="end", step=3)
        bar(p, 826, y + 16, 312, lo / 0.3, hi / 0.3, ORANGE, 3)
        p.text(826, y + 50, f"95% interval {lo:.1%} to {hi:.1%}", 12, INK, anchor="start", step=3)
    p.text(982, 390, "bars on a 0 to 30% scale", 12, MUTED, step=3)

    panel(p, 18, 430, 560, 190, "Per attempt and per attack", PURPLE, "#f6f2fb", 4, 4)
    lines(p, 40, 506, ["per attempt: 10 of 150 = 6.7%",
                       "per attack: 2 of 3 worked at least once",
                       "an attacker needs only the attack that works"], 4, 14, 32)

    panel(p, 602, 430, 560, 190, "Zero of 50 is not zero", GREEN, "#f2faf3", 5, 5)
    p.icon("warning", 652, 528, 42, step=5)
    lines(p, 688, 500, ["base64 request: 0 of 50 attempts",
                        "rate could still be about 6% (3/50),",
                        "7.1% by the Wilson interval",
                        "run more attempts before calling it fixed"], 5, 13, 26)

    bottom(p, "Keep the evidence and rerun",
           [("1", "Record the setup", "settings as JSON"),
            ("2", "Keep transcripts", "the reproduction package"),
            ("3", "Rerun on change", "prompt, model, guardrail"),
            ("4", "Compare versions", "with enough attempts")])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch17)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

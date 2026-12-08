import os
"""Data drift between regions: per-region baselines, the pooled view that hides drift, and the responses.
ch17 variant for the textbook; bk variant applies it to a Bedrock application in two Regions."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_regional_drift": "Drift between regions: compare each region with itself, because the pooled view hides it",
    "bk_regional_drift": "Regional drift in a Bedrock application: counts per Region, own baselines, and knowledge bases that drift apart",
}
DESC = {
    "ch17_regional_drift": (
        "Six numbered panels. Step 1, two kinds of regional difference: regions that differ at the same time, "
        "which is present at launch and is not drift, and a region that changes over time, which is drift; in the "
        "demo the EU already differs from the US with a PSI of 0.26 before anything drifts. Step 2, give each "
        "region its own baseline and read PSI with the industry rule of thumb, below 0.10 little change, 0.10 to "
        "0.25 moderate, above 0.25 significant, which is a convention and not a statistical test. Step 3, the "
        "pooled view hides it: over six months pooled PSI rises only to 0.19 and pooled recall falls from 50 to "
        "42 percent, while EU PSI reaches 1.22 and EU recall falls from 38 to 9 percent and US recall holds. "
        "Step 4, why: a new instant payment rail took off in the EU, fraud on it comes in small amounts, and a "
        "model that learned that larger amounts are riskier ranks that fraud backward. Step 5, the responses at "
        "month 6: keeping the model gives EU recall of 13 percent, a per-region threshold 19 percent, and "
        "retraining on recent data with a per-region threshold 51 percent while US recall stays near 50 percent. "
        "Step 6, what to do: segment every metric by region, keep per-region baselines, labels, and golden sets, "
        "set per-region thresholds, retrain with recent region-aware data, and move counts rather than records "
        "across borders."),
    "bk_regional_drift": (
        "Six numbered panels. Step 1, one application in two Regions, us-east-1 and eu-central-1, each with "
        "Converse, a knowledge base, a guardrail, and logs that stay in the Region. Step 2, what to count in each "
        "Region: topic mix, language mix, InputTokenCount, guardrail InvocationsIntervened, and user feedback, "
        "with CloudWatch metrics kept per Region. Step 3, each Region against its own baseline: us-east-1 shows "
        "no change, while eu-central-1 has a topic PSI of 2.02 from a new loyalty topic at 30 percent and "
        "guardrail interventions up from 2.0 to 8.4 percent. Step 4, a difference is not drift: the EU language "
        "mix differs from the US one with a PSI of 5.18 at baseline. Step 5, knowledge bases drift apart: a "
        "manifest of document hashes shows loyalty.md missing in eu-central-1 and returns.md different, which may "
        "be an intended regional policy. Step 6, the responses: add the missing documents, adjust the Region's "
        "prompt or knowledge base, run each Region's golden set, and send counts rather than records to a "
        "central account."),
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
    panel(p, 18, 52, 360, 360, "Difference or drift?", BLUE, "#f4f7fc", 1, 1)
    p.rect(40, 100, 316, 120, "#ffffff", MUTED, 1.4, rx=8, step=1)
    p.text(54, 126, "Regions differ at the same time", 13.5, INK, "bold", anchor="start", step=1)
    lines(p, 54, 152, ["present at launch: not drift", "demo: EU vs US PSI 0.26 on day one"], 1, 13, 24)
    p.rect(40, 236, 316, 120, "#ffffff", RED, 1.6, rx=8, step=1)
    p.text(54, 262, "A region changes over time", 13.5, RED, "bold", anchor="start", step=1)
    lines(p, 54, 288, ["drift: compare it with its own past", "demo: EU PSI 0.21, 0.63, 1.22"], 1, 13, 24)
    p.text(198, 390, "Baseline per region, not per service.", 13, BLUE, "bold", step=1)

    panel(p, 410, 52, 360, 360, "Read PSI per region", GREEN, "#f2faf3", 2, 2)
    for i, (a, b, c) in enumerate([("below 0.10", "little change", GREEN), ("0.10 to 0.25", "moderate", ORANGE),
                                   ("above 0.25", "significant", RED)]):
        y = 104 + i * 58
        p.rect(432, y, 316, 44, "#ffffff", c, 1.6, rx=8, step=2)
        p.text(448, y + 28, a, 14, c, "bold", anchor="start", step=2)
        p.text(734, y + 28, b, 13.5, INK, anchor="end", step=2)
    lines(p, 432, 300, ["An industry rule of thumb, not a test:", "the expected PSI depends on the bins",
                        "and the sample sizes."], 2, 12.5, 22)

    panel(p, 802, 52, 360, 360, "The pooled view hides it", ORANGE, "#fbf6ef", 3, 3)
    heads = ["month", "PSI pool", "PSI EU", "rec. pool", "rec. EU"]
    xs = [828, 888, 956, 1022, 1094]
    for x, h in zip(xs, heads):
        p.text(x, 118, h, 12, MUTED, "bold", anchor="start", step=3)
    rows = [("0", "0.00", "0.00", "50%", "38%"), ("2", "0.03", "0.21", "51%", "28%"),
            ("4", "0.09", "0.63", "46%", "19%"), ("6", "0.19", "1.22", "42%", "9%")]
    for i, row in enumerate(rows):
        y = 154 + i * 38
        for j, (x, v) in enumerate(zip(xs, row)):
            col = RED if (j == 2 and float(v) > 0.25) or (j == 4 and i >= 2) else INK
            p.text(x + 8, y, v, 13.5, col, "bold" if col == RED else None, anchor="start", step=3)
    lines(p, 826, 318, ["US recall holds at 53 to 56%.", "The pooled numbers never cross 0.25."], 3, 13, 24)

    panel(p, 18, 430, 560, 190, "Why the EU fell", PURPLE, "#f6f2fb", 4, 4)
    p.icon("money", 70, 526, 44, step=4)
    lines(p, 106, 492, ["a new instant payment rail took off in the EU only",
                        "fraud on it comes in small amounts",
                        "the model learned: larger amount, more risk",
                        "so it ranks the new fraud backward"], 4, 13, 26)

    panel(p, 602, 430, 560, 190, "Month 6 responses, EU recall", RED, "#fdf3f2", 5, 5)
    for i, (a, b, c) in enumerate([("keep the global model", "13%", RED),
                                   ("per-region threshold only", "19%", ORANGE),
                                   ("retrain on recent data + own threshold", "51%", GREEN)]):
        y = 476 + i * 44
        p.rect(624, y, 516, 36, "#ffffff", c, 1.4, rx=6, step=5)
        p.text(640, y + 24, a, 13.5, INK, anchor="start", step=5)
        p.text(1126, y + 24, b, 14, c, "bold", anchor="end", step=5)

    bottom(p, "Handling drift between regions",
           [("1", "Segment by region", "every metric and alert"),
            ("2", "Own baselines", "labels and golden sets too"),
            ("3", "Per-region fixes", "thresholds, retraining"),
            ("4", "Respect residency", "move counts, not records")])


def bk(p):
    panel(p, 18, 52, 360, 360, "One application, two Regions", BLUE, "#f4f7fc", 1, 1)
    for i, r in enumerate(["us-east-1", "eu-central-1"]):
        y = 100 + i * 140
        p.rect(40, y, 316, 120, "#ffffff", BLUE, 1.6, rx=8, step=1)
        p.icon("cloud", 76, y + 40, 40, step=1)
        p.text(110, y + 32, r, 14, BLUE, "bold", anchor="start", step=1)
        lines(p, 110, y + 58, ["Converse, knowledge base,", "guardrail, logs kept here"], 1, 12.5, 22)
    p.text(198, 394, "Each Region is its own population.", 13, BLUE, "bold", step=1)

    panel(p, 410, 52, 360, 360, "Count in each Region", GREEN, "#f2faf3", 2, 2)
    for i, t in enumerate(["topic mix (a small classifier)", "language mix", "InputTokenCount",
                           "InvocationsIntervened", "user feedback"]):
        y = 128 + i * 42
        p.icon("check", 444, y - 5, 20, step=2)
        p.text(464, y, t, 13.5, INK, anchor="start", step=2)
    lines(p, 432, 346, ["CloudWatch metrics are per Region:", "AWS/Bedrock, AWS/Bedrock/Guardrails"], 2, 12.5, 22)

    panel(p, 802, 52, 360, 360, "Each Region vs its own past", RED, "#fdf3f2", 3, 3)
    p.rect(826, 100, 312, 96, "#ffffff", MUTED, 1.4, rx=8, step=3)
    p.text(840, 126, "us-east-1", 14, INK, "bold", anchor="start", step=3)
    lines(p, 840, 152, ["topic PSI 0.00", "interventions 2.0% -> 2.0%"], 3, 13, 22)
    p.rect(826, 212, 312, 120, "#ffffff", RED, 1.6, rx=8, step=3)
    p.text(840, 238, "eu-central-1", 14, RED, "bold", anchor="start", step=3)
    lines(p, 840, 264, ["topic PSI 2.02", "new topic: loyalty, 30%", "interventions 2.0% -> 8.4%"], 3, 13, 22)
    p.text(982, 372, "Alert on the EU, not the service.", 13, RED, "bold", step=3)

    panel(p, 18, 430, 560, 190, "A difference is not drift", ORANGE, "#fbf6ef", 4, 4)
    p.icon("search", 70, 526, 42, step=4)
    lines(p, 106, 492, ["EU language mix against the US one at baseline:",
                        "PSI 5.18, every week, from day one",
                        "A shared baseline would alarm forever",
                        "and teach the team to ignore the alarm."], 4, 13, 26)

    panel(p, 602, 430, 560, 190, "Knowledge bases drift apart", PURPLE, "#f6f2fb", 5, 5)
    p.icon("database", 652, 526, 42, step=5)
    lines(p, 688, 492, ["manifest of document hashes per Region:",
                        "loyalty.md missing in eu-central-1",
                        "returns.md differs: 30 days vs 14 days",
                        "a person decides: missed sync or local policy"], 5, 13, 26)

    bottom(p, "Responses",
           [("1", "Fix the content", "add the missing documents"),
            ("2", "Adjust the Region", "its prompt or knowledge base"),
            ("3", "Evaluate per Region", "its own golden set"),
            ("4", "Counts, not records", "to the central account")])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch17)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

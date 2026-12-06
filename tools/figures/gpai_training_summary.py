import os
"""Article 53(1)(c) and (d) of the EU AI Act: the copyright policy and the public summary of training content that
every provider of a general-purpose AI model owes, what stays private, who must comply, and when.
One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_gpai_training_summary": "What a general-purpose AI provider must publish about its training data",
    "bk_gpai_training_summary": "What the provider of a Bedrock model must publish about its training data",
}
DESC = ("Six numbered parts. Step 1, training data comes from six kinds of source that the Commission template "
        "lists in its Section 2: public datasets, licensed and other private datasets, crawled and scraped web data, "
        "user data, synthetic data, and other sources. Step 2, the copyright policy of Article 53(1)(c): the "
        "provider's crawler reads robots.txt and skips any site that reserves its rights against that crawler, "
        "follows other machine-readable opt-outs, does not get around paywalls, skips piracy domains, and gives "
        "rights holders a contact point for complaints, the last three as commitments of the Code of Practice. Step 3, the public summary of Article 53(1)(d), on the "
        "mandatory template: general information with data sizes in wide ranges, the data sources with the top 10 "
        "percent of crawled domains by size, or for a small or medium-sized enterprise the top 5 percent or 1,000 "
        "domains, whichever is lower, and how opt-outs were honored and illegal content removed. It is published "
        "on the provider's website and distribution channels when the model goes on the market, and after further "
        "training it is updated every six months, or sooner if the change is significant. Step 4, what stays "
        "private: the data itself, lists of individual works, the exact data mix, and trade secrets. ")
TAIL = {
    "ch17_gpai_training_summary": (
        "Step 5, who must comply: every provider, including open-source providers, whose exemption covers only "
        "the documentation duties, and a downstream modifier that uses more than one third of the original training "
        "compute, which then reports only the data of its modification. Step 6, the timeline: the duties apply from "
        "August 2, 2025, the AI Office can fine up to 3 percent of worldwide annual turnover or 15 million euros, "
        "whichever is higher, from August 2, 2026, and models placed on the market before August 2, 2025 must "
        "comply by August 2, 2027."),
    "bk_gpai_training_summary": (
        "Step 5, the Bedrock view: when you call a model on Amazon Bedrock the duties sit with its provider, such as "
        "Amazon for Nova; if you modify a model with more than one third of its original training compute you become "
        "the provider of the modified model and report only the data of your modification; and the Bedrock Knowledge "
        "Bases Web Crawler follows robots.txt under RFC 9309 as the bedrockbot user agent. Step 6, the timeline: "
        "the duties apply from August 2, 2025, the AI Office can fine up to 3 percent of worldwide annual turnover "
        "or 15 million euros, whichever is higher, from August 2, 2026, and models placed on the market before "
        "August 2, 2025 must comply by August 2, 2027."),
}


def lines(p, x, y, rows, step, size=13, gap=20, color=INK, anchor="start"):
    for i, r in enumerate(rows):
        bold = r.startswith("*")
        p.text(x, y + i * gap, r.lstrip("*"), size, color, "bold" if bold else "normal", anchor=anchor, step=step)


def draw(name):
    bk = name.startswith("bk_")
    p = Fig(1180, 790, LABELS[name], DESC + TAIL[name])

    # ---------- 1: sources ----------
    p.rect(18, 52, 360, 330, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 84, "Where training data comes from", 16.5, BLUE, "bold", anchor="start", step=1)
    p.text(36, 106, "template Section 2 asks about each kind", 12.5, MUTED, anchor="start", step=1)
    src = [("database", "2.1", "Public datasets"), ("document", "2.2", "Licensed and private data"),
           ("bot", "2.3", "Crawled and scraped web"), ("user", "2.4", "User data"),
           ("gear", "2.5", "Synthetic data"), ("nodes", "2.6", "Other sources")]
    for i, (ic, sec, t) in enumerate(src):
        y = 140 + i * 39
        p.icon(ic, 56, y, 30, step=1)
        p.text(84, y + 5, sec, 13.5, BLUE, "bold", anchor="start", step=1)
        p.text(116, y + 5, t, 13.5, INK, "bold" if sec == "2.3" else "normal", anchor="start", step=1)
    p.badge(1, 352, 76, step=1)

    # ---------- 2: copyright policy ----------
    p.rect(410, 52, 360, 330, "#f2faf3", GREEN, 2, rx=12, step=2)
    p.text(428, 84, "Copyright policy, Article 53(1)(c)", 16.5, GREEN, "bold", anchor="start", step=2)
    p.rect(428, 100, 186, 76, "#ffffff", MUTED, 1.2, rx=6, step=2)
    for i, t in enumerate(["robots.txt", "User-agent: TrainBot", "Disallow: /"]):
        p.text(440, 122 + i * 20, t, 12.5, INK, "bold" if i == 0 else "normal", anchor="start", step=2)
    p.icon("bot", 668, 136, 44, step=2)
    p.text(700, 128, "rights", 13, RED, "bold", anchor="start", step=2)
    p.text(700, 146, "reserved:", 13, RED, "bold", anchor="start", step=2)
    p.text(700, 164, "skip", 13, RED, "bold", anchor="start", step=2)
    lines(p, 428, 204, ["*Required: honor rights reservations made",
                        "*under Article 4(3) of the 2019 Directive,",
                        "such as robots.txt rules for the crawler",
                        "and other machine-readable opt-outs",
                        "*Code of Practice signatories also commit to:",
                        "not get around paywalls or logins,",
                        "skip piracy domains, and give rights",
                        "holders a contact point and complaint route"], 2, size=13, gap=20)
    p.badge(2, 744, 76, step=2, color=GREEN)

    # ---------- 3: public summary ----------
    p.rect(802, 52, 360, 330, "#fbf6ef", ORANGE, 2, rx=12, step=3)
    p.text(820, 84, "Public summary, Article 53(1)(d)", 16.5, ORANGE, "bold", anchor="start", step=3)
    p.text(820, 106, "on the Commission's mandatory template", 12.5, MUTED, anchor="start", step=3)
    lines(p, 820, 136, ["*1 General information",
                        "modalities; size in wide ranges, such as",
                        "1 billion to 10 trillion text tokens",
                        "*2 Data sources",
                        "crawled: top 10% of domains by size;",
                        "an SME: top 5% or 1,000, whichever is lower",
                        "*3 Processing",
                        "how opt-outs were honored and illegal",
                        "content removed",
                        "*Published with the model; after further training,",
                        "*updated every six months, or sooner if significant"], 3, size=13, gap=21)
    p.badge(3, 1136, 76, step=3, color=ORANGE)

    p.arrow([(378, 217), (410, 217)], None, INK, step=2, width=2.6)
    p.arrow([(770, 217), (802, 217)], None, INK, step=3, width=2.6)

    # ---------- 4: what stays private ----------
    p.rect(18, 402, 560, 196, "#fdf3f2", RED, 2, rx=12, step=4)
    p.text(36, 434, "Not published", 16.5, RED, "bold", anchor="start", step=4)
    p.icon("lock", 182, 428, 30, step=4)
    lines(p, 36, 466, ["*The training data itself, and no list of individual works",
                       "*The exact data mix or how the data was weighted",
                       "*Trade secrets, such as licensing terms and curation methods",
                       "Recital 107: the summary is comprehensive in scope, not technically",
                       "detailed, so that rights holders can decide whether to act."], 4, size=13.5, gap=24)
    p.badge(4, 552, 426, step=4, color=RED)

    # ---------- 5: who must comply ----------
    p.rect(602, 402, 560, 196, "#f6f2fb", PURPLE, 2, rx=12, step=5)
    if not bk:
        p.text(620, 434, "Who must comply", 16.5, PURPLE, "bold", anchor="start", step=5)
        lines(p, 620, 466, ["*Every provider of a general-purpose AI model",
                            "*Open-source providers too: Article 53(2) waives the",
                            "documentation duties (a) and (b), never (c) or (d)",
                            "*A downstream modifier that uses over one third of the",
                            "original training compute becomes a provider and",
                            "reports only the data of its modification"], 5, size=13.5, gap=24)
    else:
        p.text(620, 434, "The Amazon Bedrock view", 16.5, PURPLE, "bold", anchor="start", step=5)
        lines(p, 620, 466, ["*Calling a model: the duties sit with its provider,",
                            "such as Amazon for Nova; read its published summary",
                            "*Modifying with over one third of the original compute:",
                            "you become the provider of the modified model",
                            "*Knowledge Bases Web Crawler: user agent bedrockbot,",
                            "follows robots.txt under RFC 9309"], 5, size=13.5, gap=24)
    p.badge(5, 1136, 426, step=5, color=PURPLE)

    # ---------- 6: timeline ----------
    p.rect(18, 618, 1144, 158, "#fbfbfd", MUTED, 2, rx=12, step=6)
    p.text(36, 650, "When the duties bite", 16.5, INK, "bold", anchor="start", step=6)
    tx0, tx1, ty = 120, 1080, 692
    p.arrow([(tx0 - 40, ty), (tx1 + 50, ty)], None, MUTED, step=6, width=2.4)
    marks = [(tx0 + 40, "August 2, 2025", ["duties apply to models placed", "on the market from this date"], BLUE),
             ((tx0 + tx1) / 2, "August 2, 2026", ["AI Office can fine up to 3% of", "worldwide turnover or 15 million",
                                                  "euros, whichever is higher"], RED),
             (tx1 - 40, "August 2, 2027", ["deadline for models placed on", "the market before August 2, 2025"],
              ORANGE)]
    for x, d, body, c in marks:
        p.circle(x, ty, 8, c, c, 2, step=6)
        p.text(x, ty - 16, d, 14, c, "bold", step=6)
        for j, t in enumerate(body):
            p.text(x, ty + 28 + j * 18, t, 12.5, INK, step=6)
    p.badge(6, 1136, 642, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

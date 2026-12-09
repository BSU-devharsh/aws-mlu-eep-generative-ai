import os
"""Open datasets as a supply chain: what each check proves, an intake gate, provenance, lineage and chain of custody,
and matching an advisory through the register, inventory, and AIBOM. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "An open dataset is a supply chain: gate it, record where it came from, and know where it runs"
LABELS = {"ch17_dataset_intake": TITLE, "bk_dataset_intake": TITLE}
ALT = (
    "Four numbered panels. Step 1, what an open dataset can carry and what each check proves, poisoned rows, label "
    "errors, and a license that forbids the intended use, with label errors averaging at least 3.3 percent across 10 "
    "benchmark test sets and licenses omitted on more than 70 percent and wrong on more than 50 percent of datasets "
    "on popular hosting sites, while a checksum and a malware scan show only that the file is intact as published "
    "and a dataset card states the publisher's claims, and in the demo a model trained on the file as received "
    "scored 99.9 percent accuracy while its hidden trigger worked every time. Step 2, the intake gate, from the "
    "source to quarantine, checks, approval, and an internal mirror, comparing the hash with the publisher's, "
    "reading the license at the original source, and screening for label disagreement, rare one-sided tokens, "
    "duplicates, and personal data, which in the demo removed 52 of 60 label errors and all 25 trigger rows and "
    "cut trigger success to 0, while the label check alone missed every poison. Step 3, three records for three "
    "questions, provenance for origin, license, and consent, lineage for every transformation and which data "
    "version trained which model, and a tamper-evident chain of custody for who handled the data, when, and why, "
    "which in the demo broke at entry 2 when one actor was rewritten, noting that classification and retention "
    "schedules do not show where data came from, and that CycloneDX ML-BOM and SPDX 3.0 AI and Dataset profiles "
    "carry these facts. Step 4, the AI risk register, the inventory of where each system runs, and the AIBOM of what "
    "each contains are joined so an advisory about a dataset found 2 affected deployments and one about a library "
    "found 3, each with its owner, while bans, meetings, and more feeds located none.")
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


def chain(p, x0, y, items, gap, n, size=42):
    xs = [x0 + i * gap for i in range(len(items))]
    for x, (ic, lab, sub) in zip(xs, items):
        p.icon(ic, x, y, size, lab, sub, step=n, label_size=13)
    for a, b in zip(xs, xs[1:]):
        p.arrow([(a + size / 2 + 4, y), (b - size / 2 - 4, y)], step=n)


def figure(p):
    y, h = 54, 258
    panel(p, 18, y, 566, h, "What an open dataset can carry, and what checks prove", RED, "#fdf3f2", 1)
    lines(p, 34, y + 62, ["Poisoned rows, label errors, a license that forbids your use.",
                          "Label errors: at least 3.3% on average across 10 test sets.",
                          "Licenses: omitted on over 70%, wrong on over 50% of datasets.",
                          "*Checksum and malware scan: intact as published, nothing more.",
                          "*Dataset card: the publisher's claims, not verification.",
                          "*Evaluation after training: misses targeted poisoning.",
                          "!Demo: 99.9% accuracy, and the trigger worked every time.",
                          "!A mirror that altered 3 labels failed the hash check."], 1)

    panel(p, 596, y, 566, h, "The intake gate, before anything trains on it", GREEN, "#f1f8f1", 2)
    chain(p, 652, y + 80, [("cloud", "source", "pin version"), ("lock", "quarantine", "no training"),
                           ("search", "checks", "hash, license"), ("check", "approve", "named owner"),
                           ("database", "mirror", "serve from here")], 113, 2)
    lines(p, 612, y + 160, ["Screen for label disagreement, rare one-sided tokens,",
                            "duplicates, and personal data; read the license at the source.",
                            "+Demo: 52 of 60 label errors and all 25 trigger rows removed;",
                            "+trigger success fell from 100% to 0%.",
                            "!The label check alone missed every poison."], 2)

    y2, h2 = 324, 246
    panel(p, 18, y2, 566, h2, "Three records answer three different questions", PURPLE, "#f6f2fb", 3)
    lines(p, 34, y2 + 62, ["*Provenance: where it came from, license, and consent.",
                           "*Lineage: each transformation; which data trained which model.",
                           "*Chain of custody: who handled it, when, and why; tamper-evident.",
                           "+Demo: rewriting one actor broke the hash chain at entry 2.",
                           "!Classification says how sensitive; retention, how long.",
                           "!Neither says where the data came from.",
                           "Bills: CycloneDX ML-BOM; SPDX 3.0 AI and Dataset profiles.",
                           "AI RMF GOVERN 1.6: inventory your AI systems."], 3)

    panel(p, 596, y2, 566, h2, "From an advisory to every affected deployment", BLUE, "#f4f7fc", 4)
    chain(p, 666, y2 + 84, [("warning", "advisory", "dataset or library"), ("document", "AIBOM", "what it contains"),
                            ("rack", "inventory", "where it runs"), ("logbook", "register", "owner and risk")], 141, 4)
    lines(p, 612, y2 + 170, ["+Demo: reviews-2k 1.0 found in 2 deployments, owner m.chen.",
                             "+tokenizer-lib 0.9.1 found in 3 deployments, 2 owners.",
                             "!Bans, meetings, and more feeds: 0 deployments located.",
                             "Compare deployments with the AIBOM to catch drift."], 4)


def draw(name):
    p = Fig(1180, 588, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

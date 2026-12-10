import os
"""Why temperature 0 still varies: a request joins a batch, the kernel splits its sums by batch size, rounding depends
on the order of additions, a near tie flips the next token, the rest of the reply follows, and what to do about it.
One drawing, two label sets: ch17 and the Bedrock book (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch17_llm_nondeterminism": {
        "title": "Why temperature 0 still varies: batches, rounding order, a near tie, and what it means for security",
        "you": "you, temperature 0", "others": "other users", "srv": "inference server", "srv_icon": "server",
        "p1": ["The batch size depends on traffic you", "cannot see. The same kernel on the same",
               "batch gives the same bits every time."],
        "p2": ["Small batches split each sum to keep cores", "busy: RMSNorm, matmul split-K, attention",
               "split-KV. The forward pass has no atomic adds."],
        "p6_title": "Fixes, and what it means for security",
        "p6": [("check", GREEN, ["Batch-invariant kernels: 1 distinct reply", "of 1,000, in 42 s instead of 26 s."]),
               ("warning", RED, ["Batch neighbors interact: a victim's prompt", "was recovered from a mixture-of-experts batch."]),
               ("check", GREEN, ["Verify a provider with a drift-tolerant", "fingerprint such as TOPLOC, not a hash."]),
               ("check", GREEN, ["Keep outputs as evidence, and test", "properties instead of exact bytes."])],
    },
    "bk_llm_nondeterminism": {
        "title": "Why the same Converse request at temperature 0 can return different text, and what to do on Amazon Bedrock",
        "you": "Converse, temperature 0", "others": "other customers", "srv": "Bedrock endpoint", "srv_icon": "cloud",
        "p1": ["The batch depends on other customers'", "traffic, and a cross-Region inference",
               "profile also picks the Region."],
        "p2": ["Small batches split each sum to keep cores", "busy. On a shared service these kernels",
               "belong to the provider, not to you."],
        "p6_title": "What to do on Amazon Bedrock",
        "p6": [("check", GREEN, ["Turn on model invocation logging and keep", "each reply with its model ID and settings."]),
               ("check", GREEN, ["Test the label, schema, or refusal,", "not the exact bytes of the reply."]),
               ("check", GREEN, ["Serve repeats from a cache keyed on the", "model ID, the settings, and the prompt."]),
               ("check", BLUE, ["Serving a model yourself with vLLM:", "set VLLM_BATCH_INVARIANT=1."])],
    },
}

PW, PH = 374, 336
COLS = [18, 403, 788]
ROWS = [52, 404]


def panel(p, col, row, title, step, color):
    x, y = COLS[col], ROWS[row]
    p.rect(x, y, PW, PH, "#ffffff" if (col + row) % 2 else "#f7f9fb", "#52606d", 2, rx=12, step=step)
    p.badge(step, x + 26, y + 26, step=step, color=color)
    p.text(x + 48, y + 31, title, 15, INK, "bold", anchor="start", step=step)
    return x, y


def lines(p, x, y, rows, step, size=12.5, color=INK, gap=18):
    for i, ln in enumerate(rows):
        assert text_width(ln, size) <= PW - 36, ln
        p.text(x + 18, y + i * gap, ln, size, color, anchor="start", step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Six numbered panels in two rows. A request joins a batch on a shared server; the kernel splits its sums "
            "by batch size; rounding depends on the order of additions; a near tie flips the next token; the rest of "
            "the reply follows the flip; and a last panel lists what to do.")
    # 1: the batch
    x, y = panel(p, 0, 0, "Your request joins a batch", 1, BLUE)
    p.icon("user-laptop", x + 94, y + 96, 54, L["you"], None, step=1, label_size=12.5)
    p.icon("group", x + 94, y + 206, 54, L["others"], None, step=1, label_size=12.5)
    p.icon(L["srv_icon"], x + 296, y + 150, 62, L["srv"], None, step=1, label_size=12.5)
    p.arrow([(x + 126, y + 100), (x + 260, y + 140)], None, BLUE, step=1)
    p.arrow([(x + 126, y + 202), (x + 260, y + 162)], None, MUTED, step=1)
    lines(p, x, y + 276, L["p1"], 1)
    # 2: the split
    x, y = panel(p, 1, 0, "The kernel splits its sums by batch size", 2, BLUE)
    cw = (PW - 40) / 16
    for r, (b, k) in enumerate([(1, 16), (4, 4), (16, 1)]):
        yy = y + 64 + r * 62
        p.text(x + 20, yy, f"batch {b}: {k} partial sum{'s' if k > 1 else ''}", 12.5, INK, "bold", anchor="start",
               step=2)
        per = 16 // k
        for g in range(k):
            fill = ["#dbe7f6", "#f6e7d6"][g % 2]
            p.rect(x + 20 + g * per * cw, yy + 8, per * cw - 3, 24, fill, BLUE, 1.2, rx=3, step=2)
    lines(p, x, y + 276, L["p2"], 2)
    # 3: rounding
    x, y = panel(p, 2, 0, "Rounding depends on the order", 3, ORANGE)
    p.text(x + 20, y + 72, "(0.1 + 1e20) - 1e20 = 0", 15, INK, "bold", anchor="start", step=3)
    p.text(x + 20, y + 102, "0.1 + (1e20 - 1e20) = 0.1", 15, INK, "bold", anchor="start", step=3)
    p.text(x + 20, y + 146, "Demo: one logit, 1,024 float32 terms", 12.5, MUTED, anchor="start", step=3)
    p.text(x + 20, y + 172, "batch 1, 16 splits:   -15.463319778", 13.5, INK, anchor="start", step=3)
    p.text(x + 20, y + 196, "batch 16, 1 split:    -15.463298798", 13.5, INK, anchor="start", step=3)
    p.text(x + 20, y + 232, "Same batch size twice: identical bits.", 12.5, MUTED, anchor="start", step=3)
    lines(p, x, y + 276, ["Floating-point addition is not associative,", "so the same numbers summed in another",
                          "order differ in the last bits."], 3)
    # 4: near tie
    x, y = panel(p, 0, 1, "A near tie flips the next token", 4, ORANGE)
    p.text(x + 20, y + 66, "after: ... born on May 11, 1918, in", 12.5, MUTED, anchor="start", step=4)
    for r, (lab, w, col) in enumerate([("Queens,", 268, BLUE), ("New York City,", 266, PURPLE)]):
        yy = y + 84 + r * 44
        p.rect(x + 20, yy, w, 26, col, col, 1, rx=3, step=4, opacity=0.85)
        p.text(x + 28, yy + 18, lab, 13, "#ffffff", "bold", anchor="start", step=4)
    p.text(x + 20, y + 196, "Greedy decoding takes the larger logit, so", 12.5, INK, anchor="start", step=4)
    p.text(x + 20, y + 214, "a gap below the rounding error decides.", 12.5, INK, anchor="start", step=4)
    lines(p, x, y + 258, ["Thinking Machines: 1,000 runs agreed for", "102 tokens. At token 103, 992 said Queens,",
                          "New York, and 8 said New York City."], 4)
    # 5: the ripple
    x, y = panel(p, 1, 1, "Every later token builds on the flip", 5, PURPLE)
    p.rect(x + 20, y + 120, 112, 40, "#f2f4f6", INK, 1.5, rx=6, step=5)
    p.text(x + 76, y + 145, "... 1918, in", 13, INK, "bold", step=5)
    for r, (lab, col) in enumerate([("Queens, New York ...", BLUE), ("New York City ...", PURPLE)]):
        yy = y + 70 + r * 100
        p.rect(x + 196, yy, 160, 40, "#ffffff", col, 2, rx=6, step=5)
        p.text(x + 276, yy + 25, lab, 13, col, "bold", step=5)
        p.arrow([(x + 132, y + 140), (x + 196, yy + 20)], None, col, step=5)
    lines(p, x, y + 258, ["Each token conditions on all before it, so", "one flip sends the rest down another path:",
                          "80 distinct replies from 1,000 requests."], 5)
    # 6: what to do
    x, y = panel(p, 2, 1, L["p6_title"], 6, GREEN)
    for r, (ic, col, rows) in enumerate(L["p6"]):
        yy = y + 64 + r * 66
        p.icon(ic, x + 36, yy + 10, 26, None, None, step=6)
        for i, ln in enumerate(rows):
            assert text_width(ln, 12.5) <= PW - 70, ln
            p.text(x + 58, yy + 8 + i * 18, ln, 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

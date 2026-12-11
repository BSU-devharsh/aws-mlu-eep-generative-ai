import os, json, math
"""AI basics for security work: discriminative and generative models, LLM and SLM, epochs and validation,
compression, prompting styles, and data types with balancing. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out", "")
CURVE = json.load(open(os.path.join(HERE, "ai_basics_curve.json")))

LABELS = {
    "ch17_ai_basics": {"title": "AI basics that change a security decision: model type, size, training, compression, prompts, and data",
                       "p2": ["An SLM can run where the data lives; its", "weights then ship with the app, so treat", "them as exposed."]},
    "bk_ai_basics": {"title": "AI basics behind a Bedrock choice: model type, size, training, compression, prompts, and data",
                     "p2": ["On Bedrock, smaller models in a family cost", "less per token; test each one, because a", "size change is a model change."]},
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


def lines(p, x, y, rows, step, size=12.5, color=INK, gap=18, indent=18, bold=False):
    for i, ln in enumerate(rows):
        assert text_width(ln, size) <= PW - indent - 14, ln
        p.text(x + indent, y + i * gap, ln, size, color, "bold" if bold else None, anchor="start", step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"], "Six numbered panels in two rows: discriminative and generative models, large and "
            "small language models, epochs with training and validation loss, compression, prompting styles, and "
            "data types with balancing.")
    # 1 discriminative vs generative
    x, y = panel(p, 0, 0, "Discriminative or generative", 1, BLUE)
    import random
    r = random.Random(3)
    for cx, cy, col in [(x + 95, y + 135, BLUE), (x + 165, y + 95, RED)]:
        for _ in range(14):
            p.raw(f'<circle cx="{cx + r.gauss(0, 13):.1f}" cy="{cy + r.gauss(0, 11):.1f}" r="3.4" fill="{col}"/>', step=1)
    p.raw(f'<line x1="{x + 70}" y1="{y + 70}" x2="{x + 200}" y2="{y + 160}" stroke="{INK}" stroke-width="2"/>', step=1)
    p.text(x + 60, y + 182, "boundary: P(label | input)", 11.5, INK, "bold", anchor="start", step=1)
    for cx, cy, col in [(x + 280, y + 135, BLUE), (x + 315, y + 95, RED)]:
        p.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="24" fill="none" stroke="{col}" stroke-width="2"/>', step=1)
        p.raw(f'<circle cx="{cx}" cy="{cy}" r="3.4" fill="{col}"/>', step=1)
    p.raw(f'<circle cx="{x + 345}" cy="{y + 160}" r="4" fill="none" stroke="{ORANGE}" stroke-width="2"/>', step=1)
    p.text(x + 238, y + 182, "density: P(input | label)", 11.5, INK, "bold", anchor="start", step=1)
    lines(p, x, y + 222, ["Discriminative models separate classes;", "generative models learn the data itself, so",
                          "they can sample new records and flag an", "input unlike any training data."], 1)
    # 2 LLM vs SLM
    x, y = panel(p, 1, 0, "Large and small language models", 2, PURPLE)
    p.icon("rack", x + 95, y + 105, 70, None, None, step=2)
    p.text(x + 95, y + 160, "LLM", 13, INK, "bold", step=2)
    p.text(x + 95, y + 178, "tens to hundreds of", 11.5, INK, step=2)
    p.text(x + 95, y + 194, "billions of parameters", 11.5, INK, step=2)
    p.icon("phone", x + 275, y + 112, 46, None, None, step=2)
    p.text(x + 275, y + 160, "SLM", 13, INK, "bold", step=2)
    p.text(x + 275, y + 178, "phi-3-mini: 3.8 billion,", 11.5, INK, step=2)
    p.text(x + 275, y + 194, "runs on a phone", 11.5, INK, step=2)
    lines(p, x, y + 236, L["p2"], 2)
    # 3 epochs and validation
    x, y = panel(p, 2, 0, "Epochs and a validation split", 3, ORANGE)
    X0, Y0, W, H = x + 46, y + 230, 300, 160
    sx = lambda e: X0 + W * (math.sqrt(e) - 1) / (math.sqrt(200) - 1)
    sy = lambda v: Y0 - H * v / 1.2
    p.raw(f'<line x1="{X0}" y1="{Y0}" x2="{X0 + W}" y2="{Y0}" stroke="{MUTED}" stroke-width="1.5"/>', step=3)
    p.raw(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y0 - H}" stroke="{MUTED}" stroke-width="1.5"/>', step=3)
    for key, col in [(1, BLUE), (2, RED)]:
        pts = " ".join(f"{sx(c[0]):.1f},{sy(c[key]):.1f}" for c in CURVE)
        p.raw(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.2"/>', step=3)
    p.raw(f'<line x1="{sx(6):.1f}" y1="{Y0}" x2="{sx(6):.1f}" y2="{Y0 - H}" stroke="{GREEN}" stroke-width="1.6" stroke-dasharray="5 4"/>', step=3)
    for e in (1, 6, 50, 200):
        p.text(sx(e), Y0 + 15, str(e), 11, MUTED, step=3)
    p.text(X0 + W, Y0 + 30, "epoch", 11, MUTED, anchor="end", step=3)
    p.text(sx(6) + 6, Y0 - H + 12, "stop at 6", 11.5, GREEN, "bold", anchor="start", step=3)
    p.text(X0 + W, sy(1.107) - 8, "validation loss", 11.5, RED, "bold", anchor="end", step=3)
    p.text(X0 + W, sy(0.023) - 8, "training loss", 11.5, BLUE, "bold", anchor="end", step=3)
    lines(p, x, y + 282, ["Training loss keeps falling; validation loss", "turns at epoch 6, where training should stop."], 3)
    # 4 compression
    x, y = panel(p, 0, 1, "Compression", 4, GREEN)
    rows = [("quantize", "32-bit to 8-bit codes:", "128 to 36 bytes, 76% kept"),
            ("prune", "drop small weights:", "32 to 8 weights, 79%"),
            ("distill", "a small student learns", "a large teacher's outputs")]
    for k, (tag, a, b) in enumerate(rows):
        yy = y + 70 + k * 62
        p.rect(x + 18, yy - 4, 88, 30, "#e3f1e4", GREEN, 1.3, rx=6, step=4)
        p.text(x + 62, yy + 16, tag, 12.5, GREEN, "bold", step=4)
        p.text(x + 118, yy + 8, a, 12, INK, "bold", anchor="start", step=4)
        p.text(x + 118, yy + 25, b, 12, INK, anchor="start", step=4)
    lines(p, x, y + 274, ["Test every compressed copy again: a model", "can change behavior once quantized."], 4)
    # 5 prompting styles
    x, y = panel(p, 1, 1, "Prompting styles", 5, RED)
    colors = {"s": PURPLE, "u": BLUE, "a": GREEN}
    for k, (nm, seq) in enumerate([("zero-shot", "su"), ("one-shot", "suau"), ("few-shot", "suauau")]):
        yy = y + 70 + k * 40
        p.text(x + 18, yy + 15, nm, 12.5, INK, "bold", anchor="start", step=5)
        for j, ch in enumerate(seq):
            bx = x + 110 + j * 40
            p.rect(bx, yy, 32, 22, colors[ch], colors[ch], 1, rx=4, step=5)
            p.text(bx + 16, yy + 16, ch, 12, "#ffffff", "bold", step=5)
    p.text(x + 18, y + 208, "s system   u user   a assistant (example answer)", 11.5, MUTED, anchor="start", step=5)
    lines(p, x, y + 238, ["A role goes in the system message; a", "template puts untrusted text in a delimited",
                          "slot that the system message calls data."], 5)
    # 6 data types and balancing
    x, y = panel(p, 2, 1, "Data types and balancing", 6, BLUE)
    for k, (ic, lab, sub) in enumerate([("database", "structured", "tables"), ("document", "semi-structured", "JSON, logs"),
                                        ("camera", "unstructured", "text, images")]):
        cx = x + 68 + k * 118
        p.icon(ic, cx, y + 92, 44, None, None, step=6)
        p.text(cx, y + 132, lab, 12, INK, "bold", step=6)
        p.text(cx, y + 149, sub, 11.5, MUTED, step=6)
    p.rect(x + 18, y + 172, 338, 56, "#fdecea", RED, 1.3, rx=8, step=6)
    p.text(x + 30, y + 194, "oversample before the split: recall 100%", 12, RED, "bold", anchor="start", step=6)
    p.text(x + 30, y + 214, "oversample after the split: recall 38%", 12, GREEN, "bold", anchor="start", step=6)
    lines(p, x, y + 262, ["Augment and rebalance only the training split,", "or copies leak into validation."], 6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

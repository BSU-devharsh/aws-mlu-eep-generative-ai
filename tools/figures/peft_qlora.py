import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# The PEFT family and QLoRA: where each method trains, how LoRA sits beside a frozen 4-bit weight, why NF4 follows
# the normal curve, and the memory each approach needs (ch17), or the fine-tuning paths around Bedrock (bk).
import math

LABELS = {
    "ch17_peft_qlora": {
        "title": "PEFT and QLoRA: train a few weights beside a frozen, 4-bit base model",
        "mode": "ch17",
    },
    "bk_peft_qlora": {
        "title": "PEFT and QLoRA for Bedrock: train a few weights, then bring the model to Bedrock",
        "mode": "bk",
    },
}
T = dict(size=12.5, color=INK)
NF4 = [-1.0, -0.696, -0.525, -0.395, -0.284, -0.185, -0.091, 0.0, 0.080, 0.161, 0.246, 0.338, 0.441, 0.563, 0.723, 1.0]


def mem_bars(p, x0, y0, step):
    rows = [("full fine-tuning, 16-bit", 783.4, RED), ("LoRA, 16-bit frozen base", 140.2, ORANGE),
            ("QLoRA, NF4 base", 43.3, GREEN)]
    scale = 250 / 800
    for k, (lab, gb, col) in enumerate(rows):
        y = y0 + k * 46
        p.text(x0, y + 15, lab, 12.5, INK, "bold", anchor="start", step=step)
        p.rect(x0 + 196, y + 2, max(gb * scale, 3), 24, col, col, 1, rx=3, step=step)
        p.text(x0 + 196 + gb * scale + 8, y + 19, f"{gb:,.0f} GB", 12.5, INK, "bold", anchor="start", step=step)
    gx = x0 + 196 + 48 * scale
    p.raw(f'<line x1="{gx:.1f}" y1="{y0 - 8}" x2="{gx:.1f}" y2="{y0 + 132}" stroke="{BLUE}" stroke-width="2" '
          f'stroke-dasharray="5 4"/>', step)
    p.text(gx + 4, y0 + 148, "one 48 GB GPU", 12, BLUE, "bold", anchor="middle", step=step)


def draw(name):
    L = LABELS[name]
    bk = L["mode"] == "bk"
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, the PEFT family and where each method trains in a transformer block. Top "
            "right, LoRA trains two thin matrices beside a frozen weight that QLoRA stores in 4-bit NF4. Bottom "
            "left, the NF4 levels or the memory each fine-tuning approach needs. Bottom right, the memory needed, or "
            "the fine-tuning paths that lead to Amazon Bedrock.")

    # ---------- 1: the PEFT family ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "PEFT: train a few weights, freeze the rest", 15, INK, "bold", anchor="start")
    blocks = [(104, "soft prompt + input tokens"), (170, "attention: Wq, Wk, Wv, Wo"), (236, "MLP: gate, up, down"),
              (302, "next layer")]
    for y, t in blocks:
        p.rect(40, y, 210, 44, "#ffffff", "#9aa5b1", 1.6, rx=6, step=1)
        p.text(145, y + 27, t, 12, INK, anchor="middle", step=1)
    for a, b in zip(blocks, blocks[1:]):
        p.arrow([(145, a[0] + 44), (145, b[0])], step=1, width=1.8)
    marks = [("prompt tuning", "learned vectors before the input", PURPLE, 126),
             ("prefix tuning", "learned keys and values in every layer", BLUE, 182),
             ("LoRA, QLoRA", "low-rank matrices beside the weights", GREEN, 204),
             ("adapters", "small bottleneck layers after sublayers", ORANGE, 258),
             ("IA3", "learned vectors that rescale activations", RED, 280)]
    for k, (nm, what, col, my) in enumerate(marks):
        ty = 116 + k * 50
        p.circle(256, my, 6, col, col, 1, step=1)
        p.raw(f'<polyline points="262,{my} 276,{my} 276,{ty - 4} 284,{ty - 4}" fill="none" stroke="{col}" '
              f'stroke-width="1.6"/>', 1)
        p.text(290, ty, nm, 12.5, col, "bold", anchor="start", step=1)
        p.text(290, ty + 17, what, 12, INK, anchor="start", step=1)
    p.text(40, 380, "Hugging Face's peft library implements LoRA, prompt and prefix", **T, anchor="start", step=1)
    p.text(40, 398, "tuning, and IA3. In every method the base weights stay frozen.", **T, anchor="start", step=1)
    p.badge(1, 562, 80, step=1, color=BLUE)

    # ---------- 2: LoRA beside a frozen 4-bit weight ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "QLoRA: LoRA on a 4-bit frozen base", 15, INK, "bold", anchor="start")
    p.box(640, 112, 150, 150, "W0, frozen\nstored as NF4\nblocks of 64\nscales in 8 bits", step=2, kind="plain",
          size=12.5)
    p.box(830, 112, 40, 150, "B", step=2, kind="ok", size=13)
    p.box(880, 112, 150, 40, "A", step=2, kind="ok", size=13)
    p.text(955, 182, "B is d x r, A is r x k", 12, GREEN, "bold", anchor="middle", step=2)
    p.text(955, 200, "rank r such as 16 or 64", 12, INK, anchor="middle", step=2)
    p.text(955, 236, "trained in 16 bits", 12, INK, anchor="middle", step=2)
    p.text(810, 192, "+", 22, INK, "bold", anchor="middle", step=2)
    p.text(640, 296, "Output = W0 x + B A x. The 4-bit W0 is turned back into", **T, anchor="start", step=2)
    p.text(640, 314, "16 bits on the fly; gradients reach only A and B.", **T, anchor="start", step=2)
    p.text(640, 344, "Paged optimizers move optimizer state to CPU memory", **T, anchor="start", step=2)
    p.text(640, 362, "when the GPU runs short.", **T, anchor="start", step=2)
    p.text(640, 398, "Dettmers and colleagues fine-tuned a 65B model on one 48 GB GPU.", 12.5, MUTED,
           anchor="start", step=2)
    p.badge(2, 1132, 80, step=2, color=GREEN)

    # ---------- 3 ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    if bk:
        p.text(36, 476, "Memory to fine-tune LLaMA 65B, before activations", 15, INK, "bold", anchor="start")
        mem_bars(p, 40, 516, 3)
        foot = ["Weights, gradients, and Adam state only; LoRA rank 64 on", "every linear layer, 800 million weights.",
                "NF4 levels follow the normal curve: error 0.092 against", "0.108 for a plain 4-bit grid."]
        for k, t in enumerate(foot):
            p.text(40, 712 + k * 18 + (10 if k >= 2 else 0), t, **T, anchor="start", step=3)
    else:
        p.text(36, 476, "NF4 places its 16 levels where weights fall", 15, INK, "bold", anchor="start")
        x0, x1, yb = 70, 530, 640
        X = lambda v: x0 + (v + 1.1) / 2.2 * (x1 - x0)
        sig = 1 / 1.848
        pts = [(X(v), yb - 120 * math.exp(-0.5 * (v / sig) ** 2)) for v in [i / 100 - 1.1 for i in range(221)]]
        p.raw('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="#eef3fb" '
              f'stroke="{BLUE}" stroke-width="2.4"/>', 3)
        p.raw(f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="{MUTED}" stroke-width="1.6"/>', 3)
        for v in NF4:
            p.raw(f'<line x1="{X(v):.1f}" y1="{yb - 14}" x2="{X(v):.1f}" y2="{yb}" stroke="{GREEN}" '
                  f'stroke-width="2.4"/>', 3)
        for i in range(-7, 8):
            p.raw(f'<line x1="{X(i / 7):.1f}" y1="{yb + 4}" x2="{X(i / 7):.1f}" y2="{yb + 18}" stroke="{ORANGE}" '
                  f'stroke-width="2.4"/>', 3)
        p.text(X(-1), yb + 36, "-1", 12, MUTED, anchor="middle", step=3)
        p.text(X(0), yb + 36, "0", 12, MUTED, anchor="middle", step=3)
        p.text(X(1), yb + 36, "1", 12, MUTED, anchor="middle", step=3)
        p.text(40, 690, "NF4 levels (green, above the axis), error 0.092", 12.5, GREEN, "bold", anchor="start", step=3)
        p.text(40, 710, "plain 4-bit grid (orange, below), error 0.108", 12.5, ORANGE, "bold", anchor="start", step=3)
        p.text(40, 744, "Double quantization stores the block scales in 8 bits:", **T, anchor="start", step=3)
        p.text(40, 762, "0.5 bits a weight becomes 0.127, about 3 GB less on a 65B", **T, anchor="start", step=3)
        p.text(40, 780, "model.", **T, anchor="start", step=3)
    p.badge(3, 562, 476, step=3, color=ORANGE)

    # ---------- 4 ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    if bk:
        p.text(626, 476, "Fine-tuning paths around Bedrock", 15, INK, "bold", anchor="start")
        rows = [("gear", "Amazon Nova on SageMaker AI: LoRA PEFT recipes;", "PEFT models run on demand in Bedrock"),
                ("server", "Full-rank Nova: Provisioned Throughput or a", "SageMaker AI endpoint"),
                ("database", "Custom Model Import: Hugging Face weights under", "200 GB, so under 100B parameters at 16 bits"),
                ("cloud", "Ergo-1.0 weights to fine-tune yourself: about", "570 GB of base weights at 4 bits"),
                ("shield", "Adapters are small files: check where each", "came from before you load it")]
        for j, (ic, a, b) in enumerate(rows):
            y = 504 + j * 62
            p.icon(ic, 652, y + 12, 34, None, None, step=4)
            p.text(682, y + 6, a, **T, anchor="start", step=4)
            p.text(682, y + 24, b, **T, anchor="start", step=4)
    else:
        p.text(626, 476, "Memory to fine-tune LLaMA 65B, before activations", 15, INK, "bold", anchor="start")
        mem_bars(p, 630, 516, 4)
        foot = ["Mixture of experts: memory follows total parameters,", "compute follows active ones. Ergo-1.0 needs about",
                "570 GB at NF4 but about 110 GFLOPs a token, like a", "dense 55B model."]
        for k, t in enumerate(foot):
            p.text(630, 712 + k * 18, t, **T, anchor="start", step=4)
    p.badge(4, 1132, 476, step=4, color=PURPLE)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

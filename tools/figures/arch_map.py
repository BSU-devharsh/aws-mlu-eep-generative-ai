import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Machine learning versus LLMs, the neural architecture families, the cost of attention against a state space
# model as context grows, and mixture-of-experts sizing from published parameter counts (ch17 and bk).
import math

LABELS = {
    "ch17_arch_map": "Machine learning, LLMs, and the architecture families that shape the attack surface",
    "bk_arch_map": "From machine learning to LLMs: architecture families and what they cost to run",
}
FAM = [("MLP", "weighted sums in layers", "scores fraud in tables", BLUE),
       ("Autoencoder, VAE", "rebuilds its own input", "large error flags anomaly", GREEN),
       ("RNN, LSTM, GRU", "reads one token at a time", "DeepLog models system logs", ORANGE),
       ("Transformer", "attention over all pairs", "injection rides in context", PURPLE),
       ("Mixture of experts", "router sends each token to few", "shared batches link users", RED),
       ("CNN, ViT", "filters or image patches", "malware bytes as images", BLUE),
       ("GNN", "messages along graph edges", "fake edges poison a graph", GREEN),
       ("GAN, diffusion", "generate new samples", "deepfakes, copied images", ORANGE),
       ("SSM, RWKV, Hyena", "fixed state, linear time", "cheap long context", PURPLE)]
SUP = {3: "\u00b3", 6: "\u2076", 9: "\u2079", 12: "\u00b9\u00b2"}
MOE = [("Amazon Ergo-1.0", 1105.6, 55), ("DeepSeek-V4-Pro", 1600, 49), ("DeepSeek-V4-Flash", 284, 13),
       ("Muse Spark Open", 816, 42), ("Llama 4 Scout", 108.6, 17), ("gpt-oss-120b", 116.8, 5.1)]


def draw(name):
    p = Fig(1180, 790, LABELS[name],
            "Four panels. Top left, machine learning contains deep learning, which contains transformers, which "
            "contain large language models. Top right, nine architecture families, each with how it works and one "
            "security link. Bottom left, attention work grows with the square of the context while a state space "
            "model grows linearly. Bottom right, mixture-of-experts models hold far more parameters than each token "
            "uses.")

    # ---------- 1: ML and LLMs ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "An LLM is one kind of machine learning model", 15, INK, "bold", anchor="start")
    nest = [(36, 98, 282, 290, "#eef5fc", BLUE, "machine learning"),
            (50, 132, 254, 246, "#e8f3ea", GREEN, "deep learning"),
            (64, 166, 226, 202, "#fdf2e6", ORANGE, "transformers"),
            (78, 200, 198, 158, "#f3ecf8", PURPLE, "LLMs")]
    for x, y, w, h, fill, col, lab in nest:
        p.rect(x, y, w, h, fill, col, 2, rx=10, step=1)
        p.text(x + 12, y + 22, lab, 13, col, "bold", anchor="start", step=1)
    p.icon("robot", 177, 290, 76, step=1)
    rows = [(118, "Typical ML model", BLUE, ["labeled data for one task", "features chosen by people",
                                              "thousands to millions of weights", "retrain to change the task"]),
            (252, "Large language model", PURPLE, ["predicts the next token", "learns from huge unlabeled text",
                                                   "billions of weights on GPUs", "adapt by prompt, RAG, or PEFT"])]
    for y, head, col, lines in rows:
        p.text(334, y, head, 13.5, col, "bold", anchor="start", step=1)
        for k, t in enumerate(lines):
            p.text(334, y + 21 + k * 19, t, 12, INK, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: architecture families ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "Architecture families and one security link each", 15, INK, "bold", anchor="start")
    tw, th = 172, 92
    for k, (nm, how, sec, col) in enumerate(FAM):
        x = 612 + (k % 3) * (tw + 9)
        y = 96 + (k // 3) * (th + 8)
        p.rect(x, y, tw, th, "#ffffff", col, 2, rx=8, step=2)
        p.rect(x, y, tw, 7, col, col, 1, rx=3, step=2)
        p.text(x + tw / 2, y + 30, nm, 13, col, "bold", step=2)
        p.text(x + tw / 2, y + 53, how, 11.5, INK, step=2)
        p.text(x + tw / 2, y + 74, sec, 11.5, MUTED, step=2)
    p.badge(2, 1136, 76, step=2)

    # ---------- 3: attention against an SSM ----------
    p.rect(18, 420, 560, 352, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "Work per layer as the context grows", 15, INK, "bold", anchor="start")
    x0, span, lo, hi = 150, 330, 3, 12
    sx = lambda v: x0 + span * (math.log10(v) - lo) / (hi - lo)
    for d in range(lo, hi + 1, 3):
        gx = sx(10 ** d)
        p.raw(f'<line x1="{gx:.1f}" y1="466" x2="{gx:.1f}" y2="652" stroke="#e4e7eb"/>', 3)
        p.text(gx, 668, "10" + SUP[d], 11.5, MUTED, step=3)
    groups = [("1,000 tokens", 1e6, 1.6e4, "1 million", "16,000"),
              ("128,000 tokens", 1.6384e10, 2.048e6, "16 billion", "2 million"),
              ("1 million tokens", 1e12, 1.6e7, "1 trillion", "16 million")]
    for k, (lab, att, ssm, at_t, ss_t) in enumerate(groups):
        y = 476 + k * 62
        p.text(36, y + 26, lab, 12.5, INK, "bold", anchor="start", step=3)
        for j, (v, t, col) in enumerate([(att, at_t, RED), (ssm, ss_t, GREEN)]):
            yy = y + j * 24
            w = sx(v) - x0
            p.rect(x0, yy, w, 18, col, col, 1, rx=3, step=3)
            p.text(x0 + w + 6, yy + 14, t, 12, INK, "bold", anchor="start", step=3)
    p.text(36, 668, "log scale", 11.5, MUTED, anchor="start", step=3)
    p.rect(150, 682, 14, 12, RED, RED, 1, rx=2, step=3)
    p.text(170, 693, "attention pairs", 12, INK, anchor="start", step=3)
    p.rect(300, 682, 14, 12, GREEN, GREEN, 1, rx=2, step=3)
    p.text(320, 693, "SSM numbers updated, per channel", 12, INK, anchor="start", step=3)
    p.text(36, 724, "KV cache per token: LLaMA 65B 2.6 MB, DeepSeek-V4.1-Flash 890 bytes.", 12.5, INK,
           anchor="start", step=3)
    p.text(36, 744, "At 1 million tokens that is 2.6 TB against 0.89 GB of memory.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 552, 444, step=3)

    # ---------- 4: mixture-of-experts sizing ----------
    p.rect(596, 420, 566, 352, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "Mixture of experts: memory follows total, speed follows active", 15, INK, "bold",
           anchor="start")
    bx, scale = 752, 230 / 1600
    for k, (nm, tot, act) in enumerate(MOE):
        y = 468 + k * 38
        p.text(bx - 10, y + 17, nm, 12.5, INK, "bold", anchor="end", step=4)
        p.rect(bx, y, tot * scale, 22, "#c9d6ea", "#c9d6ea", 1, rx=3, step=4)
        p.rect(bx, y, max(act * scale, 3), 22, BLUE, BLUE, 1, rx=3, step=4)
        p.text(bx + tot * scale + 6, y + 16, f"{tot:,.0f}B, {act:g}B active", 12, INK, anchor="start", step=4)
    p.rect(bx, 700, 14, 12, "#c9d6ea", "#c9d6ea", 1, rx=2, step=4)
    p.text(bx + 20, 711, "total parameters", 12, INK, anchor="start", step=4)
    p.rect(bx + 140, 700, 14, 12, BLUE, BLUE, 1, rx=2, step=4)
    p.text(bx + 160, 711, "active per token", 12, INK, anchor="start", step=4)
    p.text(614, 738, "Ergo-1.0 needs about 553 GB of weights at 4 bits, yet each token", 12.5, INK,
           anchor="start", step=4)
    p.text(614, 757, "costs about 110 GFLOPs, like a dense 55-billion-parameter model.", 12.5, INK,
           anchor="start", step=4)
    p.badge(4, 1136, 444, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

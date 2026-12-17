import os
"""Choosing an inference accelerator: the families, why memory bandwidth sets the decode ceiling, batching and the KV
cache, the software stack, and what the choice changes. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_inference_accel": "Choosing an inference accelerator: families, the bandwidth ceiling, and the stack",
    "bk_inference_accel": "Inference accelerators under a Bedrock application: what sets tokens per second",
}
DESC = ("Six numbered cards. Step 1, GPUs are the most flexible family, from the NVIDIA L4 with 24 GB at 300 GB per "
        "second and the L40S with 48 GB at 864 GB per second to the H100 with 80 GB at 3.35 TB per second, the H200 "
        "with 141 GB at 4.8 TB per second, GB200 and GB300 NVL72 racks, and the AMD MI355X with 288 GB at 8 TB per "
        "second. Step 2, cloud ASICs include Google's TPU7x Ironwood with 192 GiB at 7.38 TB per second and AWS "
        "Inferentia2 with 32 GB of HBM per chip, up to 12 chips and 9.8 TB per second in an Inf2 instance, plus "
        "Trainium; rack-scale designs such as Qualcomm's Dragonfly AI200, with 768 GB of LPDDR per card, trade "
        "bandwidth for capacity. Step 3, each generated token reads every weight, so the batch-1 ceiling is memory "
        "bandwidth divided by the bytes of weights; a 70-billion-parameter model at FP8 is 70 GB, about 48 tokens "
        "per second on an H100 and 114 on an MI355X. Step 4, batching lets one weight read serve many sequences, but "
        "every sequence adds KV cache, and memory capacity caps the batch. Step 5, software moves the result as much "
        "as the chip, because FP8, INT4, and FP4 shrink the bytes, and serving engines such as vLLM, SGLang, and "
        "TensorRT-LLM schedule the batches; SemiAnalysis InferenceX reruns open benchmarks continuously. ")
DESC6 = {
    "ch17_inference_accel": ("Step 6, the choice changes security work too, because every family brings its own "
                             "firmware, driver, and compiler stack to record and patch, its own partitioning for "
                             "sharing between tenants, and its own claims to test on your own traffic."),
    "bk_inference_accel": ("Step 6, on AWS, Bedrock hides the hardware and sells tokens or model units of "
                           "Provisioned Throughput, while EC2 Inf2 and Trainium instances and SageMaker AI expose the "
                           "chips and the Neuron SDK, so the same ceiling arithmetic decides which path is cheaper."),
}
C1, C2, C3 = BLUE, ORANGE, PURPLE
DY = 36


def card(p, x, y, w, h, c, ic, title, lines, step, size=13):
    y += DY
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 32, y + 44, 40, step=step)
    p.text(x + 60, y + 50, title, 15, c, "bold", anchor="start", step=step)
    yy = y + 88
    for t in lines:
        if t.startswith("*"):
            p.text(x + 14, yy, t[1:], size, INK, "bold", anchor="start", step=step)
        elif t:
            p.text(x + 14, yy, t, size, INK, anchor="start", step=step)
        yy += 19
    p.badge(step, x + w - 20, y + 24, step=step, color=c)


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC + DESC6[name])
    w, xs = 370, [18, 405, 792]
    card(p, xs[0], 20, w, 250, C1, "server", "GPUs: the flexible default",
         ["NVIDIA L4: 24 GB, 300 GB/s", "NVIDIA L40S: 48 GB, 864 GB/s", "NVIDIA H100: 80 GB, 3.35 TB/s",
          "NVIDIA H200: 141 GB, 4.8 TB/s", "GB200 and GB300 NVL72 racks", "AMD MI355X: 288 GB, 8 TB/s",
          "*Broadest model and engine support"], 1)
    card(p, xs[1], 20, w, 250, C1, "cloud", "ASICs and rack-scale designs",
         ["Google TPU7x Ironwood: 192 GiB,", "7.38 TB/s per chip", "AWS Inferentia2: 32 GB HBM per chip;",
          "an Inf2 has up to 12 (9.8 TB/s)", "Qualcomm Dragonfly AI200: 768 GB", "LPDDR per card, capacity over speed",
          "*Each needs its own compiler stack"], 2)
    card(p, xs[2], 20, w, 250, C2, "memory", "Every token reads every weight",
         ["Dense model, batch 1: ceiling =", "memory bandwidth / bytes of weights", "70B parameters at FP8 = 70 GB:",
          "  H100: about 48 tokens/s", "  H200: about 69 tokens/s", "  MI355X: about 114 tokens/s",
          "*Bandwidth, not FLOPS, sets the pace"], 3)
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=C1, step=2)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=C2, step=3)
    card(p, xs[2], 300, w, 250, C2, "group", "Batching and the KV cache",
         ["One weight read serves every", "sequence in the step, so total", "tokens/s rises with the batch",
          "Each sequence adds KV cache that", "grows with context; capacity", "caps the batch",
          "*Per-user speed falls as batch grows"], 4)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=C2, step=4)
    card(p, xs[1], 300, w, 250, C3, "code", "Software moves the result",
         ["FP8, INT4, and FP4 shrink the bytes", "per weight and raise the ceiling", "Engines such as vLLM, SGLang, and",
          "TensorRT-LLM schedule batches", "SemiAnalysis InferenceX reruns open", "benchmarks across chips",
          "*Test with your model and traffic"], 5)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=C3, step=5)
    if name == "ch17_inference_accel":
        card(p, xs[0], 300, w, 250, C3, "shield", "What the choice changes for security",
             ["Each family brings firmware, drivers,", "and a compiler stack to record and", "patch",
              "Sharing between tenants depends on", "its partitioning and isolation", "",
              "*Verify vendor claims on your traffic"], 6)
    else:
        card(p, xs[0], 300, w, 250, C3, "cloud", "Where the chip shows on AWS",
             ["Bedrock hides the hardware: you buy", "tokens or Provisioned Throughput", "model units",
              "EC2 Inf2 and Trainium instances and", "SageMaker AI expose the chips and", "the Neuron SDK",
              "*Same arithmetic, different bill"], 6)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=C3, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

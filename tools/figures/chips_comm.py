import os
"""Processor types, how chips split the work (MapReduce, parameter servers, ring all-reduce), and expert routing,
with the security consequences. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_chips_comm": "Processors, how chips split the work, and where it can go wrong",
    "bk_chips_comm": "Processors, all-reduce, and expert routing under a Bedrock model",
}
DESC = ("Six numbered cards. Step 1, general processors, where the CPU runs operating systems and orchestrates, the GPU "
        "runs thousands of parallel cores, and the NPU accelerates AI on devices, with Copilot+ PCs requiring 40 or "
        "more trillion operations per second. Step 2, fixed and configurable silicon, where ASICs such as Google's TPU "
        "and Groq's LPU, which keeps weights in about 230 MB of on-chip SRAM per chip, are built for one job, and "
        "FPGAs are configured by a bitstream that sets logic blocks and interconnect after manufacture, not physically "
        "rewired. Step 3, MapReduce, where a master assigns map and reduce tasks and tells reduce workers where the "
        "intermediate data is, and R reduce workers fetch it by remote procedure call and combine it in parallel, so "
        "the master never combines data. Step 4, a parameter server, where workers send gradients to server nodes "
        "that hold the shared parameters, so the server links carry everything. Step 5, ring all-reduce, a "
        "reduce-scatter then an all-gather of N minus 1 steps each, in which each worker sends about 2 times N minus 1 "
        "over N times the gradient size, the bandwidth-optimal amount, and every worker ends with the same sum. ")
DESC6 = {
    "ch17_chips_comm": ("Step 6, what can go wrong, because an average is linear, so one faulty or malicious "
                        "worker shifts every replica's update, gradients can leak training data, and mixture-of-experts "
                        "routing that depends on the rest of the batch lets one user's queries change another user's "
                        "output."),
    "bk_chips_comm": ("Step 6, expert routing in serving, where Switch Transformer sends each token to one expert, "
                      "Mixtral to 2 of 8, and DeepSeek-V3 to 8 of 256 routed experts plus 1 shared, and routing "
                      "that depends on the rest of the batch lets one user's queries change another user's output."),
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
    card(p, xs[0], 20, w, 250, C1, "desktop", "General processors",
         ["CPU: operating systems, data", "preparation, orchestration", "GPU: thousands of parallel cores",
          "for training and serving", "NPU: AI on the device; Copilot+", "PCs need 40+ TOPS",
          "*Most flexible, least specialized"], 1)
    card(p, xs[1], 20, w, 250, C1, "memory", "Fixed and configurable silicon",
         ["ASIC: built for one job, such as", "Bitcoin mining, Google's TPU, or", "Groq's LPU (about 230 MB of",
          "on-chip SRAM holds the weights)", "FPGA: a bitstream configures logic", "blocks and wiring after manufacture",
          "*Configured, not physically rewired"], 2)
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=C1, step=2)
    card(p, xs[2], 20, w, 250, C2, "group", "MapReduce: no central combiner",
         ["The master assigns map and reduce", "tasks and passes data locations", "R reduce workers fetch their",
          "partitions by RPC and reduce them", "in parallel", "*The master coordinates; it never",
          "*combines the data"], 3)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=C2, step=3)
    card(p, xs[2], 300, w, 250, C2, "server", "Parameter server",
         ["Workers compute gradients and", "send them to server nodes that hold", "the shared parameters",
          "Every update crosses the server", "links", "*Centralized: the server links are",
          "*the bottleneck"], 4)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=C2, step=4)
    card(p, xs[1], 300, w, 250, C3, "nodes", "Ring all-reduce",
         ["Reduce-scatter, then all-gather:", "N-1 steps each around the ring", "Each worker sends 2(N-1)/N of the",
          "gradient: bandwidth optimal", "", "*Every worker ends with the",
          "*same sum and the same update"], 5)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=C3, step=5)
    if name == "ch17_chips_comm":
        card(p, xs[0], 300, w, 250, C3, "warning", "What can go wrong",
             ["An average is linear: one bad", "worker shifts every replica", "Gradients can leak training data",
              "MoE routing that depends on the", "batch lets one user's queries", "change another user's output",
              "*Isolate workers; check gradients"], 6)
    else:
        card(p, xs[0], 300, w, 250, C3, "router", "Expert routing in serving",
             ["Switch Transformer: 1 expert", "Mixtral: 2 of 8 experts", "DeepSeek-V3: 8 of 256 routed",
              "experts plus 1 shared", "Batch-dependent routing lets one", "user's queries change another's",
              "*Isolate tenants in the batch"], 6)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=C3, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

import os
"""The memory hierarchy, secondary storage up to registers: what each level costs and what leaks there (ch01),
and the same ladder on a GPU serving a model (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch01_memory_hierarchy": "The memory hierarchy from secondary storage to registers: measured cost and what leaks at each level",
    "bk_memory_hierarchy": "The same hierarchy on a GPU: how model weights climb from storage to the tensor cores",
}
DESC = {
    "ch01_memory_hierarchy": (
        "Six levels stacked as a pyramid, widest at the bottom. A cold load climbs them in numbered steps. Step 1, "
        "secondary storage, an SSD or disk, 38 microseconds for a 4 KiB direct read in the demo, persistent; swap "
        "and hibernation files keep copies of RAM there, and SSDs keep old copies, so erasing needs the drive's "
        "sanitize command. Step 2, main memory, DRAM, 224 nanoseconds, 7 GiB on the demo machine; it keeps data for "
        "seconds after power loss, which cold boot attacks use, and Rowhammer flips bits in it, as Phoenix showed "
        "on fifth-generation double data rate (DDR5) memory in 2025. Step 3, the L3 cache, 56 nanoseconds, shared by all cores; Flush+Reload works across "
        "cores and virtual machines through it, and Spectre and Meltdown use it as their covert channel. Step 4, the "
        "L2 cache, 4.65 nanoseconds, 2 MiB per core. Step 5, the L1 cache, 1.31 nanoseconds, 48 KiB per core; "
        "Prime+Probe works when the attacker shares the core. Step 6, the registers, 0.26 nanoseconds; Zenbleed in "
        "2023 leaked stale vector register contents across processes, and TRESOR keeps a disk key only in "
        "registers. Toward the top each level is faster, smaller, and costlier per byte. Forensics collects in the "
        "reverse order, most volatile first, as RFC 3227 recommends."),
    "bk_memory_hierarchy": (
        "Six levels on a GPU server, climbed in numbered steps by a model's weights. Step 1, storage, the model "
        "files in Amazon S3, read when Custom Model Import restores a model that was removed for inactivity. "
        "Step 2, host memory on the server. Step 3, GPU high-bandwidth memory, 80 GB at 3.35 TB/s on an H100 "
        "SXM, linked to the host by PCIe Gen5 at 128 GB/s; every generated token reads every weight from "
        "here. Step 4, the GPU's L2 cache, 50 MB on an H100. Step 5, on-chip SRAM, the shared memory and L1 of "
        "each streaming multiprocessor, about 20 MB in total at about 19 TB/s against 1.5 TB/s for HBM on an A100, where FlashAttention "
        "keeps attention tiles. Step 6, registers feeding the tensor cores. A side panel gives the rule that at batch "
        "size 1, tokens per second cannot exceed HBM bandwidth divided by the bytes of weights, about 209 for an "
        "8-billion-parameter model in BF16 on an H100. A second panel notes LeftoverLocals, CVE-2023-4969, in "
        "which on-chip GPU memory left behind by one process let another rebuild an LLM's responses on AMD, "
        "Apple, and Qualcomm GPUs."),
}

LEVELS_CH01 = [  # name, measured, size note, color, fill, leak lines
    ("CPU registers", "0.26 ns", "a few hundred bytes", RED, "#fdf3f2",
     ["Zenbleed (2023): stale vector register data", "leaked across processes; TRESOR keeps a", "disk key only in registers"]),
    ("L1 cache", "1.31 ns", "48 KiB per core", ORANGE, "#fbf6ef",
     ["Prime+Probe: an attacker on the same core", "fills a cache set and times its own reloads"]),
    ("L2 cache", "4.65 ns", "2 MiB per core", ORANGE, "#fbf6ef",
     ["Private to a core, so attacks need the", "same core or its hyperthread sibling"]),
    ("L3 cache", "56 ns", "shared by every core", PURPLE, "#f6f2fb",
     ["Flush+Reload across cores and VMs;", "Spectre and Meltdown send stolen bytes", "through it as a covert channel"]),
    ("Main memory (DRAM)", "224 ns", "7 GiB here", BLUE, "#f4f7fc",
     ["Cold boot: DRAM keeps data for seconds", "without power. Rowhammer flips bits,", "Phoenix on DDR5 (2025)"]),
    ("Secondary storage", "38 us per 4 KiB", "SSD or disk, persistent", GREEN, "#f2faf3",
     ["Swap and hibernation files hold RAM;", "SSDs keep old copies, so erasing needs", "the drive's own sanitize command"]),
]


def ladder(p, levels, x_mid, top, row_h, gap, w_top, w_bot, step_from_bottom=True):
    n = len(levels)
    for i, lv in enumerate(levels):
        name, meas, size, color, fill = lv[:5]
        y = top + i * (row_h + gap)
        w = w_top + (w_bot - w_top) * i / (n - 1)
        step = n - i if step_from_bottom else i + 1
        p.rect(x_mid - w / 2, y, w, row_h, fill, color, 2, rx=10, step=step)
        p.text(x_mid, y + 28, name, 15.5, color, "bold", step=step)
        p.text(x_mid, y + 52, f"{meas}  |  {size}", 13, INK, step=step)
        p.badge(step, x_mid - w / 2 - 22, y + row_h / 2, step=step, color=color)


def ch01(p):
    top, row_h, gap = 92, 78, 12
    ladder(p, LEVELS_CH01, 300, top, row_h, gap, 250, 500)
    for i, lv in enumerate(LEVELS_CH01):
        y = top + i * (row_h + gap)
        step = len(LEVELS_CH01) - i
        for k, t in enumerate(lv[5]):
            p.text(600, y + 22 + k * 22, t, 14, INK, anchor="start", step=step)
    p.text(600, 76, "What leaks or persists at this level", 14.5, MUTED, "bold", anchor="start", step=1)
    p.text(300, 76, "measured on the demo machine  |  size", 13.5, MUTED, "bold", anchor="middle", step=1)
    y0 = top + 6 * (row_h + gap) + 8
    p.rect(18, y0, 1144, 96, "#f7f7f7", MUTED, 1.5, rx=10, step=6)
    p.text(40, y0 + 30, "Up the pyramid: faster, smaller, costlier per byte, and gone at power-off.", 14, INK, "bold", anchor="start", step=6)
    p.text(40, y0 + 56, "Down the pyramid: slower, larger, cheaper, and persistent. A cold load climbs steps 1 to 6.", 13.5, INK, anchor="start", step=6)
    p.text(40, y0 + 80, "Forensics collects in the reverse order, most volatile first (RFC 3227, Figure 13.4).", 13.5, INK, anchor="start", step=6)


LEVELS_BK = [
    ("Registers and tensor cores", "fed every cycle", "per SM", RED, "#fdf3f2"),
    ("On-chip SRAM (shared memory, L1)", "about 19 TB/s on an A100", "20 MB in total", ORANGE, "#fbf6ef"),
    ("GPU L2 cache", "shared by all SMs", "50 MB on an H100", PURPLE, "#f6f2fb"),
    ("GPU HBM", "3.35 TB/s on an H100 SXM", "80 GB", BLUE, "#f4f7fc"),
    ("Host memory", "PCIe Gen5 link, 128 GB/s", "server DRAM", BLUE, "#f4f7fc"),
    ("Storage (model files in S3)", "read on a cold start", "safetensors", GREEN, "#f2faf3"),
]


def bk(p):
    top, row_h, gap = 70, 78, 12
    ladder(p, LEVELS_BK, 330, top, row_h, gap, 330, 560)
    x = 650
    p.rect(x, top, 512, 230, "#f4f7fc", BLUE, 2, rx=12, step=4)
    p.text(x + 20, top + 32, "Every token reads every weight from HBM", 15.5, BLUE, "bold", anchor="start", step=4)
    for k, t in enumerate(["At batch size 1, tokens per second cannot exceed", "HBM bandwidth / bytes of weights:",
                           "8B parameters x 2 bytes (BF16) = 16 GB", "3.35 TB/s / 16 GB = about 209 tokens per second",
                           "INT8 halves the bytes and doubles the ceiling;", "batching shares one read across many requests."]):
        p.text(x + 20, top + 64 + k * 26, t, 13.5, INK, "bold" if k == 3 else "normal", anchor="start", step=4)
    p.rect(x, top + 245, 512, 150, "#fbf6ef", ORANGE, 2, rx=12, step=5)
    p.text(x + 20, top + 277, "Keep work near the top", 15.5, ORANGE, "bold", anchor="start", step=5)
    for k, t in enumerate(["FlashAttention keeps attention tiles in SRAM", "instead of writing them back to HBM.",
                           "Prompt caching keeps a processed prefix", "instead of reading the prompt again."]):
        p.text(x + 20, top + 307 + k * 22, t, 13.5, INK, anchor="start", step=5)
    p.rect(x, top + 410, 512, 122, "#fdf3f2", RED, 2, rx=12, step=6)
    p.text(x + 20, top + 440, "On-chip memory can leak", 15.5, RED, "bold", anchor="start", step=6)
    for k, t in enumerate(["LeftoverLocals (CVE-2023-4969): leftover GPU", "local memory let one process rebuild another's",
                           "LLM responses on AMD, Apple, and Qualcomm GPUs."]):
        p.text(x + 20, top + 468 + k * 22, t, 13.5, INK, anchor="start", step=6)
    y0 = top + 6 * (row_h + gap) + 8
    p.rect(18, y0, 1144, 70, "#f7f7f7", MUTED, 1.5, rx=10, step=6)
    p.text(40, y0 + 30, "Loading climbs steps 1 to 3 once; every token then streams the weights from HBM through steps 4 to 6.", 14, INK, "bold", anchor="start", step=6)
    p.text(40, y0 + 54, "A model removed for inactivity must climb from step 1 again: a cold start.", 13.5, INK, anchor="start", step=6)


def draw(name):
    h = 752 if name.startswith("ch01") else 712
    p = Fig(1180, h, LABELS[name], DESC[name])
    (ch01 if name.startswith("ch01") else bk)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

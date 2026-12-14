import os
"""Recording the accelerator stack: what a GPU node record holds, isolation flaws in the container toolkit,
integrity flaws in GPU memory, matching records to advisories, unknown fields as findings, and keeping records
current. Node results come from the chapter's demo; advisory facts come from the cited bulletins and papers.
One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_accel_stack": "Recording the accelerator stack: GPUs, firmware, drivers, toolkits, and security settings",
    "bk_accel_stack": "Recording the accelerator stack beside Bedrock: the GPU nodes you run yourself",
}
SIX = {"ch17_accel_stack": ["Collect from each node: nvidia-smi -q,", "the package manager, the BMC",
                            "Store in the HBOM or AIBOM; alert", "on drift; recollect after every", "image change"],
       "bk_accel_stack": ["Bedrock and Custom Model Import:", "AWS runs the GPUs; record model,",
                          "version, and Region. EC2 and EKS", "GPU nodes and workstations:", "record the full stack yourself"]}
DESC = ("Six numbered panels. Step 1, a GPU node record holds six layers: the GPU model and memory type, firmware "
        "such as the BMC, the driver, the CUDA toolkit and libraries, the container toolkit and GPU operator, and "
        "security settings such as ECC, MIG, confidential computing, and whether the GPU is shared. Step 2, isolation: "
        "CVE-2024-0132 in NVIDIA Container Toolkit before 1.16.2 and CVE-2025-23266, NVIDIAScape, in versions up to "
        "1.17.7 and GPU Operator up to 25.3.0 let a crafted container reach the host and its neighbors. Step 3, "
        "integrity: GPUHammer flipped bits in the GDDR6 memory of an RTX A6000 with ECC off and cut a model's accuracy "
        "from about 80 percent to under 1 percent, and NVIDIA advised enabling System-Level ECC; GPUThor produced 387 "
        "uncorrectable double-bit errors and 2 miscorrected triple-bit errors with ECC on, on four Ampere GDDR6 GPUs. "
        "Step 4, matching six node records to the advisories: one H100 node is fine, one A6000 node needs four "
        "actions, a shared A6000 with ECC on still faces GPUThor, an L40S node needs the NVIDIAScape fix, an A10 node "
        "is fine, and one node cannot be assessed. Step 5, unknown fields are findings: the sixth node lacks five "
        "fields, and a hypothetical driver bulletin finds one affected node and one unknown in a single query. Step 6, ")
DESC_T = {"ch17_accel_stack": "collect records from each node, store them in the hardware or AI bill of materials, and alert on drift.",
          "bk_accel_stack": "for Bedrock and Custom Model Import, AWS runs the accelerators, while for GPU nodes you run on EC2 or EKS, and for workstations, you record the full stack."}


def panel(p, x, y, w, h, st, c, ic, title):
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=st)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=st)
    p.icon(ic, x + 32, y + 42, 38, step=st)
    p.text(x + 60, y + 48, title, 15.5, c, "bold", anchor="start", step=st)
    p.badge(st, x + w - 22, y + 26, step=st, color=c)


def lines(p, x, y, rows, st, size=13, gap=20):
    for t in rows:
        bold = t.startswith("*")
        p.text(x, y, t.lstrip("*"), size, INK, "bold" if bold else "normal", anchor="start", step=st)
        y += gap
    return y


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC + DESC_T[name])
    w, gap = 370, 17
    X = [18 + k * (w + gap) for k in range(3)]
    y1, y2, h = 52, 420, 350

    # 1 the stack
    panel(p, X[0], y1, w, h, 1, BLUE, "chip", "What a node record holds")
    layers = [("Security settings: ECC, MIG, CC mode, tenancy", "#dbe9f7"),
              ("Container toolkit, GPU operator", "#e4eefa"),
              ("CUDA toolkit and libraries", "#eaf2fb"),
              ("Driver version and branch", "#eff5fc"),
              ("Firmware: VBIOS, BMC", "#f3f7fd"),
              ("GPU model and memory type", "#f7fafe")]
    yy = y1 + 76
    for t, f in layers:
        p.rect(X[0] + 16, yy, w - 32, 38, f, BLUE, 1.2, rx=6, step=1)
        p.text(X[0] + 28, yy + 24, t, 13.5, INK, anchor="start", step=1)
        yy += 44

    # 2 isolation
    panel(p, X[1], y1, w, h, 2, RED, "server", "Isolation: toolkit escapes")
    lines(p, X[1] + 16, y1 + 92, ["*CVE-2024-0132 (September 2024)", "Container Toolkit before 1.16.2", "",
                                  "*CVE-2025-23266, NVIDIAScape (July 2025)", "Container Toolkit up to 1.17.7,",
                                  "GPU Operator up to 25.3.0", "",
                                  "A crafted container image reaches the", "host, and every tenant on the node"], 2)

    # 3 integrity
    panel(p, X[2], y1, w, h, 3, ORANGE, "memory", "Integrity: GPU memory flips")
    lines(p, X[2] + 16, y1 + 92, ["*GPUHammer (USENIX Security 2025)", "RTX A6000, GDDR6, ECC off: one flip",
                                  "cut accuracy from 80% to under 1%;", "NVIDIA: enable System-Level ECC", "",
                                  "*GPUThor (ACM CCS 2026), ECC on", "4 Ampere GDDR6 GPUs: 387 errors ECC",
                                  "cannot correct, 2 it corrects wrongly", "",
                                  "*ECC is needed but not enough there:", "do not share those GPUs across tenants"], 3)

    # 4 matching
    panel(p, X[0], y2, w, h, 4, GREEN, "checklist", "Match records to advisories")
    rows = [("gpu-01", "H100, dedicated", "ok", GREEN), ("gpu-02", "A6000, 1.16.1, ECC off", "4 actions", RED),
            ("gpu-03", "A6000, ECC on, shared", "GPUThor", ORANGE), ("gpu-04", "L40S, 1.17.7", "NVIDIAScape", RED),
            ("gpu-05", "A10, 1.17.8, shared", "ok", GREEN), ("gpu-06", "fields missing", "unknown", MUTED)]
    yy = y2 + 96
    for node, desc, res, col in rows:
        p.text(X[0] + 16, yy, node, 13, INK, "bold", anchor="start", step=4)
        p.text(X[0] + 82, yy, desc, 13, INK, anchor="start", step=4)
        p.text(X[0] + w - 18, yy, res, 13, col, "bold", anchor="end", step=4)
        yy += 30
    lines(p, X[0] + 16, yy + 14, ["3 of 6 nodes need action"], 4)

    # 5 unknown
    panel(p, X[1], y2, w, h, 5, PURPLE, "search", "Unknown is a finding")
    lines(p, X[1] + 16, y2 + 92, ["gpu-06 has no GPU model, driver,", "toolkit, ECC setting, or BMC firmware",
                                  "on record, so no advisory can be", "checked against it", "",
                                  "*A new driver bulletin (hypothetical):", "one query finds gpu-02 affected",
                                  "and gpu-06 unknown"], 5)

    # 6 keep current
    panel(p, X[2], y2, w, h, 6, INK, "logbook", "Keep the records current")
    lines(p, X[2] + 16, y2 + 92, SIX[name] + ["", "Fixes often ship as new images,", "so replace nodes, not only packages"], 6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

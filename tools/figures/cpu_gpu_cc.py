import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# CPU TEE versus GPU confidential computing: why a confidential VM alone leaves the accelerator exposed, how a GPU in
# CC mode joins the TEE and earns a model key through attestation, which control protects each data state, and the costs.

LABELS = {
    "ch17_cpu_gpu_cc": "CPU TEE versus GPU confidential computing: the boundary, the attestation, the data states, the costs",
    "bk_cpu_gpu_cc": "Confidential computing for model inference: CPU TEE, GPU CC mode, attestation, and data states",
}


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, a confidential VM alone leaves data in plaintext on the PCIe bus and in GPU memory, "
            "while a GPU in confidential computing mode joins the TEE through an encrypted bounce buffer and a protected "
            "region of GPU memory. Top right, five numbered steps of attestation and key release. Bottom left, the "
            "control for each data state, with mirroring marked as availability only. Bottom right, measured costs and "
            "the TEE.fail limit.")

    # ---------- 1: the boundary ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "Where the trusted boundary ends", 15, INK, "bold", anchor="start")
    for col, (title, ok) in enumerate((("CPU TEE alone", False), ("CPU TEE plus GPU CC", True))):
        x = 44 + col * 270
        p.text(x + 120, 104, title, 13.5, GREEN if ok else RED, "bold", step=1)
        p.rect(x, 114, 240, 64, "#e9f6ee", GREEN, 1.5, rx=8, step=1)
        p.icon("server", x + 30, 146, 34, step=1)
        p.text(x + 140, 142, "confidential VM", 13, INK, "bold", step=1)
        p.text(x + 140, 162, "memory encrypted", 12, INK, step=1)
        p.rect(x, 202, 240, 44, "#e9f6ee" if ok else "#fdecea", GREEN if ok else RED, 1.5, rx=8, step=1)
        p.text(x + 120, 221, "PCIe: encrypted bounce" if ok else "PCIe: plaintext DMA", 12.5, INK, "bold", step=1)
        p.text(x + 120, 238, "buffer in shared memory" if ok else "host can read it", 12, INK, step=1)
        p.rect(x, 270, 240, 60, "#e9f6ee" if ok else "#fdecea", GREEN if ok else RED, 1.5, rx=8, step=1)
        p.icon("chip", x + 30, 300, 34, step=1)
        p.text(x + 140, 296, "GPU in CC mode" if ok else "GPU, CC off", 13, INK, "bold", step=1)
        p.text(x + 140, 316, "protected HBM region" if ok else "weights readable", 12, INK, step=1)
        p.arrow([(x + 120, 178), (x + 120, 202)], color=MUTED, step=1, width=1.5)
        p.arrow([(x + 120, 246), (x + 120, 270)], color=MUTED, step=1, width=1.5)
    p.text(36, 356, "A CPU TEE protects the VM's memory; the GPU is a separate", 12.5, INK, anchor="start", step=1)
    p.text(36, 376, "device with its own memory, so it needs its own CC mode.", 12.5, INK, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: attestation and key release ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "Attestation before any secret arrives", 15, INK, "bold", anchor="start")
    steps = [("server", "CVM boots; each component is measured", "TDX or SEV-SNP report, signed"),
             ("chip", "GPU reports its mode and firmware", "signed with its device identity key"),
             ("certificate", "Verifier checks both against references", "NRAS or a local verifier, fresh nonce"),
             ("key", "Key broker releases the model key", "only into the attested CVM"),
             ("check", "GPU set ready; weights decrypted inside", "never in plaintext outside the TEE")]
    for i, (ic, h, sub) in enumerate(steps):
        y = 104 + i * 58
        p.icon(ic, 652, y + 14, 30, step=i + 2)
        p.text(684, y + 10, h, 13, INK, "bold", anchor="start", step=i + 2)
        p.text(684, y + 29, sub, 12, INK, anchor="start", step=i + 2)
        p.badge(i + 2, 622, y + 12, step=i + 2)

    # ---------- 3: data states ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "Each data state needs its own control", 15, INK, "bold", anchor="start")
    rows = [("database", "At rest", "disk, volume, object encryption", "stops a stolen disk or snapshot", BLUE),
            ("router", "In transit", "TLS; encrypted CPU-GPU links", "stops an on-path reader", BLUE),
            ("memory", "In use", "CPU TEE plus GPU CC mode", "stops a privileged host or operator", GREEN),
            ("rack", "Extra copies", "mirroring and replication", "availability, not confidentiality", ORANGE)]
    for i, (ic, h, a, b, col) in enumerate(rows):
        y = 476 + i * 64
        p.icon(ic, 62, y + 16, 34, step=7)
        p.text(94, y + 10, h, 13.5, col, "bold", anchor="start", step=7)
        p.text(230, y + 10, a, 12.5, INK, anchor="start", step=7)
        p.text(230, y + 30, b, 12, MUTED, anchor="start", step=7)
    p.text(36, 742, "A mirror copies whatever it is given, ciphertext or plaintext;", 12.5, INK, anchor="start", step=7)
    p.text(36, 762, "it protects confidentiality only if the copies are encrypted.", 12.5, INK, anchor="start", step=7)
    p.badge(7, 552, 444, step=7)

    # ---------- 4: costs and limits ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "What it costs and where it stops", 15, INK, "bold", anchor="start")
    blocks = [("clock", "Inference, CC-aware engine", GREEN, ["NVIDIA, 8 B200: 96.1 to 98.2% of throughput"]),
              ("hourglass", "Training and naive engines", ORANGE, ["Tinfoil, H200 and B300: training 18 to 32%",
                                                                   "slower; one request on a naive engine +118%"]),
              ("warning", "TEE.fail, October 2025", RED, ["DDR5 bus interposer, under $1,000, extracts",
                                                           "attestation keys and forges reports"])]
    y = 486
    for ic, h, col, subs in blocks:
        p.icon(ic, 640, y + 14, 30, step=8)
        p.text(672, y + 6, h, 13, col, "bold", anchor="start", step=8)
        for k, sub in enumerate(subs):
            p.text(672, y + 27 + k * 19, sub, 12.5, INK, anchor="start", step=8)
        y += 46 + 19 * len(subs)
    p.text(614, 716, "Physical attacks fall outside the vendors' threat models:", 12.5, INK, anchor="start", step=8)
    p.text(614, 736, "pair attestation with key revocation, physical security,", 12.5, INK, anchor="start", step=8)
    p.text(614, 756, "and a TEE-I/O path where the hardware offers one.", 12.5, INK, anchor="start", step=8)
    p.badge(8, 1136, 444, step=8)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

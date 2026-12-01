import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Type 1 and Type 2 hypervisors side by side, where the line blurs, and where escapes happen.
# One drawing, two label sets: the cybersecurity book (ch17) and the Bedrock book (bk).

LABELS = {
    "ch17_hypervisor_types": {
        "title": "Type 1 and Type 2 hypervisors, where the line blurs, and where escapes happen",
        "t1_ex": "ESXi, Hyper-V, Xen",
        "t2_ex": "VirtualBox, VMware Workstation",
        "t1_top": "VM 1   |   VM 2   |   VM 3",
        "t1_note": "Hyper-V and Xen keep a privileged management partition",
        "blur": [("KVM", "a Linux kernel module turns", "the host kernel into the hypervisor"),
                 ("Hyper-V", "the hypervisor slides under Windows,", "which becomes the root partition"),
                 ("AWS Nitro", "a minimized KVM-based hypervisor;", "device models moved to Nitro Cards")],
        "esc": [("VMSA-2025-0004, March 2025", "three ESXi zero-days, VM to hypervisor"),
                ("Pwn2Own Berlin 2025", "first ESXi escape; VirtualBox, Workstation"),
                ("Pwn2Own Berlin 2026", "ESXi escape that reached another tenant")],
    },
    "bk_hypervisor_types": {
        "title": "The hypervisors under a Bedrock application, and where escapes happen",
        "t1_ex": "Nitro Hypervisor under EC2",
        "t2_ex": "VirtualBox or Workstation on a laptop",
        "t1_top": "Instance 1   |   Instance 2   |   Instance 3",
        "t1_note": "Nitro removed Dom0; Nitro Cards took over its work",
        "blur": [("Nitro Hypervisor", "minimized, KVM-based; device", "models moved to Nitro Cards"),
                 ("Firecracker", "a KVM-based microVM monitor that", "runs Lambda functions and Fargate tasks"),
                 ("AgentCore Runtime", "one Firecracker microVM per session,", "terminated and wiped when it ends")],
        "esc": [("VMSA-2025-0004, March 2025", "three ESXi zero-days, VM to hypervisor"),
                ("Pwn2Own Berlin 2025", "first ESXi escape; VirtualBox, Workstation"),
                ("Shared responsibility", "AWS keeps the hypervisor; you keep the guest")],
    },
}


def stack(p, x, layers, step, color, title, sub):
    p.text(x + 150, 92, title, 15.5, color, "bold", step=step)
    p.text(x + 150, 112, sub, 12.5, MUTED, step=step)
    y = 128
    for lab, fill, stroke, h, ic in layers:
        p.rect(x, y, 300, h, fill, stroke, 1.6, rx=8, step=step)
        if ic:
            p.icon(ic, x + 26, y + h / 2, 26, step=step)
        p.text(x + 150 + (10 if ic else 0), y + h / 2 + 5, lab, 13, INK, "bold", step=step)
        y += h + 6


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 560, L["title"],
            "Step 1, a Type 1 or bare-metal hypervisor runs directly on the hardware and hosts the virtual machines. Step 2, a Type 2 or hosted hypervisor runs as a program on a "
            "host operating system, next to other programs, and the virtual machines run on top of it. Step 3 lists "
            "cases where the line blurs. Step 4 shows where escapes happen: from a guest through the emulated devices "
            "or the per-VM process into the hypervisor, with recent examples.")
    vm = [("VM 1", "#eef5fc", BLUE, 30, None), ("VM 2", "#eef5fc", BLUE, 30, None)]
    stack(p, 18, [(L["t1_top"], "#eef5fc", BLUE, 44, "desktop"),
                  ("Type 1 hypervisor", "#e7f4e8", GREEN, 44, "gear"),
                  ("Hardware", "#f1f3f5", "#9aa5b1", 44, "chip")],
          1, GREEN, "Type 1: bare metal", L["t1_ex"])
    p.badge(1, 318, 92, step=1, color=GREEN)
    p.text(168, 302, L["t1_note"], 12, MUTED, step=1)
    stack(p, 340, [("VM 1   |   VM 2", "#eef5fc", BLUE, 32, "desktop"),
                   ("Type 2 hypervisor app", "#fff7ef", ORANGE, 32, "gear"),
                   ("Host operating system", "#f3eefa", PURPLE, 32, "laptop"),
                   ("Hardware", "#f1f3f5", "#9aa5b1", 32, "chip")],
          2, ORANGE, "Type 2: hosted", L["t2_ex"])
    p.badge(2, 640, 92, step=2, color=ORANGE)
    p.text(490, 302, "other host programs share the OS", 12, MUTED, step=2)
    # 3 blur
    p.rect(668, 74, 494, 238, "#ffffff", PURPLE, 2, rx=14, step=3)
    p.badge(3, 1142, 94, step=3, color=PURPLE)
    p.text(688, 102, "Where the line blurs", 15, PURPLE, "bold", anchor="start", step=3)
    for k, (h, a, b) in enumerate(L["blur"]):
        y = 140 + k * 58
        p.icon("server", 704, y + 8, 30, step=3)
        p.text(730, y, h, 13.5, INK, "bold", anchor="start", step=3)
        p.text(730, y + 18, a, 12, MUTED, anchor="start", step=3)
        p.text(730, y + 34, b, 12, MUTED, anchor="start", step=3)
    # 4 escape path
    zy = 336
    p.rect(18, zy, 1144, 204, "#fdeeee", RED, 2, rx=14, step=4)
    p.badge(4, 1142, zy + 20, step=4, color=RED)
    p.text(36, zy + 30, "Where escapes happen", 15, RED, "bold", anchor="start", step=4)
    path = [("attacker", "Admin inside a guest"), ("bug", "Emulated device or VMX"), ("gear", "Hypervisor"), ("desktop", "Other guests")]
    for k, (ic, lab) in enumerate(path):
        x = 40 + k * 150
        p.icon(ic, x + 50, zy + 84, 38, step=4)
        p.text(x + 50, zy + 124, lab, 12, INK, "bold", step=4)
        if k < 3:
            p.arrow([(x + 80, zy + 84), (x + 118, zy + 84)], color=RED, step=4, width=2.2)
    p.text(40, zy + 166, "Device emulation, the per-VM process, and the management plane", 12.5, INK, anchor="start", step=4)
    p.text(40, zy + 184, "are the usual ways out, whatever the hypervisor's type.", 12.5, INK, anchor="start", step=4)
    for k, (h, b) in enumerate(L["esc"]):
        y = zy + 66 + k * 44
        p.text(660, y, h, 13.5, INK, "bold", anchor="start", step=4)
        p.text(660, y + 18, b, 12, MUTED, anchor="start", step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

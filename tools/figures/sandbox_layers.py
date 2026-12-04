import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Four isolation stacks for untrusted code, from a shared-kernel container to a hardware-isolated sandbox, with the
# boundary an attacker must cross in each. One drawing, two label sets: the cybersecurity book (ch17) and the Bedrock
# book (bk).

LABELS = {
    "ch17_sandbox_layers": {
        "title": "Four ways to run untrusted code, and the kernel an attacker must break",
        "cols": [
            ("Container (runc)", [("code", "App and its libraries"), ("firewall", "seccomp, capabilities"), ("chip", "Host Linux kernel, shared")],
             "one kernel bug can reach the host", RED),
            ("gVisor (runsc)", [("code", "App and its libraries"), ("shield", "Sentry: a Go kernel"), ("chip", "Host kernel, few calls allowed")],
             "a second kernel the app talks to", ORANGE),
            ("Kata Containers", [("code", "App and its libraries"), ("server", "Guest kernel in a light VM"), ("chip", "Hypervisor, then host kernel")],
             "a VM boundary per pod", BLUE),
            ("MicroVM service", [("code", "App or agent session"), ("server", "Own guest kernel"), ("chip", "Firecracker or Nitro VMM")],
             "Fargate, Nitro Sandboxes, AgentCore", GREEN),
        ],
        "trade": [("clock", "Start-up and overhead", "runc fastest; gVisor pays per", "system call; VMs pay at boot"),
                  ("gear", "Compatibility", "gVisor implements most, not all,", "of Linux; VMs run a real kernel"),
                  ("chip", "GPUs", "often unavailable inside a", "sandbox; check before choosing")],
    },
    "bk_sandbox_layers": {
        "title": "Where agent and tool code can run on AWS, and the kernel an attacker must break",
        "cols": [
            ("EKS pod on EC2 (runc)", [("code", "Tool server or agent code"), ("firewall", "seccomp RuntimeDefault"), ("chip", "Node kernel, shared by pods")],
             "you set the profile", RED),
            ("EKS pod with gVisor", [("code", "Tool server or agent code"), ("shield", "Sentry, user-space kernel"), ("chip", "Node kernel, few calls allowed")],
             "you install runsc yourself", ORANGE),
            ("EKS Nitro Sandbox", [("code", "Pod with isolated-sandbox"), ("server", "Own guest kernel"), ("chip", "Nitro hypervisor")],
             "one RuntimeClass field", BLUE),
            ("AgentCore session", [("code", "Agent or Code Interpreter"), ("server", "Guest kernel per session"), ("chip", "Firecracker microVM")],
             "AWS runs and wipes it", GREEN),
        ],
        "trade": [("clock", "Start-up and overhead", "runc fastest; gVisor pays per", "system call; VMs pay at boot"),
                  ("gear", "Compatibility", "gVisor implements most, not all,", "of Linux; VMs run a real kernel"),
                  ("chip", "GPUs", "sandboxed pods often get none;", "check before choosing")],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 560, L["title"],
            "Four columns compare how untrusted code is isolated. Step 1, an ordinary container: the application talks to "
            "the shared host kernel, filtered only by seccomp and capabilities, so one kernel bug can reach the host. "
            "Step 2, gVisor: the application talks to the Sentry, a kernel written in Go that runs in user space and "
            "makes only a small set of filtered calls to the host. Step 3, Kata Containers: each pod gets a guest "
            "kernel inside a lightweight virtual machine, behind a hypervisor. Step 4, managed microVM services such as "
            "Fargate, Nitro Sandboxes, and AgentCore sessions give each workload its own guest kernel. Step 5 lists the "
            "trade-offs: start-up time and overhead, compatibility with Linux, and access to GPUs.")
    CW, G, Y0 = 272, 18, 54
    for k, (head, layers, note, col) in enumerate(L["cols"]):
        x = 18 + k * (CW + G)
        p.rect(x, Y0, CW, 352, "#f7f9fb", col, 2, rx=14, step=k + 1)
        p.text(x + CW / 2, Y0 + 34, head, 15, INK, "bold", step=k + 1)
        p.badge(k + 1, x + CW - 20, Y0 + 20, step=k + 1, color=col)
        for j, (ic, lab) in enumerate(layers):
            by = Y0 + 56 + j * 86
            fill = ["#ffffff", "#eef5fc", "#eceff3"][j]
            p.rect(x + 14, by, CW - 28, 62, fill, "#c7d3e3", 1.4, rx=10, step=k + 1)
            p.icon(ic, x + 46, by + 31, 34, step=k + 1)
            p.text(x + 72, by + 36, lab, 12.5, INK, "bold", anchor="start", step=k + 1)
            if j < 2:
                p.arrow([(x + CW / 2, by + 62), (x + CW / 2, by + 86)], color=MUTED, step=k + 1, width=1.6)
        # the boundary an attacker must cross
        p.raw(f'<line x1="{x + 10}" y1="{Y0 + 56 + 2 * 86 - 12}" x2="{x + CW - 10}" y2="{Y0 + 56 + 2 * 86 - 12}" stroke="{col}" '
              f'stroke-width="3" stroke-dasharray="7 5"/>', step=k + 1)
        p.text(x + CW / 2, Y0 + 330, note, 12.5, col, "bold", step=k + 1)
    zy = 424
    p.zone(18, zy, 1144, 120, "Trade-offs to check", color=PURPLE, fill="#f4f0fa", step=5)
    for k, (ic, head, a, b) in enumerate(L["trade"]):
        bx = 66 + k * 376
        p.icon(ic, bx, zy + 70, 38, step=5)
        p.text(bx + 32, zy + 50, head, 14, INK, "bold", anchor="start", step=5)
        p.text(bx + 32, zy + 72, a, 12.5, MUTED, anchor="start", step=5)
        p.text(bx + 32, zy + 92, b, 12.5, MUTED, anchor="start", step=5)
    p.badge(5, 1142, zy + 20, step=5, color=PURPLE)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

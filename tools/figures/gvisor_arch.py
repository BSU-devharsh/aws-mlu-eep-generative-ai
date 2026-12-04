import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Inside gVisor: runsc, the Sentry, the platform, the Gofer with LISAFS and directfs, seccomp on both processes,
# runtime monitoring with Falco, what changed since the early diagrams, and why Copy Fail could not run.
# One drawing, two label sets: the cybersecurity book (ch17) and the Bedrock book (bk).

LABELS = {
    "ch17_gvisor_arch": {
        "title": "Inside gVisor: one kernel in Go between the container and the host",
        "caller": ("Docker or Kubernetes", "asks for a container"),
        "runsc": "OCI runtime, replaces runc",
    },
    "bk_gvisor_arch": {
        "title": "Inside gVisor on an EKS node: one kernel in Go between a tool and the host",
        "caller": ("EKS pod", "RuntimeClass for runsc"),
        "runsc": "you install it on EC2 nodes",
    },
}


def box(p, x, y, w, h, title, lines, color, fill, step, icon=None):
    p.rect(x, y, w, h, fill, color, 2, rx=10, step=step)
    tx = x + 16
    if icon:
        p.icon(icon, x + 30, y + 30, 34, step=step)
        tx = x + 56
    p.text(tx, y + 28, title, 15, color, "bold", anchor="start", step=step)
    for k, t in enumerate(lines):
        p.text(x + 16, y + 56 + k * 19, t, 12.5, INK, anchor="start", step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Step 1, the container engine calls runsc, which starts the sandbox and a Gofer process. Step 2, a system call "
            "from the application is trapped by the platform, systrap by default or KVM on bare metal, and handed to the "
            "Sentry. Step 3, the Sentry, a kernel written in Go, handles the call itself and makes only a few host calls "
            "through a strict seccomp filter. Step 4, the Gofer owns the container file system, talks to the Sentry over "
            "LISAFS, and with directfs donates mount file descriptors so the Sentry can open files itself inside an empty "
            "mount namespace. Step 5, a monitor such as Falco receives trace points from the Sentry over a Unix socket. "
            "Step 6 lists what changed since the early diagrams: 9P became LISAFS, ptrace gave way to systrap, and Gofer "
            "round trips gave way to directfs. Step 7 shows Copy Fail, a 2026 Linux kernel flaw whose exploit fails in "
            "gVisor because gVisor does not support the vulnerable protocol.")
    # 1 caller and runsc
    p.icon("nodes", 92, 92, 46, step=1)
    p.text(92, 136, L["caller"][0], 13.5, INK, "bold", step=1)
    p.text(92, 154, L["caller"][1], 12, INK, step=1)
    p.arrow([(196, 92), (246, 92)], "OCI", INK, step=1, size=12, width=2.2)
    box(p, 250, 58, 250, 86, "runsc", [L["runsc"], "starts the sandbox and the Gofer"], BLUE, "#eef5fc", 1, icon="gear")
    p.badge(1, 490, 58, step=1, color=BLUE)
    # sandbox zone
    p.zone(200, 168, 520, 250, "Sandbox", "#7b8794", "#f8f9fa", step=2, dash=True)
    box(p, 220, 206, 170, 90, "Application", ["untrusted code", "makes system calls"], INK, "#ffffff", 2, icon="code")
    box(p, 220, 320, 170, 82, "Platform", ["systrap by default,", "KVM on bare metal"], ORANGE, "#fff7ef", 2)
    p.arrow([(305, 296), (305, 320)], None, ORANGE, step=2, width=2.2)
    p.arrow([(392, 360), (432, 300)], "trap", ORANGE, step=2, size=12, width=2.2, label_dy=-6, label_dx=-6)
    p.badge(2, 380, 206, step=2, color=ORANGE)
    box(p, 436, 206, 254, 196, "Sentry", ["Linux system calls, written in Go",
                                          "own network stack (netstack)", "own file layer (VFS)",
                                          "user, mount, and network namespaces", "empty mount view, no host paths",
                                          "opens files only via donated FDs"], GREEN, "#e7f4e8", 3)
    p.badge(3, 680, 206, step=3, color=GREEN)
    p.arrow([(305, 146), (305, 200)], None, BLUE, step=1, width=2.0, dash=True)
    # gofer
    box(p, 774, 206, 250, 140, "Gofer", ["separate process outside the sandbox", "owns the container file system",
                                         "validates every request"], PURPLE, "#f3eefa", 4, icon="database")
    p.arrow([(694, 240), (770, 240)], "LISAFS", PURPLE, step=4, size=12, width=2.2, both=True, label_dy=-8)
    p.arrow([(770, 310), (694, 310)], "mount FDs", PURPLE, step=4, size=12, width=2.2, label_dy=-8)
    p.text(737, 336, "(directfs)", 12, PURPLE, "bold", step=4)
    p.badge(4, 1014, 206, step=4, color=PURPLE)
        # seccomp and host kernel
    p.rect(470, 438, 200, 42, "#fdeeee", RED, 2, rx=8, step=3)
    p.text(570, 465, "seccomp: strict", 13.5, RED, "bold", step=3)
    p.rect(800, 438, 200, 42, "#fdeeee", RED, 2, rx=8, step=4)
    p.text(900, 465, "seccomp: file calls", 13.5, RED, "bold", step=4)
    p.arrow([(570, 404), (570, 434)], None, INK, step=3, width=2.2)
    p.arrow([(570, 482), (570, 502)], None, INK, step=3, width=2.2)
    p.arrow([(900, 348), (900, 434)], None, INK, step=4, width=2.2)
    p.arrow([(900, 482), (900, 502)], None, INK, step=4, width=2.2)
    p.rect(200, 506, 960, 44, "#f1f3f5", "#9aa5b1", 2, rx=8, step=3)
    p.icon("chip", 232, 528, 28, step=3)
    p.text(680, 534, "Host Linux kernel: reached by a few filtered calls, never by the application directly", 14, INK, "bold", step=3)
    # 5 runtime monitoring
    p.icon("eye", 1100, 236, 44, step=5)
    p.text(1100, 282, "Falco", 13.5, INK, "bold", step=5)
    p.text(1100, 300, "trace points over", 12, INK, step=5)
    p.text(1100, 316, "a Unix socket", 12, INK, step=5)
    p.arrow([(660, 204), (660, 150), (1100, 150), (1100, 210)], None, BLUE, step=5, width=2.0)
    p.badge(5, 1150, 214, step=5, color=BLUE)
    # 6 what changed
    zy = 566
    p.rect(20, zy, 560, 180, "#ffffff", ORANGE, 2, rx=12, step=6)
    p.badge(6, 562, zy + 18, step=6, color=ORANGE)
    p.text(38, zy + 28, "What changed since the early diagrams", 15, ORANGE, "bold", anchor="start", step=6)
    rows = [("9P to LISAFS", "a file-descriptor protocol with fewer round trips"),
            ("ptrace to systrap", "the default platform since mid-2023; ptrace is unsupported"),
            ("Gofer round trips to directfs", "the default since June 2023; the Gofer still owns files")]
    for k, (a, b) in enumerate(rows):
        y = zy + 62 + k * 40
        p.text(38, y, a, 13.5, INK, "bold", anchor="start", step=6)
        p.text(38, y + 18, b, 12.5, INK, anchor="start", step=6)
    # 7 copy fail
    p.rect(600, zy, 560, 180, "#ffffff", RED, 2, rx=12, step=7)
    p.badge(7, 1142, zy + 18, step=7, color=RED)
    p.text(618, zy + 28, "Copy Fail meets a second kernel", 15, RED, "bold", anchor="start", step=7)
    rows = [("bug", "CVE-2026-31431, disclosed April 29, 2026", "a Linux AF_ALG flaw from 2017 that gives root"),
            ("shield", "Inside gVisor the exploit fails", "gVisor does not support the vulnerable protocol"),
            ("checklist", "Still patch the host", "the bug is unreachable, not fixed")]
    for k, (ic, a, b) in enumerate(rows):
        y = zy + 62 + k * 40
        p.icon(ic, 634, y + 4, 26, step=7)
        p.text(658, y, a, 13.5, INK, "bold", anchor="start", step=7)
        p.text(658, y + 18, b, 12.5, INK, anchor="start", step=7)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

import os
"""QEMU's three uses, where its security promise ends, the device model as attack surface, least privilege and QMP,
and QEMU in a browser. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_qemu_modes": "QEMU: three uses, one security promise, and the browser ports",
    "bk_qemu_modes": "QEMU beside the microVMs under a Bedrock agent: emulation is not isolation",
}
DESC = ("Six numbered cards. Step 1, full-system emulation runs operating systems for any machine on any supported "
        "architecture, and its default accelerator, the Tiny Code Generator (TCG), is purely emulated; QEMU does not "
        "treat TCG bugs as security bugs, so TCG is not a security boundary. Step 2, user-mode emulation runs Linux "
        "or BSD programs built for another architecture by translating each system call into the equivalent host "
        "call, so the program acts with the rights of the user running QEMU. Step 3, virtualization uses an "
        "accelerator, KVM, Xen, or MSHV on Linux, HVF on macOS, WHPX on Windows, or NVMM on NetBSD, and QEMU's security "
        "promise covers the virtualization use case with KVM or HVF and supported machine types. Step 4, the device "
        "model is the attack surface a guest can reach, as VENOM in the virtual floppy controller showed, while "
        "Firecracker offers only VirtIO network, block, and vsock devices, a serial console, and a partial keyboard "
        "controller. Step 5, run QEMU as an unprivileged user with the sandbox option's seccomp filter, SELinux or "
        "AppArmor, cgroups, and namespaces, and keep the QEMU Machine Protocol socket, a JSON control channel that "
        "can stop a guest or dump its memory, where only the manager can open it. ")
DESC6 = {
    "ch17_qemu_modes": ("Step 6, Qemu.js compiled QEMU with Emscripten for single-threaded WebAssembly and 32-bit "
                        "guests, and QEMU Wasm adds a TCG backend that turns each translation block into a "
                        "WebAssembly module, with multi-threaded TCG and x86_64, AArch64, and RISC-V64 guests, so in a "
                        "browser the isolation comes from the browser's sandbox, not from QEMU."),
    "bk_qemu_modes": ("Step 6, under a Bedrock agent, Lambda and AgentCore Runtime run on Firecracker microVMs, while a "
                      "tool sandbox you build yourself on EC2 should rely on KVM, not TCG, and code you emulate for "
                      "another architecture needs a virtual machine boundary around the emulator."),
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
    card(p, xs[0], 20, w, 250, C1, "desktop", "Full-system emulation",
         ["Boots operating systems for any", "machine on any supported host", "Default accelerator: TCG, the",
          "Tiny Code Generator, purely", "emulated", "*TCG bugs are not security bugs:",
          "*no guest isolation promised"], 1)
    card(p, xs[1], 20, w, 250, C1, "code", "User-mode emulation",
         ["Runs a Linux or BSD program built", "for another architecture", "Translates each system call into",
          "the equivalent host call", "", "*No sandbox: the program acts with",
          "*the QEMU user's rights"], 2)
    card(p, xs[2], 20, w, 250, C2, "server", "Virtualization",
         ["KVM, Xen, or MSHV on Linux; HVF", "on macOS; WHPX on Windows; NVMM", "on NetBSD",
          "Guest code runs on the real CPU", "", "*Security promise: KVM or HVF with",
          "*supported machine types"], 3)
    card(p, xs[2], 300, w, 250, C2, "bug", "The device model is the surface",
         ["Every emulated device is code a", "guest can reach; VENOM was in", "the virtual floppy controller",
          "Firecracker: VirtIO net, block, and", "vsock, a serial console, a partial", "keyboard controller",
          "*Fewer devices, less to attack"], 4)
    card(p, xs[1], 300, w, 250, C3, "lock", "Least privilege and QMP",
         ["Run as an unprivileged user", "--sandbox: a seccomp filter", "SELinux or AppArmor, cgroups, and",
          "namespaces, often set by libvirt", "QMP, the QEMU Machine Protocol, can", "stop a guest or dump its memory",
          "*Keep its socket for the manager only"], 5)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=C2, step=4)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=C3, step=5)
    if name == "ch17_qemu_modes":
        card(p, xs[0], 300, w, 250, C3, "browser", "QEMU in a browser",
             ["Qemu.js: Emscripten, single-threaded", "WebAssembly, 32-bit guests only",
              "QEMU Wasm: a Wasm module per", "translation block, multi-threaded", "TCG, x86_64, AArch64, RISC-V64",
              "*The browser sandbox is the", "*boundary, not QEMU"], 6)
    else:
        card(p, xs[0], 300, w, 250, C3, "cloud", "Under a Bedrock agent",
             ["Lambda and AgentCore Runtime run", "on Firecracker microVMs", "A tool sandbox you build on EC2",
              "should rely on KVM, not TCG", "Emulating another architecture?", "*Put a VM boundary around the",
              "*emulator"], 6)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=C3, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

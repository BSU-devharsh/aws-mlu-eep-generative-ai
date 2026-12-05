import os
"""Kali Linux and Parrot OS side by side, the chain that verifies a distribution image before it boots,
and the scope of a penetration test against a Bedrock application under the AWS testing policy."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch06_kali_parrot": "Kali Linux and Parrot OS, and verifying an image before it boots",
    "bk_pentest_scope": "Testing your own Bedrock application from a Kali or Parrot instance",
}
MONO = "Menlo, Consolas, 'DejaVu Sans Mono', 'Courier New', monospace"


def rows(p, x, y, items, step, label_w=92, gap=33, size=13.5, color=BLUE):
    """Label and value pairs down a card."""
    for i, (k, v) in enumerate(items):
        p.text(x, y + i * gap, k, size, color, "bold", anchor="start", step=step)
        p.text(x + label_w, y + i * gap, v, size, INK, anchor="start", step=step)


def draw_distros(name):
    p = Fig(1180, 668, LABELS[name],
            "Two cards and a five-step chain. Step 1, Kali Linux: maintained and funded by OffSec since 2013, based on "
            "Debian Testing and rolling with fresh images every few months, Xfce by default with GNOME and KDE Plasma "
            "optional, builds for installers, live media, virtual machines, ARM, WSL, cloud, and containers, the "
            "NetHunter variant for Android and the Purple variant for defenders, and used by the PEN-200 course and the "
            "OSCP exam; Kali's documentation aims it at professionals rather than first-time Linux users. Step 2, Parrot "
            "OS: the Parrot Dev Team led by Lorenzo Faletra since 2013, a Debian 13 base since Parrot 7.0 in late 2025, "
            "KDE Plasma 6 on Wayland by default after MATE through Parrot 6, the Security, Home, HTB, IoT, Cloud and "
            "Container editions, amd64 and arm64 images and a riscv64 core archive in 7.0, and AnonSurf, which forces "
            "traffic through Tor, with OnionShare; its Home edition is built for daily use. Steps 3 to 7 verify any "
            "image: download the image, the hash list, and its signature from the official site, compare the signing "
            "key's fingerprint with the project's documentation, verify the list with gpg, check the image's SHA-256 "
            "against the list with sha256sum, and boot it only in an isolated lab virtual machine. A note warns that a "
            "matching hash alone proves nothing if a mirror swapped the image and the list together.")

    # ---------- 1: Kali ----------
    p.rect(18, 52, 562, 300, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(38, 84, "Kali Linux", 18, BLUE, "bold", anchor="start", step=1)
    p.icon("attacker", 506, 96, 56, step=1)
    rows(p, 38, 126, [("Who", "Maintained and funded by OffSec since 2013"),
                      ("Base", "Debian Testing, rolling, new images every few months"),
                      ("Desktop", "Xfce by default; GNOME and KDE Plasma optional"),
                      ("Builds", "installer, live, VM, ARM, WSL, cloud, containers"),
                      ("Variants", "NetHunter for Android; Purple for defenders"),
                      ("Training", "the PEN-200 course and the OSCP exam use Kali")], 1)
    p.text(38, 328, "Kali's docs aim it at professionals, not at a first Linux desktop.", 13, PURPLE, "bold",
           anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: Parrot ----------
    p.rect(600, 52, 562, 300, "#f2faf3", GREEN, 2, rx=12, step=2)
    p.text(620, 84, "Parrot OS", 18, GREEN, "bold", anchor="start", step=2)
    p.icon("shield", 1088, 96, 52, step=2)
    rows(p, 620, 126, [("Who", "Parrot Dev Team, led by Lorenzo Faletra, since 2013"),
                       ("Base", "Debian 13 since Parrot 7.0, late 2025"),
                       ("Desktop", "KDE Plasma 6 on Wayland; MATE through Parrot 6"),
                       ("Editions", "Security, Home, HTB, IoT, Cloud and Container"),
                       ("Images", "amd64 and arm64; a riscv64 core archive in 7.0"),
                       ("Privacy", "AnonSurf forces traffic through Tor; OnionShare")], 2, color=GREEN)
    p.text(620, 328, "Home is built for daily use; Security for testing and forensics.", 13, PURPLE, "bold",
           anchor="start", step=2)
    p.badge(2, 1134, 76, step=2)

    # ---------- 3 to 7: verify, then boot ----------
    p.rect(18, 372, 1144, 284, "#fbfbfd", MUTED, 2, rx=12, step=3)
    p.text(38, 404, "Verify any image before you boot it", 16, INK, "bold", anchor="start", step=3)
    boxes = [("Download all three", "the image, the hash", "list, and its signature", "from the official site"),
             ("Check the key", "compare the signing", "key's fingerprint with", "the project's docs"),
             ("Verify the list", "gpg --verify", "SHA256SUMS.gpg", "SHA256SUMS"),
             ("Check the image", "sha256sum -c", "--ignore-missing", "SHA256SUMS"),
             ("Boot it in the lab", "isolated VM on a", "host-only network,", "snapshot first")]
    w, gap, y = 186, 40, 430
    x0 = 18 + (1144 - (5 * w + 4 * gap)) / 2
    for i, lines in enumerate(boxes):
        x = x0 + i * (w + gap)
        kind = "ok" if i == 4 else "process"
        p.box(x, y, w, 112, "\n".join(lines), step=3 + i, kind=kind, size=13.5)
        p.badge(3 + i, x + w - 6, y - 2, step=3 + i, color=GREEN if i == 4 else BLUE)
        if i < 4:
            p.arrow([(x + w + 2, y + 56), (x + w + gap - 2, y + 56)], None, INK, step=4 + i, width=2.2)
    p.text(38, 576, "Kali publishes SHA256SUMS and SHA256SUMS.gpg beside each image. Parrot publishes "
           "signed-hashes.txt for each release.", 13, INK, anchor="start", step=3)
    p.icon("warning", 60, 618, 34, step=5)
    p.text(88, 614, "A matching hash alone proves nothing if a mirror swapped the image and the list together.",
           13.5, RED, "bold", anchor="start", step=5)
    p.text(88, 634, "Only the signature, checked with the project's key, ties the list to the project.", 13.5, RED,
           "bold", anchor="start", step=5)
    p.save(OUT + name)


def draw_scope(name):
    p = Fig(1180, 650, LABELS[name],
            "A test account, an in-scope zone, an out-of-scope zone, and an evidence strip. Step 1, rules of engagement "
            "name the accounts, Regions, resources, dates, rate cap, and contacts. Step 2, the tester runs Kali or Parrot "
            "on Amazon EC2 in an isolated test account, from the official Kali AMI or a Parrot image, since AWS lets "
            "customers host assessment tools in its IP space. Step 3, test what you own at the agreed rate: API Gateway "
            "and Lambda for authentication and input handling, the AgentCore runtime you deployed for tool permissions, "
            "and the guardrail, IAM, and logging configuration. Step 4, stop at what the policy forbids: assessments of "
            "the Amazon Bedrock service itself, which is not on the permitted list; denial of service and port, protocol, "
            "or request flooding against any AWS asset; and outbound tests launched from API Gateway or AgentCore. "
            "Step 5, collect CloudTrail, invocation logs, and guardrail traces and write the findings report.")

    # ---------- 1 and 2: test account ----------
    p.rect(18, 52, 318, 498, "#f4f7fc", BLUE, 2, rx=12, step=1)
    p.text(36, 82, "Your test account", 16, BLUE, "bold", anchor="start", step=1)
    p.icon("document", 80, 136, 52, step=1)
    for i, t in enumerate(["Rules of engagement", "accounts, Regions,", "resources, dates,", "rate cap, contacts"]):
        p.text(118, 122 + i * 20, t, 13.5 if i else 14, INK, "bold" if i == 0 else "normal", anchor="start", step=1)
    p.badge(1, 308, 76, step=1)
    p.icon("laptop", 177, 330, 92, step=2)
    p.text(177, 400, "Kali or Parrot on EC2", 15, INK, "bold", step=2)
    p.text(177, 422, "official Kali AMI or a Parrot image", 13, INK, step=2)
    p.text(177, 452, "AWS lets you host assessment", 13, MUTED, step=2)
    p.text(177, 470, "tools in its IP space", 13, MUTED, step=2)
    p.badge(2, 238, 286, step=2)

    # ---------- 3: in scope ----------
    p.rect(396, 52, 766, 236, "#f2faf3", GREEN, 2, rx=12, step=3)
    p.text(414, 82, "Your application: test it at the agreed rate", 16, GREEN, "bold", anchor="start", step=3)
    ok = [("API Gateway and Lambda", "authentication, input", "handling, tool endpoints"),
          ("AgentCore runtime", "the agent you deployed:", "tool permissions, sessions"),
          ("Configuration", "guardrail, IAM roles,", "invocation logging")]
    for i, lines in enumerate(ok):
        p.box(420 + i * 248, 112, 222, 100, "\n".join(lines), step=3, kind="ok", size=14)
    p.text(779, 250, "Prompt injection, authorization, and tool abuse tests aimed at what you built", 13, INK,
           step=3)
    p.badge(3, 1134, 76, step=3, color=GREEN)

    # ---------- 4: out of scope ----------
    p.rect(396, 312, 766, 238, "#fdf3f2", RED, 2, rx=12, step=4)
    p.text(414, 342, "Stop: not allowed without AWS", 16, RED, "bold", anchor="start", step=4)
    bad = [("The Bedrock service", "not on the permitted", "list; no assessments", "of AWS services"),
           ("Floods and DoS", "port, protocol, or", "request flooding of", "any AWS asset"),
           ("Outbound from", "API Gateway or", "AgentCore as the", "source of a test")]
    for i, lines in enumerate(bad):
        p.box(420 + i * 248, 370, 222, 120, "\n".join(lines), step=4, kind="danger", size=14)
    p.text(779, 524, "Anything else outside the permitted list goes to AWS Support first", 13, INK, step=4)
    p.badge(4, 1134, 336, step=4, color=RED)

    # tester to the two zones
    p.arrow([(232, 300), (366, 300), (366, 170), (394, 170)], "test", GREEN, step=3, width=2.4, label_at=0.2)
    p.arrow([(232, 340), (366, 340), (366, 430), (394, 430)], "stop", RED, step=4, width=2.4, dash=True,
            label_at=0.25, label_dy=22)

    # ---------- 5: evidence ----------
    p.rect(18, 570, 1144, 64, "#fbfbfd", MUTED, 2, rx=12, step=5)
    p.icon("logbook", 64, 602, 40, step=5)
    p.text(98, 597, "Evidence: CloudTrail events, model invocation logs, and guardrail traces for every test",
           14, INK, "bold", anchor="start", step=5)
    p.text(98, 619, "Each finding names the resource, the request, the response, and the fix", 13, INK,
           anchor="start", step=5)
    p.badge(5, 1134, 594, step=5)
    p.save(OUT + name)


DRAW = {"ch06_kali_parrot": draw_distros, "bk_pentest_scope": draw_scope}

if __name__ == "__main__":
    for n in LABELS:
        DRAW[n](n)
    print("ok")

import os
"""Inside EternalBlue: the 2017 timeline, the 32-bit size written as 16 bits, the overrun copy, the safe MS17-010
check, and how to find and remove SMBv1. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch15_eternalblue": {
        "title": "Inside EternalBlue: a 32-bit size written as 16 bits, the check that finds it, and SMBv1 today",
        "p6_title": "Check your own network",
        "p6": [["Get-WindowsOptionalFeature -Online", "-FeatureName SMB1Protocol"],
               ["Get-SmbServerConfiguration |", "Select EnableSMB1Protocol"],
               ["nmap -p445 --script smb-vuln-ms17-010", "on hosts you are authorized to scan"],
               ["Block 445 at the edge and segment", "the hosts that still need SMB."]],
        "icon": "checklist",
    },
    "bk_eternalblue": {
        "title": "Inside EternalBlue, and the same exposure in an AWS account that runs a Bedrock application",
        "p6_title": "Check the AWS side",
        "p6": [["No security group should allow 445", "from 0.0.0.0/0 or ::/0."],
               ["Security Hub EC2.19 and CIS 5.1.2", "flag unrestricted CIFS on port 445."],
               ["Patch Windows instances and remove", "SMBv1 where a workload still has it."],
               ["Give agents no tool that opens file", "shares on the network."]],
        "icon": "check",
    },
}

PW, PH = 374, 336
COLS = [18, 403, 788]
ROWS = [52, 404]


def panel(p, col, row, title, step, color):
    x, y = COLS[col], ROWS[row]
    p.rect(x, y, PW, PH, "#ffffff" if (col + row) % 2 else "#f7f9fb", "#52606d", 2, rx=12, step=step)
    p.badge(step, x + 26, y + 26, step=step, color=color)
    p.text(x + 48, y + 31, title, 15, INK, "bold", anchor="start", step=step)
    return x, y


def lines(p, x, y, rows, step, size=12.5, color=INK, gap=18, indent=18):
    for i, ln in enumerate(rows):
        assert text_width(ln, size) <= PW - indent - 18, ln
        p.text(x + indent, y + i * gap, ln, size, color, anchor="start", step=step)


def checklist(p, x, y, items, step, icon="check", gap=66):
    for r, rows in enumerate(items):
        yy = y + r * gap
        p.icon(icon, x + 36, yy + 10, 26, None, None, step=step)
        lines(p, x, yy + 8, rows, step, indent=58)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Six numbered panels in two rows: the 2017 timeline, the size bug in bytes, the overrun copy, the safe "
            "check and its answers, the defaults that removed SMBv1, and what to check.")
    # 1: timeline
    x, y = panel(p, 0, 0, "From patch to worm (2017)", 1, BLUE)
    ev = [("Mar 14", ["MS17-010 fixes six SMBv1", "flaws, CVE-2017-0143 to 0148"]),
          ("April", ["The Shadow Brokers leak", "the EternalBlue exploit"]),
          ("May", ["WannaCry spreads through", "unpatched SMBv1 servers"])]
    for i, (d, t) in enumerate(ev):
        yy = y + 66 + i * 76
        p.rect(x + 18, yy, 84, 44, "#dbe7f6", BLUE, 1.4, rx=6, step=1)
        p.text(x + 60, yy + 27, d, 12.5, BLUE, "bold", step=1)
        for k, t1 in enumerate(t):
            p.text(x + 114, yy + 18 + k * 17, t1, 12, INK, anchor="start", step=1)
        if i < len(ev) - 1:
            p.arrow([(x + 60, yy + 44), (x + 60, yy + 76)], None, BLUE, step=1, width=1.4)
    lines(p, x, y + 302, ["The patch came first; the outbreak hit", "the machines that never got it."], 1)
    # 2: the bug in bytes
    x, y = panel(p, 1, 0, "Bug A: 32 bits written as 16", 2, RED)
    def bytes_row(yy, label, vals, colors, step):
        p.text(x + 18, yy + 22, label, 12, INK, "bold", anchor="start", step=step)
        for k, (v, c) in enumerate(zip(vals, colors)):
            p.rect(x + 132 + k * 56, yy, 50, 34, c, "#52606d", 1.2, rx=4, step=step)
            p.text(x + 157 + k * 56, yy + 22, v, 13, INK, "bold", step=step)
    W, R, G = "#ffffff", "#fdecea", "#e8f5e9"
    bytes_row(y + 64, "cbList before", ["00", "00", "01", "00"], [W, W, W, W], 2)
    bytes_row(y + 120, "buggy store", ["ec", "fd", "01", "00"], [G, G, R, R], 2)
    bytes_row(y + 176, "correct store", ["ec", "fd", "00", "00"], [G, G, G, G], 2)
    lines(p, x, y + 244, ["Shrinking 0x10000 to the valid 0xFDEC", "writes only the low two bytes, so the list",
                          "now claims 0x1FDEC bytes (little-endian)."], 2)
    # 3: the overrun copy
    x, y = panel(p, 2, 0, "The copy runs past the buffer", 3, RED)
    p.rect(x + 24, y + 70, 150, 54, "#e8f5e9", GREEN, 1.4, rx=6, step=3)
    p.text(x + 99, y + 94, "NT buffer", 12.5, GREEN, "bold", step=3)
    p.text(x + 99, y + 112, "sized for 0xFEEC", 12, INK, step=3)
    p.rect(x + 24, y + 140, 326, 54, "#fdecea", RED, 1.4, rx=6, step=3)
    p.text(x + 187, y + 164, "copy walks 0x1FDE8 bytes of records", 12.5, RED, "bold", step=3)
    p.text(x + 187, y + 182, "and writes past the end into the next pool chunk", 12, INK, step=3)
    lines(p, x, y + 228, ["Bug B lets a large NT Trans request be", "processed as Trans2 to reach that size;",
                          "bug C grooms the non-paged pool so the", "overrun lands on a chosen buffer."], 3)
    # 4: the safe check
    x, y = panel(p, 0, 1, "The safe check: FID 0 on IPC$", 4, PURPLE)
    p.icon("search", x + 54, y + 100, 40, None, None, step=4)
    p.arrow([(x + 96, y + 100), (x + 236, y + 100)], "PeekNamedPipe, FID 0", PURPLE, step=4, width=1.6)
    p.icon("server", x + 268, y + 100, 44, None, None, step=4)
    rows = [("0xC0000205", "insufficient resources: unpatched", RED),
            ("0xC0000022", "access denied: patched", GREEN), ("0xC0000008", "invalid handle: patched", GREEN)]
    for i, (code, txt, col) in enumerate(rows):
        yy = y + 150 + i * 46
        p.rect(x + 18, yy, 112, 32, "#ffffff", col, 1.4, rx=6, step=4)
        p.text(x + 74, yy + 21, code, 12, col, "bold", step=4)
        p.text(x + 140, yy + 21, txt, 12, INK, anchor="start", step=4)
    # 5: defaults
    x, y = panel(p, 1, 1, "SMBv1 is gone by default", 5, GREEN)
    checklist(p, x, y + 58, [["Not installed by default since Windows", "10 and Server version 1709."],
                             ["A clean install of Windows 11 or Server", "2019 and later has no SMBv1 at all."],
                             ["Upgraded and older systems can still", "have it: inventory, do not assume."]], 5,
              icon="check", gap=74)
    # 6
    x, y = panel(p, 2, 1, L["p6_title"], 6, GREEN)
    checklist(p, x, y + 58, L["p6"], 6, icon=L["icon"])
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

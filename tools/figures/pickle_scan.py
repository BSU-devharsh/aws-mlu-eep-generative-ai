import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# How a pickle scanner reads a model file, how scanners were evaded, and the safer path.
# One drawing, two label sets: the cybersecurity book (ch17) and the Bedrock book (bk).

LABELS = {
    "ch17_pickle_scan": {
        "title": "Scanning a pickle model file: what the scanner reads, what it misses, and what to do instead",
        "safe": ["prefer safetensors: tensors only,", "no code; else weights_only=True", "on current PyTorch, in a sandbox"],
    },
    "bk_pickle_scan": {
        "title": "Why Bedrock Custom Model Import takes safetensors, not pickle files",
        "safe": ["Custom Model Import accepts only", "safetensors weights, so convert and", "verify before the import job"],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 520, L["title"],
            "Step 1, a pickle-based model file arrives, such as a PyTorch .bin or .pt file. Step 2, a scanner walks the "
            "file's opcodes without running it and finds a GLOBAL that imports posix.system and a REDUCE that would call "
            "it. Step 3, a denylist that names only os.system passes the file, while an allowlist of the few callables a "
            "model needs blocks it. Step 4 lists four ways scanners have been evaded: a broken or 7z-compressed file, a "
            "renamed extension, a checksum error that stops ZIP scanning, and an import of a submodule of a blocked "
            "package. Step 5, the safer path is a format that cannot carry code.")
    Y0 = 54
    # 1 file
    p.rect(18, Y0, 250, 200, "#eef5fc", BLUE, 2, rx=14, step=1)
    p.icon("document", 143, Y0 + 70, 70, step=1)
    p.text(143, Y0 + 136, "model.bin (pickle)", 14.5, INK, "bold", step=1)
    p.text(143, Y0 + 160, "downloaded from a public hub", 12.5, MUTED, step=1)
    p.badge(1, 248, Y0 + 20, step=1, color=BLUE)
    p.arrow([(270, Y0 + 100), (300, Y0 + 100)], color=INK, step=2, width=2.2)
    # 2 opcodes
    p.rect(302, Y0, 330, 200, "#ffffff", ORANGE, 2, rx=14, step=2)
    p.text(467, Y0 + 32, "The scanner reads opcodes", 14.5, INK, "bold", step=2)
    ops = [("PROTO 2", MUTED), ("GLOBAL 'posix system'", RED), ("BINUNICODE 'echo pwned'", MUTED), ("TUPLE1", MUTED), ("REDUCE  (call it)", RED), ("STOP", MUTED)]
    for k, (t, c) in enumerate(ops):
        p.text(330, Y0 + 62 + k * 22, t, 13, c, "bold" if c == RED else "normal", anchor="start", step=2)
    p.badge(2, 612, Y0 + 20, step=2, color=ORANGE)
    p.arrow([(634, Y0 + 100), (664, Y0 + 100)], color=INK, step=3, width=2.2)
    # 3 denylist vs allowlist
    p.rect(666, Y0, 496, 200, "#f7f9fb", PURPLE, 2, rx=14, step=3)
    p.badge(3, 1142, Y0 + 20, step=3, color=PURPLE)
    for k, (ic, head, l1, l2, col) in enumerate([
            ("warning", "Denylist: pass", "blocks os.system, but the", "file says posix.system", RED),
            ("shield", "Allowlist: block", "only tensor-rebuild calls", "are allowed; this is not", GREEN)]):
        x = 690 + k * 236
        p.icon(ic, x + 30, Y0 + 70, 42, step=3)
        p.text(x + 62, Y0 + 66, head, 14, col, "bold", anchor="start", step=3)
        p.text(x + 10, Y0 + 124, l1, 12.5, MUTED, anchor="start", step=3)
        p.text(x + 10, Y0 + 144, l2, 12.5, MUTED, anchor="start", step=3)
    # 4 evasions
    zy = 274
    p.zone(18, zy, 740, 228, "How scanners have been evaded (2025)", color=RED, fill="#fdeeee", step=4)
    p.badge(4, 738, zy + 20, step=4, color=RED)
    ev = [("bug", "Broken or 7z-compressed file", "nullifAI: the payload ran before the break"),
          ("document", "Renamed extension", "a plain pickle saved as .bin or .pt"),
          ("warning", "Checksum error in the ZIP", "scanner gives up, PyTorch still loads it"),
          ("code", "Submodule import", "slips past a list of blocked packages")]
    for k, (ic, a, b) in enumerate(ev):
        y = zy + 58 + k * 42
        p.icon(ic, 52, y, 28, step=4)
        p.text(76, y - 2, a, 13, INK, "bold", anchor="start", step=4)
        p.text(330, y - 2, b, 12.5, MUTED, anchor="start", step=4)
    # 5 safer path
    p.rect(776, zy, 386, 228, "#edf7ee", GREEN, 2, rx=14, step=5)
    p.badge(5, 1142, zy + 20, step=5, color=GREEN)
    p.icon("shield", 832, zy + 70, 56, step=5)
    p.text(876, zy + 66, "The safer path", 15, INK, "bold", anchor="start", step=5)
    for j, t in enumerate(L["safe"]):
        p.text(800, zy + 130 + j * 24, t, 13, INK, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

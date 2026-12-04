import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# C++ name mangling and demangling: overloaded methods in source, the names GCC, Clang, and MSVC emit, how the
# Itanium name reads token by token, and recovering signatures from a stripped library with nm and c++filt.

LABELS = {
    "ch15_cxxfilt": "C++ name mangling, and reading the names back with c++filt",
    "bk_cxxfilt": "Demangling C++ symbols: what a deterministic tool reads in a mangled name",
}
MONO = "Menlo, Consolas, 'DejaVu Sans Mono', 'Courier New', monospace"


def mono(p, x, y, t, size=14, color=INK, weight="normal", anchor="start", step=None):
    """Code and symbol names in a fixed-width face."""
    p.raw(f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{color}" font-weight="{weight}" '
          f'text-anchor="{anchor}">{esc(t)}</text>', step=step)


def draw(name):
    p = Fig(1180, 660, LABELS[name],
            "Four panels. Top left, C++ source with a namespace net, a class Socket, and two overloaded send "
            "methods. Top right, the symbol names that GCC and Clang emit under the Itanium C++ ABI, beginning with "
            "_Z, and the decorated names Microsoft Visual C++ emits, beginning with a question mark. Middle, the name "
            "_ZN3net6Socket4sendEPKcm read token by token: _Z marks a mangled name, N and E bracket the nested name, "
            "3net, 6Socket, and 4send give each part as a length and an identifier, PKc is a pointer to const char, "
            "and m is unsigned long. Bottom, a stripped shared library listed with nm -D and piped through c++filt "
            "prints net::Socket::send(char const*, unsigned long) and net::Socket::send(int); MSVC names pass "
            "through c++filt unchanged and need undname or llvm-undname.")

    # ---------- 1: source ----------
    p.rect(18, 52, 542, 250, "#f7f9fb", MUTED, 2, rx=12, step=1)
    p.text(36, 80, "Source code", 15, INK, "bold", anchor="start", step=1)
    p.icon("code", 500, 112, 44, step=1)
    code = [(60, "namespace net {"), (84, "class Socket {"), (108, "int send(const char *buf, size_t len);"),
            (108, "int send(int byte);"), (84, "};"), (60, "}")]
    for i, (x, t) in enumerate(code):
        mono(p, x, 118 + i * 24, t, 14, INK, step=1)
    p.text(36, 278, "Two methods share one name, so the linker needs more than the name.", 12.5, BLUE, "bold",
           anchor="start", step=1)
    p.badge(1, 534, 76, step=1)

    p.arrow([(562, 180), (598, 180)], None, INK, step=2, width=2.2)

    # ---------- 2: what the compilers emit ----------
    p.rect(600, 52, 562, 250, "#ffffff", INK, 2, rx=12, step=2)
    p.text(618, 80, "The compiler mangles each name", 15, INK, "bold", anchor="start", step=2)
    p.icon("gear", 1110, 112, 40, step=2)
    p.text(618, 118, "GCC and Clang, Itanium C++ ABI", 13, INK, "bold", anchor="start", step=2)
    mono(p, 618, 146, "_ZN3net6Socket4sendEPKcm", 15, BLUE, "bold", step=2)
    mono(p, 618, 172, "_ZN3net6Socket4sendEi", 15, BLUE, "bold", step=2)
    p.text(618, 212, "Microsoft Visual C++, decorated names", 13, INK, "bold", anchor="start", step=2)
    mono(p, 618, 240, "?send@Socket@net@@QEAAHPEBD_K@Z", 15, PURPLE, "bold", step=2)
    mono(p, 618, 266, "?send@Socket@net@@QEAAHH@Z", 15, PURPLE, "bold", step=2)
    p.badge(2, 1136, 76, step=2)

    # ---------- 3: reading the Itanium name ----------
    p.rect(18, 320, 1144, 150, "#eef5fc", BLUE, 2, rx=12, step=3)
    p.text(36, 348, "Reading _ZN3net6Socket4sendEPKcm", 15, INK, "bold", anchor="start", step=3)
    toks = [("_Z", "mangled", "name", MUTED), ("N", "nested name", "begins", MUTED), ("3net", "namespace", "net", BLUE),
            ("6Socket", "class", "Socket", BLUE), ("4send", "function", "send", BLUE), ("E", "nested name", "ends", MUTED),
            ("PKc", "pointer to", "const char", GREEN), ("m", "unsigned", "long", GREEN)]
    widths = [64, 54, 84, 112, 92, 54, 76, 54]
    gap = 34
    x = 18 + (1144 - (sum(widths) + gap * (len(widths) - 1))) / 2
    for (t, l1, l2, col), w in zip(toks, widths):
        p.rect(x, 362, w, 36, "#ffffff", col, 2, rx=6, step=3)
        mono(p, x + w / 2, 386, t, 16, col, "bold", "middle", step=3)
        p.text(x + w / 2, 420, l1, 12, INK, anchor="middle", step=3)
        p.text(x + w / 2, 436, l2, 12, INK, "bold", anchor="middle", step=3)
        x += w + gap
    p.text(590, 460, "Each part is its length and then its name. An ordinary function's return type is not encoded.",
           12.5, BLUE, "bold", step=3)
    p.badge(3, 1136, 344, step=3)

    # ---------- 4: recovering names from a stripped library ----------
    p.rect(18, 488, 1144, 152, "#f2faf3", GREEN, 2, rx=12, step=4)
    p.text(36, 516, "Recovering signatures from a stripped library", 15, INK, "bold", anchor="start", step=4)
    p.icon("document", 84, 568, 44, step=4)
    p.text(84, 614, "libnet.so, stripped", 12, INK, "bold", step=4)
    p.arrow([(118, 568), (176, 568)], None, INK, step=4, width=2.2)
    p.box(178, 546, 210, 44, "nm -D --defined-only", step=4, size=13, style="bold")
    p.arrow([(390, 568), (438, 568)], None, INK, step=4, width=2.2)
    p.box(440, 546, 110, 44, "c++filt", step=4, size=14, style="bold")
    p.arrow([(552, 568), (600, 568)], None, GREEN, step=4, width=2.2)
    mono(p, 606, 562, "net::Socket::send(char const*, unsigned long)", 14, GREEN, "bold", step=4)
    mono(p, 606, 584, "net::Socket::send(int)", 14, GREEN, "bold", step=4)
    p.text(606, 618, "MSVC names pass through c++filt unchanged; use undname or llvm-undname.", 12.5, PURPLE,
           "bold", anchor="start", step=5)
    p.badge(4, 1136, 512, step=4)
    p.badge(5, 588, 612, step=5, color=PURPLE)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

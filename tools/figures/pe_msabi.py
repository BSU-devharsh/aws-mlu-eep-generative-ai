import os
"""PE versus the Microsoft C++ ABI: one source compiled to COFF objects under two C++ ABIs, the linker packing them into
PE images, and what the ABI decides (names, the this register, the virtual function table). One drawing, two label
sets: ch15 and the Bedrock book (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch15_pe_msabi": {
        "title": "PE is the container, the C++ ABI is the compiler's rules: one class through MSVC-style and MinGW toolchains",
        "p6_title": "What the analyst checks",
        "p6": [("check", ["PE header first: Machine 0x14c is x86,", "0x8664 is x64; PE32 or PE32+."]),
               ("check", ["The name, not the file, names the ABI:", "? is Microsoft, _Z is Itanium (MinGW)."]),
               ("warning", ["this in ECX holds only for 32-bit x86;", "x64 passes it in RCX, the first argument."]),
               ("warning", ["MSVC fills the one destructor slot with the", "vector deleting dtor; older Clang used scalar."])],
    },
    "bk_pe_msabi": {
        "title": "Which demangler a Bedrock agent's tool should pick: the name decides the C++ ABI, not the PE file",
        "p6_title": "Rules for the agent's tool",
        "p6": [("check", ["Route by prefix: ? goes to llvm-undname,", "_Z goes to c++filt, others are rejected."]),
               ("check", ["Read Machine from the PE header and pass it", "on, so the model does not guess the register."]),
               ("warning", ["A PE file can hold Itanium names: MinGW", "builds export _Z names from a DLL."]),
               ("warning", ["Never let the model decode the letters itself;", "UBEHXZ and UEBAHXZ differ by one convention."])],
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


def lines(p, x, y, rows, step, size=12.5, color=INK, gap=18):
    for i, ln in enumerate(rows):
        assert text_width(ln, size) <= PW - 36, ln
        p.text(x + 18, y + i * gap, ln, size, color, anchor="start", step=step)


def box(p, x, y, w, h, title, sub, col, step, fill="#ffffff"):
    p.rect(x, y, w, h, fill, col, 1.8, rx=6, step=step)
    p.text(x + w / 2, y + (h / 2 + 5 if not sub else 20), title, 12.5, col, "bold", step=step)
    if sub:
        p.text(x + w / 2, y + 37, sub, 11.5, INK, step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Six numbered panels in two rows. One C++ source becomes COFF object files under the Microsoft ABI and under "
            "MinGW's Itanium ABI; the linker packs object files into a PE image; the ABI decides the decorated name, the "
            "register that carries this, and the virtual function table; a last panel lists the checks.")
    # 1: source to COFF objects
    x, y = panel(p, 0, 0, "One source, two C++ ABIs", 1, BLUE)
    box(p, x + 20, y + 58, PW - 40, 40, "rect.cpp: class Rect, virtual area()", None, INK, 1, "#f2f4f6")
    for i, (t, sub, col) in enumerate([("MSVC or clang-cl", "Microsoft C++ ABI", BLUE),
                                       ("MinGW GCC or Clang", "Itanium C++ ABI", PURPLE)]):
        bx = x + 20 + i * 172
        p.arrow([(bx + 81, y + 100), (bx + 81, y + 124)], None, col, step=1, width=1.6)
        box(p, bx, y + 126, 162, 50, t, sub, col, 1)
        p.arrow([(bx + 81, y + 178), (bx + 81, y + 202)], None, col, step=1, width=1.6)
        box(p, bx, y + 204, 162, 50, "rect.obj", "COFF object file", col, 1)
    lines(p, x, y + 290, ["Both toolchains write COFF object files.", "The ABI changes what is inside them."], 1)
    # 2: the linker packs COFF into PE
    x, y = panel(p, 1, 0, "The linker builds the PE image", 2, BLUE)
    parts = [("MS-DOS stub, MZ", "#eef1f4"), ("PE signature, PE\\0\\0", "#eef1f4"),
             ("COFF file header: Machine", "#dbe7f6"), ("Optional header: PE32 / PE32+", "#dbe7f6"),
             ("Section table", "#dbe7f6"), (".text  code", "#f6e7d6"), (".rdata  vftables, RTTI, exports", "#f6e7d6"),
             (".reloc  base relocations", "#f6e7d6")]
    for i, (t, fill) in enumerate(parts):
        yy = y + 52 + i * 28
        p.rect(x + 120, yy, 234, 24, fill, "#8a96a3", 1, rx=3, step=2)
        p.text(x + 128, yy + 17, t, 12, INK, anchor="start", step=2)
    p.icon("chip", x + 58, y + 150, 46, "linker", None, step=2, label_size=12)
    p.arrow([(x + 88, y + 150), (x + 118, y + 150)], None, BLUE, step=2)
    lines(p, x, y + 290, ["The PE format specification covers both", "image files and COFF object files."], 2)
    # 3: names
    x, y = panel(p, 2, 0, "The ABI decides the name", 3, ORANGE)
    rows = [("x86 MSVC", "?area@Rect@@UBEHXZ", "virtual int __thiscall area() const", BLUE),
            ("x64 MSVC", "?area@Rect@@UEBAHXZ", "virtual int __cdecl area() const", BLUE),
            ("x64 MinGW", "_ZNK4Rect4areaEv", "Rect::area() const", PURPLE)]
    for i, (lab, sym, dec, col) in enumerate(rows):
        yy = y + 60 + i * 64
        p.text(x + 20, yy, lab, 12, MUTED, "bold", anchor="start", step=3)
        p.text(x + 20, yy + 20, sym, 14, col, "bold", anchor="start", step=3)
        p.text(x + 20, yy + 38, dec, 12, INK, anchor="start", step=3)
    lines(p, x, y + 272, ["U public virtual, B const, E __thiscall,", "H int, X no arguments. x64 inserts E, the",
                          "64-bit pointer qualifier, and uses A (__cdecl)."], 3)
    # 4: this register
    x, y = panel(p, 0, 1, "Where this arrives", 4, ORANGE)
    for i, (lab, asm, col) in enumerate([("x86, __thiscall", ["mov eax, [ecx+8]", "imul eax, [ecx+4]", "ret"], BLUE),
                                         ("x64, one convention", ["mov eax, [rcx+0Ch]", "imul eax, [rcx+8]", "ret"],
                                          GREEN)]):
        bx = x + 20 + i * 172
        p.text(bx, y + 66, lab, 12.5, col, "bold", anchor="start", step=4)
        p.rect(bx, y + 76, 162, 84, "#1f2933", "#1f2933", 1, rx=5, step=4)
        for k, a in enumerate(asm):
            p.text(bx + 10, y + 100 + k * 22, a, 12.5, "#ffffff", anchor="start", step=4)
    lines(p, x, y + 204, ["On x86, MSVC member functions take this in", "ECX. On x64, __thiscall is accepted and",
                          "ignored: this is the first argument, in RCX.", "The fields sit 4 bytes later on x64 because",
                          "the vptr there is 8 bytes."], 4)
    # 5: vftables
    x, y = panel(p, 1, 1, "The ABI decides the vtable", 5, PURPLE)
    p.text(x + 20, y + 62, "Microsoft, x86", 12.5, BLUE, "bold", anchor="start", step=5)
    for i, (off, t, fill) in enumerate([("vptr-4", "RTTI Complete Object Locator", "#eef1f4"),
                                        ("vptr+0", "deleting destructor (one slot)", "#dbe7f6"),
                                        ("vptr+4", "Rect::area", "#dbe7f6")]):
        yy = y + 72 + i * 26
        p.text(x + 20, yy + 16, off, 12, MUTED, anchor="start", step=5)
        p.rect(x + 76, yy, 278, 22, fill, "#8a96a3", 1, rx=3, step=5)
        p.text(x + 84, yy + 16, t, 12, INK, anchor="start", step=5)
    p.text(x + 20, y + 170, "Itanium, x64 (MinGW)", 12.5, PURPLE, "bold", anchor="start", step=5)
    for i, (off, t, fill) in enumerate([("vptr-16", "offset to top", "#eef1f4"), ("vptr-8", "typeinfo for Rect", "#eef1f4"),
                                        ("vptr+0", "complete object destructor", "#ece4f5"),
                                        ("vptr+8", "deleting destructor", "#ece4f5"),
                                        ("vptr+16", "Rect::area", "#ece4f5")]):
        yy = y + 180 + i * 26
        p.text(x + 20, yy + 16, off, 12, MUTED, anchor="start", step=5)
        p.rect(x + 76, yy, 278, 22, fill, "#8a96a3", 1, rx=3, step=5)
        p.text(x + 84, yy + 16, t, 12, INK, anchor="start", step=5)
    # 6: checks
    x, y = panel(p, 2, 1, L["p6_title"], 6, GREEN)
    for r, (ic, rows) in enumerate(L["p6"]):
        yy = y + 64 + r * 66
        p.icon(ic, x + 36, yy + 10, 26, None, None, step=6)
        for i, ln in enumerate(rows):
            assert text_width(ln, 12.5) <= PW - 70, ln
            p.text(x + 58, yy + 8 + i * 18, ln, 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

"""Number the book's figures and tables by chapter and keep every reference to them in step.

Each part numbers its own figures and tables in reading order, across its pages and labs: the
Introduction uses I (Figure I.1), the Primer uses P (Figure P.3), each module uses its number (Figure 2.14,
Table 3.2), and the three appendices use A, B, and C. The back matter is not numbered.

What counts as a figure or a table:
  - a {figure} directive with :name: fig-... whose caption starts with Figure N.M:
  - a {mermaid} directive with :name: fig-... and a :caption: that starts with Figure N.M:
  - a notebook code cell whose metadata mystnb.figure has a name and a caption starting Figure N.M:
  - a {table} or {list-table} directive whose title starts with Table N.M: and that has :name: tbl-...

References in the prose are written {ref}`Figure N.M <fig-...>` or {ref}`Table N.M <tbl-...>`.

Usage:
  python tools/number_figures.py           rewrite stale numbers in captions and references
  python tools/number_figures.py --check   report stale numbers, unknown labels, and figures or
                                             tables that no text refers to; exit 1 if any number is
                                             stale or any label is unknown
"""
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "book")

FIG_DIRECTIVE = re.compile(r"```\{figure\}[^\n]*\n.*?```", re.S)
MERMAID = re.compile(r"```\{mermaid\}[^\n]*\n.*?```", re.S)
TABLE_DIRECTIVE = re.compile(r"```\{(?:table|list-table)\} Table [\w.]+: [^\n]*\n.*?```", re.S)
NAME = re.compile(r"(?m)^:name:\s*(\S+)")
FIG_CAPTION = re.compile(r"(?m)^(Figure )[\w.]+(: )")
MERMAID_CAPTION = re.compile(r"(?m)^(:caption: Figure )[\w.]+(: )")
TABLE_TITLE = re.compile(r"^(```\{(?:table|list-table)\} Table )[\w.]+(: )")
REF = re.compile(r"\{ref\}`(Figure|Table) ([\w.]+) <((?:fig|tbl)-[^>]+)>`")


def toc_files():
    """Book files in reading order, from _toc.yml."""
    files = []
    for line in open(os.path.join(ROOT, "_toc.yml")):
        m = re.match(r"\s*(?:-\s*)?(?:file|root):\s*(\S+)", line)
        if m:
            files.append(m.group(1))
    out = []
    for f in files:
        for ext in (".ipynb", ".md"):
            p = os.path.join(ROOT, f + ext)
            if os.path.exists(p):
                out.append(p)
                break
    return out


def prefix(path):
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    if rel.startswith("intro."):
        return "I"
    if rel.startswith("primer/"):
        return "P"
    m = re.match(r"module-(\d)/", rel)
    if m:
        return m.group(1)
    m = re.match(r"(ml|dl|agentic)-(\d)/", rel)        # AWS MLU course parts: ML1-ML3, DL1-DL3, AG1-AG5
    if m:
        return {"ml": "ML", "dl": "DL", "agentic": "AG"}[m.group(1)] + m.group(2)
    if rel.startswith("appendix-ai-security-exams"):
        return "A"
    if rel.startswith("appendix-outcomes-mapping"):
        return "B"
    return None


class Doc:
    """A chapter as a list of text blocks (markdown cells, or the whole file) plus code cells."""

    def __init__(self, path):
        self.path = path
        self.nb = None
        if path.endswith(".ipynb"):
            self.nb = json.load(open(path))
            self.raw = open(path).read()

    def blocks(self):
        if self.nb is None:
            yield "md", None, open(self.path).read()
            return
        for i, c in enumerate(self.nb["cells"]):
            if c["cell_type"] == "markdown":
                yield "md", i, "".join(c["source"])
            elif c["cell_type"] == "code":
                yield "code", i, c

    def set_text(self, i, text):
        if self.nb is None:
            open(self.path, "w").write(text)
            return
        lines = text.split("\n")
        self.nb["cells"][i]["source"] = [l + "\n" for l in lines[:-1]] + ([lines[-1]] if lines[-1] else [])

    def save(self):
        if self.nb is not None:
            text = json.dumps(self.nb, indent=1, ensure_ascii=False)
            if self.raw.endswith("\n"):
                text += "\n"
            open(self.path, "w").write(text)


def collect(docs):
    """Assign numbers in reading order. Returns {label: (kind, number)}."""
    numbers = {}
    counters = {}   # one counter per part, so numbering runs on across a part's pages and labs
    for d in docs:
        p = prefix(d.path)
        if p is None:
            continue
        counts = counters.setdefault(p, {"Figure": 0, "Table": 0})
        for kind, _, block in d.blocks():
            items = []
            if kind == "md":
                for m in FIG_DIRECTIVE.finditer(block):
                    items.append((m.start(), "Figure", m.group(0)))
                for m in MERMAID.finditer(block):
                    if MERMAID_CAPTION.search(m.group(0)):
                        items.append((m.start(), "Figure", m.group(0)))
                for m in TABLE_DIRECTIVE.finditer(block):
                    items.append((m.start(), "Table", m.group(0)))
            else:
                fig = block.get("metadata", {}).get("mystnb", {}).get("figure", {})
                if fig.get("name") and str(fig.get("caption", "")).startswith("Figure "):
                    items.append((0, "Figure", ":name: " + fig["name"]))
            for _, k, text in sorted(items, key=lambda t: t[0]):
                name = NAME.search(text)
                if not name:
                    continue
                counts[k] += 1
                numbers[name.group(1)] = (k, f"{p}.{counts[k]}")
    return numbers


def rewrite(docs, numbers, check):
    stale, unknown, referenced = [], [], set()

    def fix_ref(m):
        kind, num, label = m.groups()
        referenced.add(label)
        if label not in numbers:
            unknown.append(label)
            return m.group(0)
        want = numbers[label][1]
        if want != num:
            stale.append(f"{label}: {kind} {num} -> {want}")
        return f"{{ref}}`{kind} {want} <{label}>`"

    def fix_directive(text, pattern):
        name = NAME.search(text)
        if not name or name.group(1) not in numbers:
            return text
        want = numbers[name.group(1)][1]
        new = pattern.sub(lambda m: m.group(1) + want + m.group(2), text, count=1)
        if new != text:
            stale.append(f"{name.group(1)}: caption -> {want}")
        return new

    for d in docs:
        changed = False
        for kind, i, block in d.blocks():
            if kind == "md":
                new = FIG_DIRECTIVE.sub(lambda m: fix_directive(m.group(0), FIG_CAPTION), block)
                new = MERMAID.sub(lambda m: fix_directive(m.group(0), MERMAID_CAPTION), new)
                new = TABLE_DIRECTIVE.sub(lambda m: fix_directive(m.group(0), TABLE_TITLE), new)
                new = REF.sub(fix_ref, new)
                if new != block:
                    changed = True
                    d.set_text(i, new)
            else:
                fig = block.get("metadata", {}).get("mystnb", {}).get("figure", {})
                name = fig.get("name")
                if name in numbers:
                    cap = str(fig.get("caption", ""))
                    new = re.sub(r"^Figure [\w.]+: ", f"Figure {numbers[name][1]}: ", cap)
                    if new != cap:
                        stale.append(f"{name}: caption -> {numbers[name][1]}")
                        fig["caption"] = new
                        changed = True
        if changed and not check:
            d.save()
    return stale, unknown, referenced


def main():
    check = "--check" in sys.argv
    docs = [Doc(p) for p in toc_files()]
    numbers = collect(docs)
    stale, unknown, referenced = rewrite(docs, numbers, check)
    unreferenced = [l for l in numbers if l not in referenced]
    figs = sum(1 for k, _ in numbers.values() if k == "Figure")
    print(f"{figs} figures and {len(numbers) - figs} tables numbered; "
          f"{len(stale)} stale numbers {'found' if check else 'fixed'}; {len(unknown)} unknown labels; "
          f"{len(unreferenced)} not referenced in the text")
    for s in unknown:
        print("  unknown label:", s)
    for s in unreferenced:
        print("  not referenced:", s)
    if check and (stale or unknown):
        for s in stale:
            print("  stale:", s)
        sys.exit(1)


if __name__ == "__main__":
    main()

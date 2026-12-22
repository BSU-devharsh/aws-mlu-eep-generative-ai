"""Find formulas and Markdown that a reader would see as raw text in the built book.

Usage: python3 check_math.py BUILD_HTML_DIR
Reports: LaTeX commands with doubled backslashes, unbalanced braces, dollar math or Markdown left as plain text
(usually because it sits inside an HTML paragraph, where neither is processed).
"""
import glob
import os
import re
import sys
from html.parser import HTMLParser

CMD = (r"(?:beta|alpha|gamma|delta|theta|lambda|sigma|mu|pi|phi|cdot|cdots|ldots|frac|mathrm|mathbf|mathbb|mathcal|text|sum|"
       r"prod|int|sqrt|left|right|times|partial|nabla|infty|leq|geq|neq|approx|hat|bar|vec|log|ln|exp|max|min|operatorname)")
VOID = ("br", "img", "input", "meta", "link", "hr", "source", "wbr", "col", "path")
RAW = ("pre", "code", "script", "style", "kbd", "textarea", "title", "svg", "text")
PLAIN = re.compile(r"\$[^$\n]{0,80}\\[a-zA-Z]+[^$\n]{0,80}\$|\$\$|\\\(|\\\[|\\(?:frac|cdot|mathrm|sum|sqrt)\b"
                   r"|(?<![\w`])\$[A-Za-z]_?\w{0,3}\$|(?<!`)`[^`\n]{2,60}`(?!`)|\{(?:ref|doc|cite)\}`")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack, self.math, self.text, self.cur = [], [], [], None

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        cls = (dict(attrs).get("class") or "").split()
        self.stack.append((tag, cls))
        if "math" in cls and self.cur is None:
            self.cur = [len(self.stack), ""]

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                if self.cur and self.cur[0] > i:
                    self.math.append(self.cur[1])
                    self.cur = None
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.cur is not None:
            self.cur[1] += data
        elif any(t == "article" for t, _ in self.stack) and not any(t in RAW for t, _ in self.stack):
            if not any("output" in c for _, c in self.stack):          # recorded program output stays as printed
                self.text.append(data)


def main(root):
    bad = spans = 0
    for f in sorted(glob.glob(root + "/**/*.html", recursive=True)):
        if "/_static/" in f:
            continue
        page = Page()
        page.feed(open(f, errors="replace").read())
        spans += len(page.math)
        found = [("doubled backslash", m) for m in page.math if re.search(r"(?<!\\)\\\\" + CMD + r"(?![a-zA-Z])", m)]
        found += [("unbalanced braces", m) for m in page.math
                  if m.count("{") - m.count("\\{") != m.count("}") - m.count("\\}")]
        found += [("plain text", t[max(0, m.start() - 30):m.end() + 30]) for t in page.text for m in PLAIN.finditer(t)]
        for kind, text in found:
            bad += 1
            print(f"{os.path.relpath(f, root)}: {kind}: {text.strip()[:140]!r}")
    print(f"{spans} formulas checked, {bad} problems")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1]) else 0)

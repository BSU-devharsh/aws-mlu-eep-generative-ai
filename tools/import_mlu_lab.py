"""Copy an AWS Machine Learning University lab notebook into the book as a lab page.

The notebook is not executed. The styled HTML title becomes a Markdown H1 so Jupyter Book uses it as the page
title, the HTML table of contents is dropped (the page has its own), section header divs become Markdown headings,
an attribution cell is added, and every image the notebook references is copied next to it, keeping the relative
path. Usage: import_mlu_lab.py SRC.ipynb DEST.ipynb "Lab N: Title" "course name" "repo URL"
"""
import json, os, re, shutil, sys

H1 = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S)
SECTION = re.compile(r"<!--[^>]*Header[^>]*-->\s*<div id=\"section[^\"]*\"[^>]*>\s*<h([234])[^>]*>(.*?)</h\1>\s*</div>", re.S)
TOC = re.compile(r"<!-- Table of Contents[^>]*-->", re.S)
IMG = re.compile(r"""(?:src=["']|\]\()(\.\./[^"')\s]+\.(?:png|jpe?g|gif|svg))""")


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


def convert(src, dest, title, course, repo):
    nb = json.load(open(src))
    cells, images = [], set()
    for i, c in enumerate(nb["cells"]):
        text = "".join(c["source"])
        images |= set(IMG.findall(text))
        if c["cell_type"] == "markdown":
            if i == 0 and H1.search(text):
                continue                                   # replaced by the Markdown title below
            if TOC.search(text):
                continue
            text = SECTION.sub(lambda m: "#" * int(m.group(1)) + " " + strip_tags(m.group(2)), text)
            c["source"] = text.splitlines(keepends=True)
        elif "pip install" in text:
            c["outputs"] = []                              # installer logs are environment noise, not lab results
            if text.startswith("%%capture"):               # the IPython lexer cannot read !pip after a cell magic
                c["source"] = text.replace("!pip", "%pip").splitlines(keepends=True)
        cells.append(c)
    head = {"cell_type": "markdown", "metadata": {}, "source": [
        f"# {title}\n", "\n",
        f"This lab comes from the AWS Machine Learning University course *{course}* ([repository]({repo})). "
        "Its sample code is licensed under MIT-0 and its text under CC BY-SA 4.0. The book shows the notebook "
        "without running it; to work through it, clone the repository and open the notebook in Amazon SageMaker AI "
        "Studio (JupyterLab), SageMaker Studio Lab, or a local Jupyter installation, where its data files and "
        "helper modules are available.\n"]}
    nb["cells"] = [head] + cells
    for c in nb["cells"]:
        c.setdefault("id", os.urandom(4).hex())
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    json.dump(nb, open(dest, "w"), ensure_ascii=False, indent=1)
    open(dest, "a").write("\n")
    for rel in sorted(images):
        s = os.path.normpath(os.path.join(os.path.dirname(src), rel))
        d = os.path.normpath(os.path.join(os.path.dirname(dest), rel))
        if os.path.exists(s):
            os.makedirs(os.path.dirname(d), exist_ok=True)
            shutil.copy(s, d)
        else:
            print("missing image", s)
    return len(nb["cells"]), sorted(images)


if __name__ == "__main__":
    print(convert(*sys.argv[1:6]))

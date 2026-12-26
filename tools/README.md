# PDF build tooling

Scripts used to render the book to a single, print-quality PDF for archiving
(e.g., on Zenodo). The website itself is built with Jupyter Book (`jupyter-book
build book`); these scripts are only for the PDF edition.

## Why these exist

A non-JavaScript HTML-to-PDF renderer (WeasyPrint) is used so the PDF builds
without a headless browser. That introduces two issues these scripts fix:

- **Code blocks:** Pygments wraps every token in styled spans, which corrupts the
  PDF text layer (dropped operators, merged words). `build_pdf.py` flattens each
  `<pre>` to clean, copy-pasteable monospace text.
- **Math:** MathJax renders formulas with JavaScript, which WeasyPrint does not
  run. `build_pdf.py` converts `\[...\]` / `\(...\)` LaTeX to Unicode (e.g.
  `\frac`, `\cdot`, `\lVert`) **outside** code blocks, so the cosine-similarity
  formula and similar render correctly.

It also adds `[IN]`/`[OUT]` badges to notebook cells and figure captions.

## Usage (adjust the hard-coded paths near the top first)

```bash
pip install jupyter-book weasyprint pypdf
jupyter-book build book                 # produces book/_build/html
python tools/make_cover.py              # writes the cover PDF
python tools/build_pdf.py 0 48          # renders each section to /tmp/parts
# then merge cover + parts in order (see the merge snippet in build_pdf.py history)
```

The scripts currently use absolute scratch paths (`/tmp/...`); generalize them to
your environment before running. They are committed for reproducibility of the
PDF edition, not as a turnkey CLI.

# Question export

`export_mcqs.py` turns the book's multiple-choice questions into plain text for a quiz or certification app. The pages
in `book/` stay the single source, so edit a question there and run the export again.

```bash
python3 tools/export_mcqs.py            # writes tools/mcq/bedrock-mcqs.json and tools/mcq/bedrock-mcqs.csv
python3 tools/export_mcqs.py --check    # checks the pages and that both files are up to date
```

- `tools/mcq/map.csv` gives each question a stable id, an ISC2 AI Security subdomain, a fit (`exam`, `aws`, or
  `background`), and the id of the same question in the practice app, if there is one. A new question gets a new line
  with the next free id.
- `bedrock-mcqs.json` holds `questions`, with named fields, and `app_rows`, the exam-fit questions in the row format of
  the practice app. The exam names no vendor, so `app_rows` use the neutral wording in `tools/mcq/neutral.csv`.
- Rules for a new question: four options of similar length and shape, one right answer, wrong options that a person
  could believe, a stem that makes sense without the page, and an explanation that names the idea instead of a letter,
  because an app may shuffle the options. `--check` tests what a script can test.

"""Keep Sphinx from adding its own figure and table numbers to HTML captions.

Every caption in this book already carries a part-based number, such as Figure 2.14 or Table P.3,
written by tools/number_figures.py. sphinx_jupyterbook_latex sets numfig to True during
config-inited for its LaTeX support, and Sphinx then prefixes each HTML caption with a second,
book-wide number (Fig. 190, Table 120). The CSS in _static/figure-build.css hides that prefix
on screen, but it stays in the HTML, where text extraction and search snippets still read it.
Turning numfig off for HTML builds, after the LaTeX extension has run, removes it at the source.
"""


def _html_numfig_off(app):
    if app.builder.format == "html":
        app.config.numfig = False


def setup(app):
    app.connect("builder-inited", _html_numfig_off, priority=900)
    return {"parallel_read_safe": True, "parallel_write_safe": True}

# Animated icon figures

These scripts draw the animated SVG figures in `book/_static/figures/`, with a PNG copy of each for the PDF.

- `fig.py` and `icons.py` hold the drawing helpers and the icon library (original artwork, no third-party assets).
- `bk_redraws.py`, `bk_new_a.py`, `bk_new_b.py`, `bk_new_c.py`, `bk_new_d.py`, `bk_new_e.py`, and `bk_model_types.py` draw the figures; each writes to `out/`.
- `integrate.py` holds the helpers that insert a figure into a page.

Each element of a figure carries a build step. A one-shot CSS fade, active only when the reader has not asked for
reduced motion, reveals the steps in order; `book/_static/figure-build.js` restarts the build when a figure scrolls
into view and adds a Replay button. Rendering a PNG needs `rsvg-convert`.

Every build step carries a numbered badge, so the numbers run 1 to N with no gaps. When a script does not place a
step's badge itself, `fig.py` adds one at save time beside the step's first box, label, or icon.

Arrows keep clear of what they point at. At save time `clearance.py` pulls each arrow's ends back until they sit at
least 4 px from any box, icon, badge, circle, or label, draws a thinner arrow where the gap is too short for a full
head, and moves each arrow label off its own line and arrowhead. An end never retreats more than 40 px; a figure
that needs more is a layout to fix, and `CLEARANCE_LOG=file` lists such arrows. Icons count at their drawn extent,
from `icon_bounds.json`. A large shape that an arrow points into on purpose counts only at its outline, and a
background band drawn with `rect(..., bg=True)` is no obstacle at all.

Boxes hug their text. At save time `svgfit.py` finds each horizontal band that is empty across the whole figure except
for the sides of a box, where the band starts at the box's top edge or ends at its bottom edge, and cuts all of it but
14 units: the box gets shorter and everything below it moves up. A band that any text, icon, line, or arrow crosses is
left alone, so rows stay aligned. `FIG_FIT=0` turns this off, and `python3 svgfit.py FILE.svg --write` applies it to a
saved figure and redraws its PNG.

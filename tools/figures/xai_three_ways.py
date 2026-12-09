import os
"""One phishing-link score explained three ways: SHAP (exact split), LIME (local surrogate), partial dependence
with ICE (average effect and who differs). ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "SHAP, LIME, and partial dependence: three answers to three different questions"
LABELS = {"ch17_xai_three_ways": TITLE, "bk_xai_three_ways": TITLE}
ALT = (
    "Three numbered panels and a summary strip, all from one phishing-link model. Step 1, SHAP splits one email's "
    "score exactly: from the average score of 0.136, the IP-address host adds 0.452, the outside sender 0.158, the "
    "link shortener 0.098, and the old domain subtracts 0.026, reaching the email's score of 0.818. Step 2, LIME "
    "samples neighbors of the email, weights them by closeness, and fits a straight-line surrogate; its slopes are "
    "0.53 for the IP host, 0.35 for the outside sender, 0.17 for the shortener, and minus 0.15 for the old domain, "
    "the fit has an R squared of 0.89, the slopes sum to 0.883 rather than 0.681, and they move with the random "
    "seed and the number of samples. Step 3, partial dependence averages the model over all emails with the "
    "shortener switched off and then on: the average effect is only plus 0.047, while the individual curves rise "
    "by 0.178 on average for outside senders and fall by 0.078 for inside senders. Step 4, each method answers its "
    "own question: SHAP, why this score; LIME, what the model does near this input; partial dependence, what a "
    "feature does on average; and ICE curves, who differs from that average.")
DESC = {k: ALT for k in LABELS}


def panel(p, x, y, w, h, title, color, fill, n):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=n)
    p.text(x + 16, y + 30, title, 15.5, color, "bold", anchor="start", step=n)
    p.badge(n, x + w - 24, y + 22, step=n, color=color)


def figure(p):
    # Step 1: SHAP waterfall
    x0, y0 = 18, 54
    panel(p, x0, y0, 370, 470, "SHAP: an exact split", BLUE, "#f4f7fc", 1)
    p.text(x0 + 16, y0 + 56, "Why this score?", 13.5, INK, "bold", anchor="start", step=1)
    rows = [("average", 0.136, None), ("ip_host = 1", 0.452, BLUE), ("outside sender", 0.158, BLUE),
            ("shortener = 1", 0.098, BLUE), ("old domain", -0.026, RED)]
    scale, left, top = 300, x0 + 24, y0 + 90
    cum = 0.0
    for i, (lab, v, col) in enumerate(rows):
        y = top + i * 56
        p.text(left, y, lab, 13, INK, anchor="start", step=1)
        if col is None:
            p.rect(left, y + 8, v * scale, 18, "#d9d9d9", MUTED, 1, rx=3, step=1)
            p.text(left + v * scale + 8, y + 22, f"{v:.3f}", 13, INK, "bold", anchor="start", step=1)
            cum = v
        else:
            a, b = cum, cum + v
            p.rect(left + min(a, b) * scale, y + 8, abs(v) * scale, 18, col, col, 1, rx=3, step=1)
            p.text(left + max(a, b) * scale + 8, y + 22, f"{v:+.3f}", 13, INK, "bold", anchor="start", step=1)
            cum = b
    y = top + 5 * 56
    p.rect(left, y + 8, cum * scale, 18, "#1f3b73", "#1f3b73", 1, rx=3, step=1)
    p.text(left, y, "this email", 13, INK, "bold", anchor="start", step=1)
    p.text(left + cum * scale - 4, y + 44, f"{cum:.3f}", 13, INK, "bold", anchor="end", step=1)
    p.text(x0 + 16, y0 + 452, "Values add up to score minus average.", 13, BLUE, "bold", anchor="start", step=1)

    # Step 2: LIME surrogate
    x0 = 405
    panel(p, x0, y0, 370, 470, "LIME: a local surrogate", PURPLE, "#f6f2fb", 2)
    p.text(x0 + 16, y0 + 56, "What does the model do near here?", 13.5, INK, "bold", anchor="start", step=2)
    cx, cy = x0 + 185, y0 + 175
    pts = [(-90, -40, 0.4), (-60, 30, 0.6), (-30, -20, 0.9), (20, 40, 0.9), (50, -35, 0.7), (80, 20, 0.5),
           (-110, 10, 0.3), (110, -10, 0.3), (0, 60, 0.6), (35, -60, 0.6)]
    svg = []
    for dx, dy, wgt in pts:
        r = 4 + 8 * wgt
        svg.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="{r:.1f}" fill="{PURPLE}" opacity="{0.25 + 0.5 * wgt:.2f}"/>')
    svg.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/>')
    svg.append(f'<line x1="{cx - 130}" y1="{cy + 55}" x2="{cx + 130}" y2="{cy - 55}" stroke="{PURPLE}" stroke-width="3"/>')
    p.raw("".join(svg), step=2)
    p.text(cx, cy + 92, "neighbors weighted by closeness, one line fit", 12.5, MUTED, step=2)
    for i, (lab, v) in enumerate([("ip_host", "+0.53"), ("outside sender", "+0.35"), ("shortener", "+0.17"),
                                  ("old domain", "-0.15")]):
        p.text(x0 + 30, y0 + 312 + i * 24, lab, 13, INK, anchor="start", step=2)
        p.text(x0 + 230, y0 + 312 + i * 24, v, 13, INK, "bold", anchor="start", step=2)
    p.text(x0 + 16, y0 + 424, "Fit R squared 0.89. Slopes sum to 0.883,", 13, PURPLE, "bold", anchor="start", step=2)
    p.text(x0 + 16, y0 + 446, "not 0.681, and move with the seed.", 13, PURPLE, "bold", anchor="start", step=2)

    # Step 3: PDP vs ICE
    x0 = 792
    panel(p, x0, y0, 370, 470, "Partial dependence", ORANGE, "#fbf6ef", 3)
    p.text(x0 + 16, y0 + 56, "What does the shortener do on average?", 13.5, INK, "bold", anchor="start", step=3)
    gx0, gx1, gy = x0 + 70, x0 + 300, y0 + 250
    svg = [f'<line x1="{gx0}" y1="{gy - 150}" x2="{gx0}" y2="{gy + 110}" stroke="{MUTED}" stroke-width="1"/>',
           f'<line x1="{gx1}" y1="{gy - 150}" x2="{gx1}" y2="{gy + 110}" stroke="{MUTED}" stroke-width="1"/>']
    for k in range(6):
        s0 = gy - 20 + k * 6
        svg.append(f'<line x1="{gx0}" y1="{s0}" x2="{gx1}" y2="{s0 - 110 - k * 4}" stroke="{RED}" stroke-width="1.6" opacity="0.7"/>')
        svg.append(f'<line x1="{gx0}" y1="{s0 - 30}" x2="{gx1}" y2="{s0 + 30 + k * 3}" stroke="{BLUE}" stroke-width="1.6" opacity="0.7"/>')
    svg.append(f'<line x1="{gx0}" y1="{gy - 22}" x2="{gx1}" y2="{gy - 40}" stroke="{INK}" stroke-width="4"/>')
    p.raw("".join(svg), step=3)
    p.text(gx0, gy + 132, "off", 13, INK, "bold", step=3)
    p.text(gx1, gy + 132, "on", 13, INK, "bold", step=3)
    p.text((gx0 + gx1) / 2, gy + 132, "curves drawn to show shape", 11.5, MUTED, step=3)
    p.text(x0 + 16, y0 + 412, "Average (black): +0.047 only", 13, INK, "bold", anchor="start", step=3)
    p.text(x0 + 16, y0 + 434, "Outside senders (red): +0.178", 13, RED, "bold", anchor="start", step=3)
    p.text(x0 + 16, y0 + 456, "Inside senders (blue): -0.078", 13, BLUE, "bold", anchor="start", step=3)

    # Step 4: which question each answers
    y = 542
    p.rect(18, y, 1144, 158, "#f7f7f7", MUTED, 1.5, rx=10, step=4)
    p.badge(4, 1136, y + 24, step=4, color=MUTED)
    p.text(40, y + 34, "Pick the method by the question", 15, INK, "bold", anchor="start", step=4)
    lines = [("SHAP", "Why this score? Local, and the parts add up exactly; global when averaged over many inputs."),
             ("LIME", "What does the model do near this input? A local approximation; check its fit and stability."),
             ("Partial dependence", "What does a feature do on average? Global; add ICE curves to see who differs.")]
    for i, (a, b) in enumerate(lines):
        p.text(40, y + 66 + i * 28, a, 13.5, INK, "bold", anchor="start", step=4)
        p.text(220, y + 66 + i * 28, b, 13.5, INK, anchor="start", step=4)


def draw(name):
    p = Fig(1180, 718, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

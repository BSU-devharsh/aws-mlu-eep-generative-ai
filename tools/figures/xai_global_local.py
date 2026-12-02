import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Global and local explanations: permutation importance, a SHAP waterfall, mean and largest |SHAP|, and Bedrock.
# One drawing, two label sets: the cybersecurity book uses ch17_xai_global_local; the Bedrock book uses bk_xai_global_local.

LABELS = {
    "ch17_xai_global_local": {
        "title": "Global and local explanations of one phishing-URL detector: permutation importance, SHAP, counterfactuals",
        "d_mode": "counterfactual",
    },
    "bk_xai_global_local": {
        "title": "Global and local explanations, and how to get them from an LLM triage call on Bedrock",
        "d_mode": "bedrock",
    },
}
PERM = [("ip_host", 0.034), ("brand_in_path", 0.010), ("domain_age_y", 0.010), ("subdomains", 0.010),
        ("https", 0.007), ("url_length", 0.005)]


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, permutation importance for the whole detector. Top right, SHAP values that "
            "explain one flagged URL. Bottom left, mean and largest absolute SHAP values. Bottom right, a "
            "counterfactual for a false positive, or how to explain an LLM triage call on Bedrock.")
    # ---------- A: global ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Global: what drives the detector overall", 15, INK, "bold", anchor="start")
    p.text(40, 108, "Accuracy lost when one column is shuffled across the test set", 12.5, INK, anchor="start",
           step=1)
    for j, (feat, v) in enumerate(PERM):
        y = 128 + j * 40
        p.text(186, y + 20, feat, 12.5, INK, anchor="end", step=1)
        p.rect(196, y + 6, max(4, v * 9000), 22, "#c9daf0" if j else "#f3c6c6", BLUE if j else RED, 1.5, rx=4,
               step=1)
        p.text(206 + v * 9000, y + 22, f"{v:.3f}", 12.5, INK, anchor="start", step=1)
    p.text(40, 392, "Test accuracy 0.928. Permutation importance ranks what the", 12.5, INK, anchor="start", step=1)
    p.text(40, 410, "model needs for accurate answers on this data, not why it decided.", 12.5, INK, anchor="start",
           step=1)
    p.badge(1, 560, 80, step=1, color=BLUE)

    # ---------- B: local ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "Local: why this one URL was flagged", 15, INK, "bold", anchor="start")
    p.text(630, 108, "SHAP values for a URL whose host is an IP address", 12.5, INK, anchor="start", step=2)
    x0, sc = 790, 360                         # axis origin and pixels per unit of probability
    steps = [("average f", 0.0, 0.072, MUTED), ("ip_host = 1", 0.072, 0.771, RED),
             ("domain_age_y = 1.7", 0.771, 0.835, RED), ("url_length = 39", 0.835, 0.779, GREEN),
             ("other three", 0.779, 0.732, GREEN)]
    for j, (lab, a, b2, col) in enumerate(steps):
        y = 128 + j * 40
        lo, hi = min(a, b2), max(a, b2)
        p.rect(x0 + lo * sc, y + 6, max(4, (hi - lo) * sc), 22, "#f3c6c6" if col == RED else
               ("#cfe8d2" if col == GREEN else "#e6e9ee"), col, 1.5, rx=4, step=2)
        p.text(x0 - 8, y + 22, lab, 12, INK, anchor="end", step=2)
        p.text(x0 + hi * sc + 8, y + 22, f"{b2 - a:+.3f}" if j else "0.072", 12, INK, anchor="start", step=2)
    p.text(630, 348, "The values add up to the score minus the average:", 12.5, INK, anchor="start", step=2)
    p.text(630, 366, "0.732 minus 0.072 is 0.660. A feature set on 3 percent", 12.5, INK, anchor="start", step=2)
    p.text(630, 384, "of URLs decides this one.", 12.5, INK, anchor="start", step=2)
    p.badge(2, 1132, 80, step=2, color=RED)

    # ---------- C: SHAP gives both ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "SHAP gives both: average the local values", 15, INK, "bold", anchor="start")
    p.box(40, 498, 528, 36, "Mean |SHAP| over 300 URLs, and the largest", step=3, kind="process", size=12.5,
          style="bold")
    rows = [("ip_host", "0.037", "0.754"), ("brand_in_path", "0.038", "0.306"), ("domain_age_y", "0.037", "0.345"),
            ("https", "0.033", "0.188")]
    p.text(300, 562, "mean", 12.5, MUTED, "bold", anchor="middle", step=3)
    p.text(440, 562, "largest", 12.5, MUTED, "bold", anchor="middle", step=3)
    for j, (feat, mean, big) in enumerate(rows):
        y = 590 + j * 28
        p.text(60, y, feat, 12.5, INK, anchor="start", step=3)
        p.text(300, y, mean, 12.5, INK, anchor="middle", step=3)
        p.text(440, y, big, 12.5, RED if j == 0 else INK, "bold" if j == 0 else "normal", anchor="middle", step=3)
    p.text(40, 728, "The means look alike, yet ip_host can move one score by 0.75.", 12.5, INK, anchor="start",
           step=3)
    p.text(40, 746, "Averages hide rare, decisive features; report both numbers.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 560, 476, step=3, color=ORANGE)

    # ---------- D ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "counterfactual":
        p.text(626, 476, "Counterfactual: the smallest change that flips it", 15, INK, "bold", anchor="start")
        p.box(630, 498, 510, 36, "A legitimate URL is flagged: score 0.517", step=4, kind="danger", size=12.5,
              style="bold")
        p.arrow([(885, 536), (885, 556)], None, INK, step=4)
        p.box(630, 558, 510, 36, "Shorten url_length from 89 to 84: score 0.466", step=4, kind="ok", size=12.5,
              style="bold")
        p.text(630, 624, "For the site owner, that is advice they can act on.", 12.5, INK, anchor="start", step=4)
        p.icon("attacker", 652, 690, 40, None, None, step=5)
        p.text(684, 680, "For a phisher, the same search is an evasion", 12.5, INK, anchor="start", step=5)
        p.text(684, 698, "recipe, and many counterfactual answers can", 12.5, INK, anchor="start", step=5)
        p.text(684, 716, "rebuild the model itself.", 12.5, INK, anchor="start", step=5)
        p.text(630, 780, "Give explanations to analysts, not to senders.", 12.5, RED, "bold", anchor="start", step=5)
        p.badge(4, 1132, 476, step=4, color=GREEN)
        p.badge(5, 1132, 668, step=5, color=RED)
    else:
        p.text(626, 476, "Explaining an LLM triage call on Bedrock", 15, INK, "bold", anchor="start")
        rows = [("checklist", "Mark a field unknown and ask again: 2 to the 5,", "32 Converse calls, exact Shapley values"),
                ("search", "Shuffle one field across labeled emails:", "permutation importance for the whole prompt"),
                ("gear", "Temperature 0 and a cache keep repeated calls", "consistent within one model version"),
                ("attacker", "An explanation tells a sender what to change,", "so keep it with the analyst")]
        for j, (ic, a, b2) in enumerate(rows):
            y = 500 + j * 64
            p.icon(ic, 652, y + 10, 36, None, None, step=4)
            p.text(684, y + 4, a, 12.5, INK, anchor="start", step=4)
            p.text(684, y + 22, b2, 12.5, INK, anchor="start", step=4)
        p.text(630, 780, "Same methods, different model: only the queries change.", 12.5, GREEN, "bold",
               anchor="start", step=4)
        p.badge(4, 1132, 476, step=4, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

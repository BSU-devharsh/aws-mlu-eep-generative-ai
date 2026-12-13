import os
"""Six kinds of model test: invariance, directional expectation, and metamorphic relations, set beside adversarial
robustness, regression, and calibration tests. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_model_test_types": "Invariance, directional, and metamorphic tests beside robustness, regression, and calibration tests",
    "bk_model_test_types": "Six kinds of test for a model behind a Bedrock application",
}
CARDS = [
    (1, BLUE, "search", "Invariance test (INV)",
     [("*Asks", "does a change that should not matter"), ("", "leave the output alone?"),
      ("*Example", "swap Chicago for Denver in a review;"), ("", "the sentiment must stay the same"),
      ("*Inputs", "label-preserving edits: names, typos,"), ("", "paraphrases, chosen in advance"),
      ("*Passes if", "the prediction does not change")]),
    (2, BLUE, "nodes", "Directional expectation (DIR)",
     [("*Asks", "does a change move the output only"), ("", "in the expected direction?"),
      ("*Example", "append You are lame. to a review; the"), ("", "sentiment must not become more positive"),
      ("*Inputs", "edits whose effect has a known sign"),
      ("*Passes if", "the score never moves the wrong way")]),
    (3, BLUE, "gear", "Metamorphic relation",
     [("*Asks", "do outputs of related inputs keep a"), ("", "known relation when no oracle exists?"),
      ("*Example", "a date filter returns a subset of the"), ("", "unfiltered search; sin(x) = sin(pi - x)"),
      ("*Note", "CheckList built INV and DIR on"), ("", "metamorphic testing"),
      ("*Passes if", "the relation holds on every pair")]),
    (4, RED, "attacker", "Adversarial robustness",
     [("*Asks", "what is the worst input within a"), ("", "budget, chosen by an attacker?"),
      ("*Example", "search synonyms, or an epsilon ball"), ("", "with PGD, for the edit that flips it"),
      ("*Inputs", "found by an optimizer, not at random"),
      ("*Reports", "accuracy under attack, per budget")]),
    (5, GREEN, "checklist", "Regression test",
     [("*Asks", "did the new version break what the"), ("", "old version did?"),
      ("*Example", "run one frozen suite on v1 and v2"), ("", "and compare case by case"),
      ("*Inputs", "a fixed set, plus every past failure"),
      ("*Passes if", "no case that passed now fails"), ("", "without a recorded sign-off")]),
    (6, ORANGE, "clock", "Calibration test",
     [("*Asks", "is the model right 90 percent of the"), ("", "time when it says 90 percent?"),
      ("*Example", "bin replies by confidence and compare"), ("", "each bin's accuracy with its confidence"),
      ("*Measure", "expected calibration error (ECE),"), ("", "a reliability diagram"),
      ("*Passes if", "ECE stays under the set limit")]),
]
DESC = ("Six numbered cards in two rows. Row one holds behavioral tests that need no oracle. Step 1, an invariance "
        "test asks whether a change that should not matter leaves the output alone, for example swapping Chicago "
        "for Denver in a review, with label-preserving edits chosen in advance, and passes if the prediction does "
        "not change. Step 2, a directional expectation test asks whether a change moves the output only in the "
        "expected direction, for example appending You are lame. to a review must not make it more positive. "
        "Step 3, a metamorphic relation asks whether outputs of related inputs keep a known relation when no oracle "
        "gives the right answer, for example a date-filtered search returns a subset of the unfiltered one; "
        "CheckList built its invariance and directional tests on metamorphic testing. Row two holds tests that answer other "
        "questions. Step 4, adversarial robustness asks for the worst input within a budget, found by an optimizer "
        "such as a synonym search or PGD, and reports accuracy under attack. Step 5, a regression test runs one "
        "frozen suite on the old and new versions and passes if no case that passed now fails without sign-off. "
        "Step 6, a calibration test bins predictions by confidence and measures the expected calibration error. "
        "Step 7, a closing line: random edits estimate typical robustness, only a search finds the worst case, and "
        "every failure found goes into the regression suite.")


def draw(name):
    p = Fig(1180, 680, LABELS[name], DESC)
    p.text(18, 66, "Behavioral tests that need no oracle", 15.5, BLUE, "bold", anchor="start")
    p.text(18, 368, "Tests that answer different questions", 15.5, MUTED, "bold", anchor="start")
    w, gap = 370, 17
    for k, (st, c, ic, title, rows) in enumerate(CARDS):
        x = 18 + (k % 3) * (w + gap)
        y = 80 if k < 3 else 382
        p.rect(x, y, w, 252, "#ffffff", c, 2.2, rx=12, step=st)
        p.rect(x, y, w, 8, c, c, 1, rx=4, step=st)
        p.icon(ic, x + 34, y + 44, 40, step=st)
        p.text(x + 62, y + 50, title, 15.5, c, "bold", anchor="start", step=st)
        yy = y + 84
        for label, body in rows:
            if label:
                yy += 8
                p.text(x + 16, yy, label[1:], 13.5, c, "bold", anchor="start", step=st)
            p.text(x + 96, yy, body, 13.5, INK, anchor="start", step=st)
            yy += 20
        p.badge(st, x + w - 22, y + 26, step=st, color=c)
    msg = ("Random edits estimate typical robustness; only a search finds the worst case. "
           "Put every failure you find into the regression suite.")
    p.text(18, 668, msg, 14, RED, "bold", anchor="start", step=7)
    p.badge(7, 1150, 662, step=7, color=RED)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

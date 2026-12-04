import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Graduated autonomy for an AI agent: shadow mode, in the loop, on the loop, and out of the loop under human command,
# with the shadow evidence a promotion needs, the reviewer cost of a gate, and the errors that slip past sampling.

LABELS = {
    "ch17_oversight_ladder": "Graduated autonomy: shadow mode, in the loop, on the loop, and in command, by the numbers",
    "bk_oversight_ladder": "Human oversight for a Bedrock agent: shadow mode, confirmation, monitoring, and limits",
}


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, four stages of autonomy from shadow mode through in the loop and on the loop to out "
            "of the loop, under a band for human command that sets the mode and limits. Top right, the 95 percent upper "
            "bound on an agent's error rate after 300, 1,500, and 3,000 shadow decisions at a true rate of 0.4 percent, "
            "against a 1 percent promotion threshold. Bottom left, the reviewers a gate needs for 1,200 refunds a day. "
            "Bottom right, how many errors act before sampled review sees one, at three sample rates.")

    # ---------- 1: the ladder ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "Who decides, stage by stage", 15, INK, "bold", anchor="start")
    p.rect(40, 98, 516, 44, "#efe6f7", PURPLE, 1.5, rx=8, step=1)
    p.icon("group", 66, 120, 30, step=1)
    p.text(92, 116, "Human in command", 13.5, PURPLE, "bold", anchor="start", step=1)
    p.text(92, 134, "chooses the stage, sets limits, can withdraw the system", 12, INK, anchor="start", step=1)
    stages = [("eye", "Shadow", "agent proposes;", "nothing executes", MUTED),
              ("user", "In the loop", "person approves", "each action: a gate", BLUE),
              ("hourglass", "On the loop", "agent acts; person", "watches: a switch", ORANGE),
              ("robot", "Out of loop", "agent acts within", "preset limits", RED)]
    for i, (ic, h, a, b, col) in enumerate(stages):
        x = 40 + i * 134                  # 112-wide cards with 22 px between them, room for each arrow
        p.rect(x, 158, 112, 150, "#ffffff", col, 1.5, rx=8, step=1)
        p.icon(ic, x + 56, 192, 40, step=1)
        p.text(x + 56, 238, h, 13, col, "bold", step=1)
        p.text(x + 56, 260, a, 12, INK, step=1)
        p.text(x + 56, 278, b, 12, INK, step=1)
        if i < 3:
            p.arrow([(x + 113, 233), (x + 133, 233)], color=MUTED, step=1, width=1.5)
    p.text(298, 332, "authority grows with evidence; any stage can step back", 12, MUTED, step=1)
    p.text(36, 366, "Over the loop is not a standard term: IPU and EU guidelines", 12.5, INK, anchor="start", step=1)
    p.text(36, 386, "call the governance level human in command.", 12.5, INK, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: shadow evidence ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "Shadow evidence before a promotion", 15, INK, "bold", anchor="start")
    x0, x1 = 760, 1120
    X = lambda v: x0 + v / 2.0 * (x1 - x0)
    for v in (0, 0.5, 1.0, 1.5, 2.0):
        p.raw(f'<line x1="{X(v):.1f}" y1="110" x2="{X(v):.1f}" y2="262" stroke="#e4e7eb"/>', 2)
        p.text(X(v), 280, f"{v:g}%", 12, MUTED, step=2)
    rows = [("300 decisions, 1 wrong", 1.57), ("1,500, 6 wrong", 0.79), ("3,000, 12 wrong", 0.65)]
    for i, (lab, ub) in enumerate(rows):
        y = 124 + i * 46
        p.text(746, y + 18, lab, 12.5, INK, "bold", anchor="end", step=2)
        col = RED if ub > 1 else GREEN
        p.rect(x0, y + 4, X(ub) - x0, 22, col, "none", 1, rx=4, step=2)
        p.text(X(ub) - 8, y + 20, f"{ub:.2f}%", 12, "#ffffff", "bold", anchor="end", step=2)
    p.raw(f'<line x1="{X(1):.1f}" y1="106" x2="{X(1):.1f}" y2="266" stroke="#52606d" stroke-width="2" '
          f'stroke-dasharray="6 4"/>', 2)
    p.text(X(1) + 6, 106, "promotion line", 12, INK, anchor="start", step=2)
    p.text(614, 316, "95% upper bound on the error rate; true rate 0.4%.", 12.5, INK, anchor="start", step=2)
    p.text(614, 338, "With no errors at all, about 3 / n: 300 clean decisions", 12.5, INK, anchor="start", step=2)
    p.text(614, 358, "show below 1%, and 3,000 show below 0.1%.", 12.5, INK, anchor="start", step=2)
    p.badge(2, 1136, 76, step=2)

    # ---------- 3: the gate's cost ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "A gate costs reviewer time", 15, INK, "bold", anchor="start")
    p.text(36, 476, "1,200 refunds a day, 90 s a careful review, 6 hours", 12.5, MUTED, anchor="start", step=3)
    for i in range(5):
        p.icon("user-laptop", 70 + i * 52, 530, 40, step=3)
    p.text(330, 524, "5 reviewers", 13.5, GREEN, "bold", anchor="start", step=3)
    p.text(330, 544, "keep up at 90 s", 12.5, INK, anchor="start", step=3)
    for i in range(2):
        p.icon("user-laptop", 70 + i * 52, 620, 40, step=3)
    p.icon("clock", 186, 620, 34, step=3)
    p.text(330, 610, "2 reviewers", 13.5, RED, "bold", anchor="start", step=3)
    p.text(330, 630, "36 s a review,", 12.5, INK, anchor="start", step=3)
    p.text(330, 648, "or 720 a day pile up", 12.5, INK, anchor="start", step=3)
    p.text(36, 712, "Understaffed gates turn into rubber stamps: watch the", 12.5, INK, anchor="start", step=3)
    p.text(36, 732, "approval rate and the seconds spent on each approval.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 552, 444, step=3)

    # ---------- 4: sampling on the loop ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "The sample rate sets how many errors slip past review", 15, INK, "bold", anchor="start")
    p.text(614, 476, "Errors acting before review sees one, at a 0.4% rate", 12.5, MUTED, anchor="start", step=4)
    x0, x1 = 720, 1080
    data = [("2%", 50, "about 10 days"), ("10%", 10, "about 2 days"), ("50%", 2, "half a day")]
    for i, (s, e, t) in enumerate(data):
        y = 500 + i * 52
        p.text(706, y + 21, f"sample {s}", 12.5, INK, "bold", anchor="end", step=4)
        w = (x1 - x0) * e / 50
        p.rect(x0, y + 6, max(w, 4), 24, ORANGE, "none", 1, rx=4, step=4)
        p.text(x0 + max(w, 4) + 8, y + 23, f"{e}, {t}", 12, INK, anchor="start", step=4) if w < 250 else \
            p.text(x0 + w - 8, y + 23, f"{e}, {t}", 12, INK, "bold", anchor="end", step=4)
    p.text(614, 678, "Limits bound the rest: with a $200 cap a week of", 12.5, INK, anchor="start", step=4)
    p.text(614, 698, "errors costs $6,720, but if an injected prompt makes every", 12.5, INK, anchor="start", step=4)
    p.text(614, 718, "refund wrong, only a $2,000 daily breaker keeps the week", 12.5, INK, anchor="start", step=4)
    p.text(614, 738, "at $14,000 instead of $1,680,000.", 12.5, RED, anchor="start", step=4)
    p.badge(4, 1136, 444, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

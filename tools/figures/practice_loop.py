import os
"""The practice loop for learning security by doing: a lab you own, attack, detect, respond, adapt and retest.
One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch01_practice_loop": "The practice loop: attack, detect, respond, then change the attack and test again",
    "bk_practice_loop": "The practice loop on your own Bedrock application",
}
DESC = ("Six numbered cards. Step 1, a lab you own, with an isolated network, snapshots, and a written scope; on a "
        "cloud account the provider's rules still apply, and on AWS that means no floods or denial of service and "
        "prior approval for command and control, so authorization comes first. Step 2, attack, by running one "
        "technique and noting the time, source, and target, for example one password sprayed across 40 accounts in "
        "2 minutes. Step 3, detect, by finding the attack in the logs and asking whether an alert fired and on what "
        "evidence; a rule of 10 failures in 5 minutes fires at 13:00:27. Step 4, respond, by containing, checking "
        "what got in, and fixing the cause; the block lands 15 minutes later, but user17 was already in at "
        "13:00:51, so detection is not prevention. Step 5, adapt the attack and retest, an arrow back to step 2, where "
        "one account every 20 minutes keeps the 5-minute rule silent, while a rule of 10 accounts from one source "
        "in 24 hours alerts at 16:00:00, so rules are written from how the attack works. ")
DESC6 = {
    "ch01_practice_loop": ("Step 6, keep learning, because the CISSP requires 120 continuing education credits every "
                           "three years, NIST updated the NICE Framework Components in December 2025 and April 2026, "
                           "and AI and machine learning top the 2026 list of skills needs at 41 percent, so the loop "
                           "is run again on each new topic."),
    "bk_practice_loop": ("Step 6, the loop on Bedrock, where the attack is prompts against your own application, "
                         "detection uses model invocation logs, guardrail traces, and your tools' own logs, and the "
                         "response fixes the class of attack outside the model before every prompt is rerun; the "
                         "Bedrock service itself stays out of scope."),
}
C1, C2, C3 = BLUE, RED, GREEN
DY = 36


def card(p, x, y, w, h, c, ic, title, lines, step, size=13):
    y += DY
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 32, y + 44, 40, step=step)
    p.text(x + 60, y + 50, title, 15, c, "bold", anchor="start", step=step)
    yy = y + 88
    for t in lines:
        if t.startswith("*"):
            p.text(x + 14, yy, t[1:], size, INK, "bold", anchor="start", step=step)
        elif t:
            p.text(x + 14, yy, t, size, INK, anchor="start", step=step)
        yy += 19
    p.badge(step, x + w - 20, y + 24, step=step, color=c)


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC + DESC6[name])
    w, xs = 370, [18, 405, 792]
    card(p, xs[0], 20, w, 250, C1, "server", "A lab you own",
         ["An isolated network, snapshots,", "and a written scope", "On a cloud account the provider's",
          "rules still apply; on AWS, no floods", "or DoS, and C2 needs approval", "*Authorization comes first"], 1)
    card(p, xs[1], 20, w, 250, C2, "attacker", "Attack",
         ["Run one technique and note", "the time, source, and target", "Example: one password sprayed",
          "across 40 accounts in 2 minutes", "", "*Know what you did, and when"], 2)
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=C2, step=2)
    card(p, xs[2], 20, w, 250, C1, "search", "Detect",
         ["Find it in the logs: did an alert", "fire, and on what evidence?", "A rule of 10 failures in",
          "5 minutes fires at 13:00:27", "", "*No evidence, no detection"], 3)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=C1, step=3)
    card(p, xs[2], 300, w, 250, C1, "shield", "Respond",
         ["Contain, check what got in,", "and fix the cause", "The block lands 15 minutes later;",
          "user17 was already in at 13:00:51", "", "*Detection is not prevention"], 4)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=C1, step=4)
    card(p, xs[1], 300, w, 250, C2, "clock", "Adapt the attack, retest",
         ["One account every 20 minutes:", "the 5-minute rule stays silent", "10 accounts from one source",
          "in 24 hours alerts at 16:00:00", "", "*Write rules from how attacks work"], 5)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=C2, step=5)
    p.arrow([(xs[1] + w / 2, 300 + DY), (xs[1] + w / 2, 270 + DY)], label="retest", color=C2, step=5)
    if name == "ch01_practice_loop":
        card(p, xs[0], 300, w, 250, C3, "logbook", "Keep learning",
             ["CISSP: 120 continuing education", "credits every three years",
              "NICE Framework Components updated", "in December 2025 and April 2026",
              "AI and ML top 2026 skills needs, 41%", "*Run the loop on each new topic"], 6)
    else:
        card(p, xs[0], 300, w, 250, C3, "robot", "The loop on Bedrock",
             ["Attack: prompts against your app", "Detect: invocation logs, guardrail",
              "traces, and your tools' own logs", "Respond: fix the class outside the",
              "model, then rerun every prompt", "*The Bedrock service is out of scope"], 6)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=C3, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

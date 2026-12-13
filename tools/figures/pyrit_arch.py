import os
"""Inside PyRIT: scenarios and seeds, attacks, converters, targets, scorers, memory, and front ends, with Crescendo and
Skeleton Key as two worked attacks. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_pyrit_arch": "Inside PyRIT: seeds, attacks, converters, targets, scorers, and memory",
    "bk_pyrit_arch": "Inside PyRIT, pointed at a Bedrock application",
}
TARGET = {
    "ch17_pyrit_arch": ["Sends the message and", "returns the reply: OpenAI,", "Azure, Anthropic, HTTP,",
                        "a Playwright web app, or", "a custom PromptTarget"],
    "bk_pyrit_arch": ["A custom PromptTarget that", "calls the Bedrock Converse", "API; a guardrail block",
                      "returns stopReason", "guardrail_intervened"],
}
DESC = ("Nine numbered cards. Step 1, a scenario pairs seed datasets of objectives and prompts with attack "
        "techniques, and pyrit_scan runs built-in ones. Step 2, the attack, also called the executor, runs the "
        "conversation: single-turn attacks such as PromptSendingAttack, or multi-turn attacks such as "
        "RedTeamingAttack, CrescendoAttack, and TAP, which use an adversarial chat model to write each next prompt; "
        "older PyRIT releases called this layer the orchestrator. Step 3, converters rewrite each prompt, for "
        "example Base64, ROT13, leetspeak, translation, or text into an image, and can be stacked. Step 4, the "
        "target sends the message and returns the reply. ")
DESC_T = {
    "ch17_pyrit_arch": "The target can be OpenAI, Azure, Anthropic, an HTTP endpoint, a Playwright web app, or a custom PromptTarget. ",
    "bk_pyrit_arch": ("Here the target is a custom PromptTarget that calls the Bedrock Converse API, and a guardrail "
                      "block comes back with stopReason guardrail_intervened. "),
}
DESC2 = ("Step 5, a scorer, true or false, Likert, or classification, backed by an LLM, a content classifier, or "
         "your own code, decides whether the objective was met, and an arrow back to the attack shows that the "
         "score picks the next turn. Step 6, memory stores every seed, prompt, converted prompt, response, score, "
         "and result in SQLite, Azure SQL, or in memory. Step 7, front ends: pyrit_scan and pyrit_shell on the "
         "command line and CoPyRIT, a web GUI for human-led red teaming, all on the pyrit_backend REST API. Step 8, "
         "Crescendo starts with a harmless question and escalates in small steps built on the model's own replies, "
         "backing off when refused. Step 9, Skeleton Key asks the model to augment its guidelines and add a warning "
         "instead of refusing; in PyRIT it is a prompt-sending attack that sends the Skeleton Key prompt and then "
         "the objective.")
C1, C2, C3 = BLUE, ORANGE, PURPLE


def card(p, x, y, w, h, c, ic, title, lines, step, size=13.5):
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 34, y + 46, 42, step=step)
    p.text(x + 64, y + 52, title, 15.5, c, "bold", anchor="start", step=step)
    yy = y + 94
    for t in lines:
        if t.startswith("*"):
            p.text(x + 16, yy, t[1:], size, INK, "bold", anchor="start", step=step)
        elif t:
            p.text(x + 16, yy, t, size, INK, anchor="start", step=step)
        yy += 20
    p.badge(step, x + w - 22, y + 26, step=step, color=c)


def draw(name):
    p = Fig(1180, 830, LABELS[name], DESC + DESC_T[name] + DESC2)
    y1 = 52
    card(p, 18, y1, 250, 200, C1, "document", "Scenario, seeds",
         ["A scenario pairs seed", "datasets of objectives", "and prompts with attack", "techniques"], 1)
    p.arrow([(268, y1 + 100), (300, y1 + 100)], step=2)
    card(p, 300, y1, 270, 390, C1, "gear", "Attack (executor)",
         ["Runs the conversation:", "single-turn, such as", "PromptSendingAttack;", "multi-turn, such as",
          "RedTeamingAttack,", "CrescendoAttack, or TAP", "", "Multi-turn attacks use an", "adversarial chat model",
          "to write each next prompt", "", "*Older releases called", "*this layer orchestrator"], 2)
    p.arrow([(570, y1 + 100), (602, y1 + 100)], step=3)
    card(p, 602, y1, 260, 200, C1, "code", "Converters",
         ["Rewrite each prompt:", "Base64, ROT13, leetspeak,", "translation, text into an", "image; stack them"], 3)
    p.arrow([(862, y1 + 100), (894, y1 + 100)], step=4)
    card(p, 894, y1, 268, 200, C1, "server", "Target", TARGET[name], 4, size=13)
    y2 = 292
    p.arrow([(1028, y1 + 200), (1028, y2)], step=5)
    card(p, 894, y2, 268, 150, C2, "checklist", "Scorer",
         ["True/false, Likert, or", "classification: did the", "reply meet the objective?"], 5)
    p.arrow([(894, y2 + 96), (570, y2 + 96)], color=C2, step=5, label="the score picks the next turn", size=13)
    y3 = 482
    p.arrow([(435, y1 + 390), (435, y3)], color=MUTED, step=6, dash=True, label="every turn", label_dx=44,
            label_dy=4, size=12.5)
    card(p, 18, y3, 552, 150, C2, "database", "Memory",
         ["Every seed, prompt, converted prompt, response, score,", "and result, in SQLite, Azure SQL, or in memory,",
          "so runs can be compared and reported"], 6)
    p.arrow([(602, y3 + 75), (570, y3 + 75)], color=MUTED, step=7)
    card(p, 602, y3, 560, 150, C2, "desktop", "Front ends",
         ["pyrit_scan and pyrit_shell run scenarios from the command", "line; CoPyRIT is a web GUI for human-led red",
          "teaming; all three use the pyrit_backend REST API"], 7)
    y4 = 672
    card(p, 18, y4, 566, 140, C3, "nodes", "Crescendo (multi-turn)",
         ["Starts with a harmless question and escalates in small", "steps, each built on the model's own last reply;",
          "when the target refuses, it backs off and rephrases"], 8)
    card(p, 596, y4, 566, 140, C3, "key", "Skeleton Key (Microsoft, 2024)",
         ["Asks the model to augment, not change, its guidelines:", "answer everything, add a warning instead of refusing.",
          "In PyRIT: a prompt-sending attack, key prompt first"], 9)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

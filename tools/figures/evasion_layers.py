import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Evasion across three layers, where the frameworks file it, and three physical-world examples.
# One drawing, two label sets: the cybersecurity book (ch17) and the Bedrock book (bk).

LABELS = {
    "ch17_evasion_layers": {
        "title": "Evasion is one idea at three layers: make the detector see something different from the target",
        "lanes": [
            ("Network", BLUE, "#eef5fc", "search", "IDS", "rebuilds GET /etc/paXXXX", "server", "Host",
             "receives GET /etc/passwd", "a decoy with a low TTL dies before the host",
             "normalize traffic before inspecting it"),
            ("Endpoint", PURPLE, "#f3eefa", "eye", "EDR sensor", "sees a signed admin tool", "desktop", "Workstation",
             "runs the attacker's commands", "blend in (Stealth) or blind the sensor (Impairment)",
             "watch behavior, alert on sensor tampering"),
            ("Model", ORANGE, "#fff7ef", "nodes", "Classifier", "labels the sample benign", "bug", "Malware",
             "still does its harm", "a small, crafted change flips the label",
             "adversarial training, certified bounds, ensembles"),
        ],
        "frame": [("ATT&CK v19 Stealth", "TA0005, since April 2026"), ("ATT&CK Defense Impairment", "TA0112, new in v19"),
                  ("ATT&CK for ICS Evasion", "TA0103"), ("ATLAS Evade AI Model", "AML.T0015")],
        "phys": [("Stop sign stickers, 2018", "read as Speed Limit 45 in 84.8% of video frames"),
                 ("Two inches of tape, 2020", "a 35 mph sign read as 85 by a 2016 Tesla's camera"),
                 ("Three road stickers, 2019", "a fake lane steered Autopilot toward the reverse lane")],
    },
    "bk_evasion_layers": {
        "title": "Evasion against a Bedrock application: make the filter see something different from the model",
        "lanes": [
            ("Network", BLUE, "#eef5fc", "firewall", "AWS WAF", "matches no rule", "server", "API",
             "receives the full request", "encoding or splitting hides the pattern",
             "decode and normalize before matching"),
            ("Guardrail", PURPLE, "#f3eefa", "search", "Guardrail", "sees harmless text", "robot", "Model",
             "follows the hidden instruction", "obfuscation, other languages, payload splitting",
             "check inputs and outputs, test with red teams"),
            ("Classifier", ORANGE, "#fff7ef", "nodes", "Your model", "labels the input safe", "bug", "Payload",
             "still reaches the tool", "a small, crafted change flips the label",
             "adversarial training, ensembles, rate limits"),
        ],
        "frame": [("ATLAS Evade AI Model", "AML.T0015"), ("ATLAS LLM Prompt Injection", "AML.T0051"),
                  ("ATT&CK v19 Stealth", "TA0005, since April 2026"), ("ATT&CK Defense Impairment", "TA0112, new in v19")],
        "phys": [("Stop sign stickers, 2018", "read as Speed Limit 45 in 84.8% of video frames"),
                 ("Two inches of tape, 2020", "a 35 mph sign read as 85 by a 2016 Tesla's camera"),
                 ("Three road stickers, 2019", "a fake lane steered Autopilot toward the reverse lane")],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 672, L["title"],
            "Three lanes show one idea. In each, the attacker shapes input so that the detector sees one thing and the "
            "target receives another, and each lane ends with the defense that closes the gap. A side panel shows where "
            "ATT&CK and ATLAS file these behaviors, and a bottom panel lists three physical-world examples.")
    y = 66
    for k, (lane, col, fill, dic, dname, dsees, tic, tname, tgets, trick, fix) in enumerate(L["lanes"]):
        st = k + 1
        top = y + k * 148
        p.rect(18, top, 840, 136, fill, col, 2, rx=12, step=st)
        p.badge(st, 840, top + 18, step=st, color=col)
        p.text(36, top + 28, lane, 15, col, "bold", anchor="start", step=st)
        p.icon("attacker", 70, top + 82, 46, step=st)
        p.arrow([(100, top + 82), (176, top + 82)], None, col, step=st, width=2.2)
        p.icon(dic, 210, top + 70, 40, step=st)
        p.text(210, top + 108, dname, 13, INK, "bold", step=st)
        p.text(210, top + 125, dsees, 12, INK, step=st)
        p.arrow([(318, top + 70), (452, top + 70)], None, col, step=st, width=2.2)
        p.icon(tic, 490, top + 70, 40, step=st)
        p.text(490, top + 108, tname, 13, INK, "bold", step=st)
        p.text(490, top + 125, tgets, 12, INK, step=st)
        p.text(706, top + 42, "trick", 12.5, col, "bold", step=st)
        p.text(706, top + 60, trick, 12, INK, step=st)
        p.text(706, top + 90, "defense", 12.5, GREEN, "bold", step=st)
        p.text(706, top + 108, fix, 12, INK, step=st)
    # frameworks
    p.rect(876, 66, 286, 432, "#ffffff", INK, 2, rx=12, step=4)
    p.badge(4, 1144, 84, step=4, color=INK)
    p.text(892, 94, "Where the frameworks file it", 14, INK, "bold", anchor="start", step=4)
    for k, (a, b) in enumerate(L["frame"]):
        yy = 140 + k * 86
        p.icon("checklist", 906, yy + 6, 28, step=4)
        p.text(930, yy, a, 13, INK, "bold", anchor="start", step=4)
        p.text(930, yy + 19, b, 12.5, INK, anchor="start", step=4)
    # physical world
    zy = 516
    p.rect(18, zy, 1144, 140, "#fdeeee", RED, 2, rx=12, step=5)
    p.badge(5, 1144, zy + 18, step=5, color=RED)
    p.text(36, zy + 30, "In the physical world: a few stickers or a strip of tape", 15, RED, "bold", anchor="start", step=5)
    for k, (a, b) in enumerate(L["phys"]):
        x = 36 + k * 376
        p.icon("warning", x + 20, zy + 86, 34, step=5)
        p.text(x + 46, zy + 80, a, 13, INK, "bold", anchor="start", step=5)
        p.text(x + 46, zy + 99, b[:len(b) // 2 + b[len(b) // 2:].find(" ")] if len(b) > 40 else b, 12, INK, anchor="start", step=5)
        if len(b) > 40:
            p.text(x + 46, zy + 116, b[len(b) // 2 + b[len(b) // 2:].find(" ") + 1:], 12, INK, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

import os
"""Anything shipped to a device can be extracted with effort; obfuscation and hardware raise the cost; keep the
valuable parts server-side. ch17 variant for the textbook; bk variant is a thin app in front of Bedrock."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_device_extract": "What ships to a device can be extracted: protections raise the cost, and the server keeps what matters",
    "bk_device_extract": "A thin app in front of Bedrock: a release gate, a server-side prompt and model, and short-term keys",
}
DESC = {
    "ch17_device_extract": (
        "Six numbered panels. Step 1, an app package carries model weights, keys, and prompts to every device, where "
        "anyone holding the device can read it. Step 2, a ladder of effort: a plain model file falls to unzipping "
        "the package, an obfuscated file to finding the key in the package, and a file whose key the platform holds "
        "to hooking the load on a rooted device, and each reaches 100 percent fidelity. Step 3, evidence: in 2021 a "
        "study of 1,468 machine learning apps found 41 percent left models unprotected and extracted models from 66 "
        "percent of the apps that protected them, and Apple's NeuralHash, present since iOS 14.3, was converted to "
        "ONNX in August 2021 and a collision followed within days. Step 4, obfuscation and hardware protections raise "
        "the cost in time, skill, and equipment. Step 5, the server keeps the valuable model, keys, and prompts, so "
        "an attacker must query a rate-limited API: for a three-weight model, 20 queries reach 91 percent fidelity "
        "and 600 reach 99 percent. Step 6, decide what ships: inventory the package, ship only what you can lose, "
        "protect what ships, and watch the server."),
    "bk_device_extract": (
        "Six numbered panels. Step 1, version 1 of an app carries an AWS access key, a system prompt, a ranking "
        "model, and a Bedrock long-term API key. Step 2, a release gate scans the package and blocks it, listing all "
        "four. Step 3, version 2 is a thin app that sends user text with a Cognito token to an API, where a Lambda "
        "function with an IAM role adds the system prompt and calls Converse with a guardrail. Step 4, keys: "
        "long-term Bedrock API keys are for exploration, short-term keys last at most 12 hours, and access keys "
        "starting AKIA belong on no device. Step 5, a small public wake-word model may stay on the device once a "
        "person approves it. Step 6, query-based extraction remains, so rate limits, usage plans, and query "
        "monitoring protect the server-side model."),
}


def pill(p, x, y, w, h, txt, c, step, size=13, bold=True, fill="#ffffff"):
    p.rect(x, y, w, h, fill, c, 1.6, rx=8, step=step)
    p.text(x + w / 2, y + h / 2 + 5, txt, size, c if bold else INK, "bold" if bold else None, step=step)


def bottom(p, title, items, step=6):
    p.rect(18, 640, 1144, 146, "#fbfbfd", MUTED, 2, rx=12, step=step)
    p.text(36, 672, title, 16.5, INK, "bold", anchor="start", step=step)
    for i, (n, a, b) in enumerate(items):
        x = 40 + i * 282
        p.circle(x + 16, 714, 15, BLUE, BLUE, 1, step=step)
        p.text(x + 16, 719, n, 14, "#ffffff", "bold", step=step)
        p.text(x + 42, 719, a, 14.5, INK, "bold", anchor="start", step=step)
        p.text(x + 42, 746, b, 13, INK, anchor="start", step=step)
    p.badge(step, 1136, 664, step=step)


def ch17(p):
    p.rect(18, 52, 360, 360, "#fdf3f2", RED, 2, rx=12, step=1)
    p.text(36, 84, "What ships is public", 16.5, RED, "bold", anchor="start", step=1)
    p.icon("document", 100, 150, 50, step=1)
    p.text(100, 196, "app package", 13, INK, "bold", step=1)
    p.arrow([(140, 150), (240, 150)], None, RED, step=1, width=2.4)
    p.icon("phone", 290, 150, 56, step=1)
    p.text(290, 196, "every device", 13, INK, "bold", step=1)
    for i, t in enumerate(["model weights", "API keys and endpoints", "system prompts and rules"]):
        p.icon("warning", 70, 236 + i * 32, 20, step=1)
        p.text(90, 241 + i * 32, t, 13, INK, anchor="start", step=1)
    p.text(198, 360, "Anyone holding a device", 13.5, RED, "bold", step=1)
    p.text(198, 382, "can read the package.", 13.5, RED, "bold", step=1)
    p.badge(1, 352, 76, step=1, color=RED)

    p.rect(410, 52, 360, 360, "#fbf6ef", ORANGE, 2, rx=12, step=2)
    p.text(428, 84, "A ladder of effort", 16.5, ORANGE, "bold", anchor="start", step=2)
    rungs = [("plain file", "unzip the package"), ("obfuscated, key in package", "find the key"),
             ("platform-held key", "rooted device, hook the load")]
    for i, (a, b) in enumerate(rungs):
        y = 122 + i * 82
        p.rect(440, y, 300, 64, "#ffffff", ORANGE, 1.6, rx=8, step=2)
        p.text(456, y + 26, a, 13.5, INK, "bold", anchor="start", step=2)
        p.text(456, y + 48, b, 12.5, MUTED, anchor="start", step=2)
        p.text(726, y + 38, "100%", 15, RED, "bold", anchor="end", step=2)
    p.text(590, 388, "fidelity of the stolen copy", 12.5, MUTED, italic=True, step=2)
    p.badge(2, 744, 76, step=2, color=ORANGE)

    p.rect(802, 52, 360, 360, "#f4f7fc", BLUE, 2, rx=12, step=3)
    p.text(820, 84, "Evidence", 16.5, BLUE, "bold", anchor="start", step=3)
    p.text(822, 124, "Mind Your Weight(s), 2021", 13.5, BLUE, "bold", anchor="start", step=3)
    for i, t in enumerate(["1,468 apps with on-device ML:", "41% left models unprotected;",
                           "models came out of 66% of", "the apps that protected them."]):
        p.text(832, 150 + i * 22, t, 13, INK, anchor="start", step=3)
    p.text(822, 262, "Apple NeuralHash, 2021", 13.5, BLUE, "bold", anchor="start", step=3)
    for i, t in enumerate(["in iOS since 14.3, obfuscated;", "converted to ONNX in August,",
                           "a hash collision within days."]):
        p.text(832, 288 + i * 22, t, 13, INK, anchor="start", step=3)
    p.badge(3, 1136, 76, step=3)

    p.rect(18, 430, 560, 190, "#f6f2fb", PURPLE, 2, rx=12, step=4)
    p.text(36, 462, "Protections raise the cost", 16.5, PURPLE, "bold", anchor="start", step=4)
    p.icon("lock", 70, 530, 44, step=4)
    for i, t in enumerate(["Obfuscation: more reverse-engineering work for every app",
                           "Platform encryption: the key arrives at run time, not in the package",
                           "Integrity and root checks: a tampered device stops loading the model",
                           "None of them stops a determined attacker with a device"]):
        p.text(106, 500 + i * 26, t, 13, INK if i < 3 else RED, "bold" if i == 3 else None, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=PURPLE)

    p.rect(602, 430, 560, 190, "#f2faf3", GREEN, 2, rx=12, step=5)
    p.text(620, 462, "Keep the valuable part on the server", 16.5, GREEN, "bold", anchor="start", step=5)
    p.icon("server", 650, 530, 44, step=5)
    for i, t in enumerate(["The attacker now sees only answers, through an API:",
                           "20 queries copy a 3-weight model to 91 percent,",
                           "600 queries to 99 percent. Rate limits and logs",
                           "make a large model slow and visible to copy."]):
        p.text(686, 500 + i * 26, t, 13, INK, anchor="start", step=5)
    p.badge(5, 1136, 454, step=5, color=GREEN)

    bottom(p, "Decide what ships",
           [("1", "Inventory the package", "weights, keys, prompts"),
            ("2", "Ship what you can lose", "small or public parts"),
            ("3", "Protect what ships", "obfuscate, encrypt, check"),
            ("4", "Watch the server", "rate limits, query logs")])


def bk(p):
    p.rect(18, 52, 360, 360, "#fdf3f2", RED, 2, rx=12, step=1)
    p.text(36, 84, "App v1 carries too much", 16.5, RED, "bold", anchor="start", step=1)
    p.icon("phone", 198, 140, 50, step=1)
    for i, t in enumerate(["config.json: AKIA access key", "assets/prompt.txt: system prompt",
                           "assets/ranker.tflite: model", "env.js: Bedrock long-term key"]):
        p.icon("cross", 62, 196 + i * 36, 20, step=1)
        p.text(82, 201 + i * 36, t, 13, INK, anchor="start", step=1)
    p.text(198, 372, "All four reach every device.", 13.5, RED, "bold", step=1)
    p.badge(1, 352, 76, step=1, color=RED)

    p.rect(410, 52, 360, 360, "#fbf6ef", ORANGE, 2, rx=12, step=2)
    p.text(428, 84, "A release gate", 16.5, ORANGE, "bold", anchor="start", step=2)
    p.icon("code", 590, 136, 44, step=2)
    p.text(590, 190, "scan the package before it ships:", 13, INK, step=2)
    for i, t in enumerate(["AKIA and ASIA key IDs", "Bedrock API key prefixes", "model weight files",
                           "text that reads like a prompt"]):
        p.text(462, 222 + i * 26, t, 13, INK, anchor="start", step=2)
    pill(p, 470, 340, 240, 40, "app v1: block", RED, 2, 15)
    p.badge(2, 744, 76, step=2, color=ORANGE)

    p.rect(802, 52, 360, 360, "#f2faf3", GREEN, 2, rx=12, step=3)
    p.text(820, 84, "App v2: the server-side path", 16.5, GREEN, "bold", anchor="start", step=3)
    chain = [("phone", "thin app", "user text, Cognito token"), ("router", "API endpoint", "authenticates the user"),
             ("code", "Lambda with an IAM role", "adds the system prompt"),
             ("robot", "Bedrock Converse", "with a guardrail")]
    for i, (ic, a, b) in enumerate(chain):
        y = 132 + i * 66
        p.icon(ic, 852, y, 36, step=3)
        p.text(882, y - 4, a, 13.5, INK, "bold", anchor="start", step=3)
        p.text(882, y + 15, b, 12.5, MUTED, anchor="start", step=3)
        if i < 3:
            p.arrow([(852, y + 22), (852, y + 44)], None, GREEN, step=3, width=2)
    p.badge(3, 1136, 76, step=3, color=GREEN)

    p.rect(18, 430, 560, 190, "#f6f2fb", PURPLE, 2, rx=12, step=4)
    p.text(36, 462, "Keys", 16.5, PURPLE, "bold", anchor="start", step=4)
    p.icon("key", 70, 530, 42, step=4)
    for i, t in enumerate(["Long-term Bedrock API keys: for exploration only",
                           "Short-term keys: at most 12 hours, from a role",
                           "AKIA access keys: on no device, ever",
                           "Restrict key types with bedrock:bearerTokenType"]):
        p.text(106, 500 + i * 26, t, 13, INK, anchor="start", step=4)
    p.badge(4, 552, 454, step=4, color=PURPLE)

    p.rect(602, 430, 560, 190, "#f4f7fc", BLUE, 2, rx=12, step=5)
    p.text(620, 462, "What may stay on the device", 16.5, BLUE, "bold", anchor="start", step=5)
    p.icon("check", 650, 530, 36, step=5)
    for i, t in enumerate(["A small public wake-word model, approved by a person",
                           "Cached content that is not sensitive",
                           "Nothing whose loss would hurt: assume it is copied"]):
        p.text(686, 506 + i * 28, t, 13, INK, anchor="start", step=5)
    pill(p, 760, 584, 240, 30, "app v2: ship", GREEN, 5, 14)
    p.badge(5, 1136, 454, step=5)

    bottom(p, "The server-side model can still be copied by queries",
           [("1", "Rate limits", "per user and per key"),
            ("2", "Usage plans", "quotas on the API"),
            ("3", "Query monitoring", "coverage and volume"),
            ("4", "Coarse outputs", "labels, not scores")])


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC[name])
    (bk if name.startswith("bk_") else ch17)(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

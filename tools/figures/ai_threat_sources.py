import os
"""Where to look up AI threats: the OWASP ML and LLM lists, MITRE ATLAS, the MIT AI Risk Repository, and the
CVE Program's AI working group, with one review's six threats mapped across them. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_ai_threat_sources": {"title": "Where to look up AI threats: two OWASP lists, MITRE ATLAS, the MIT AI Risk Repository, and CVE",
                               "p6": ["A behavior of the model goes in the model", "register; a flaw in a product gets a CVE."]},
    "bk_ai_threat_sources": {"title": "Where to look up threats to a Bedrock application: OWASP, ATLAS, the MIT repository, and CVE",
                             "p6": ["A model's behavior goes in your register;", "Inspector reports CVEs in the code around it."]},
}
PW, PH = 374, 336
COLS = [18, 403, 788]
ROWS = [52, 404]


def panel(p, col, row, title, step, color):
    x, y = COLS[col], ROWS[row]
    p.rect(x, y, PW, PH, "#ffffff" if (col + row) % 2 else "#f7f9fb", "#52606d", 2, rx=12, step=step)
    p.badge(step, x + 26, y + 26, step=step, color=color)
    p.text(x + 48, y + 31, title, 15, INK, "bold", anchor="start", step=step)
    return x, y


def lines(p, x, y, rows, step, size=12.5, color=INK, gap=18, indent=18, bold=False):
    for i, ln in enumerate(rows):
        assert text_width(ln, size) <= PW - indent - 14, ln
        p.text(x + indent, y + i * gap, ln, size, color, "bold" if bold else None, anchor="start", step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"], "Six numbered panels in two rows: the OWASP Machine Learning Security Top 10, the "
            "OWASP Top 10 for LLM Applications, MITRE ATLAS, the MIT AI Risk Repository, the CVE Program's AI working "
            "group, and six threats from one review mapped across them.")
    x, y = panel(p, 0, 0, "OWASP ML Security Top 10 (2023)", 1, BLUE)
    items = ["ML01 Input Manipulation", "ML02 Data Poisoning", "ML03 Model Inversion", "ML04 Membership Inference",
             "ML05 Model Theft", "ML06 ML Supply Chain", "ML07 Transfer Learning", "ML08 Model Skewing",
             "ML09 Output Integrity", "ML10 Model Poisoning"]
    for k, it in enumerate(items):
        col, row = k // 5, k % 5
        p.text(x + 18 + col * 178, y + 70 + row * 26, it, 11.5, INK, "bold" if k in (0, 1, 4, 5) else None, anchor="start", step=1)
    lines(p, x, y + 222, ["A lab project whose list is still a draft;", "it covers classic ML models, not only",
                          "language models."], 1)
    x, y = panel(p, 1, 0, "OWASP Top 10 for LLM (2026)", 2, PURPLE)
    items = ["LLM01 Prompt Injection", "LLM02 Sensitive Info", "LLM03 Excessive Agency", "LLM04 Supply Chain",
             "LLM05 Data and Model Poisoning", "LLM06 Unbounded Consumption", "LLM07 Misinformation",
             "LLM08 Hidden Context", "LLM09 Vectors, Embeddings", "LLM10 Output Handling"]
    for k, it in enumerate(items):
        p.text(x + 18, y + 64 + k * 20, it, 11.5, INK, "bold" if k == 0 else None, anchor="start", step=2)
    lines(p, x, y + 282, ["Use it for applications built on language", "models and agents."], 2)
    x, y = panel(p, 2, 0, "MITRE ATLAS", 3, ORANGE)
    for k, (tid, nm) in enumerate([("AML.T0015", "Evade AI Model"), ("AML.T0020", "Training Data Poisoning"),
                                   ("AML.T0024.002", "Extract AI Model"), ("AML.T0051", "LLM Prompt Injection"),
                                   ("AML.T0010", "AI Supply Chain Compromise")]):
        yy = y + 70 + k * 34
        p.rect(x + 16, yy - 16, 118, 26, "#fdf0e1", ORANGE, 1.2, rx=5, step=3)
        p.text(x + 75, yy + 2, tid, 11.5, ORANGE, "bold", step=3)
        p.text(x + 144, yy + 2, nm, 11.5, INK, anchor="start", step=3)
    lines(p, x, y + 262, ["Tactics and techniques of real attacks,", "in the style of ATT&CK, with case studies."], 3)
    x, y = panel(p, 0, 1, "MIT AI Risk Repository", 4, GREEN)
    lines(p, x, y + 66, ["1,700+ risks from 74 frameworks"], 4, bold=True)
    lines(p, x, y + 96, ["Causal: entity (human, AI), intent", "(intentional, unintentional), timing",
                         "(pre-deployment, post-deployment)"], 4)
    lines(p, x, y + 160, ["7 domains: discrimination and toxicity,", "privacy and security, misinformation,",
                          "malicious actors, human-computer", "interaction, socioeconomic and", "environmental, AI system safety"], 4)
    x, y = panel(p, 1, 1, "CVE Program AI Working Group", 5, RED)
    p.icon("bug", x + 70, y + 100, 50, None, None, step=5)
    p.text(x + 70, y + 148, "product flaw", 12, INK, "bold", step=5)
    p.text(x + 70, y + 165, "CVE record", 12, GREEN, "bold", step=5)
    p.icon("robot", x + 280, y + 100, 50, None, None, step=5)
    p.text(x + 280, y + 148, "model behavior", 12, INK, "bold", step=5)
    p.text(x + 280, y + 165, "usually no CVE", 12, RED, "bold", step=5)
    lines(p, x, y + 212, ["The group defines swim lanes for AI issues", "in CVE; not every AI issue fits a CVE."], 5)
    x, y = panel(p, 2, 1, "One review, six threats", 6, BLUE)
    for k, (nm, v) in enumerate([("OWASP lists", 5), ("MITRE ATLAS", 5), ("MIT repository", 6), ("CVE Program", 1)]):
        yy = y + 72 + k * 34
        p.text(x + 18, yy + 4, nm, 12, INK, "bold", anchor="start", step=6)
        p.rect(x + 140, yy - 10, 180 * v / 6, 18, BLUE if v > 1 else RED, BLUE if v > 1 else RED, 1, rx=3, step=6)
        p.text(x + 146 + 180 * v / 6, yy + 4, f"{v} of 6", 11.5, INK, anchor="start", step=6)
    lines(p, x, y + 238, L["p6"], 6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

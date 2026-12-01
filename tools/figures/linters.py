import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Formatters, linters, security linters, and IaC linters; where each runs; and the linters' own risks.
# One drawing, two label sets: the cybersecurity book (ch10) and the Bedrock book (bk).

LABELS = {
    "ch10_linters": {
        "title": "Formatters, linters, and security analyzers: what each checks, and where each runs",
        "cards": [("document", "Formatter", "rewrites layout only;\nthe syntax tree stays the same",
                   "Prettier, Black, rustfmt,\nclang-format", MUTED),
                  ("search", "Linter", "style rules and likely bugs,\none file at a time, in seconds",
                   "ESLint, Ruff, Pylint, Stylelint,\nRuboCop, clang-tidy, ShellCheck", BLUE),
                  ("bug", "Security linter, SAST", "dangerous calls, and untrusted\ninput that reaches them",
                   "Bandit, Ruff S rules, gosec,\nSemgrep, CodeQL", ORANGE),
                  ("cloud", "Infrastructure linter", "templates checked against\nschemas and policies",
                   "cfn-lint, TFLint, Checkov,\nhadolint", PURPLE)],
    },
    "bk_linters": {
        "title": "Linting a Bedrock application: the code, the infrastructure, and the linters themselves",
        "cards": [("document", "Formatter", "rewrites layout only;\nthe syntax tree stays the same",
                   "ruff format or Black\non your Lambda code", MUTED),
                  ("search", "Linter", "style rules and likely bugs\nin action group code",
                   "Ruff or Pylint on the\nfunctions your agent calls", BLUE),
                  ("bug", "Security linter, SAST", "model output that reaches\na shell, eval, or SQL",
                   "Ruff S602 on shell=True\nwith a tool's input", ORANGE),
                  ("cloud", "Infrastructure linter", "guardrail and agent templates\nchecked before deploy",
                   "cfn-lint for CloudFormation,\nTFLint and Checkov for Terraform", PURPLE)],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 700, L["title"],
            "Four cards compare a formatter, a linter, a security linter, and an infrastructure linter. A pipeline "
            "shows where each runs, from the editor through a pre-commit hook and continuous integration to a "
            "deployment gate. A bottom panel lists the risks that linters themselves carry and the defenses.")
    # 1 to 4: the cards
    for k, (ic, t, what, ex, col) in enumerate(L["cards"]):
        x = 18 + k * 290
        st = k + 1
        p.rect(x, 60, 274, 214, "#ffffff", col, 2.2, rx=12, step=st)
        p.badge(st, x + 256, 78, step=st, color=col)
        p.icon(ic, x + 137, 104, 44, step=st)
        p.text(x + 137, 152, t, 16, col, "bold", step=st)
        for i, line in enumerate(what.split("\n")):
            p.text(x + 137, 178 + i * 17, line, 13, INK, step=st)
        for i, line in enumerate(ex.split("\n")):
            p.text(x + 137, 228 + i * 17, line, 12.5, INK, "bold", step=st)
    # 5 to 8: the pipeline
    p.rect(18, 290, 1144, 196, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 316, "Where they run: the earlier the check, the cheaper the fix", 15, INK, "bold", anchor="start")
    stages = [("laptop", "Editor", "formatter and linter", "as you type", BLUE),
              ("checklist", "Pre-commit hook", "fast checks", "block the commit", BLUE),
              ("server", "Continuous integration", "the full rule set and SAST", "required to merge", ORANGE),
              ("cloud", "Deployment gate", "infrastructure linters", "block the deploy", PURPLE)]
    for k, (ic, t, a, b, col) in enumerate(stages):
        cx = 160 + k * 290
        st = 5 + k
        p.icon(ic, cx, 372, 48, step=st)
        p.text(cx, 424, t, 14, INK, "bold", step=st)
        p.text(cx, 444, a, 12.5, INK, step=st)
        p.text(cx, 462, b, 12.5, INK, step=st)
        p.badge(st, cx + 44, 344, step=st, color=col)
        if k < 3:
            p.arrow([(cx + 40, 372), (cx + 250, 372)], None, INK, step=st + 1)
    # 9: the linter is code too
    p.rect(18, 500, 1144, 186, "#fdeeee", RED, 2, rx=12, step=9)
    p.badge(9, 1144, 518, step=9, color=RED)
    p.text(36, 528, "The linter is code too", 15, RED, "bold", anchor="start", step=9)
    risks = [("Configuration runs code", "eslint.config.js is JavaScript, and", "Pylint's init-hook option runs Python"),
             ("Plugins are dependencies", "a phished maintainer's token published", "malicious eslint-config-prettier, 2025"),
             ("Caches get loaded", "Pylint before 4.0.9 unpickled its", "stats cache (CVE-2026-114608)")]
    for k, (t, a, b) in enumerate(risks):
        x = 40 + k * 376
        p.icon("warning", x + 18, 572, 32, step=9)
        p.text(x + 44, 566, t, 13.5, INK, "bold", anchor="start", step=9)
        p.text(x + 44, 585, a, 12.5, INK, anchor="start", step=9)
        p.text(x + 44, 602, b, 12.5, INK, anchor="start", step=9)
    p.icon("shield", 58, 650, 30, step=9)
    p.text(84, 655, "Pin linter versions, lint untrusted code with your own configuration, and give lint jobs no secrets",
           13.5, GREEN, "bold", anchor="start", step=9)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

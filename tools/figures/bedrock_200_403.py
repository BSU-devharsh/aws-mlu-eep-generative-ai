import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# What a 200 and a 403 from Amazon Bedrock mean: stopReason on every 200, and which policy said no on a 403.

def draw(name="bk_bedrock_200_403"):
    p = Fig(1180, 560, "A 200 from Bedrock is not always an answer, and a 403 is always about policy",
            "Step 1, an application calls Converse. Step 2, an HTTP 200 response carries a stopReason: end_turn is a "
            "finished answer, tool_use asks the application to run a tool, max_tokens means the answer was cut off, "
            "guardrail_intervened means a guardrail blocked or masked content and the output holds the configured "
            "message, content_filtered and model_context_window_exceeded mean no usable answer. Step 3, an HTTP 403 "
            "AccessDeniedException means a policy refused the call. Step 4 lists where the refusal can come from: an "
            "identity policy without bedrock:InvokeModel, a service control policy that limits Regions, missing AWS "
            "Marketplace permissions or payment method on the first call to a third-party model, the Anthropic "
            "first-time use form, and condition keys such as source IP. Step 4 notes that the Model access page was retired "
            "on October 15, 2025, so access is governed with IAM and service control policies.")
    Y0 = 56
    p.rect(18, Y0, 210, 200, "#eef5fc", BLUE, 2, rx=14, step=1)
    p.badge(1, 208, Y0 + 20, step=1, color=BLUE)
    p.icon("code", 123, Y0 + 64, 60, step=1)
    p.text(123, Y0 + 128, "client.converse(...)", 13, INK, "bold", step=1)
    p.text(123, Y0 + 150, "guardrailConfig set", 12, MUTED, step=1)
    p.text(123, Y0 + 168, "and maxTokens", 12, MUTED, step=1)
    p.arrow([(230, Y0 + 70), (262, Y0 + 70)], color=GREEN, step=2, width=2.2)
    p.arrow([(230, Y0 + 150), (262, Y0 + 330)], color=RED, step=3, width=2.2)
    # 200 panel
    p.rect(264, Y0, 898, 236, "#edf7ee", GREEN, 2, rx=14, step=2)
    p.badge(2, 1142, Y0 + 20, step=2, color=GREEN)
    p.text(284, Y0 + 30, "HTTP 200: read stopReason before you use the output", 15, GREEN, "bold", anchor="start", step=2)
    rows = [("check", "end_turn", "a finished answer: use it", GREEN),
            ("gear", "tool_use", "run the requested tool, then call again", BLUE),
            ("hourglass", "max_tokens", "cut off: the answer is incomplete", ORANGE),
            ("warning", "guardrail_intervened", "blocked, or masked by ANONYMIZE: same value", PURPLE),
            ("cross", "content_filtered", "no usable answer", RED),
            ("cross", "model_context_window_exceeded", "the prompt no longer fits", RED)]
    for k, (ic, code, why, col) in enumerate(rows):
        x = 290 + (k % 2) * 440
        y = Y0 + 72 + (k // 2) * 54
        p.icon(ic, x + 14, y + 6, 28, step=2)
        p.text(x + 38, y, code, 13.5, col, "bold", anchor="start", step=2)
        p.text(x + 38, y + 19, why, 12, INK, anchor="start", step=2)
    # 403 panel
    zy = 312
    p.rect(264, zy, 898, 228, "#fdeeee", RED, 2, rx=14, step=3)
    p.badge(3, 1142, zy + 20, step=3, color=RED)
    p.text(284, zy + 30, "HTTP 403 AccessDeniedException: find which policy said no", 15, RED, "bold", anchor="start", step=3)
    causes = [("key", "Identity policy", "no bedrock:InvokeModel for the model", "or the inference profile (Converse needs it)"),
              ("firewall", "Service control policy", "a Region limit that blocks a cross-Region", "profile's destination Regions"),
              ("certificate", "First call to a Marketplace model", "needs aws-marketplace Subscribe and", "ViewSubscriptions, plus a payment method"),
              ("checklist", "A form or condition not met", "Anthropic first-time use form (before", "Claude Opus 4.7); keys like aws:SourceIp")]
    for k, (ic, head, l1, l2) in enumerate(causes):
        x = 290 + (k % 2) * 440
        y = zy + 74 + (k // 2) * 74
        p.icon(ic, x + 16, y + 10, 32, step=3)
        p.text(x + 42, y, head, 13.5, INK, "bold", anchor="start", step=3)
        p.text(x + 42, y + 19, l1, 12, MUTED, anchor="start", step=3)
        p.text(x + 42, y + 36, l2, 12, MUTED, anchor="start", step=3)
    # left note
    p.rect(18, 290, 210, 250, "#ffffff", MUTED, 1.4, rx=12, step=4)
    p.badge(4, 208, 310, step=4, color=MUTED)
    p.icon("warning", 123, 336, 40, step=4)
    p.text(123, 384, "Model access page", 13, INK, "bold", step=4)
    p.text(123, 404, "retired October 15,", 12, MUTED, step=4)
    p.text(123, 422, "2025; serverless", 12, MUTED, step=4)
    p.text(123, 440, "models are on by", 12, MUTED, step=4)
    p.text(123, 458, "default, so govern", 12, MUTED, step=4)
    p.text(123, 476, "access with IAM", 12, MUTED, step=4)
    p.text(123, 494, "and SCPs", 12, MUTED, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    draw()
    print("ok")

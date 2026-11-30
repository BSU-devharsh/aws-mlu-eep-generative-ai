import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# What a 429 from Amazon Bedrock counts: tokens reserved at admission, not tokens used.


def draw(name="bk_bedrock_429"):
    p = Fig(1180, 560, "What a 429 from Amazon Bedrock counts: tokens reserved at admission, not tokens used",
            "Step 1, an application calls Converse with 3,000 input tokens, 1,000 tokens written to the prompt cache, "
            "and max_tokens set to 32,000. Step 2, Bedrock admits the request only if the model's tokens-per-minute "
            "quota in that Region can hold the reservation, which is input plus cache write plus max_tokens, 36,000 "
            "tokens; with max_tokens set to 1,250 the reservation is 5,250. Step 3, an admitted request generates "
            "1,000 output tokens and finally counts 3,000 plus 1,000 plus 1,000 times a burndown rate of 5, or 9,000 "
            "tokens, and the rest of the reservation returns to the quota; billing counts only the tokens used. A "
            "request that does not fit gets HTTP 429 with ThrottlingException. Step 4, read the error type: "
            "ThrottlingException is a quota, ModelNotReadyException also uses 429, and 503 ServiceUnavailableException "
            "is capacity, not your quota. Step 5 lists fixes in order.")
    Y0 = 54
    # 1 request
    p.rect(18, Y0, 250, 224, "#eef5fc", BLUE, 2, rx=14, step=1)
    p.icon("code", 143, Y0 + 62, 64, step=1)
    p.text(143, Y0 + 122, "Converse request", 14.5, INK, "bold", step=1)
    for j, t in enumerate(["input: 3,000 tokens", "cache write: 1,000", "max_tokens: 32,000"]):
        p.text(143, Y0 + 148 + j * 21, t, 13, RED if j == 2 else MUTED, "bold" if j == 2 else "normal", step=1)
    p.badge(1, 248, Y0 + 20, step=1, color=BLUE)
    p.arrow([(270, Y0 + 112), (300, Y0 + 112)], color=INK, step=2, width=2.2)
    # 2 admission gauge
    p.rect(302, Y0, 360, 224, "#ffffff", ORANGE, 2, rx=14, step=2)
    p.text(482, Y0 + 30, "Admission: does the reservation fit?", 14.5, INK, "bold", step=2)
    p.text(482, Y0 + 50, "tokens-per-minute quota, per model and Region", 12.5, MUTED, step=2)
    gx, gw = 330, 304
    for k, (lab, val, col) in enumerate([("max_tokens 32,000", 36000, RED), ("max_tokens 1,250", 5250, GREEN)]):
        y = Y0 + 78 + k * 64
        p.text(gx, y, lab, 12.5, INK, "bold", anchor="start", step=2)
        p.rect(gx, y + 8, gw, 22, "#f1f3f5", "#9aa5b1", 1.2, rx=4, step=2)
        p.rect(gx, y + 8, gw * val / 40000, 22, col, col, 1, rx=4, step=2, opacity=0.8)
        p.text(gx + gw * val / 40000 + (6 if val < 30000 else -6), y + 24, f"reserves {val:,}", 12, INK if val < 30000 else "#fff",
               "bold", anchor="start" if val < 30000 else "end", step=2)
    p.text(482, Y0 + 210, "reservation = input + cache write + max_tokens", 12, MUTED, step=2)
    p.badge(2, 642, Y0 + 20, step=2, color=ORANGE)
    # 3 outcomes
    p.rect(696, Y0, 466, 224, "#f7f9fb", PURPLE, 2, rx=14, step=3)
    p.badge(3, 1142, Y0 + 20, step=3, color=PURPLE)
    p.arrow([(664, Y0 + 84), (696, Y0 + 62)], color=GREEN, step=3, width=2.2)
    p.arrow([(664, Y0 + 150), (696, Y0 + 172)], color=RED, step=3, width=2.2)
    p.icon("check", 738, Y0 + 56, 40, step=3)
    p.text(768, Y0 + 44, "Fits: the model runs", 14, GREEN, "bold", anchor="start", step=3)
    p.text(768, Y0 + 66, "final count 3,000 + 1,000 + 1,000 x 5 = 9,000", 12.5, INK, anchor="start", step=3)
    p.text(768, Y0 + 86, "the unused reservation returns to the quota", 12, MUTED, anchor="start", step=3)
    p.text(768, Y0 + 104, "billing counts only the tokens actually used", 12, MUTED, anchor="start", step=3)
    p.icon("cross", 738, Y0 + 168, 40, step=3)
    p.text(768, Y0 + 158, "Does not fit: HTTP 429", 14, RED, "bold", anchor="start", step=3)
    p.text(768, Y0 + 180, "ThrottlingException, request not admitted", 12.5, INK, anchor="start", step=3)
    p.text(768, Y0 + 200, "burndown 5x is this example; rates vary by model", 12, MUTED, anchor="start", step=3)
    # 4 read the error
    zy = 302
    p.rect(18, zy, 540, 236, "#ffffff", BLUE, 2, rx=14, step=4)
    p.badge(4, 538, zy + 20, step=4, color=BLUE)
    p.icon("search", 56, zy + 40, 40, step=4)
    p.text(86, zy + 36, "Read the error type, not just the status", 14.5, INK, "bold", anchor="start", step=4)
    rows = [("429", "ThrottlingException", "a quota: tokens or requests per minute", RED),
            ("429", "ModelNotReadyException", "the model is not ready yet; retry later", ORANGE),
            ("503", "ServiceUnavailableException", "capacity in the Region, not your quota", PURPLE),
            ("529", "overloaded_error (some APIs)", "transient overload; honor Retry-After", MUTED)]
    for k, (code, err, why, col) in enumerate(rows):
        y = zy + 84 + k * 38
        p.rect(40, y - 18, 52, 26, col, col, 1, rx=6, step=4, opacity=0.9)
        p.text(66, y, code, 13, "#fff", "bold", step=4)
        p.text(106, y - 4, err, 13, INK, "bold", anchor="start", step=4)
        p.text(106, y + 13, why, 12, MUTED, anchor="start", step=4)
    # 5 fixes
    p.rect(576, zy, 586, 236, "#edf7ee", GREEN, 2, rx=14, step=5)
    p.badge(5, 1142, zy + 20, step=5, color=GREEN)
    p.icon("checklist", 614, zy + 40, 40, step=5)
    p.text(644, zy + 36, "Fixes, roughly in order", 14.5, INK, "bold", anchor="start", step=5)
    fixes = ["1. Set max_tokens close to the answer you expect",
             "2. Limit by tokens and concurrency, not requests alone",
             "3. Retry with jitter in a budget; honor Retry-After",
             "4. Move offline work to batch inference or the Flex tier",
             "5. Use cross-Region inference if data rules allow it",
             "6. Request a quota increase, or buy Provisioned Throughput"]
    for k, t in enumerate(fixes):
        p.text(604, zy + 82 + k * 25, t, 13, INK, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    draw()
    print("ok")

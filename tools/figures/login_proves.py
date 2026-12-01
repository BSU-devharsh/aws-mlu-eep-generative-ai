import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# What a login proves: a spoofed prompt and the trusted path, a relayed one-time code, an origin-bound passkey, and 1:n matching.
# One drawing, two label sets: the cybersecurity book uses ch11_login_proves; the Bedrock book uses bk_login_proves.

LABELS = {
    "ch11_login_proves": {
        "title": "What a login proves: the trusted path, one-time codes, passkeys, and identification against verification",
        "a_title": "Login spoofing and the trusted path", "a_user": "User", "a_fake": "Fake login screen",
        "a_fake_sub": "left running by an attacker", "a_real": "Operating system", "a_q1": "name and password",
        "a_q2": "fake error, then the real screen", "a_fix": "Ctrl+Alt+Del reaches only Windows",
        "a_res": ["A secure attention sequence is a trusted path: the user knows the",
                  "next prompt comes from the system, not from a program on it."],
        "b_title": "A one-time code survives a phishing relay", "b_user": "User", "b_proxy": "Phishing proxy",
        "b_srv": "bank.example", "b_q1": "code 081804", "b_q2": "same code, within 30 s",
        "b_res": ["TOTP = HOTP(key, floor(t / 30)), RFC 6238. NIST SP 800-63B-4:",
                  "OTP authentication is not phishing-resistant."],
        "c_title": "A passkey signs the origin the browser sees", "c_fake": "Phishing page",
        "c_fake_sub": "origin: bank-example.login.example", "c_real": "bank.example",
        "c_q1": "signature over the phishing origin", "c_bad": "rejected: wrong origin",
        "c_ok": "Same passkey on bank.example: accepted",
        "c_res": ["The server stores only a public key, and the signature covers the",
                  "origin, so a relayed assertion fails. Nothing reusable is typed."],
        "d_title": "Verification (1:1) against identification (1:n)",
        "d_rows": [("1 template, 1:1", "0.01%", 0.0001), ("100 templates", "1.00%", 0.01),
                   ("10,000 templates", "63.21%", 0.6321), ("1,000,000 templates", "100.00%", 1.0)],
        "d_axis": "P(at least one false match), false match rate 0.01% per comparison",
        "d_res": ["A matcher that is safe for checking one claimed identity can be",
                  "unsafe for searching a database of everyone."],
    },
    "bk_login_proves": {
        "title": "What a login proves in a Bedrock application: approvals, one-time codes, passkeys, and 1:n matching",
        "a_title": "Agent approvals need a trusted path", "a_user": "User", "a_fake": "Model-written text",
        "a_fake_sub": "asks the user to type yes", "a_real": "Your app's dialog", "a_q1": "yes",
        "a_q2": "replace with returnControl fields", "a_fix": "requireConfirmation: ENABLED",
        "a_res": ["Text the model writes can be steered by injected content. Show the",
                  "function and parameters that Bedrock returns, and ask outside the chat."],
        "b_title": "A one-time code survives a phishing relay", "b_user": "User", "b_proxy": "Phishing proxy",
        "b_srv": "Cognito sign-in", "b_q1": "TOTP code", "b_q2": "same code, within 30 s",
        "b_res": ["Cognito supports TOTP for MFA. Like every typed code, it can be",
                  "relayed, so NIST does not count it as phishing-resistant."],
        "c_title": "A passkey signs the origin the browser sees", "c_fake": "Phishing page",
        "c_fake_sub": "origin: app-login.example.net", "c_real": "Cognito user pool",
        "c_q1": "signature over the phishing origin", "c_bad": "rejected: wrong origin",
        "c_ok": "Same passkey on your app: accepted",
        "c_res": ["Cognito user pools have supported passkeys since November 2024.",
                  "Use them for the people who can reach your agents and data."],
        "d_title": "Matching a face or voice against everyone is 1:n",
        "d_rows": [("1 customer, 1:1", "0.01%", 0.0001), ("100 customers", "1.00%", 0.01),
                   ("10,000 customers", "63.21%", 0.6321), ("1,000,000 customers", "100.00%", 1.0)],
        "d_axis": "P(at least one false match), false match rate 0.01% per comparison",
        "d_res": ["An embedding search that finds the closest enrolled person is",
                  "identification, and its false matches grow with every person added."],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, a spoofed prompt and the trusted path. Top right, a one-time code relayed by a "
            "phishing proxy. Bottom left, a passkey assertion that fails on the wrong origin. Bottom right, false "
            "matches as a biometric search grows.")
    # A: spoofing and the trusted path
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, L["a_title"], 15, INK, "bold", anchor="start")
    p.icon("user", 74, 150, 46, L["a_user"], None, step=1, label_size=13)
    p.box(250, 112, 200, 64, L["a_fake"] + "\n" + L["a_fake_sub"], step=1, kind="danger", size=12.5)
    p.arrow([(100, 136), (246, 136)], L["a_q1"], RED, step=1, size=12)
    p.badge(1, 124, 156, step=1, color=RED)
    p.icon("desktop", 486, 236, 54, None, None, step=2)
    p.text(486, 280, L["a_real"], 13, INK, "bold", step=2)
    p.arrow([(350, 180), (350, 236), (454, 236)], L["a_q2"], ORANGE, step=2, size=12, label_at=0.22,
            label_anchor="end", label_dx=-12, label_dy=4)
    p.badge(2, 370, 204, step=2, color=ORANGE)
    p.icon("shield", 74, 300, 34, None, None, step=3)
    p.text(98, 306, L["a_fix"], 13, GREEN, "bold", anchor="start", step=3)
    p.badge(3, 548, 300, step=3, color=GREEN)
    for i, ln in enumerate(L["a_res"]):
        p.text(36, 352 + i * 18, ln, 12.5, INK, anchor="start", step=3)
    # B: a relayed one-time code
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, L["b_title"], 15, INK, "bold", anchor="start")
    p.icon("user-laptop", 660, 170, 54, L["b_user"], None, step=4, label_size=13)
    p.icon("attacker", 880, 170, 50, L["b_proxy"], None, step=4, label_color=RED, label_size=13)
    p.icon("server", 1100, 170, 54, L["b_srv"], None, step=4, label_size=13)
    p.arrow([(694, 160), (848, 160)], L["b_q1"], BLUE, step=4, size=12)
    p.arrow([(912, 160), (1066, 160)], L["b_q2"], RED, step=4, size=12)
    p.badge(4, 710, 178, step=4, color=RED)
    p.icon("warning", 650, 276, 30, None, None, step=4)
    p.text(672, 282, "Accepted: the code proves only that someone typed it in time", 13, RED, "bold",
           anchor="start", step=4)
    for i, ln in enumerate(L["b_res"]):
        p.text(626, 352 + i * 18, ln, 12.5, INK, anchor="start", step=4)
    # C: an origin-bound passkey
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, L["c_title"], 15, INK, "bold", anchor="start")
    p.icon("browser", 140, 520, 54, L["c_fake"], L["c_fake_sub"], step=5, label_color=RED, label_size=13)
    p.icon("key", 252, 520, 40, None, None, step=5)
    p.icon("server", 486, 520, 54, L["c_real"], None, step=5, label_size=13)
    p.arrow([(276, 510), (452, 510)], L["c_q1"], RED, step=5, size=12)
    p.badge(5, 292, 530, step=5, color=RED)
    p.icon("cross", 52, 618, 26, None, None, step=5)
    p.text(74, 623, L["c_bad"], 13, RED, "bold", anchor="start", step=5)
    p.icon("check", 52, 656, 26, None, None, step=6)
    p.text(74, 661, L["c_ok"], 13, GREEN, "bold", anchor="start", step=6)
    p.badge(6, 548, 656, step=6, color=GREEN)
    for i, ln in enumerate(L["c_res"]):
        p.text(36, 704 + i * 18, ln, 12.5, INK, anchor="start", step=6)
    # D: 1:1 against 1:n
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    p.text(626, 448, L["d_title"], 15, INK, "bold", anchor="start")
    p.text(626, 474, L["d_axis"], 12, MUTED, anchor="start", step=7)
    x0, wmax = 790, 256
    for i, (lab, val, frac) in enumerate(L["d_rows"]):
        y = 494 + i * 44
        col = GREEN if frac < 0.05 else RED
        p.text(626, y + 20, lab, 12.5, INK, "bold", anchor="start", step=7 + (i > 1))
        p.rect(x0, y + 4, wmax, 24, "#eef1f4", "#c5ccd3", 1, rx=3, step=7 + (i > 1))
        p.rect(x0, y + 4, max(3, wmax * frac), 24, col, col, 1, rx=3, step=7 + (i > 1), opacity=0.85)
        p.text(x0 + wmax + 8, y + 21, val, 12.5, col, "bold", anchor="start", step=7 + (i > 1))
    p.badge(7, 1146, 516, step=7, color=GREEN)
    p.badge(8, 1146, 604, step=8, color=RED)
    for i, ln in enumerate(L["d_res"]):
        p.text(626, 704 + i * 18, ln, 12.5, INK, anchor="start", step=8)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

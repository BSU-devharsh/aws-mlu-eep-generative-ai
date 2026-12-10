import os
"""OTP, HOTP, and TOTP: where a one-time code is made, how a counter and a clock drift, and who else can make a
valid code. One drawing, two label sets: ch11 and the Bedrock book (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

LABELS = {
    "ch11_otp_kinds": {
        "title": "OTP, HOTP, and TOTP: where the code is made, how a counter and a clock drift, and who else can make it",
        "a_title": "One umbrella, two sources of codes",
        "a_dev": "Token or app", "a_dev_sub": "holds the secret", "a_srv": "Verifier",
        "a_srv_sub": "holds the same secret", "a_q1": "HOTP or TOTP code",
        "a_res1": "Made on the device: HMAC-SHA-1 of the secret and a counter or time step",
        "a_user": "User", "a_chan": "SMS, voice, email", "a_q2": "random code", "a_q3": "delivered",
        "a_res2": ["Sent out of band: random, at least 6 digits, used once within",
                   "10 minutes. NIST restricts SMS and voice and forbids email."],
        "b_kind": "hotp",
        "b_title": "HOTP: a counter, and a look-ahead window of s = 5",
        "b_row1": "token 4 presses ahead: accepted", "b_row1_sub": "server counter moves 0 to 5",
        "b_row2": "token 7 presses ahead: rejected", "b_row2_sub": "outside the window 5 to 9",
        "b_res": ["An unused HOTP code never expires. An attacker succeeds with",
                  "probability s times v over 10^6: 0.0025% for s = 5 and v = 5."],
        "c_title": "TOTP: a clock, and one step either way",
        "c_win": "accepted: the current step and one each way",
        "c_rows": [("clock off by +20 s", "30 of 30 s", 1.0), ("clock off by +45 s", "15 of 30 s", 0.5),
                   ("clock off by -40 s", "20 of 30 s", 2 / 3), ("clock off by +75 s", "0 of 30 s", 0.0)],
        "c_res": ["A captured TOTP code that is never used works for 30 to 90 s.",
                  "The verifier can record a token's drift after a success."],
        "d_title": "Who else can make a valid code",
        "d_cols": ["HOTP, TOTP", "SMS, voice", "email", "passkey"],
        "d_rows": [("relays what the user types", [1, 1, 1, 0]), ("moves the phone number", [0, 1, 0, 0]),
                   ("reads the mailbox", [0, 0, 1, 0]), ("steals the seed table", [1, 0, 0, 0])],
        "d_res": ["FCC rules due December 17 and 18, 2026: carriers must notify before",
                  "a SIM change or port-out and offer a free account lock."],
    },
    "bk_otp_kinds": {
        "title": "One-time codes for a Bedrock application in Cognito: TOTP, SMS, email, and who else can make a valid code",
        "a_title": "Cognito offers three one-time codes",
        "a_dev": "Authenticator app", "a_dev_sub": "holds the secret", "a_srv": "Cognito",
        "a_srv_sub": "retains the same secret", "a_q1": "TOTP code",
        "a_res1": "Made on the device: HMAC-SHA-1 only; Cognito has no hardware tokens",
        "a_user": "User", "a_chan": "SNS or SES", "a_q2": "random code", "a_q3": "SMS or email",
        "a_res2": ["Sent out of band: email MFA needs the Essentials or Plus plan and",
                   "your own SES; once SMS is configured, it can't be disabled."],
        "b_kind": "resend",
        "b_title": "A resend must not reset the failed-attempt count",
        "b_bars": [("count kept, 100 tries", "0.01%", 0.0001), ("reset on 50 resends, 5,100 tries", "0.51%", 0.0051)],
        "b_axis": "chance that guessing finds a random 6-digit code",
        "b_res": ["NIST SP 800-63B-4: generating a new code shall not reset the",
                  "failed count. Keep the count in any code flow you build."],
        "c_title": "TOTP: Cognito accepts 30 s either way",
        "c_win": "accepted: within 30 s before or after the attempt",
        "c_rows": [("clock off by +20 s", "30 of 30 s", 1.0), ("clock off by +45 s", "15 of 30 s", 0.5),
                   ("clock off by -40 s", "20 of 30 s", 2 / 3), ("clock off by +75 s", "0 of 30 s", 0.0)],
        "c_res": ["Rates assume one 30-second step either way. A user whose",
                  "phone clock is wrong can get ERROR from VerifySoftwareToken."],
        "d_title": "Who else can make a valid code",
        "d_cols": ["TOTP", "SMS", "email", "passkey"],
        "d_rows": [("relays what the user types", [1, 1, 1, 0]), ("moves the phone number", [0, 1, 0, 0]),
                   ("reads the mailbox", [0, 0, 1, 0]), ("steals the stored secrets", [1, 0, 0, 0])],
        "d_res": ["Turn on TOTP and passkeys, and leave SMS and email off, for the",
                  "people who can reach your agents, knowledge bases, and logs."],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, codes made on a device and codes sent out of band. Top right, either an HOTP "
            "look-ahead window or the effect of resetting a count. Bottom left, TOTP clock drift. Bottom right, which "
            "attacker can make a valid code for each factor.")
    # A: two sources of one-time codes
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, L["a_title"], 15, INK, "bold", anchor="start")
    p.icon("phone", 90, 140, 50, L["a_dev"], L["a_dev_sub"], step=1, label_size=13)
    p.icon("key", 300, 152, 34, None, None, step=1)
    p.text(300, 184, "shared secret", 12, MUTED, step=1)
    p.icon("server", 500, 140, 50, L["a_srv"], L["a_srv_sub"], step=1, label_size=13)
    p.arrow([(122, 128), (466, 128)], L["a_q1"], BLUE, step=1, size=12, label_at=0.25)
    p.badge(1, 150, 152, step=1, color=BLUE)
    p.text(36, 222, L["a_res1"], 12.5, INK, anchor="start", step=1)
    p.icon("user2-phone", 90, 286, 50, L["a_user"], None, step=2, label_size=13)
    p.icon("tower", 300, 286, 48, L["a_chan"], None, step=2, label_size=13)
    p.icon("server", 500, 286, 50, L["a_srv"], None, step=2, label_size=13)
    p.arrow([(466, 274), (334, 274)], L["a_q2"], ORANGE, step=2, size=12)
    p.arrow([(266, 274), (122, 274)], L["a_q3"], ORANGE, step=2, size=12)
    p.badge(2, 196, 300, step=2, color=ORANGE)
    for i, ln in enumerate(L["a_res2"]):
        p.text(36, 352 + i * 18, ln, 12.5, INK, anchor="start", step=2)
    # B: HOTP look-ahead, or a resend that resets the count
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, L["b_title"], 15, INK, "bold", anchor="start")
    if L["b_kind"] == "hotp":
        x0, w = 640, 36
        for row, (lo, hit, step, col, lab, sub) in enumerate(
                [(0, 4, 3, GREEN, L["b_row1"], L["b_row1_sub"]), (5, 12, 4, RED, L["b_row2"], L["b_row2_sub"])]):
            y = 104 + row * 118
            for c in range(13):
                inwin = lo <= c < lo + 5
                p.rect(x0 + c * w, y, w - 4, 30, "#e7f3e8" if inwin else "#f2f4f6",
                       GREEN if inwin else "#c5ccd3", 1.5 if inwin else 1, rx=3, step=step)
                p.text(x0 + c * w + (w - 4) / 2, y + 20, str(c), 12, INK, "bold" if c == hit else "normal", step=step)
            p.icon("check" if col == GREEN else "cross", x0 + hit * w + (w - 4) / 2, y + 52, 22, None, None,
                   step=step)
            p.text(x0, y + 86, lab, 13, col, "bold", anchor="start", step=step)
            p.text(x0, y + 104, sub, 12, MUTED, anchor="start", step=step)
            p.badge(step, 1132, y + 15, step=step, color=col)
    else:
        p.text(626, 112, L["b_axis"], 12, MUTED, anchor="start", step=3)
        x0, wmax = 626, 380
        for i, (lab, val, frac) in enumerate(L["b_bars"]):
            y = 132 + i * 86
            col = GREEN if i == 0 else RED
            st = 3 + i
            p.text(x0, y + 14, lab, 13, INK, "bold", anchor="start", step=st)
            p.rect(x0, y + 24, wmax, 26, "#eef1f4", "#c5ccd3", 1, rx=3, step=st)
            p.rect(x0, y + 24, max(4, wmax * frac / 0.0051), 26, col, col, 1, rx=3, step=st, opacity=0.85)
            p.text(x0 + wmax + 10, y + 43, val, 13, col, "bold", anchor="start", step=st)
            p.badge(st, 1132, y + 37, step=st, color=col)
    for i, ln in enumerate(L["b_res"]):
        p.text(626, 352 + i * 18, ln, 12.5, INK, anchor="start", step=4)
    # C: TOTP clock drift
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, L["c_title"], 15, INK, "bold", anchor="start")
    sx, sw = 60, 96
    for k, lab in enumerate(["n - 2", "n - 1", "n", "n + 1", "n + 2"]):
        inwin = 1 <= k <= 3
        p.rect(sx + k * sw, 466, sw - 6, 34, "#e7f3e8" if inwin else "#ffffff", GREEN if inwin else "#c5ccd3",
               1.5 if inwin else 1, rx=3, step=5)
        p.text(sx + k * sw + (sw - 6) / 2, 488, "step " + lab, 12, INK, "bold" if k == 2 else "normal", step=5)
    p.text(sx + 1 * sw, 518, L["c_win"], 12, GREEN, "bold", anchor="start", step=5)
    p.badge(5, 552, 483, step=5, color=GREEN)
    x0, wmax = 200, 280
    for i, (lab, val, frac) in enumerate(L["c_rows"]):
        y = 532 + i * 36
        col = GREEN if frac == 1 else (ORANGE if frac > 0 else RED)
        p.text(36, y + 20, lab, 12.5, INK, "bold", anchor="start", step=6)
        p.rect(x0, y + 6, wmax, 20, "#ffffff", "#c5ccd3", 1, rx=3, step=6)
        p.rect(x0, y + 6, max(3, wmax * frac), 20, col, col, 1, rx=3, step=6, opacity=0.85)
        p.text(x0 + wmax + 8, y + 21, val, 12.5, col, "bold", anchor="start", step=6)
    p.badge(6, 552, 566, step=6, color=ORANGE)
    for i, ln in enumerate(L["c_res"]):
        p.text(36, 704 + i * 18, ln, 12.5, INK, anchor="start", step=6)
    # D: who else can make a valid code
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    p.text(626, 448, L["d_title"], 15, INK, "bold", anchor="start")
    cx0, cw = 858, 74
    for j, col in enumerate(L["d_cols"]):
        p.text(cx0 + j * cw, 478, col, 12, INK, "bold", step=7)
    for i, (lab, vals) in enumerate(L["d_rows"]):
        y = 496 + i * 44
        p.rect(622, y, 526, 36, "#f7f9fb" if i % 2 == 0 else "#ffffff", "#e1e5ea", 1, rx=4, step=7)
        p.text(634, y + 23, lab, 12.5, INK, anchor="start", step=7)
        for j, v in enumerate(vals):
            p.text(cx0 + j * cw, y + 23, "yes" if v else "no", 13, RED if v else GREEN, "bold", step=7)
    p.badge(7, 1146, 456, step=7, color=RED)
    for i, ln in enumerate(L["d_res"]):
        p.text(626, 704 + i * 18, ln, 12.5, INK, anchor="start", step=8)
    p.badge(8, 1146, 712, step=8, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

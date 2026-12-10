import os
"""SCIM: joiner, mover, and leaver events as REST calls, the PATCH that disables a user, the bearer token that is the
whole credential, and the sessions SCIM does not end. One drawing, two label sets: ch11 and the Bedrock book (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

PATCH_JSON = ['{"schemas": ["urn:ietf:params:scim:api:messages:2.0:PatchOp"],',
              ' "Operations": [{"op": "replace",',
              '                 "path": "active", "value": false}]}']

LABELS = {
    "ch11_scim": {
        "title": "SCIM: joiner, mover, and leaver as REST calls, the token behind them, and what they do not end",
        "a_title": "Lifecycle events become SCIM calls",
        "a_src": "HR system", "a_idp": "IdP", "a_idp_sub": "SCIM client", "a_app": "Application",
        "a_app_sub": "SCIM service provider", "a_q1": "event", "a_q2": "REST and JSON",
        "a_rows": [("Joiner", "POST /Users, then PATCH /Groups to add a member"),
                   ("Mover", "PATCH /Groups: remove from old, add to new"),
                   ("Leaver", "PATCH active false; later DELETE: 204, then 404")],
        "b_title": "One PATCH disables a user",
        "b_res": ["Membership changes go through /Groups, since a User's groups",
                  "attribute is read-only. A stale If-Match version gets 412."],
        "c_title": "The bearer token is the whole credential",
        "c_lines": [("No token", "401", GREEN), ("Stolen token", "new user added to Admins", RED)],
        "c_res": ["RFC 7644 requires TLS 1.2 and bearer tokens with enough entropy",
                  "and a limited lifetime. Keep the token in a vault and rotate it."],
        "d_title": "What disabling the account does not end",
        "d_rows": [("App that never rechecks", 1.0, "old session still works", RED),
                   ("App that checks active", 0.0, "old session refused", GREEN),
                   ("OAuth grants, API keys", 1.0, "revoke each one too", RED)],
        "d_res": ["SCIM changes the account; each application decides what an",
                  "existing session, token, or key may still do."],
    },
    "bk_scim": {
        "title": "SCIM into IAM Identity Center for Bedrock users: lifecycle calls, the one-year token, and 12-hour sessions",
        "a_title": "Your IdP provisions IAM Identity Center",
        "a_src": "HR system", "a_idp": "Okta or Entra ID", "a_idp_sub": "SCIM client", "a_app": "IAM Identity Center",
        "a_app_sub": "SCIM service provider", "a_q1": "event", "a_q2": "SCIM",
        "a_rows": [("Joiner", "user and group created; permission set for Bedrock"),
                   ("Mover", "group membership changes the permission sets"),
                   ("Leaver", "user disabled or deleted by the IdP")],
        "b_title": "A disable request, if your IdP sends one",
        "b_res": ["Sync intervals and deprovisioning behavior are set by your",
                  "IdP. After SCIM is on, the console can't add or edit users."],
        "c_title": "The SCIM token lasts one year",
        "c_lines": [("Token expires", "sync stops", RED), ("Identity Store API edits", "drift from the IdP", ORANGE)],
        "c_res": ["Rotate it when the reminders start, 90 days before expiry, and deny",
                  "identitystore Create, Update, and Delete with an SCP if unused."],
        "d_title": "After a leaver is disabled",
        "d_rows": [("AWS access portal", 0.0, "immediately", GREEN),
                   ("Application sessions", 0.04, "within 30 minutes", ORANGE),
                   ("IAM role sessions", 1.0, "up to 12 hours", RED)],
        "d_res": ["Keep a Deny SCP on identitystore:userId in place for 12 hours, so",
                  "an open session can't keep calling InvokeModel."],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, lifecycle events flow from an HR system through an identity provider to an "
            "application as SCIM calls. Top right, the PATCH body that disables a user. Bottom left, the bearer token. "
            "Bottom right, what remains after the account is disabled.")
    # A: lifecycle calls
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, L["a_title"], 15, INK, "bold", anchor="start")
    p.icon("idcard", 80, 138, 46, L["a_src"], None, step=1, label_size=13)
    p.icon("server", 300, 138, 48, L["a_idp"], L["a_idp_sub"], step=1, label_size=13)
    p.icon("server", 510, 138, 48, L["a_app"], L["a_app_sub"], step=1, label_size=13)
    p.arrow([(108, 128), (270, 128)], L["a_q1"], BLUE, step=1, size=12)
    p.arrow([(330, 128), (480, 128)], L["a_q2"], BLUE, step=1, size=12)
    cols = [GREEN, ORANGE, RED]
    for i, (lab, txt) in enumerate(L["a_rows"]):
        y = 232 + i * 52
        p.rect(36, y, 536, 40, "#ffffff", cols[i], 1.5, rx=6, step=1 + i)
        p.text(52, y + 25, lab, 13.5, cols[i], "bold", anchor="start", step=1 + i)
        p.text(140, y + 25, txt, 12.5, INK, anchor="start", step=1 + i)
        p.badge(1 + i, 548, y + 20, step=1 + i, color=cols[i])
    # B: the PATCH body
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, L["b_title"], 15, INK, "bold", anchor="start")
    p.text(626, 114, "PATCH /Users/2819c223", 13, BLUE, "bold", anchor="start", step=4)
    p.rect(626, 128, 518, 96, "#f4f6f8", "#c5ccd3", 1, rx=6, step=4)
    for i, ln in enumerate(PATCH_JSON):
        p.text(640, 156 + i * 24, ln, 12, INK, anchor="start", step=4)
    p.text(626, 258, "200 OK, active is now false", 13, GREEN, "bold", anchor="start", step=4)
    p.badge(4, 1132, 114, step=4, color=BLUE)
    for i, ln in enumerate(L["b_res"]):
        p.text(626, 334 + i * 18, ln, 12.5, INK, anchor="start", step=4)
    # C: the token
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, L["c_title"], 15, INK, "bold", anchor="start")
    p.icon("key", 80, 520, 46, None, None, step=5)
    for i, (lab, res, col) in enumerate(L["c_lines"]):
        y = 482 + i * 54
        p.rect(130, y, 440, 42, "#ffffff", col, 1.5, rx=6, step=5)
        p.text(146, y + 26, lab, 13, INK, "bold", anchor="start", step=5)
        p.text(556, y + 26, res, 13, col, "bold", anchor="end", step=5)
    p.badge(5, 552, 612, step=5, color=RED)
    for i, ln in enumerate(L["c_res"]):
        p.text(36, 680 + i * 18, ln, 12.5, INK, anchor="start", step=5)
    # D: what remains
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    p.text(626, 448, L["d_title"], 15, INK, "bold", anchor="start")
    x0, wmax = 830, 170
    for i, (lab, frac, res, col) in enumerate(L["d_rows"]):
        y = 476 + i * 58
        p.text(626, y + 22, lab, 13, INK, "bold", anchor="start", step=6)
        p.rect(x0, y + 6, wmax, 22, "#eef1f4", "#c5ccd3", 1, rx=3, step=6)
        p.rect(x0, y + 6, max(4, wmax * frac), 22, col, col, 1, rx=3, step=6, opacity=0.85)
        p.text(x0 + wmax + 10, y + 22, res, 12.5, col, "bold", anchor="start", step=6)
    p.badge(6, 1146, 448, step=6, color=RED)
    for i, ln in enumerate(L["d_res"]):
        p.text(626, 694 + i * 18, ln, 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

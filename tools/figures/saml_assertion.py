import os
"""Inside a SAML assertion: the sign-in flow, the elements, the service provider's checks, signature wrapping,
parser differentials, and where SAML, OpenID Connect, and SCIM each fit. Two label sets."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch11_saml_assertion": {
        "title": "Inside a SAML assertion: what the service provider checks, how wrapping fools it, and where SCIM fits",
        "sp": "service provider", "p6_title": "Where each standard fits",
        "p6": [("OpenID Connect", ["An ID token, a signed JSON Web Token,", "proves a sign-in to one client."]),
               ("SAML 2.0", ["A signed XML assertion proves a", "sign-in to one service provider."]),
               ("SCIM 2.0", ["REST calls with JSON create, update,", "and deactivate the accounts."])],
    },
    "bk_saml_assertion": {
        "title": "SAML around a Bedrock application: the assertion Cognito checks, how wrapping fools a parser, and SCIM",
        "sp": "Cognito user pool", "p6_title": "On AWS",
        "p6": [("Cognito user pool", ["Acts as the SAML service provider and", "gives your app OpenID Connect tokens."]),
               ("Replay", ["Cognito refuses an assertion whose ID", "it has already accepted."]),
               ("IAM Identity Center", ["SAML signs people in to AWS; SCIM", "creates and deactivates their accounts."])],
    },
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


def lines(p, x, y, rows, step, size=12.5, color=INK, gap=18, indent=18):
    for i, ln in enumerate(rows):
        assert text_width(ln, size) <= PW - indent - 18, ln
        p.text(x + indent, y + i * gap, ln, size, color, anchor="start", step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Six numbered panels in two rows: a service-provider-initiated sign-in, the parts of an assertion, the "
            "checks a service provider must make, signature wrapping, parser differentials, and where each standard fits.")
    # 1 flow
    x, y = panel(p, 0, 0, "A sign-in the service provider starts", 1, BLUE)
    for cx, ic, lab in [(x + 52, "user", "browser"), (x + 187, "server", L["sp"]), (x + 322, "server", "identity provider")]:
        p.icon(ic, cx, y + 92, 44, None, None, step=1)
        p.text(cx, y + 132, lab, 11.5, INK, "bold", step=1)
    p.arrow([(x + 80, y + 170), (x + 160, y + 170)], "open the app", BLUE, step=1, width=1.6)
    p.arrow([(x + 214, y + 206), (x + 294, y + 206)], "AuthnRequest _req1", BLUE, step=1, width=1.6)
    p.arrow([(x + 294, y + 246), (x + 214, y + 246)], "signed assertion", GREEN, step=1, width=1.6)
    lines(p, x, y + 286, ["The browser posts the assertion to the", "assertion consumer service (ACS) URL."], 1)
    # 2 inside
    x, y = panel(p, 1, 0, "Inside the assertion", 2, PURPLE)
    rows = [("Issuer", "https://idp.example.edu"), ("Subject", "NameID intern@example.edu, bearer:"),
            ("", "Recipient, NotOnOrAfter, InResponseTo"), ("Conditions", "AudienceRestriction: the SP's ID"),
            ("AuthnStatement", "when and how the user signed in"), ("Signature", "Reference #_a1, over this element")]
    for (tag, txt), dy in zip(rows, [66, 112, 132, 182, 228, 274]):
        yy = y + dy
        if tag:
            p.rect(x + 16, yy - 15, 118, 26, "#efe7f6", PURPLE, 1.2, rx=5, step=2)
            p.text(x + 75, yy + 3, tag, 12, PURPLE, "bold", step=2)
        p.text(x + 144, yy + 3, txt, 11.5, INK, anchor="start", step=2)
    # 3 checks
    x, y = panel(p, 2, 0, "What the service provider checks", 3, GREEN)
    checks = ["signature covers this assertion", "Recipient equals the ACS URL", "NotOnOrAfter has not passed",
              "InResponseTo equals the request ID", "Audience is this SP", "assertion ID not seen before"]
    for k, c in enumerate(checks):
        yy = y + 68 + k * 42
        p.icon("check", x + 38, yy, 24, None, None, step=3)
        p.text(x + 60, yy + 5, c, 12.5, INK, anchor="start", step=3)
    # 4 wrapping
    x, y = panel(p, 0, 1, "Signature wrapping", 4, RED)
    p.rect(x + 20, y + 56, 230, 50, "#fbe9e7", RED, 1.6, rx=6, step=4)
    p.text(x + 135, y + 78, "Assertion _evil: admin", 12.5, RED, "bold", step=4)
    p.text(x + 135, y + 96, "unsigned", 11.5, INK, step=4)
    p.rect(x + 20, y + 120, 230, 92, "#f4f6f8", MUTED, 1.4, rx=6, dash=True, step=4)
    p.text(x + 30, y + 138, "Extensions", 11.5, MUTED, anchor="start", step=4)
    p.rect(x + 36, y + 148, 198, 50, "#e6f2e7", GREEN, 1.6, rx=6, step=4)
    p.text(x + 135, y + 170, "Assertion _a1: intern", 12.5, GREEN, "bold", step=4)
    p.text(x + 135, y + 188, "signed", 11.5, INK, step=4)
    p.arrow([(x + 340, y + 81), (x + 254, y + 81)], "app reads", RED, step=4, width=1.6)
    p.arrow([(x + 340, y + 173), (x + 238, y + 173)], "verifier", GREEN, step=4, width=1.6)
    lines(p, x, y + 252, ["2012: wrapping broke 11 of 14 SAML", "frameworks. Fix: read only the element", "that was verified."], 4)
    # 5 parser differentials
    x, y = panel(p, 1, 1, "Two parsers, two answers", 5, ORANGE)
    p.icon("document", x + 60, y + 104, 44, None, None, step=5)
    p.text(x + 60, y + 144, "one response", 11.5, INK, step=5)
    for k, (lab, out) in enumerate([("REXML", "finds signature A"), ("Nokogiri", "finds signature B")]):
        yy = y + 78 + k * 56
        p.arrow([(x + 104, yy + 12), (x + 166, yy + 12)], None, ORANGE, step=5, width=1.6)
        p.rect(x + 170, yy - 6, 184, 36, "#fdf0e1", ORANGE, 1.4, rx=6, step=5)
        p.text(x + 262, yy + 17, f"{lab}: {out}", 12, INK, "bold", step=5)
    lines(p, x, y + 214, ["ruby-saml before 1.12.4 and 1.18.0 let", "an attacker sign in as anyone", "(CVE-2025-25291 and CVE-2025-25292).",
                          "Fix: one parser for both checks."], 5)
    # 6 where each fits
    x, y = panel(p, 2, 1, L["p6_title"], 6, BLUE)
    for k, (tag, rows) in enumerate(L["p6"]):
        yy = y + 62 + k * 88
        p.text(x + 20, yy + 4, tag, 13, BLUE, "bold", anchor="start", step=6)
        lines(p, x, yy + 26, rows, 6, indent=20)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

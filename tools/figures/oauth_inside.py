import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# OAuth 2.0 and OpenID Connect from the inside: PKCE, ID token checks, RFC 9700, and real failures or AgentCore.
# One drawing, two label sets: the cybersecurity book uses ch11_oauth_inside; the Bedrock book uses bk_oauth_inside.

LABELS = {
    "ch11_oauth_inside": {
        "title": "Inside OAuth 2.0 and OpenID Connect: PKCE, ID token checks, RFC 9700, and real failures",
        "d_mode": "breaks",
    },
    "bk_oauth_inside": {
        "title": "OAuth 2.0 and OpenID Connect around a Bedrock agent: PKCE, ID tokens, RFC 9700, and AgentCore",
        "d_mode": "agentcore",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 820, L["title"],
            "Four panels. Top left, the authorization code flow with PKCE between a client, an authorization server, "
            "and an API. Top right, the parts of an ID token and the six checks a client makes. Bottom left, six rules "
            "from RFC 9700. Bottom right, how OAuth fails in practice, or how AgentCore applies OAuth to a Bedrock agent.")
    # ---------- A: authorization code flow with PKCE ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Authorization code flow with PKCE", 15, INK, "bold", anchor="start")
    p.icon("user-laptop", 92, 140, 62, "Client app", None, step=1)
    p.icon("server", 480, 140, 62, "OpenID provider", None, step=1)
    p.arrow([(132, 214), (440, 214)], "request: challenge S256, state, nonce", BLUE, step=1, label_dy=-8)
    p.text(480, 236, "user signs in and consents", 12.5, INK, step=2)
    p.arrow([(440, 266), (132, 266)], "code, state, iss to the exact redirect URI", BLUE, step=3, label_dy=-8)
    p.arrow([(132, 312), (440, 312)], "code and verifier to the token endpoint", BLUE, step=4, label_dy=-8)
    p.arrow([(440, 340), (132, 340)], "access token, ID token, refresh token", GREEN, step=4, dash=True, label_dy=14)
    p.icon("rack", 480, 392, 46, None, None, step=5)
    p.arrow([(92, 196), (92, 392), (446, 392)], "API call with the access token", BLUE, step=5, label_dy=-8,
            label_at=0.72)
    p.text(512, 396, "API", 13, INK, "bold", anchor="start", step=5)
    p.badge(1, 150, 196, step=1, color=BLUE)
    p.badge(2, 372, 232, step=2, color=BLUE)
    p.badge(3, 462, 266, step=3, color=BLUE)
    p.badge(4, 150, 294, step=4, color=BLUE)
    p.badge(5, 112, 376, step=5, color=BLUE)

    # ---------- B: ID token and its checks ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "An RS256 ID token and the checks a client makes", 15, INK, "bold", anchor="start")
    p.box(630, 100, 220, 44, "header\nalg RS256, kid k1", step=6, kind="note", size=12.5, style="title")
    p.box(630, 154, 220, 104, "payload\niss, sub, aud\nexp, iat\nnonce", step=6, kind="process", size=12.5,
          style="title")
    p.box(630, 268, 220, 44, "signature\nRSASSA-PKCS1-v1_5", step=6, kind="ok", size=12.5, style="title")
    checks = ["signature verifies with the JWKS key", "alg pinned, alg none refused", "iss equals the provider",
              "aud includes this client", "exp has not passed", "nonce equals this login"]
    for j, c in enumerate(checks):
        y = 112 + j * 34
        p.icon("check", 878, y, 24, None, None, step=6)
        p.text(898, y + 5, c, 12.5, INK, anchor="start", step=6)
    p.text(630, 352, "The demo signs a token, then rejects six altered copies: no", 12.5, INK, anchor="start", step=6)
    p.text(630, 370, "signature, a foreign key, another issuer, another client, an", 12.5, INK, anchor="start", step=6)
    p.text(630, 388, "expired token, and a nonce from a different login.", 12.5, INK, anchor="start", step=6)
    p.badge(6, 1132, 80, step=6, color=BLUE)

    # ---------- C: RFC 9700 ----------
    p.rect(18, 448, 572, 354, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "RFC 9700, the OAuth 2.0 security practice (January 2025)", 15, INK, "bold", anchor="start")
    rules = [("PKCE: MUST for public clients, RECOMMENDED for confidential", "ok"),
             ("Implicit grant: SHOULD NOT be used", "danger"),
             ("Resource owner password grant: MUST NOT be used", "danger"),
             ("Redirect URIs compared by exact string match", "ok"),
             ("Public clients' refresh tokens: sender-constrained or rotated", "ok"),
             ("Access tokens: minimum privilege, restricted audience", "ok")]
    for j, (r, k) in enumerate(rules):
        p.box(40, 494 + j * 40, 528, 32, r, step=7, kind=k, size=12.5, style="bold")
    p.text(40, 752, "OAuth 2.1, still an Internet-Draft at revision 17 (October 2026),", 12.5, INK, anchor="start",
           step=7)
    p.text(40, 770, "folds these rules and PKCE into the core framework.", 12.5, INK, anchor="start", step=7)
    p.badge(7, 560, 476, step=7, color=ORANGE)

    # ---------- D ----------
    p.rect(608, 448, 554, 354, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "breaks":
        p.text(626, 476, "Where OAuth breaks in practice", 15, INK, "bold", anchor="start")
        rows = [("fishhook", "Device code phishing: the victim enters the", "attacker's code; Storm-2372, February 2025"),
                ("key", "Stolen integration tokens skip MFA: Salesloft", "Drift tokens, Salesforce data, August 2025"),
                ("browser", "A look-alike redirect URI receives the code;", "exact matching refuses it, as the demo shows"),
                ("warning", "Token passthrough: a server forwards a token", "meant for itself; every API checks aud")]
        col = RED
        foot = "A bearer token works for whoever holds it."
    else:
        p.text(626, 476, "OAuth around a Bedrock agent in AgentCore", 15, INK, "bold", anchor="start")
        rows = [("shield", "Inbound JWT authorizer: iss from discoveryUrl,", "client_id and aud from the allowed lists"),
                ("idcard", "Workload access token binds the agent", "identity to the signed-in user"),
                ("user", "3LO consent with session binding: the user who", "finishes consent started the request"),
                ("key", "On-behalf-of exchange (RFC 8693): sub is the", "user, act is the agent, aud is one API")]
        col = GREEN
        foot = "Authorize on sub; audit on the actor."
    for j, (ic, a, b) in enumerate(rows):
        y = 498 + j * 64
        p.icon(ic, 652, y + 10, 36, None, None, step=8)
        p.text(684, y + 4, a, 12.5, INK, anchor="start", step=8)
        p.text(684, y + 22, b, 12.5, INK, anchor="start", step=8)
    p.text(630, 770, foot, 12.5, col, "bold", anchor="start", step=8)
    p.badge(8, 1132, 476, step=8, color=col)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

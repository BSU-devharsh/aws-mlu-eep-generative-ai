import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# HTTP 201 Created and 401 Unauthorized: a new resource and its Location, retries, the 401 challenge, and AWS answers.
# One drawing, two label sets: the cybersecurity book uses ch10_http_201_401; the Bedrock book uses bk_http_201_401.

LABELS = {
    "ch10_http_201_401": {
        "title": "201 Created and 401 Unauthorized: new resources, retries, challenges, and the 401, 403, 404 choice",
        "post": "POST /notes with a bearer token", "created": "201 Created, Location: /notes/7f3c9a",
        "get": "GET /notes/7f3c9a with no token", "thing": "note",
        "d_mode": "choice",
    },
    "bk_http_201_401": {
        "title": "201 Created and 401 Unauthorized around Bedrock: new conversations, challenges, and AWS answers",
        "post": "POST /conversations with a bearer token", "created": "201 Created, Location: /conversations/{id}",
        "get": "GET /conversations/{id} with no token", "thing": "conversation",
        "d_mode": "bedrock",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, a POST creates a resource and the server answers 201 Created with a Location. "
            "Top right, what a retried POST does with and without an idempotency key. Bottom left, a request without "
            "a token gets 401 with a WWW-Authenticate challenge. Bottom right, when to answer 401, 403, or 404, or "
            "what the AWS services around Bedrock answer.")
    # ---------- A: 201 ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "201 Created: the request made something new", 15, INK, "bold", anchor="start")
    p.icon("laptop", 80, 150, 56, "Client", step=1)
    p.icon("server", 512, 150, 56, "API", step=1)
    p.arrow([(116, 130), (476, 130)], L["post"], BLUE, step=1)
    p.arrow([(476, 172), (116, 172)], L["created"], GREEN, step=2)
    p.box(40, 236, 528, 38, "Location names the primary resource the request created", step=3, kind="process",
          size=12.5, style="bold")
    p.box(40, 288, 528, 38, "Owner set from the token, never from the request body", step=3, kind="ok", size=12.5,
          style="bold")
    p.text(40, 360, f"A random id hides how many exist, but only an ownership", 12.5, INK, anchor="start", step=3)
    p.text(40, 378, f"check stops one user from reading another user's {L['thing']}.", 12.5, INK, anchor="start",
           step=3)
    p.badge(1, 140, 108, step=1, color=BLUE)
    p.badge(2, 140, 194, step=2, color=GREEN)
    p.badge(3, 26, 234, step=3, color=BLUE)

    # ---------- B: retries ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "Retries: POST is not idempotent", 15, INK, "bold", anchor="start")
    p.box(630, 106, 510, 38, f"Retry after a lost 201 creates a second {L['thing']}", step=4, kind="danger",
          size=12.5, style="bold")
    p.box(630, 158, 510, 38, "Idempotency-Key: same key, same 201, same Location", step=4, kind="ok", size=12.5,
          style="bold")
    p.box(630, 210, 510, 38, "202 Accepted: queued, and the resource is not ready yet", step=4, kind="note",
          size=12.5, style="bold")
    p.text(630, 290, "Idempotency-Key is still an IETF Internet-Draft, revision 09", 12.5, INK, anchor="start", step=4)
    p.text(630, 308, "of November 2026: a common pattern, not yet a standard.", 12.5, INK, anchor="start", step=4)
    p.text(630, 340, "A 201 is not cacheable by heuristics, yet any response", 12.5, INK, anchor="start", step=4)
    p.text(630, 358, "that carries user data should still say Cache-Control: no-store.", 12.5, INK, anchor="start",
           step=4)
    p.badge(4, 1132, 80, step=4, color=ORANGE)

    # ---------- C: 401 ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "401 Unauthorized: a challenge, not just a refusal", 15, INK, "bold", anchor="start")
    p.icon("laptop", 80, 540, 56, "Client", step=5)
    p.icon("server", 512, 540, 56, "API", step=5)
    p.arrow([(116, 522), (476, 522)], L["get"], BLUE, step=5)
    p.arrow([(476, 562), (116, 562)], "401, WWW-Authenticate: Bearer, resource_metadata", RED, step=5)
    p.box(40, 622, 528, 38, "Client reads the metadata it names and gets a token", step=6, kind="process", size=12.5,
          style="bold")
    p.box(40, 674, 528, 38, "Expired or forged token: 401 again, error invalid_token", step=7, kind="danger",
          size=12.5, style="bold")
    p.text(40, 746, "The metadata lives at /.well-known/oauth-protected-resource", 12.5, INK, anchor="start", step=6)
    p.text(40, 764, "(RFC 9728). A request with no credentials at all gets a", 12.5, INK, anchor="start", step=7)
    p.text(40, 782, "challenge without an error code (RFC 6750).", 12.5, INK, anchor="start", step=7)
    p.badge(5, 140, 500, step=5, color=BLUE)
    p.badge(6, 26, 620, step=6, color=BLUE)
    p.badge(7, 26, 672, step=7, color=RED)

    # ---------- D ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "choice":
        p.text(626, 476, "401, 403, or 404?", 15, INK, "bold", anchor="start")
        rows = [("idcard", "No credentials, or bad ones: 401 with a", "challenge the client can answer"),
                ("key", "Valid token without the needed scope: 403 with", "error insufficient_scope and the scope"),
                ("eye", "Another user's resource: 404 hides that it", "exists, while 403 admits that it does"),
                ("cloud", "AWS SigV4 APIs answer an unknown access key", "with 403 InvalidClientTokenId, no challenge")]
        foot, fcol = "401 asks who you are; 403 knows and says no.", RED
    else:
        p.text(626, 476, "What the services around Bedrock answer", 15, INK, "bold", anchor="start")
        rows = [("firewall", "API Gateway JWT authorizer: 401 with a challenge", "for a bad token, 403 for a missing scope"),
                ("robot", "AgentCore Runtime with JWT: 401 names its metadata;", "with SigV4 it answers 403, no challenge"),
                ("database", "CreateSession, CreatePrompt, CreateFlow: 201;", "CreateAgent, CreateKnowledgeBase: 202"),
                ("shield", "A Bedrock 403 to your code is your IAM mistake,", "so your caller gets a 500, not a 403")]
        foot, fcol = "Status codes describe your API, not your dependencies.", GREEN
    for j, (ic, a, b) in enumerate(rows):
        y = 500 + j * 64
        p.icon(ic, 652, y + 10, 36, None, None, step=8)
        p.text(684, y + 4, a, 12.5, INK, anchor="start", step=8)
        p.text(684, y + 22, b, 12.5, INK, anchor="start", step=8)
    p.text(630, 780, foot, 12.5, fcol, "bold", anchor="start", step=8)
    p.badge(8, 1132, 476, step=8, color=fcol)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

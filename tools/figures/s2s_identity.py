import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Service-to-service authentication: IP trust, a shared password, and logging alone let a compromised service call
# others; scoped workload identities stop it (ch11: SPIFFE and mutual TLS; bk: IAM roles, VPC Lattice, Bedrock).

LABELS = {
    "ch11_s2s_identity": {
        "title": "Service-to-service authentication: why network trust fails and what scoped identities change",
        "api": "Payments API", "call": "POST /refunds", "d_mode": "spiffe", "good": "orders",
        "trio": ("orders", "reports", "search"), "harm": "The refund was already issued",
    },
    "bk_s2s_identity": {
        "title": "Service-to-service authentication around a Bedrock application: scoped roles, not network trust",
        "api": "Retriever", "call": "POST /search", "d_mode": "aws", "good": "chat-frontend",
        "trio": ("chat-frontend", "reports", "retriever"), "harm": "The documents were already returned",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, a service that trusts callers by IP address accepts a compromised service inside "
            "the network. Top right, a password shared by every service lets any holder call anything and hides who "
            "called. Bottom left, a log without authentication records the abuse after it happens. Bottom right, "
            "scoped workload identities authenticate every call and authorize each caller for its own job.")
    # ---------- A: trust by IP ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Trust by IP address", 15, INK, "bold", anchor="start")
    p.icon("server", 84, 140, 52, L["good"], step=1)
    p.icon("server", 84, 262, 52, "reports", step=1)
    p.icon("devil", 132, 236, 30, None, None, step=1)
    p.box(430, 110, 136, 190, L["api"] + "\nallows\n10.0.0.0/8", step=1, kind="plain", size=13)
    p.arrow([(118, 140), (430, 140)], L["call"] + " from 10.0.3.7", GREEN, step=1)
    p.arrow([(118, 262), (430, 262)], L["call"] + " from 10.0.5.2", RED, step=1)
    p.text(40, 350, "Both calls pass: the address says where a request came", 12.5, INK, anchor="start", step=1)
    p.text(40, 368, "from, not which service sent it. A compromised service", 12.5, INK, anchor="start", step=1)
    p.text(40, 386, "inherits the trust, and a spoofed X-Forwarded-For header", 12.5, INK, anchor="start", step=1)
    p.text(40, 404, "or an SSRF bug lets an outsider borrow an inside address.", 12.5, INK, anchor="start", step=1)
    p.badge(1, 562, 80, step=1, color=RED)

    # ---------- B: shared password ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "One password shared by every service", 15, INK, "bold", anchor="start")
    for j, nm in enumerate(L["trio"]):
        p.icon("server", 680 + j * 120, 140, 46, nm, step=2)
    p.icon("key", 1090, 140, 44, "same secret", step=2)
    p.box(630, 216, 510, 40, "Log: caller = holder of the shared password", step=2, kind="danger", size=12.5,
          style="bold")
    p.text(630, 290, "Any holder can call anything, and the log cannot say who.", 12.5, INK, anchor="start", step=2)
    p.text(630, 308, "One leak exposes every service, and rotating it breaks", 12.5, INK, anchor="start", step=2)
    p.text(630, 326, "all of them at once, so it rarely happens.", 12.5, INK, anchor="start", step=2)
    p.text(630, 360, "Cloudflare, November 2023: one access token and three", 12.5, INK, anchor="start", step=2)
    p.text(630, 378, "service account credentials stolen in the Okta breach,", 12.5, INK, anchor="start", step=2)
    p.text(630, 396, "never rotated because they were believed unused.", 12.5, INK, anchor="start", step=2)
    p.badge(2, 1132, 80, step=2, color=RED)

    # ---------- C: logging only ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "Logging without authentication", 15, INK, "bold", anchor="start")
    p.icon("logbook", 84, 548, 52, "access log", step=3)
    p.box(150, 512, 416, 40, "09:14:07  " + L["call"] + "  201  from 10.0.5.2", step=3, kind="note", size=12.5,
          style="bold")
    p.box(150, 566, 416, 40, L["harm"], step=3, kind="danger", size=12.5, style="bold")
    p.text(40, 650, "A log is a detective control: it records abuse after it", 12.5, INK, anchor="start", step=3)
    p.text(40, 668, "happens and prevents nothing. Without authentication it", 12.5, INK, anchor="start", step=3)
    p.text(40, 686, "cannot even name the caller, only an address that many", 12.5, INK, anchor="start", step=3)
    p.text(40, 704, "services share. Log after you authenticate, so each line", 12.5, INK, anchor="start", step=3)
    p.text(40, 722, "names a verified identity and the decision made about it.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 562, 476, step=3, color=ORANGE)

    # ---------- D ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "spiffe":
        p.text(626, 476, "Scoped workload identities", 15, INK, "bold", anchor="start")
        rows = [("certificate", "The trust domain issues each workload a 60-minute", "X.509-SVID: spiffe://shop.example/ns/prod/sa/orders"),
                ("lock", "Mutual TLS: both sides prove a key; no certificate,", "a foreign CA, or an expired one means no connection"),
                ("checklist", "Policy per identity: orders may POST /refunds,", "reports may GET /summary, so its refund gets 403"),
                ("idcard", "Every log line names the verified caller and the", "decision, so an incident has a name to follow")]
        foot = "Authenticate every call, authorize each identity, then log."
    else:
        p.text(626, 476, "Scoped IAM roles around Bedrock", 15, INK, "bold", anchor="start")
        rows = [("idcard", "Each service runs as its own IAM role, with", "temporary credentials that rotate on their own"),
                ("lock", "VPC Lattice with AWS_IAM: every call is SigV4-signed;", "an unsigned call is anonymous, and this policy denies it"),
                ("checklist", "Auth policy: only the chat-frontend role may", "POST /search on the retriever service"),
                ("shield", "The retriever role may call Retrieve on one knowledge", "base and InvokeModel on one model, nothing else")]
        foot = "Access logs and CloudTrail then name the role, not an address."
    for j, (ic, a, b) in enumerate(rows):
        y = 504 + j * 66
        p.icon(ic, 652, y + 10, 36, None, None, step=4 + j)
        p.text(684, y + 4, a, 12.5, INK, anchor="start", step=4 + j)
        p.text(684, y + 22, b, 12.5, INK, anchor="start", step=4 + j)
        p.badge(4 + j, 622, y + 10, step=4 + j, color=GREEN)
    p.text(630, 790, foot, 12.5, GREEN, "bold", anchor="start", step=7)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

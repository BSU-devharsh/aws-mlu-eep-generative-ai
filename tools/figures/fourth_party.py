import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Fourth-party risk: your vendors' suppliers, what you can see at each level, a real breach through a supplier,
# concentration behind several vendors, and the controls that reach past the contract (ch05) or around Bedrock (bk).

LABELS = {
    "ch05_fourth_party": {
        "title": "Fourth-party risk: it arises further down the supply chain, from your vendors' suppliers",
        "mode": "ch05",
    },
    "bk_fourth_party": {
        "title": "Fourth parties around a Bedrock application: your customers see AWS behind you",
        "mode": "bk",
    },
}
T = dict(size=12.5, color=INK)


def draw(name):
    L = LABELS[name]
    bk = L["mode"] == "bk"
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, the chain from you to a third party, a fourth party, and an nth party, with less "
            "visibility at each step. Top right, a breach or data flow that passes through a supplier you have no "
            "contract with. Bottom left, one fourth party behind several critical vendors. Bottom right, the "
            "controls that reach past the contract.")

    # ---------- 1: the chain ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Third, fourth, and nth parties", 15, INK, "bold", anchor="start")
    nodes = [(84, "bank", "you"), (218, "server", "third party"), (352, "cloud", "fourth party"),
             (486, "database", "nth party")]
    if bk:
        nodes = [(84, "bank", "your customer"), (218, "server", "your Bedrock app"), (352, "cloud", "AWS"),
                 (486, "database", "sub-processors")]
    for j, (x, ic, lab) in enumerate(nodes):
        p.icon(ic, x, 140, 52, None, None, step=1)
        p.text(x, 190, lab, 12.5, INK, "bold", anchor="middle", step=1)
        if j < len(nodes) - 1:
            p.arrow([(x + 34, 140), (nodes[j + 1][0] - 34, 140)], step=1, width=2)
    if bk:
        rows = [("you are their third party:", "contract, DPA, security review"),
                ("AWS is their fourth party:", "your disclosures, AWS reports"),
                ("AWS sub-processors and model", "providers lie one level further")]
    else:
        rows = [("third party: contract, audit", "rights, questionnaire, SOC 2"),
                ("fourth party: subprocessor list,", "flow-down clauses, carve-outs"),
                ("nth party: little more than", "what others choose to disclose")]
    for k, (a, b) in enumerate(rows):
        y = 230 + k * 50
        p.rect(40, y, 528 * (1 - 0.3 * k), 40, "#e3ecf7", BLUE, 1.2, rx=6, step=1)
        p.text(52, y + 17, a, **T, anchor="start", step=1)
        p.text(52, y + 33, b, **T, anchor="start", step=1)
    p.text(40, 406, "Visibility shrinks at each step; the risk does not.", 12.5, BLUE, "bold", anchor="start", step=1)
    p.badge(1, 562, 80, step=1, color=BLUE)

    # ---------- 2 ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    if bk:
        p.text(626, 80, "Where a Bedrock request's data goes", 15, INK, "bold", anchor="start")
        rows = [("lock", "Bedrock does not store or log prompts and", "completions or share them with third parties"),
                ("server", "Models run in Bedrock's own deployment accounts;", "model providers cannot access them"),
                ("clock", "Some models, such as the Claude Fable 5 family,", "require aws_review: up to 30 days of retention"),
                ("document", "AWS updates its sub-processor list at least", "30 days before engaging a new one")]
        for j, (ic, a, b) in enumerate(rows):
            y = 108 + j * 72
            p.icon(ic, 652, y + 14, 34, None, None, step=2)
            p.text(682, y + 8, a, **T, anchor="start", step=2)
            p.text(682, y + 26, b, **T, anchor="start", step=2)
        p.text(630, 406, "Terms change: re-read the data pages when you renew.", 12.5, RED, "bold", anchor="start",
               step=2)
    else:
        p.text(626, 80, "MOVEit, 2023: a breach two steps away", 15, INK, "bold", anchor="start")
        p.icon("attacker", 660, 136, 50, None, None, step=2)
        p.text(660, 182, "Clop", 12.5, RED, "bold", anchor="middle", step=2)
        p.box(708, 112, 150, 52, "MOVEit Transfer\nfourth party", step=2, kind="danger", size=12.5)
        p.box(904, 112, 120, 52, "Zellis\nthird party", step=2, kind="note", size=12.5)
        p.arrow([(688, 138), (708, 138)], color=RED, step=2, width=2)
        p.arrow([(858, 138), (904, 138)], color=RED, step=2, width=2)
        for k, nm in enumerate(["British Airways", "BBC", "Boots"]):
            y = 200 + k * 42
            p.rect(954, y, 130, 30, "#ffffff", RED, 1.4, rx=5, step=2)
            p.text(1019, y + 20, nm, 12, INK, "bold", anchor="middle", step=2)
            p.arrow([(928 + k * 6, 164), (928 + k * 6, y + 15), (954, y + 15)], color=RED, step=2, width=1.6)
        for k, t in enumerate(["A zero-day in a file-transfer tool", "let attackers take payroll files", "from Zellis.",
                               "", "Zellis said eight of its customers", "were affected. British Airways", "said it came through one of", "Zellis's suppliers, MOVEit."]):
            if t:
                p.text(630, 230 + k * 18, t, **T, anchor="start", step=2)
        p.text(630, 406, "BA staff names, addresses, and bank details were taken.", 12.5, RED, "bold", anchor="start",
               step=2)
    p.badge(2, 1132, 80, step=2, color=RED)

    # ---------- 3: concentration ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "One fourth party behind several critical vendors" if not bk else
           "Several features behind one Region and one model", 15, INK, "bold", anchor="start")
    hub = (300, 600)
    if bk:
        vend = ["support chat", "document search", "fraud triage"]
        hub_lab, foot = "one Region,\none model", ["Three features on one Region and one model", "fail together."]
    else:
        vend = ["payroll provider", "HR platform", "card processor"]
        hub_lab, foot = "cloud region\neast", ["Three tier-1 vendors share one region:", "four processes stop together."]
    for k, v in enumerate(vend):
        x = 120 + k * 180
        p.box(x - 75, 512, 150, 40, v, step=3, kind="plain", size=12.5, style="normal")
        p.arrow([(x, 552), (hub[0] + (x - hub[0]) * 0.15, hub[1] - 26)], color=ORANGE, step=3, width=2)
    p.box(hub[0] - 75, hub[1] - 24, 150, 52, hub_lab, step=3, kind="danger", size=12.5, style="normal")
    p.text(40, 680, "Chance that all three fail in the same year, at 0.02 each:", **T, anchor="start", step=3)
    p.text(40, 704, "if independent  8.0e-06", 12.5, GREEN, "bold", anchor="start", step=3)
    p.text(40, 724, "if they share one dependency  0.02, 2,500 times as likely", 12.5, RED, "bold", anchor="start",
           step=3)
    for k, t in enumerate(foot):
        p.text(40, 762 + k * 18, t, **T, anchor="start", step=3)
    p.badge(3, 562, 476, step=3, color=ORANGE)

    # ---------- 4: controls ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(626, 476, "Controls that reach past the contract" if not bk else "Controls for a Bedrock application",
           15, INK, "bold", anchor="start")
    if bk:
        rows = [("checklist", "List each feature's model, provider, and Region,", "and give customers that list"),
                ("shield", "Pin the data retention mode with an SCP on", "bedrock:DataRetentionMode"),
                ("envelope", "Subscribe to AWS sub-processor notices and", "pass changes to your customers"),
                ("gear", "Keep a fallback model from another provider,", "in another Region, tested regularly"),
                ("clock", "Track model end-of-life dates before they", "become your outage")]
    else:
        rows = [("checklist", "Ask for subprocessor lists and notice of", "changes; tier vendors by what is behind them"),
                ("document", "Flow security and notification clauses down", "to subcontractors"),
                ("search", "Read SOC 2 carve-outs and check the", "complementary subservice controls yourself"),
                ("nodes", "Map shared dependencies across vendors:", "regions, file transfer, identity, models"),
                ("bank", "US banking guidance (2023) and the EU's DORA", "subcontracting rules (2025) expect this")]
    for j, (ic, a, b) in enumerate(rows):
        y = 504 + j * 62
        p.icon(ic, 652, y + 12, 34, None, None, step=4)
        p.text(682, y + 6, a, **T, anchor="start", step=4)
        p.text(682, y + 24, b, **T, anchor="start", step=4)
    p.badge(4, 1132, 476, step=4, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

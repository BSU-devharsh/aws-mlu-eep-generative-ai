import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# EU AI Act Article 25: the default provider and deployer roles, the three triggers that make another party the
# provider of a high-risk system, what follows for the new and the initial provider, and changes that are not triggers.

LABELS = {
    "ch17_ai_act_art25": "EU AI Act Article 25: when a distributor, importer, or deployer becomes the provider",
    "bk_ai_act_art25": "EU AI Act Article 25: when the team that changes a high-risk system becomes its provider",
}


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, the default roles of provider and deployer. Top right, three numbered triggers "
            "that make another party the provider of a high-risk AI system. Bottom left, what follows for the new "
            "provider, the initial provider, and suppliers. Bottom right, changes that are not triggers, and the dates.")

    # ---------- 1: default roles ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "The default roles", 15, INK, "bold", anchor="start")
    roles = [("factory", "Provider", "develops the system or has it developed and",
              "places it on the market under its own name", "risk management, data, documentation, logs,",
              "oversight, conformity assessment: Articles 9 to 17, 43"),
             ("user-laptop", "Deployer", "uses the system under its own authority", "",
              "follow instructions, assign oversight, keep logs,", "report incidents: Article 26; rights impact: 27")]
    for i, (ic, h, a, b, c, d) in enumerate(roles):
        y = 106 + i * 146
        p.icon(ic, 62, y + 24, 36, step=1)
        p.text(96, y + 14, h, 14, BLUE, "bold", anchor="start", step=1)
        p.text(96, y + 36, a, 12.5, INK, anchor="start", step=1)
        if b:
            p.text(96, y + 55, b, 12.5, INK, anchor="start", step=1)
        p.text(96, y + 80, c, 12, MUTED, anchor="start", step=1)
        p.text(96, y + 99, d, 12, MUTED, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2-4: triggers ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "Three ways another party becomes the provider", 15, INK, "bold", anchor="start")
    p.text(614, 104, "any distributor, importer, deployer, or other third party", 12, MUTED, anchor="start")
    trig = [("idcard", "Own name or trademark", ["on a high-risk system already on the market", "Article 25(1)(a)"]),
            ("gear", "A substantial modification", ["to a high-risk system that stays high-risk", "Article 25(1)(b)"]),
            ("search", "A new intended purpose", ["that makes a system high-risk, including a", "general-purpose one: Article 25(1)(c)"])]
    y = 124
    for n, (ic, h, subs) in enumerate(trig, start=2):
        p.icon(ic, 652, y + 14, 30, step=n)
        p.text(684, y + 10, h, 13, INK, "bold", anchor="start", step=n)
        for k, sub in enumerate(subs):
            p.text(684, y + 29 + 19 * k, sub, 12, INK, anchor="start", step=n)
        p.badge(n, 622, y + 12, step=n)
        y += 88

    # ---------- 5: what follows ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "What follows", 15, INK, "bold", anchor="start")
    rows = [("certificate", "The new provider", ["takes on every provider obligation of Article 16"]),
            ("hub", "The initial provider", ["is no longer that system's provider, but cooperates:",
                                             "documentation, known limits and failure modes, access"]),
            ("warning", "Unless it opted out", ["it clearly said the system must not become high-risk"]),
            ("document", "Suppliers", ["a written agreement on information and access, 25(4)"])]
    y = 482
    for ic, h, subs in rows:
        p.icon(ic, 62, y + 12, 30, step=5)
        p.text(94, y + 6, h, 13, INK, "bold", anchor="start", step=5)
        for k, sub in enumerate(subs):
            p.text(94, y + 26 + 19 * k, sub, 12.5, INK, anchor="start", step=5)
        y += 40 + 19 * len(subs)
    p.badge(5, 552, 444, step=5)

    # ---------- 6: not triggers ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "Not triggers, and the dates", 15, INK, "bold", anchor="start")
    nots = [("check", "Using a system as instructed", "a deployer stays a deployer"),
            ("check", "Reselling it unchanged", "under the provider's own name"),
            ("check", "A logo on a chatbot that is not high-risk", "Article 50 transparency still applies")]
    for i, (ic, h, sub) in enumerate(nots):
        y = 482 + i * 58
        p.icon(ic, 640, y + 12, 28, step=6)
        p.text(672, y + 6, h, 13, INK, "bold", anchor="start", step=6)
        p.text(672, y + 26, sub, 12.5, INK, anchor="start", step=6)
    p.rect(614, 668, 530, 92, "#ffffff", BLUE, 1.5, rx=8, step=6)
    p.text(879, 694, "High-risk obligations, after the 2026 Digital Omnibus:", 12.5, INK, "bold", step=6)
    p.text(879, 716, "December 2, 2027 for the uses in Annex III", 12.5, INK, step=6)
    p.text(879, 738, "August 2, 2028 for products under Annex I", 12.5, INK, step=6)
    p.badge(6, 1136, 444, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

import os
"""Copilot, Security Copilot, and securing Copilot: three jobs that share a name, with how each is paid for.
One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_copilot_kinds": "Copilot, Security Copilot, and securing Copilot",
    "bk_copilot_kinds": "Two assistants and two capacity models, from Microsoft's Copilots to Bedrock",
}
DESC_TOP = ("Six numbered cards. Step 1, Microsoft 365 Copilot is a productivity assistant in Word, Excel, PowerPoint, "
            "Outlook, and Teams that answers from Microsoft Graph data the user can at least view. Step 2, Microsoft "
            "Security Copilot helps defenders, with a standalone portal and experiences embedded in Defender XDR, "
            "Sentinel, Entra, and Intune, agents in Purview, and plugins that bring in logs, alerts, incidents, and "
            "policies, and it is billed in Security Compute Units, not seats. Step 3, securing Copilot is a third job, "
            "because Copilot shows whatever each user can already open, so permissions, sensitivity labels, data loss "
            "prevention, and agent governance decide what it can expose. ")
DESC_BOT = {
    "ch17_copilot_kinds": ("Step 4, Microsoft 365 Copilot is paid per user per month on an annual term, 30 dollars "
                           "as an enterprise add-on and 21 dollars as Copilot Business, and is included in E7, so "
                           "every licensed seat is paid whether or not it is used. Step 5, Security Copilot uses "
                           "provisioned SCUs at 4 dollars per SCU per hour, minimum one, which expire unused, plus "
                           "overage SCUs at 6 dollars each, capped or unlimited; Microsoft 365 E5 and E7 include 400 "
                           "SCUs a month for every 1,000 licenses, up to 10,000, and requests stop when that bucket is "
                           "spent unless overage is set. Step 6, the tools for securing Copilot start with fixing "
                           "oversharing, where SharePoint Advanced Management comes with the Copilot license, then "
                           "Purview labels and data loss prevention, whose encryption usage rights Copilot honors, "
                           "and the Agent 365 registry for agents in E7."),
    "bk_copilot_kinds": ("On Bedrock, step 1 is a knowledge base that filters retrieval by the caller's permissions, "
                         "step 2 is an assistant over GuardDuty and Security Hub findings and CloudTrail where a "
                         "person acts, and step 3 is least-privilege roles, knowledge base filters, guardrails, and "
                         "invocation logs. Step 4, Security Copilot's capacity is provisioned SCUs at 4 dollars per "
                         "hour, used or not, plus overage SCUs at 6 dollars each as used. Step 5, Bedrock has the same "
                         "shape, because Provisioned Throughput buys model units billed hourly until deleted, with no "
                         "commitment, one month, or six months, and longer terms lower the hourly price, while "
                         "on-demand use is billed per token. Step 6, a reserved unit pays only in hours when it "
                         "replaces use at the higher rate, so log the hourly load before you commit."),
}
C1, C2, C3 = BLUE, ORANGE, PURPLE
DY = 36


def card(p, x, y, w, h, c, ic, title, lines, step, size=13):
    y += DY
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 32, y + 44, 40, step=step)
    p.text(x + 60, y + 50, title, 15, c, "bold", anchor="start", step=step)
    yy = y + 88
    for t in lines:
        if t.startswith("*"):
            p.text(x + 14, yy, t[1:], size, INK, "bold", anchor="start", step=step)
        elif t:
            p.text(x + 14, yy, t, size, INK, anchor="start", step=step)
        yy += 19
    p.badge(step, x + w - 20, y + 24, step=step, color=c)


TOP = {
    "ch17_copilot_kinds": [
        (C1, "user-laptop", "Microsoft 365 Copilot",
         ["Drafts, summaries, decks, spreadsheets,", "and meeting recaps in Word, Excel,",
          "PowerPoint, Outlook, and Teams", "Answers from Microsoft Graph data the", "user can at least view",
          "", "*For everyone who writes and reads"]),
        (C2, "shield", "Microsoft Security Copilot",
         ["For defenders: incident summaries,", "hunting queries, script analysis", "Standalone portal, embedded in Defender",
          "XDR, Sentinel, Entra, and Intune;", "agents in Purview too", "Plugins bring logs, alerts, incidents",
          "*For the security team"]),
        (C3, "lock", "Securing Copilot",
         ["Copilot shows what each user can", "already open, so oversharing", "becomes exposure",
          "Prompts, responses, and Graph data", "are not used to train foundation", "LLMs (Microsoft's commitment)",
          "*A job, not a product"]),
    ],
    "bk_copilot_kinds": [
        (C1, "user-laptop", "A productivity assistant",
         ["Microsoft 365 Copilot answers from", "data the user can at least view", "",
          "On Bedrock: a knowledge base that", "filters retrieval by the caller's", "permissions",
          "*Cost per request: tokens"]),
        (C2, "shield", "A security assistant",
         ["Security Copilot reads alerts,", "incidents, logs, and policies", "",
          "On Bedrock: an assistant over", "GuardDuty and Security Hub findings", "and CloudTrail; a person acts",
          "*Steady SOC load: a capacity question"]),
        (C3, "lock", "Securing either one",
         ["Both expose whatever their", "retrieval and roles allow", "",
          "On Bedrock: least-privilege roles,", "knowledge base filters, guardrails,", "and invocation logs",
          "*Neither assistant secures itself"]),
    ],
}
BOT = {
    "ch17_copilot_kinds": [
        (C1, "money", "Paying for Microsoft 365 Copilot",
         ["Per user per month, annual term:", "$30 enterprise add-on, $21 Copilot", "Business; included in E7", "",
          "*Every licensed seat is paid", "*whether it is used or not"]),
        (C2, "clock", "Paying for Security Copilot",
         ["Provisioned: $4 per SCU per hour,", "minimum 1; unused SCUs expire", "Overage: $6 per SCU used, capped",
          "or unlimited", "E5 and E7: 400 SCUs a month per", "1,000 licenses, up to 10,000",
          "*When the bucket is spent, requests", "*stop unless overage is set"]),
        (C3, "checklist", "Tools for securing Copilot",
         ["Fix oversharing first: SharePoint", "Advanced Management comes with", "the Copilot license",
          "Purview labels and DLP; Copilot", "honors encryption usage rights", "*Agents: Agent 365 registry (E7)"]),
    ],
    "bk_copilot_kinds": [
        (C2, "clock", "Security Copilot capacity",
         ["Provisioned SCUs: $4 per SCU per", "hour, paid whether used or not", "Overage SCUs: $6 per SCU used",
          "", "*A capacity reservation plus a", "*pay-per-use spill-over"]),
        (C1, "server", "Bedrock has the same shape",
         ["Provisioned Throughput: model units", "billed hourly until you delete it", "Terms: none, 1 month, or 6 months;",
          "longer terms, lower hourly price", "On-demand: billed per token", "*Custom models need Provisioned",
          "*Throughput"]),
        (C3, "checklist", "Measure before you commit",
         ["A reserved unit pays only in hours", "when it replaces use at the higher", "rate", "",
          "*Log hourly load for a few weeks,", "*then size the reservation"]),
    ],
}


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC_TOP + DESC_BOT[name])
    w, xs = 370, [18, 405, 792]
    for i, (c, ic, title, lines) in enumerate(TOP[name]):
        card(p, xs[i], 20, w, 250, c, ic, title, lines, i + 1)
    for i, (c, ic, title, lines) in enumerate(BOT[name]):
        card(p, xs[i], 300, w, 250, c, ic, title, lines, i + 4)
    if name == "ch17_copilot_kinds":
        for i in range(3):
            p.arrow([(xs[i] + w / 2, 270 + DY), (xs[i] + w / 2, 300 + DY)], color=TOP[name][i][0], step=i + 4)
    else:
        p.arrow([(xs[0] + w, 425 + DY), (xs[1], 425 + DY)], color=C2, step=5)
        p.arrow([(xs[1] + w, 425 + DY), (xs[2], 425 + DY)], color=C1, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

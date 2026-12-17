import os
"""Buying agent governance: what Microsoft 365 E5 and E7 contain, what each add-on costs, and how Agent 365 sees
agents built on other clouds. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_agent365": "Buying agent governance: Microsoft 365 E5, E7, and Agent 365",
    "bk_agent365": "Syncing Bedrock agents into Microsoft Agent 365 with a read-only key",
}
DESC = ("Seven numbered cards. Step 1, Microsoft 365 E5, 60 dollars per user per month in the United States with "
        "Teams since July 1, 2026, brings the Office apps, Windows Enterprise, Entra ID P2, Defender XDR, Intune, "
        "and Purview, with Security Copilot for eligible customers. Step 2, Microsoft 365 Copilot is a 30 dollar "
        "add-on. Step 3, the Microsoft Entra Suite, 12 dollars at list, adds Private Access, Internet Access, ID "
        "Governance, ID Protection, and Verified ID. Step 4, Agent 365, 15 dollars per user, adds an agent registry, "
        "Entra Agent ID for each agent, tool and access control, Purview records of agent activity, and risk signals "
        "from Defender, Entra, and Purview. ")
DESC_R = {
    "ch17_agent365": ("Step 5, Microsoft 365 E7 bundles steps 1 to 4 for 99 dollars, against 117 dollars at list "
                      "prices for all three add-ons and 102 dollars for Copilot and the Entra Suite, while E5 with "
                      "Copilot alone costs 90 dollars, so the bundle pays only for users who need Copilot plus another "
                      "add-on. Step 6, one registry feeds three controls, namely Entra Agent ID for identity and Conditional "
                      "Access, Purview for audit, and Defender, Entra, and Purview risk signals to rank which agents "
                      "need attention first. Step 7, registry sync pulls agents from Amazon Bedrock, Google Vertex AI, "
                      "and other platforms into the registry with a key-based credential; it is read-only by design, "
                      "and the delete permission is optional."),
    "bk_agent365": ("Step 5, the AWS platform administrator creates an IAM user with an access key, because Agent 365 "
                    "does not support role assumption or workload identity federation for connected platforms. "
                    "Step 6, the key gets read-only permissions, namely bedrock ListAgents and GetAgent, the AgentCore list "
                    "and get actions, ec2 DescribeRegions, and for activity, the trace bucket for Agents Classic or "
                    "CloudWatch Logs queries once Transaction Search is on for AgentCore; withhold bedrock DeleteAgent "
                    "and the AgentCore delete actions. Step 7, the Agent 365 AI administrator enters the key and the "
                    "Regions and syncs the agents into the registry, which reads agents and never invokes them; alert "
                    "on the key's calls in CloudTrail and list it in the identity posture inventory as a third-party "
                    "token."),
}
C1, C2, C3 = BLUE, ORANGE, PURPLE


DY = 36


def arr(p, pts, **kw):
    p.arrow([(x, y + DY) for x, y in pts], **kw)


def card(p, x, y, w, h, c, ic, title, lines, step, size=13.5):
    y += DY
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=step)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=step)
    p.icon(ic, x + 34, y + 46, 42, step=step)
    p.text(x + 64, y + 52, title, 15.5, c, "bold", anchor="start", step=step)
    yy = y + 92
    for t in lines:
        if t.startswith("*"):
            p.text(x + 16, yy, t[1:], size, INK, "bold", anchor="start", step=step)
        elif t:
            p.text(x + 16, yy, t, size, INK, anchor="start", step=step)
        yy += 20
    p.badge(step, x + w - 22, y + 26, step=step, color=c)


def draw(name):
    p = Fig(1180, 896, LABELS[name], DESC + DESC_R[name])
    x, w = 18, 556
    card(p, x, 20, w, 190, C1, "shield", "Microsoft 365 E5: $60 (was $57 until July 1, 2026)",
         ["Office apps, Windows Enterprise, Intune, Purview", "Entra ID P2: Conditional Access, ID Protection, PIM",
          "Defender XDR across mail, endpoints, identities, apps", "Security Copilot for eligible customers",
          "*Without Teams: $51.45"], 1)
    arr(p, [(x + w / 2, 210), (x + w / 2, 236)], step=2)
    card(p, x, 236, w, 130, C1, "bot", "+ Microsoft 365 Copilot: $30 add-on",
         ["Copilot in Word, Excel, Outlook, and Teams over", "the user's own files, mail, and chats"], 2)
    arr(p, [(x + w / 2, 366), (x + w / 2, 392)], step=3)
    card(p, x, 392, w, 190, C1, "lock", "+ Microsoft Entra Suite: $12 list",
         ["Private Access: zero trust network access, no VPN", "Internet Access: secure web gateway for web, SaaS, AI",
          "ID Governance: access reviews, lifecycle workflows", "Verified ID with Face Check; needs Entra ID P1;",
          "*special pricing for E5 customers"], 3)
    arr(p, [(x + w / 2, 582), (x + w / 2, 608)], step=4)
    card(p, x, 608, w, 230, C2, "robot", "+ Agent 365: $15 per user",
         ["Agent registry in the Microsoft 365 admin center:", "Microsoft, partner, and in-house agents, with owners",
          "Entra Agent ID gives each agent its own identity", "You choose which tools agents may connect to",
          "Purview keeps a record of agent activity", "Defender, Entra, Purview risk signals in one place"], 4)
    rx, rw = 606, 556
    if name == "ch17_agent365":
        card(p, rx, 20, rw, 250, C3, "money", "E7 = steps 1 to 4 for $99 ($90.45 no Teams)",
             ["At list prices, per user per month:", "  E5 + Copilot + Entra Suite + Agent 365 = $117",
              "  E5 + Copilot + Entra Suite = $102",
              "  E5 + Copilot alone = $90, cheaper than E7",
              "*The bundle pays only for users who need Copilot", "*plus another add-on; assign it by role"], 5)
        card(p, rx, 300, rw, 270, C3, "idcard", "One registry, three controls",
             ["Identity: Entra Agent ID, Conditional Access,", "access reviews, and owner attestation for agents",
              "Audit: Purview records what each agent did", "Risk: signals ranked so the riskiest agents come first",
              "", "*A license enables controls; the registry protects", "*only the agents that appear in it"], 6)
        card(p, rx, 608, rw, 230, C2, "cloud", "Agents from other clouds",
             ["Amazon Bedrock (Agents Classic, AgentCore), Google", "Vertex AI, Salesforce Agentforce, Databricks Genie,",
              "and Claude Managed Agents sync into the registry", "with a key-based credential; no role assumption",
              "*Read-only by design; delete is a separate,", "*optional permission you can withhold"], 7)
        arr(p, [(606, 723), (574, 723)], color=C2, step=7)
    else:
        card(p, rx, 20, rw, 250, C3, "key", "IAM user with an access key",
             ["The AWS platform administrator creates the key;", "Agent 365 supports no role assumption or workload",
              "identity federation for connected platforms", "", "*A long-lived key held by a third party:",
              "*scope it narrowly, rotate it, give it an owner"], 5)
        card(p, rx, 300, rw, 270, C3, "checklist", "Read-only permissions on the key",
             ["Agents Classic: bedrock:ListAgents, bedrock:GetAgent", "AgentCore: ListHarnesses, GetHarness,",
              "  ListAgentRuntimes, GetAgentRuntime", "Every connection: ec2:DescribeRegions",
              "Activity: the Classic trace bucket, or CloudWatch", "  Logs queries once Transaction Search is on",
              "*Withhold bedrock:DeleteAgent and AgentCore deletes"], 6)
        card(p, rx, 608, rw, 230, C2, "cloud", "Sync, then watch the key",
             ["The Agent 365 AI administrator enters the key and", "the Regions, then selects Sync agents",
              "Agent 365 reads agents; it never invokes them", "Alert on the key's calls in CloudTrail",
              "*List the key in the identity posture inventory", "*as a third-party token with an owner"], 7)
        arr(p, [(606, 723), (574, 723)], color=C2, step=7)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

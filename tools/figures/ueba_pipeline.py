import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# UEBA as a pipeline: collect, baseline against self and peers, score anomalies, aggregate a decaying entity risk
# score, and hand off to the SOC; with its limits. One drawing, two label sets: ch12 and bk.

LABELS = {
    "ch12_ueba": {
        "title": "User and entity behavior analytics: from logs to a ranked list of risky entities",
        "cards": [("server", "Collect", ["identity provider,", "endpoint, network,", "and cloud logs"]),
                  ("group", "Baseline", ["each user and entity,", "and its peer group", "(same role or type)"]),
                  ("search", "Score anomalies", ["impossible travel,", "off-hours access,", "unusual volume"]),
                  ("warning", "Aggregate risk", ["sum per entity,", "decay daily, alert", "above a threshold"]),
                  ("headset", "Hand-off", ["SIEM and SOAR get alerts;", "analysts triage and", "tune the models"])],
        "limits": [("cross", "role changes look like", "attacks until peers update"),
                   ("clock", "a slow attacker can", "drift the baseline"),
                   ("eye", "profiling people needs", "notice and governance")],
    },
    "bk_ueba": {
        "title": "Behavior analytics for Bedrock identities: baselines on model invocations",
        "cards": [("server", "Collect", ["CloudTrail data events", "for InvokeModel and", "guardrail results"]),
                  ("key", "Baseline", ["each IAM identity:", "models, token volume,", "Regions, hours"]),
                  ("search", "Score anomalies", ["new model or Region,", "token spike, prompt", "attacks blocked"]),
                  ("warning", "Raise findings", ["GuardDuty AI Protection:", "anomalous invocation,", "cost harvesting"]),
                  ("headset", "Hand-off", ["Security Hub gets findings;", "revoke keys, cap", "quotas, investigate"])],
        "limits": [("cross", "a new app or launch", "looks like an attack"),
                   ("clock", "a slow ramp can", "drift the baseline"),
                   ("eye", "invocation logs hold prompts;", "limit who can read them")],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 430, L["title"],
            "Step 1 collects logs about users and entities. Step 2 builds a baseline of normal behavior for each user or "
            "entity and for its peer group. Step 3 scores deviations from those baselines as anomalies. Step 4 adds the "
            "anomaly scores into a risk score for each entity that decays over time and raises an alert above a "
            "threshold. Step 5 hands the alert to the security operations center through the SIEM and SOAR, where "
            "analysts triage it and tune the models. Step 6 lists the limits: legitimate changes look like attacks until "
            "baselines and peer groups catch up, a patient attacker can drift a baseline, and profiling people needs "
            "notice and governance.")
    W, H, Y0, G = 206, 220, 54, 27
    xs = [18 + k * (W + G) for k in range(5)]
    for k, (ic, head, lines) in enumerate(L["cards"]):
        x = xs[k]
        p.rect(x, Y0, W, H, "#eef5fc" if k < 4 else "#edf7ee", BLUE if k < 4 else GREEN, 2, rx=14, step=k + 1)
        p.icon(ic, x + W / 2, Y0 + 58, 58, step=k + 1)
        p.text(x + W / 2, Y0 + 116, head, 15, INK, "bold", step=k + 1)
        for j, t in enumerate(lines):
            p.text(x + W / 2, Y0 + 144 + j * 20, t, 12.5, MUTED, step=k + 1)
        p.badge(k + 1, x + W - 20, Y0 + 20, step=k + 1, color=BLUE if k < 4 else GREEN)
        if k < 4:
            p.arrow([(x + W + 1, Y0 + H / 2), (xs[k + 1] - 1, Y0 + H / 2)], color=INK, step=k + 2, width=2.0)
    zy = 296
    p.zone(18, zy, 1144, 116, "Limits to plan for", color=RED, fill="#fdeeee", step=6)
    for k, (ic, a, b) in enumerate(L["limits"]):
        bx = 70 + k * 370
        p.icon(ic, bx, zy + 66, 40, step=6)
        p.text(bx + 34, zy + 60, a, 13.5, INK, "bold", anchor="start", step=6)
        p.text(bx + 34, zy + 80, b, 13.5, INK, "bold", anchor="start", step=6)
    p.badge(6, 1142, zy + 20, step=6, color=RED)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

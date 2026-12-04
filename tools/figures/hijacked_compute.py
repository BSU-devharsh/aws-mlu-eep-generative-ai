import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Hijacked AI compute: how exposed dashboards and stolen credentials turn into mining and LLMjacking, why a full-
# utilization alert misses a throttled miner, what to investigate, and the fixes that close each path.

LABELS = {
    "ch17_hijacked_compute": "Hijacked AI compute: two ways in, signals that disagree, what to check, what to fix",
    "bk_hijacked_compute": "Hijacked AI capacity: exposed clusters, stolen keys, the signals, and the fixes",
}


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels. Top left, two ways in, an exposed Ray dashboard that accepts jobs without a credential and "
            "a stolen cloud key that calls hosted models. Top right, three numbered signals, utilization that "
            "disagrees with the scheduler, spend by caller and model, and probing calls. Bottom left, what to "
            "investigate. Bottom right, the fixes.")

    # ---------- 1: two ways in ----------
    p.rect(18, 52, 560, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 80, "Two ways in", 15, INK, "bold", anchor="start")
    lanes = [("attacker", "Exposed cluster", "Ray dashboard, port 8265, no token", "submit a job", "server",
              "miner on the GPUs", "ShadowRay, 2024; ShadowRay 2.0, 2025"),
             ("key", "Stolen credential", "a cloud key in code or a leaked file", "call the models", "cloud",
              "your account pays per token", "LLMjacking, named in 2024")]
    for i, (ic1, h, sub, verb, ic2, res, note) in enumerate(lanes):
        y = 104 + i * 150
        p.icon(ic1, 62, y + 30, 38, step=1)
        p.text(96, y + 22, h, 13.5, RED, "bold", anchor="start", step=1)
        p.text(96, y + 42, sub, 12, INK, anchor="start", step=1)
        p.arrow([(320, y + 30), (392, y + 30)], color=RED, step=1, width=2)
        p.text(356, y + 14, verb, 11.5, MUTED, step=1)
        p.icon(ic2, 428, y + 30, 38, step=1)
        p.text(428, y + 72, res, 12.5, INK, "bold", step=1)
        p.text(96, y + 64, note, 11.5, MUTED, anchor="start", step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2-4: signals ----------
    p.rect(596, 52, 566, 350, "#ffffff", INK, 2, rx=12)
    p.text(614, 80, "Signals that disagree", 15, INK, "bold", anchor="start")
    sig = [("chip", "Utilization the scheduler cannot explain", ["ShadowRay 2.0 capped use near 60% and hid",
                                                                  "it from Ray, so a 95% alert would not fire"]),
           ("money", "Spend by caller, model, and Region", ["a running GPU costs the same busy or idle;",
                                                            "per-token bills show stolen keys"]),
           ("search", "Probing before the abuse", ["invalid requests that test access, new Regions,",
                                                   "checks that model invocation logging is off"])]
    y = 106
    for n, (ic, h, subs) in enumerate(sig, start=2):
        p.icon(ic, 652, y + 14, 30, step=n)
        p.text(684, y + 10, h, 13, INK, "bold", anchor="start", step=n)
        for k, sub in enumerate(subs):
            p.text(684, y + 29 + 19 * k, sub, 12, INK, anchor="start", step=n)
        p.badge(n, 622, y + 12, step=n)
        y += 96

    # ---------- 5: investigate ----------
    p.rect(18, 420, 560, 362, "#ffffff", INK, 2, rx=12)
    p.text(36, 448, "What to investigate", 15, INK, "bold", anchor="start")
    rows = [("firewall", "Exposed dashboards", "anything reachable from the internet without a token"),
            ("checklist", "Jobs and their submitters", "jobs the team did not start, processes named like kernels"),
            ("key", "Where credentials live", "keys in notebooks, environments, images, and logs"),
            ("logbook", "Calls made with each key", "source addresses, models, and Regions never used before"),
            ("router", "Outbound connections", "mining pools, unknown repositories, scanning traffic")]
    for i, (ic, h, sub) in enumerate(rows):
        y = 480 + i * 58
        p.icon(ic, 62, y + 12, 30, step=5)
        p.text(94, y + 6, h, 13, INK, "bold", anchor="start", step=5)
        p.text(94, y + 26, sub, 12.5, INK, anchor="start", step=5)
    p.badge(5, 552, 444, step=5)

    # ---------- 6: fix ----------
    p.rect(596, 420, 566, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 448, "Close each path", 15, INK, "bold", anchor="start")
    fixes = [("lock", "Require a token on every cluster", "Ray token authentication, from Ray 2.52"),
             ("door", "Keep dashboards private", "private networks, SSH tunnels, no public ports"),
             ("router", "Limit egress", "block mining pools and unknown downloads"),
             ("idcard", "Short-lived, scoped credentials", "no long-term keys in code or notebooks"),
             ("clock", "Budgets, quotas, and baselines", "alert per caller, model, and Region")]
    for i, (ic, h, sub) in enumerate(fixes):
        y = 480 + i * 58
        p.icon(ic, 640, y + 12, 30, step=6)
        p.text(672, y + 6, h, 13, INK, "bold", anchor="start", step=6)
        p.text(672, y + 26, sub, 12.5, INK, anchor="start", step=6)
    p.badge(6, 1136, 444, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for n in LABELS:
        draw(n)
    print("ok")

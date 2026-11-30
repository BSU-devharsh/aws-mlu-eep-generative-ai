import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Terraform, Docker Compose, and Prometheus as three layers of one deployment, with the risk at each layer.
# One drawing, two label sets: the cybersecurity book (ch17) and the Bedrock book (bk).

LABELS = {
    "ch17_iac_stack": {
        "title": "Three tools, three layers: Terraform builds, Docker Compose runs, Prometheus watches",
        "tf": ["VPC and subnet", "EC2 instance, security group", "DNS record"],
        "dc": ["web app container", "database container", "Prometheus container"],
        "pm": ["scrapes /metrics on an interval", "from the app and node exporter", "Alertmanager pages on-call"],
        "risk_tf": ["state file holds secrets in", "plain text: encrypt, lock, and", "restrict it; use write-only args"],
        "desc_extra": "",
    },
    "bk_iac_stack": {
        "title": "The same three layers around a Bedrock application",
        "tf": ["guardrail and IAM roles", "invocation logging setting", "alarm on InvocationThrottles"],
        "dc": ["your API service (calls Bedrock", "with the instance role)", "vector store, Prometheus"],
        "pm": ["scrapes your service's /metrics;", "Bedrock's own metrics stay in", "CloudWatch, namespace AWS/Bedrock"],
        "risk_tf": ["state can hold API keys and", "passwords: encrypt, lock, and", "restrict it; use write-only args"],
        "desc_extra": " In the Bedrock version, Terraform also declares the guardrail, the invocation logging setting, and a "
                      "CloudWatch alarm, and Bedrock's own metrics stay in CloudWatch.",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 470, L["title"],
            "Step 1, Terraform reads configuration files, plans the change, and creates the cloud resources, keeping a "
            "state file. Step 2, Docker Compose starts the application's containers on one host from a compose.yaml file. "
            "Step 3, Prometheus pulls metrics from the running services on a schedule and Alertmanager sends alerts. "
            "Step 4 names the main risk at each layer: secrets in the Terraform state file, published container ports "
            "that skip the host firewall, and monitoring endpoints exposed without authentication." + L["desc_extra"])
    Y0, H = 54, 214
    cols = [(18, BLUE, "#eef5fc", "code", "Terraform", "infrastructure as code, cloud layer", "main.tf: plan, then apply", L["tf"]),
            (412, ORANGE, "#fff7ef", "rack", "Docker Compose", "containers on one host", "compose.yaml: docker compose up", L["dc"]),
            (806, GREEN, "#edf7ee", "eye", "Prometheus", "metrics and alerts", "pull model over HTTP", L["pm"])]
    for k, (x, col, fill, ic, head, sub, cmd, items) in enumerate(cols):
        w = 356
        p.rect(x, Y0, w, H, fill, col, 2, rx=14, step=k + 1)
        p.badge(k + 1, x + w - 20, Y0 + 20, step=k + 1, color=col)
        p.icon(ic, x + 46, Y0 + 50, 52, step=k + 1)
        p.text(x + 84, Y0 + 44, head, 16, col, "bold", anchor="start", step=k + 1)
        p.text(x + 84, Y0 + 64, sub, 12.5, MUTED, anchor="start", step=k + 1)
        p.rect(x + 18, Y0 + 92, w - 36, 28, "#ffffff", col, 1.2, rx=6, step=k + 1)
        p.text(x + w / 2, Y0 + 111, cmd, 12.5, INK, "bold", step=k + 1)
        for j, t in enumerate(items):
            p.text(x + 30, Y0 + 150 + j * 26, t, 13, INK, anchor="start", step=k + 1)
        if k < 2:
            p.arrow([(x + w + 2, Y0 + H / 2), (x + w + 36, Y0 + H / 2)], color=INK, step=k + 2, width=2.2)
    # 4 risks
    zy = 292
    p.zone(18, zy, 1144, 160, "What goes wrong at each layer", color=RED, fill="#fdeeee", step=4)
    p.badge(4, 1142, zy + 20, step=4, color=RED)
    risks = [("key", "Secrets in state", L["risk_tf"]),
             ("firewall", "Ports that skip the firewall", ["published ports bypass ufw rules;", "bind to 127.0.0.1 or keep them", "unpublished; secrets as files"]),
             ("warning", "Monitoring with no login", ["336,000 exposed servers and", "exporters (Aqua, 2024); add TLS", "and auth, keep /debug/pprof private"])]
    for k, (ic, head, lines) in enumerate(risks):
        x = 40 + k * 384
        p.icon(ic, x + 26, zy + 72, 44, step=4)
        p.text(x + 58, zy + 66, head, 14, RED, "bold", anchor="start", step=4)
        for j, t in enumerate(lines):
            p.text(x + 58, zy + 92 + j * 22, t, 12.5, INK, anchor="start", step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

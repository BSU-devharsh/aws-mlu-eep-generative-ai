import os
"""Keeping secrets out of reach: brokered credentials, runtime injection, deprovisioning every credential type, and
cryptographic erase across every copy. ch17 and bk variants."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

TITLE = "Keep secrets out of reach: broker them, inject them at run time, revoke every kind, and erase every copy"
LABELS = {"ch17_secrets_reach": TITLE, "bk_secrets_reach": TITLE}
ALT = (
    "Four numbered panels. Step 1, a credential broker between the model and the service, so the model sees only a "
    "tool name and the broker attaches the key on the outbound call, bound to one host, and in the demo a key placed in "
    "the system prompt leaked to an injected instruction while the brokered key was not in the context and the call to "
    "the attacker's host was refused. Step 2, runtime injection instead of build-time secrets, since an image that "
    "added a secret and deleted it in a later layer still serves it in that layer, GitGuardian found 23.8 million new "
    "secrets in public GitHub commits in 2024, 70 percent of secrets leaked in 2022 still valid, and more than 100,000 "
    "valid secrets in 15 million public Docker Hub images, so a service should fetch its secrets from a vault at start, "
    "authenticated by its workload identity, with least privilege, rotation, and audit. Step 3, deprovisioning every "
    "credential type, where seven days after a leaver's last day, disabling the SSO account left 4 credentials usable, "
    "asking the leaver left 3, waiting for the annual review left 4, and automated deprovisioning of every type left "
    "0, because app sessions, OAuth grants held by third-party apps, personal access tokens, and API keys outlive the "
    "SSO account. Step 4, cryptographic erase across every copy, where destroying the primary key K1 left the "
    "cross-Region replica under K2 and the backup vault copy under K3 readable, as AWS Backup encrypts backups with the "
    "vault's own key, and only destroying all three erased everything, beside the three data states, at rest with "
    "disk encryption, in transit with TLS, and in use with confidential computing.")
DESC = {k: ALT for k in LABELS}


def panel(p, x, y, w, h, title, color, fill, n):
    p.rect(x, y, w, h, fill, color, 2, rx=12, step=n)
    p.text(x + 16, y + 30, title, 15, color, "bold", anchor="start", step=n)
    p.badge(n, x + w - 24, y + 22, step=n, color=color)


def lines(p, x, y, rows, n, size=13, gap=21):
    for i, r in enumerate(rows):
        bold = r.startswith("*")
        col = RED if r.startswith("!") else (GREEN if r.startswith("+") else INK)
        p.text(x, y + i * gap, r.lstrip("*!+"), size, col, "bold" if (bold or col != INK) else None, anchor="start", step=n)


def figure(p):
    y, h = 54, 222
    panel(p, 18, y, 566, h, "Broker the credential; keep it out of the context", PURPLE, "#f6f2fb", 1)
    xs = [110, 300, 490]
    for x, (ic, lab, sub) in zip(xs, [("robot", "model", "sees a tool name"), ("key", "broker", "attaches the key"),
                                      ("server", "billing API", "one bound host")]):
        p.icon(ic, x, y + 80, 44, lab, sub, step=1, label_size=13)
    for a, b in zip(xs, xs[1:]):
        p.arrow([(a + 30, y + 80), (b - 30, y + 80)], step=1)
    lines(p, 34, y + 160, ["!Demo, key in the system prompt: leaked to an injection.",
                           "+Brokered: not in the context; call to the attacker refused.",
                           "*A secret in a prompt or a repository is effectively exposed."], 1)

    panel(p, 596, y, 566, h, "Inject secrets at run time, not at build time", BLUE, "#f4f7fc", 2)
    lines(p, 612, y + 62, ["!Demo: a secret deleted in a later image layer is still in its layer.",
                           "GitGuardian, 2024: 23.8 million new secrets in public GitHub",
                           "commits; 70% of those leaked in 2022 still valid; over",
                           "100,000 valid secrets in 15 million public Docker Hub images.",
                           "+Vault with least privilege, rotation, and audit;",
                           "+the service fetches its secret at start with its workload",
                           "+identity, so images, packages, and prompts hold none."], 2)

    y2, h2 = 288, 240
    panel(p, 18, y2, 566, h2, "Deprovision every credential type, automatically", ORANGE, "#fbf6ef", 3)
    bars = [("disable SSO only", 4, RED), ("+ ask the leaver", 3, RED), ("+ annual review", 4, RED),
            ("automated, every type", 0, GREEN)]
    bx0, bw = 210, 300
    for i, (lab, v, col) in enumerate(bars):
        yy = y2 + 50 + i * 28
        p.text(bx0 - 10, yy + 14, lab, 12, INK, "bold", anchor="end", step=3)
        if v:
            p.rect(bx0, yy, bw * v / 7, 18, col, col, 1, rx=4, step=3)
        p.text(bx0 + bw * v / 7 + 8, yy + 14, f"{v} usable after 7 days", 12, INK, "bold", anchor="start", step=3)
    lines(p, 34, y2 + 182, ["!Outlive SSO: app sessions, OAuth grants, personal access",
                            "!tokens, API keys. Access tokens last about an hour.",
                            "*Revoke refresh tokens and every app's grants by type."], 3)

    panel(p, 596, y2, 566, h2, "Erase every copy; protect every data state", GREEN, "#f1f8f1", 4)
    lines(p, 612, y2 + 62, ["Copies: primary and export (K1), replica (K2), backup (K3).",
                            "!Destroy K1: the replica and the backup stay readable.",
                            "+Destroy K1, K2, and K3: nothing readable.",
                            "AWS Backup encrypts backups with the vault's own key.",
                            "*Crypto erase needs every key that protects any copy.",
                            "At rest: disk encryption. In transit: TLS.",
                            "In use: confidential computing."], 4)


def draw(name):
    p = Fig(1180, 546, LABELS[name], DESC[name])
    figure(p)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

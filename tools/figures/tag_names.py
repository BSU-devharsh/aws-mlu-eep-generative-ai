import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Tags in three places: Git release tags, container image tags, and cloud resource tags.
# One drawing, two label sets: the cybersecurity book (ch17) and the Bedrock book (bk).

LABELS = {
    "ch17_tag_names": {
        "title": "A tag is either a pointer that can move or a label that can grant access: name it, then guard it",
        "lanes": [
            ("Git release tag", BLUE, "#eef5fc", "code",
             ["v1.2.3 is a tag name;", "the SemVer version is 1.2.3"],
             ["tags can move: in March 2025,", "tj-actions tags v1 to v45.0.7 did"],
             ["pin the full commit SHA,", "and sign tags with git tag -s"]),
            ("Container image tag", ORANGE, "#fff7ef", "rack",
             ["tag: up to 128 letters, digits, _ . -", "repository name: lowercase only"],
             ["latest and 1.4 can point", "to new bytes tomorrow"],
             ["deploy by @sha256 digest;", "turn on ECR tag immutability"]),
            ("Cloud resource tag", PURPLE, "#f3eefa", "cloud",
             ["AWS: case-sensitive, aws: reserved;", "Azure: tag names ignore case;", "GCP labels: lowercase only"],
             ["tags can grant access (ABAC),", "and they are stored as plain text"],
             ["limit who may tag, keep secrets out,", "and enforce case with tag policies"]),
        ],
    },
    "bk_tag_names": {
        "title": "Tags in a Bedrock application: pin what you deploy, and tag what you pay for and protect",
        "lanes": [
            ("Code and actions", BLUE, "#eef5fc", "code",
             ["v1.2.3 is a tag name;", "the SemVer version is 1.2.3"],
             ["tags can move: in March 2025,", "moved tj-actions tags leaked secrets"],
             ["pin actions to a full commit SHA", "in the pipeline that deploys"]),
            ("Lambda image", ORANGE, "#fff7ef", "rack",
             ["tag: up to 128 letters, digits, _ . -", "repository name: lowercase only"],
             ["latest can point to", "new bytes tomorrow"],
             ["deploy by @sha256 digest;", "turn on ECR tag immutability"]),
            ("Inference profile tag", PURPLE, "#f3eefa", "cloud",
             ["Team=search on an application", "inference profile splits the bill"],
             ["Team and team are two keys,", "so one team's cost splits in two"],
             ["enforce case with tag policies;", "require tags with aws:RequestTag"]),
        ],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 604, L["title"],
            "Three lanes, one per kind of tag. Each lane shows the naming rule, the security risk, and the fix, "
            "and a bottom note states the rule that connects them.")
    heads = [("Naming rule", 330, INK), ("Risk", 640, RED), ("Fix", 950, GREEN)]
    for t, x, col in heads:
        p.text(x, 76, t, 14, col, "bold")
    for k, (lane, col, fill, ic, rule, risk, fix) in enumerate(L["lanes"]):
        st = k + 1
        top = 92 + k * 150
        p.rect(18, top, 1144, 136, fill, col, 2, rx=12, step=st)
        p.badge(st, 1144, top + 18, step=st, color=col)
        p.icon(ic, 96, top + 58, 48, step=st)
        p.text(96, top + 106, lane, 14, col, "bold", step=st)
        for j, (lines, x) in enumerate([(rule, 330), (risk, 640), (fix, 950)]):
            for i, line in enumerate(lines):
                p.text(x, top + 60 + i * 20, line, 13, INK, step=st)
        p.arrow([(468, top + 68), (500, top + 68)], None, RED, step=st)
        p.arrow([(778, top + 68), (810, top + 68)], None, GREEN, step=st)
    p.rect(18, 544, 1144, 48, "#ffffff", INK, 1.5, rx=10, step=4)
    p.badge(4, 1144, 556, step=4, color=INK)
    p.icon("shield", 50, 568, 28, step=4)
    p.text(76, 574, "Trust a digest, a commit SHA, or a signature, never a name that someone else can move or set",
           14, INK, "bold", anchor="start", step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

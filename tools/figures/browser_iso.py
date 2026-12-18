import os
"""Browser isolation for people and agents: why blocklists and EDR leave a gap, what a remote or disposable browser
contains, and what still gets through. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_browser_iso": "Browser isolation: what it keeps off the endpoint, and what still gets through",
    "bk_browser_iso": "An isolated browser for a Bedrock agent, and what it does not stop",
}
DESC = ("Six numbered cards. Step 1, every page is untrusted, because a person or an agent opens links from email, "
        "search results, or instructions inside other pages, and the average phishing campaign runs about 21 hours "
        "from start to last victim. Step 2, a blocklist blocks only sites already reported, so a new domain or a "
        "fresh phishing page passes until someone lists it. Step 3, endpoint detection and response watches the "
        "workstation and responds after code runs there, so a drive-by exploit has already executed on the machine "
        "it guards. Step 4, a remote or disposable browser runs page code in a remote container or microVM, sends "
        "only pixels, draw commands, or cleaned content to the user or the agent, and destroys the session after "
        "use, so exploit code never runs inside. Step 5, what isolation cannot stop, because page text still reaches "
        "the model as indirect prompt injection, credentials typed into a fake form still leave, and downloads, saved "
        "profiles, and routes to internal networks cross the boundary, so it contains code, not meaning. ")
DESC6 = {
    "ch17_browser_iso": ("Step 6, controls to pair with it, with no logins or secrets in the session, public-only "
                         "egress or a domain allowlist, downloads sanitized or blocked, and narrow tools with human "
                         "approval for consequential actions, so isolation is one layer, not the whole defense."),
    "bk_browser_iso": ("Step 6, AgentCore Browser in practice, where each session runs in its own microVM with "
                       "isolated CPU, memory, and file system and resets after use, but saved browser profiles carry "
                       "cookies and local storage into later sessions and proxies can reach internal pages, so a "
                       "profile is treated like a credential."),
}
C1, C2, C3 = BLUE, RED, PURPLE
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


def draw(name):
    p = Fig(1180, 610, LABELS[name], DESC + DESC6[name])
    w, xs = 370, [18, 405, 792]
    card(p, xs[0], 20, w, 250, C1, "browser", "Every page is untrusted",
         ["People and agents open links from", "email, search results, or orders", "hidden inside other pages",
          "The average phishing campaign runs", "about 21 hours, start to last victim",
          "*Assume any page can attack"], 1)
    card(p, xs[1], 20, w, 250, C2, "cross", "A blocklist",
         ["Blocks only sites already reported", "A new domain or a fresh phishing", "page passes until someone",
          "reports and lists it", "", "*Useful, but always behind"], 2)
    p.arrow([(xs[0] + w, 145 + DY), (xs[1], 145 + DY)], color=C2, step=2)
    card(p, xs[2], 20, w, 250, C2, "desktop", "EDR on the workstation",
         ["Watches the endpoint and responds", "after code runs there", "A drive-by exploit has already",
          "executed on the machine it guards", "", "*Detects; does not keep code off"], 3)
    p.arrow([(xs[1] + w, 145 + DY), (xs[2], 145 + DY)], color=C2, step=3)
    card(p, xs[2], 300, w, 250, C1, "cloud", "Remote or disposable browser",
         ["Page code runs in a remote", "container or microVM; only pixels,", "draw commands, or cleaned content",
          "reach the person or the agent", "The session is destroyed after use",
          "*Exploit code never runs inside"], 4)
    p.arrow([(xs[2] + w / 2, 270 + DY), (xs[2] + w / 2, 300 + DY)], color=C1, step=4)
    card(p, xs[1], 300, w, 250, C3, "warning", "What isolation cannot stop",
         ["Page text reaches the model:", "indirect prompt injection", "Credentials typed into a fake form",
          "Downloads, saved profiles, and", "routes to internal networks", "*It contains code, not meaning"], 5)
    p.arrow([(xs[2], 425 + DY), (xs[1] + w, 425 + DY)], color=C3, step=5)
    if name == "ch17_browser_iso":
        card(p, xs[0], 300, w, 250, C3, "shield", "Controls to pair with it",
             ["No logins or secrets in the session", "Public-only egress or an allowlist",
              "Sanitize or block downloads", "Narrow tools, and human approval", "for consequential actions",
              "*One layer, not the whole defense"], 6)
    else:
        card(p, xs[0], 300, w, 250, C3, "robot", "AgentCore Browser in practice",
             ["One microVM per session, with", "isolated CPU, memory, and files", "Sessions reset after use, but",
              "saved profiles carry cookies on", "Proxies can reach internal pages",
              "*Treat a profile like a credential"], 6)
    p.arrow([(xs[1], 425 + DY), (xs[0] + w, 425 + DY)], color=C3, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

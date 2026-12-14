import os
"""NemesIIS (CVE-2026-142748) and the December 10, 2026 out-of-band IIS update (CVE-2026-105519): how one request
becomes compiled code, two flaws with two updates, seven days from report to mass exploitation, and why patching
does not evict an attacker. Facts come from MSRC, CISA, Searchlight Cyber, TrustedSec, and Huntress, as cited in the
chapter. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch10_nemesiis": "NemesIIS and the December 10 out-of-band IIS update: two flaws, two updates, one response",
    "bk_nemesiis": "An emergency patch for the server in front of Bedrock: NemesIIS and the out-of-band IIS update",
}
SEVEN = {
    "ch10_nemesiis": ["Isolate first and keep the IIS logs", "Hunt: w3wp.exe starting vbc.exe,",
                      "then cmd.exe or PowerShell; web shells", "Rotate machine keys (one new pair for",
                      "the whole farm), connection strings,", "and pool and service passwords",
                      "Rebuild if more than discovery ran", "", "*Server 2012 and 2012 R2: no fix;",
                      "*take them offline and migrate"],
    "bk_nemesiis": ["Hunt as on any IIS server, then rotate", "what the worker process could reach:",
                    "*Revoke the instance role's sessions", "(AWSRevokeOlderSessions)", "Move static AWS keys out of",
                    "web.config to the instance role", "Scope bedrock:InvokeModel to the", "model ARNs the app uses",
                    "Watch GuardDuty for instance", "credential exfiltration findings"],
}
DESC = ("Seven numbered panels. Steps 1 to 4 form a chain joined by arrows. Step 1, one HTTP request with a crafted "
        "path, no login and no user interaction. Step 2, layers of IIS and ASP.NET normalize the path differently, and "
        "a cookieless token lets it reach a stock page under WinSxS. Step 3, the Visual Basic generator of ASP.NET "
        "runtime compilation writes the path into an #ExternalSource directive without escaping it. Step 4, a Unicode "
        "quotation mark and the line separator U+2028 end the string and the line, and the injected code runs as the "
        "application pool account. Step 5, two flaws and two updates: NemesIIS, CVE-2026-142748, in ASP.NET on .NET "
        "Framework, CWE-94, CVSS 9.8, fixed by the December 8, 2026 .NET Framework update and added to CISA's KEV "
        "catalog on December 9 with a December 12 due date; and CVE-2026-105519, an IIS path equivalence flaw that "
        "needs Forms authentication or URL authorization, CVSS 8.1, fixed by the December 10 out-of-band update and "
        "added to KEV on December 10 with a December 13 due date; install both, then restart. Step 6, seven days: "
        "reported December 2 by Searchlight and OpenAI, fixed with a public proof of concept on December 8, mass "
        "exploitation and KEV on December 9, the out-of-band update on December 10, and 3,395 servers hit by "
        "December 12, by Huntress's count. Step 7, patching does not evict: ")
DESC_T = {
    "ch10_nemesiis": ("isolate first and keep the IIS logs, hunt for w3wp.exe starting vbc.exe and then cmd.exe or "
                      "PowerShell and for web shells, rotate machine keys with one new pair for the whole farm, "
                      "connection strings, and pool and service passwords, rebuild if more than discovery ran, and "
                      "take Windows Server 2012 and 2012 R2, which have no fix, offline and migrate them."),
    "bk_nemesiis": ("hunt as on any IIS server, then rotate what the worker process could reach: revoke the "
                    "instance role's active sessions, move static AWS keys out of web.config to the instance role, "
                    "scope bedrock:InvokeModel to the model ARNs the application uses, and watch GuardDuty for "
                    "instance credential exfiltration findings."),
}


def panel(p, x, y, w, h, st, c, ic, title, size=15.5):
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=st)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=st)
    p.icon(ic, x + 32, y + 42, 38, step=st)
    p.text(x + 60, y + 48, title, size, c, "bold", anchor="start", step=st)
    p.badge(st, x + w - 22, y + 26, step=st, color=c)


def lines(p, x, y, rows, st, size=13, gap=20):
    for t in rows:
        bold = t.startswith("*")
        p.text(x, y, t.lstrip("*"), size, INK, "bold" if bold else "normal", anchor="start", step=st)
        y += gap
    return y


def draw(name):
    p = Fig(1180, 588, LABELS[name], DESC + DESC_T[name])
    # steps 1 to 4: the chain, left to right, joined by straight arrows
    w4, g4, y1, h1 = 258, 44, 40, 178
    X4 = [8 + k * (w4 + g4) for k in range(4)]
    chain = [
        (1, RED, "attacker", "One request", ["A crafted path in one HTTP", "request; no login and no",
                                             "user interaction"]),
        (2, ORANGE, "server", "Paths disagree", ["IIS and ASP.NET normalize", "the path differently; a cookieless",
                                                 "token reaches a stock page", "in WinSxS"]),
        (3, PURPLE, "code", "Path into source", ["Runtime compilation writes", "the path into a Visual Basic",
                                                 "#ExternalSource line,", "unescaped"]),
        (4, RED, "devil", "Code runs", ["A Unicode quote and U+2028", "end the string and the line;",
                                        "the code runs as the", "application pool account"]),
    ]
    for (st, col, ic, title, rows), x in zip(chain, X4):
        panel(p, x, y1, w4, h1, st, col, ic, title)
        lines(p, x + 16, y1 + 92, rows, st)
    for k in range(3):
        ay = y1 + h1 / 2
        p.arrow([(X4[k] + w4, ay), (X4[k + 1], ay)], step=k + 2)

    # steps 5 to 7
    w3, g3, y2, h3 = 370, 17, 246, 326
    X3 = [18 + k * (w3 + g3) for k in range(3)]
    panel(p, X3[0], y2, w3, h3, 5, BLUE, "checklist", "Two flaws, two updates")
    lines(p, X3[0] + 16, y2 + 92, ["*NemesIIS, CVE-2026-142748", "ASP.NET on .NET Framework, CWE-94, 9.8",
                                   "Fix: December 8 .NET Framework update", "CISA KEV December 9, due December 12", "",
                                   "*CVE-2026-105519, IIS path equivalence", "Forms auth or URL authorization, 8.1",
                                   "Fix: December 10 out-of-band update", "CISA KEV December 10, due December 13", "",
                                   "*Install both, then restart the server"], 5)
    panel(p, X3[1], y2, w3, h3, 6, ORANGE, "clock", "Seven days")
    lines(p, X3[1] + 16, y2 + 92, ["*December 2", "Searchlight and OpenAI report it", "*December 8",
                                   "Fix ships; a proof of concept is public", "*December 9",
                                   "Mass exploitation; CISA adds it to KEV", "*December 10",
                                   "Out-of-band update for CVE-2026-105519", "*December 12",
                                   "Huntress: 3,395 servers hit so far"], 6)
    panel(p, X3[2], y2, w3, h3, 7, GREEN, "key", "Patching does not evict")
    lines(p, X3[2] + 16, y2 + 92, SEVEN[name], 7)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

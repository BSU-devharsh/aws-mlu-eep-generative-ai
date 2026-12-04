import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# A vulnerability register sorted by CVSS versus an exposure register sorted by reachable, exploited, high-impact
# risk. One drawing, two label sets: the cybersecurity book (ch08) and the Bedrock book (bk).

LABELS = {
    "ch08_exposure_register": {
        "title": "Vulnerability register versus exposure register: the same findings, ranked by reachable risk",
        "vuln": [("9.8", "CVE on a build server", "isolated network segment"),
                 ("8.1", "CVE on a file server", "internal only"),
                 ("6.5", "CVE on the VPN appliance", "internet facing"),
                 ("5.3", "CVE on the intranet wiki", "internal only")],
        "ctx": [("router", "reachable from", "the internet?"), ("bug", "exploited in the", "wild (KEV, EPSS)?"),
                ("database", "leads to a", "crown jewel?"), ("key", "identities, secrets,", "misconfigurations")],
        "expo": [("VPN appliance CVE", "internet facing, on KEV, path to the domain"),
                 ("Leaked admin access key", "no CVE; valid and unrotated"),
                 ("Public storage bucket", "no CVE; holds customer records"),
                 ("Internal CVEs, the 9.8 last", "no route in; patch on schedule")],
        "fix": ["patch the VPN, rotate the key,", "block public access, then", "patch the build server"],
    },
    "bk_exposure_register": {
        "title": "Exposure register for a Bedrock application: the same findings, ranked by reachable risk",
        "vuln": [("9.8", "CVE in a batch job's library", "no route from the internet"),
                 ("8.1", "CVE in an admin tool image", "internal only"),
                 ("6.1", "CVE in the chat front end", "internet facing"),
                 ("5.3", "CVE in a logging library", "internal only")],
        "ctx": [("router", "reachable from", "the internet?"), ("bug", "exploited in the", "wild (KEV, EPSS)?"),
                ("database", "reaches customer", "data or the agent?"), ("key", "identities, secrets,", "misconfigurations")],
        "expo": [("Chat front end CVE", "internet facing, exploited, calls the agent"),
                 ("Leaked key with InvokeModel", "no CVE; open to cost harvesting"),
                 ("Knowledge base bucket", "no CVE; broad role reads customer data"),
                 ("Internal CVEs, the 9.8 last", "no route in; patch on schedule")],
        "fix": ["patch the front end, revoke the", "key, narrow the role, then", "patch the batch library"],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 560, L["title"],
            "Step 1: a vulnerability register lists scanner findings by CVE and sorts them by CVSS severity, so a 9.8 on an "
            "isolated server comes first. Step 2: an exposure register adds context, namely whether the asset is reachable "
            "from the internet, whether the flaw is exploited in the wild according to CISA's Known Exploited "
            "Vulnerabilities catalog or a high EPSS probability, and whether the asset leads to a crown jewel. Step 3: it "
            "also records exposures with no CVE, such as a leaked access key or a public storage bucket. Step 4: ranked by "
            "reachable risk, a medium-severity flaw on an internet-facing, exploited asset comes first and the 9.8 on the "
            "isolated server comes last. Step 5: validation tests whether each path really works. Step 6: mobilization "
            "fixes each exposure with the right tool, which is not always a patch.")
    # step 1: vulnerability register
    x0, y0, w0 = 18, 52, 352
    p.zone(x0, y0, w0, 330, "Vulnerability register: by CVSS", color=BLUE, fill="#eef5fc", step=1)
    p.badge(1, x0 + w0 - 20, y0 + 20, step=1, color=BLUE)
    for k, (score, a, b) in enumerate(L["vuln"]):
        ry = y0 + 52 + k * 68
        col = RED if float(score) >= 9 else (ORANGE if float(score) >= 7 else "#b7950b")
        p.rect(x0 + 14, ry, w0 - 28, 58, "#ffffff", "#c7d3e3", 1.4, rx=8, step=1)
        p.rect(x0 + 24, ry + 14, 54, 30, col, col, 1, rx=6, step=1)
        p.text(x0 + 51, ry + 34, score, 14, "#ffffff", "bold", step=1)
        p.text(x0 + 92, ry + 25, a, 13, INK, "bold", anchor="start", step=1)
        p.text(x0 + 92, ry + 44, b, 12, MUTED, anchor="start", step=1)
    # step 2 and 3: context
    cx0, cw = 400, 372
    p.zone(cx0, y0, cw, 330, "Add context, and exposures with no CVE", color=ORANGE, fill="#fdf3e7", step=2)
    p.badge(2, cx0 + cw - 20, y0 + 20, step=2, color=ORANGE)
    for k, (ic, a, b) in enumerate(L["ctx"]):
        col_x = cx0 + 96 + (k % 2) * 180
        row_y = y0 + 100 + (k // 2) * 140
        st = 2 if k < 3 else 3
        p.icon(ic, col_x, row_y, 50, step=st)
        p.text(col_x, row_y + 46, a, 12.5, INK, "bold", step=st)
        p.text(col_x, row_y + 64, b, 12.5, INK, "bold", step=st)
    p.badge(3, cx0 + 276 + 52, y0 + 206, step=3, color=ORANGE)
    p.arrow([(x0 + w0 + 2, y0 + 165), (cx0 - 2, y0 + 165)], color=INK, step=2, width=2.2)
    # step 4: exposure register
    ex0, ew = 802, 360
    p.zone(ex0, y0, ew, 330, "Exposure register: by reachable risk", color=GREEN, fill="#edf7ee", step=4)
    p.badge(4, ex0 + ew - 20, y0 + 20, step=4, color=GREEN)
    for k, (a, b) in enumerate(L["expo"]):
        ry = y0 + 52 + k * 68
        p.rect(ex0 + 14, ry, ew - 28, 58, "#ffffff", "#bfdcc2", 1.4, rx=8, step=4)
        p.rect(ex0 + 22, ry + 15, 40, 28, GREEN if k < 3 else MUTED, GREEN if k < 3 else MUTED, 1, rx=5, step=4)
        p.text(ex0 + 42, ry + 34, f"#{k + 1}", 13, "#ffffff", "bold", step=4)
        p.text(ex0 + 74, ry + 25, a, 13, INK, "bold", anchor="start", step=4)
        p.text(ex0 + 74, ry + 44, b, 11.5, MUTED, anchor="start", step=4)
        continue
        p.text(ex0 + 66, ry + 25, a, 13, INK, "bold", anchor="start", step=4)
        p.text(ex0 + 66, ry + 44, b, 11.5, MUTED, anchor="start", step=4)
    p.arrow([(cx0 + cw + 2, y0 + 165), (ex0 - 2, y0 + 165)], color=INK, step=4, width=2.2)
    # steps 5 and 6
    by = 400
    p.rect(18, by, 560, 140, "#f4f0fa", PURPLE, 2, rx=14, step=5)
    p.badge(5, 558, by + 20, step=5, color=PURPLE)
    p.icon("search", 92, by + 70, 64, step=5)
    p.text(160, by + 40, "Validate", 16, INK, "bold", anchor="start", step=5)
    for j, t in enumerate(["test that each path really works, with an", "attack simulation or a penetration test,",
                           "and drop or demote what cannot be reached"]):
        p.text(160, by + 68 + j * 22, t, 13, MUTED, anchor="start", step=5)
    p.rect(602, by, 560, 140, "#edf7ee", GREEN, 2, rx=14, step=6)
    p.badge(6, 1142, by + 20, step=6, color=GREEN)
    p.icon("gear", 676, by + 70, 64, step=6)
    p.text(744, by + 40, "Mobilize the right fix", 16, INK, "bold", anchor="start", step=6)
    for j, t in enumerate(L["fix"]):
        p.text(744, by + 68 + j * 22, t, 13, MUTED, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

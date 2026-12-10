import os
"""The User-Agent string and the engines behind it: anatomy of one string, how the compatibility tokens piled up, a
browser as a shell plus two engines, a User-Agent as a claim rather than an identity, and what follows for privacy,
logs, and shared bugs. One drawing, two label sets: ch10 and the Bedrock book (bk)."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

ROWS3 = [("Chrome, Edge", "Blink", "V8"), ("Safari", "WebKit", "JavaScriptCore"), ("Firefox", "Gecko", "SpiderMonkey")]
LABELS = {
    "ch10_ua_engines": {
        "title": "The User-Agent string: a pile of compatibility tokens, three engines underneath, and a claim, not an identity",
        "p3_note": ["On iOS every browser uses WebKit (rule 2.5.6),", "except with Apple's entitlement in the EU",
                    "(iOS 17.4) and Japan (iOS 26.2)."],
        "p4_title": "A claim, not an identity",
        "p4_kind": "dns",
        "p4": ["Anyone can send Googlebot/2.1. Check that the", "address reverse-resolves to googlebot.com and",
               "that name resolves back: in the demo 3 of 10 pass."],
        "p5_title": "Fewer bits in the string",
        "p5_kind": "entropy",
        "p5": ["EFF, 2010: about 10.5 bits on average. Reduction", "froze 10_15_7, Windows NT 10.0, Android 10; K",
               "and 143.0.0.0; ask for more with client hints."],
        "p6_title": "One engine, many browsers",
        "p6": [("warning", ["A Blink flaw reaches Chrome and Edge; a WebKit", "flaw reaches every iOS browser under 2.5.6."]),
               ("warning", ["The JavaScript JIT compiler adds attack", "surface; hardened modes trade speed for less."]),
               ("check", ["Edge enhanced security runs unfamiliar sites", "without JIT; Lockdown Mode disables it."]),
               ("check", ["Patch the engine, not just the brand, and use", "feature detection instead of sniffing."])],
    },
    "bk_ua_engines": {
        "title": "What an agent's browser says about itself: User-Agent tokens, the engine underneath, and a signed identity",
        "p3_note": ["AgentCore Browser is a managed Chrome browser,", "so an agent's pages run on Blink and V8 and",
                    "its requests carry a Chrome User-Agent."],
        "p4_title": "Verify a signature, not a string",
        "p4_kind": "wba",
        "p4": ["Web Bot Auth signs each request (RFC 9421);", "AWS WAF Bot Control 4.0 and later labels it",
               "verified, invalid, expired, or unknown_bot."],
        "p5_title": "Logs: attribute by identity",
        "p5_kind": "logs",
        "p5": ["CloudTrail's userAgent is what the caller's", "software reports, up to 1 KB. The userIdentity",
               "comes from the credentials that signed the call."],
        "p6_title": "What to do in a Bedrock application",
        "p6": [("check", ["Turn on browserSigning so sites can verify", "your agent instead of guessing from its string."]),
               ("check", ["On your own site, act on Bot Control labels,", "not on the User-Agent text."]),
               ("check", ["The Knowledge Bases crawler sends bedrockbot;", "keep its custom suffix out of robots.txt."]),
               ("warning", ["Never authorize a request because its", "User-Agent names a trusted bot."])],
    },
}

PW, PH = 374, 336
COLS = [18, 403, 788]
ROWS = [52, 404]


def panel(p, col, row, title, step, color):
    x, y = COLS[col], ROWS[row]
    p.rect(x, y, PW, PH, "#ffffff" if (col + row) % 2 else "#f7f9fb", "#52606d", 2, rx=12, step=step)
    p.badge(step, x + 26, y + 26, step=step, color=color)
    p.text(x + 48, y + 31, title, 15, INK, "bold", anchor="start", step=step)
    return x, y


def lines(p, x, y, rows, step, size=12.5, color=INK, gap=18):
    for i, ln in enumerate(rows):
        assert text_width(ln, size) <= PW - 36, ln
        p.text(x + 18, y + i * gap, ln, size, color, anchor="start", step=step)


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 760, L["title"],
            "Six numbered panels in two rows. The tokens of one Safari User-Agent string; how the compatibility tokens "
            "piled up from Mosaic to Chrome; a browser as a shell with a rendering engine and a JavaScript engine; "
            "verifying a claimed identity; what the string reveals or what logs record; and what follows.")
    # 1: anatomy of one string
    x, y = panel(p, 0, 0, "Anatomy of one User-Agent string", 1, BLUE)
    toks = [("Mozilla/5.0", "compatibility token, sent by nearly all", ORANGE),
            ("(Macintosh; Intel Mac OS X 10_15_7)", "platform, a frozen value", MUTED),
            ("AppleWebKit/605.1.15", "the rendering engine", BLUE),
            ("(KHTML, like Gecko)", "compatibility comment", ORANGE),
            ("Version/26.0  Safari/605.1.15", "the browser and its version", GREEN)]
    for i, (t, lab, col) in enumerate(toks):
        yy = y + 66 + i * 52
        assert text_width(t, 13.5, True) <= PW - 40, t
        p.text(x + 20, yy, t, 13.5, col, "bold", anchor="start", step=1)
        p.text(x + 20, yy + 19, lab, 12, MUTED, anchor="start", step=1)
    lines(p, x, y + 330 - 12, [], 1)
    # 2: how the disguise built up
    x, y = panel(p, 1, 0, "How the tokens piled up", 2, ORANGE)
    hist = [("NCSA_Mosaic/2.0 (Windows 3.1)", "Mosaic"), ("Mozilla/1.0 (Win3.1)", "Netscape: sites send frames only to Mozilla"),
            ("Mozilla/1.22 (compatible; MSIE 2.0; ...)", "Internet Explorer claims Mozilla"),
            ("Mozilla/5.0 (compatible; Konqueror/3.2;", "KHTML says it is like Gecko"),
            ("... AppleWebKit/85.7 (KHTML, like Gecko)", "Safari forks KHTML as WebKit"),
            ("... Chrome/0.2.149.27 Safari/525.13", "Chrome copies Safari")]
    for i, (t, lab) in enumerate(hist):
        yy = y + 62 + i * 44
        assert text_width(t, 12.5, True) <= PW - 40, t
        p.text(x + 20, yy, t, 12.5, INK, "bold", anchor="start", step=2)
        p.text(x + 20, yy + 17, lab, 12, MUTED, anchor="start", step=2)
        if i < len(hist) - 1:
            p.arrow([(x + PW - 28, yy - 6), (x + PW - 28, yy + 26)], None, ORANGE, step=2, width=1.6)
    p.text(x + 20, y + 322, "Each new browser copied the tokens sniffers checked.", 12, MUTED, anchor="start", step=2)
    # 3: shell plus two engines
    x, y = panel(p, 2, 0, "A browser is a shell plus two engines", 3, BLUE)
    hx = [x + 20, x + 136, x + 236]
    for j, h in enumerate(["Browser", "Rendering", "JavaScript"]):
        p.text(hx[j], y + 66, h, 12.5, MUTED, "bold", anchor="start", step=3)
    for i, row in enumerate(ROWS3):
        yy = y + 84 + i * 46
        p.rect(x + 14, yy, PW - 28, 36, ["#dbe7f6", "#eef1f4", "#f6e7d6"][i], "#c5ccd3", 1, rx=4, step=3)
        for j, cell in enumerate(row):
            p.text(hx[j], yy + 23, cell, 13, INK, "bold" if j else "normal", anchor="start", step=3)
    lines(p, x, y + 268, L["p3_note"], 3)
    # 4: a claim, not an identity
    x, y = panel(p, 0, 1, L["p4_title"], 4, RED)
    if L["p4_kind"] == "dns":
        p.icon("attacker", x + 60, y + 100, 50, "198.51.100.7", None, step=4, label_size=12)
        p.icon("server", x + 300, y + 100, 50, "your site", None, step=4, label_size=12)
        p.arrow([(x + 92, y + 96), (x + 268, y + 96)], "UA: Googlebot/2.1", RED, step=4, size=12)
        steps = ["reverse DNS of the address", "forward DNS of that name", "same address?"]
        for i, s in enumerate(steps):
            p.rect(x + 22 + i * 116, y + 168, 104, 44, "#f2f4f6", "#52606d", 1.2, rx=6, step=4)
            parts = [s.split(" of ")[0] + " of", s.split(" of ")[1]] if " of " in s else [s]
            for k, part in enumerate(parts):
                p.text(x + 74 + i * 116, y + (186 if len(parts) > 1 else 194) + k * 15, part, 11.5, INK, step=4)
            if i < 2:
                p.arrow([(x + 126 + i * 116, y + 190), (x + 138 + i * 116, y + 190)], None, INK, step=4, width=1.6)
    else:
        p.icon("robot", x + 60, y + 100, 50, "agent", None, step=4, label_size=12)
        p.icon("firewall", x + 300, y + 100, 50, "AWS WAF", None, step=4, label_size=12)
        p.arrow([(x + 92, y + 96), (x + 268, y + 96)], "signed request", GREEN, step=4, size=12)
        bx = x + 22
        for lab, col, w in [("verified", GREEN, 72), ("invalid", RED, 64), ("expired", ORANGE, 70),
                            ("unknown_bot", MUTED, 98)]:
            p.rect(bx, y + 172, w, 30, "#ffffff", col, 1.6, rx=5, step=4)
            p.text(bx + w / 2, y + 192, lab, 11.5, col, "bold", step=4)
            bx += w + 8
    lines(p, x, y + 258, L["p4"], 4)
    # 5: privacy or logs
    x, y = panel(p, 1, 1, L["p5_title"], 5, PURPLE)
    if L["p5_kind"] == "entropy":
        for i, (lab, bits, col) in enumerate([("full strings: 182 values", 5.97, RED),
                                              ("reduced strings: 3 values", 1.54, GREEN)]):
            yy = y + 70 + i * 66
            p.text(x + 20, yy, lab, 12.5, INK, "bold", anchor="start", step=5)
            p.rect(x + 20, yy + 10, 260, 24, "#eef1f4", "#c5ccd3", 1, rx=3, step=5)
            p.rect(x + 20, yy + 10, 260 * bits / 6.0, 24, col, col, 1, rx=3, step=5, opacity=0.85)
            p.text(x + 290, yy + 28, f"{bits:.2f} bits", 12.5, col, "bold", anchor="start", step=5)
        p.text(x + 20, y + 214, "Demo: 2,000 synthetic Chrome visitors", 12, MUTED, anchor="start", step=5)
    else:
        rows = [("userAgent", "Boto3/... (what the caller reports)", ORANGE),
                ("userIdentity", "arn of the role that signed the call", GREEN)]
        for i, (k, v, col) in enumerate(rows):
            yy = y + 70 + i * 66
            p.rect(x + 20, yy, PW - 40, 46, "#ffffff", col, 1.8, rx=6, step=5)
            p.text(x + 32, yy + 20, k, 13, col, "bold", anchor="start", step=5)
            p.text(x + 32, yy + 38, v, 12, INK, anchor="start", step=5)
    lines(p, x, y + 258, L["p5"], 5)
    # 6: what follows
    x, y = panel(p, 2, 1, L["p6_title"], 6, GREEN)
    for r, (ic, rows) in enumerate(L["p6"]):
        yy = y + 64 + r * 66
        p.icon(ic, x + 36, yy + 10, 26, None, None, step=6)
        for i, ln in enumerate(rows):
            assert text_width(ln, 12.5) <= PW - 70, ln
            p.text(x + 58, yy + 8 + i * 18, ln, 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Classic denial of service and its defenses: a SYN flood and SYN cookies, malformed fragments, an echo loop, and Dyn.
# One drawing, two label sets: the cybersecurity book uses ch03_dos_classics; the Bedrock book uses bk_dos_classics.

LABELS = {
    "ch03_dos_classics": {
        "title": "Classic denial of service and what stops it: SYN floods, malformed fragments, echo loops, and the Dyn attack",
        "a_title": "SYN flood and SYN cookies", "a_att": "Attacker", "a_cli": "Real client", "a_srv": "Web server",
        "a_q1": "spoofed SYNs, 2,000/s", "a_q2": "real SYN: refused", "a_slots": RED,
        "a_slot_txt": "Backlog of half-open slots: full",
        "a_res": ["Without cookies, 1.7% of real clients connect. With cookies, 100% do,",
                  "and a forged ACK passes 1 time in 16.8 million (2^24)."],
        "b_title": "Malformed fragments and a careful reassembler",
        "b_rows": [("Normal", [(0, 90, BLUE, 0), (90, 90, BLUE, 0)], "2,960 bytes: accept", GREEN),
                   ("Teardrop", [(0, 90, BLUE, 0), (24, 90, RED, 12)], "overlap: drop", RED),
                   ("Ping of Death", [(0, 90, BLUE, 0), (250, 90, RED, 0)], "over 65,535: drop", RED)],
        "b_limit": "65,535 bytes",
        "b_res": ["Check each fragment before allocating memory. RFC 5722 forbids",
                  "overlaps in IPv6, and no IPv4 datagram may pass 65,535 bytes."],
        "c_title": "Echo and chargen: a loop that no one feeds", "c_att": "Attacker",
        "c_a": "Chargen server", "c_a_sub": "UDP port 19", "c_b": "Echo server", "c_b_sub": "UDP port 7",
        "c_q": "one packet, spoofed from the chargen server", "c_loop1": "characters", "c_loop2": "the same characters",
        "c_icon": "server",
        "c_res": ["CVE-1999-0103 (1996). Loop DoS, CVE-2024-2169: about 300,000 hosts",
                  "could loop in 2024. Turn off small services; block UDP 7 and 19."],
        "d_title": "Dyn, October 21, 2016: floods on port 53, then retry storms",
        "d_bots": "Mirai bots", "d_bots_sub": "107,000 addresses", "d_res_n": "Recursive resolvers",
        "d_auth": "Dyn name servers", "d_q1": "SYN floods on TCP/53", "d_q2": "retries: 10 to 20 times normal",
        "d_users": "Users", "d_q3": "netflix.example?",
        "d_res": ["Mirai's water torture asks for random names, which miss every cache:",
                  "in the demo, 5 misses per 100,000 normal queries, 100,000 random."],
        "d_via_app": False,
    },
    "bk_dos_classics": {
        "title": "Classic denial of service in a Bedrock application: SYN floods, oversized calls, agent loops, and cache busting",
        "a_title": "SYN floods at the edge: Shield Standard", "a_att": "Botnet", "a_cli": "Real user",
        "a_srv": "CloudFront edge", "a_q1": "spoofed SYNs, 2,000/s", "a_q2": "real SYN: gets a cookie",
        "a_slots": GREEN, "a_slot_txt": "SYN proxy keeps no state",
        "a_res": ["Shield Standard is automatic, at no extra charge. CloudFront and Global",
                  "Accelerator answer new connections with SYN cookies first."],
        "b_title": "Oversized calls: cap what one request can cost",
        "b_rows": [("2,000 in, 400 out", [(0, 70, BLUE, 0), (70, 30, GREEN, 0)], "fits: send", GREEN),
                   ("Padded prompt", [(0, 300, RED, 0)], "over your cap: reject", RED),
                   ("maxTokens 32,000", [(0, 70, BLUE, 0), (70, 270, ORANGE, 0)], "lower maxTokens", ORANGE)],
        "b_limit": "your per-call token cap",
        "b_res": ["Check size before the call, as a reassembler checks fragments.",
                  "Bedrock admits a call on input tokens plus maxTokens."],
        "c_title": "Agent loops: a loop that no one feeds", "c_att": "Attacker",
        "c_a": "Planner agent", "c_a_sub": "calls a tool", "c_b": "Tool agent", "c_b_sub": "calls the planner",
        "c_q": "one crafted message", "c_loop1": "a request", "c_loop2": "another request",
        "c_icon": "robot",
        "c_res": ["Each turn is a billed model call, so the loop costs money until something",
                  "stops it. Cap the steps and tokens of each request."],
        "d_title": "Cache-busting prompts: every request reaches the model",
        "d_bots": "Bots", "d_bots_sub": "valid API keys", "d_res_n": "Your app and its cache",
        "d_auth": "Amazon Bedrock", "d_q1": "random padding", "d_q2": "every miss is a billed call",
        "d_users": "Users", "d_q3": "repeated questions",
        "d_res": ["Random padding misses a response cache as random names miss a DNS cache:",
                  "in the demo, 5 misses per 100,000 repeated questions, 100,000 padded."],
        "d_via_app": True,
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 772, L["title"],
            "Four panels. Top left, a SYN flood and SYN cookies. Top right, size and overlap checks. "
            "Bottom left, a loop that one packet starts. Bottom right, floods that miss every cache.")
    # A: SYN flood and SYN cookies
    p.rect(18, 52, 572, 352, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, L["a_title"], 15, INK, "bold", anchor="start")
    p.icon("attacker", 74, 140, 50, L["a_att"], None, step=1, label_color=RED, label_size=13)
    p.icon("user", 74, 226, 46, L["a_cli"], None, step=2, label_size=13)
    p.icon("server", 486, 150, 58, None, None, step=1)
    p.text(486, 196, L["a_srv"], 13, INK, "bold", step=1)
    p.arrow([(104, 140), (450, 140)], L["a_q1"], RED, step=1, size=12)
    p.badge(1, 120, 158, step=1, color=RED)
    for k in range(8):
        p.rect(424 + k * 16, 208, 13, 16, L["a_slots"], L["a_slots"], 1, rx=2, step=1, opacity=0.85)
    p.text(486, 242, L["a_slot_txt"], 12, L["a_slots"], "bold", step=1)
    p.arrow([(104, 216), (414, 216)], L["a_q2"], BLUE, step=2, size=12)
    p.badge(2, 120, 234, step=2, color=BLUE)
    # the 32-bit cookie
    p.text(36, 296, "SYN cookie: the state rides in the sequence number", 13.5, GREEN, "bold", anchor="start", step=3)
    p.badge(3, 512, 291, step=3, color=GREEN)
    segs = [(5, "t mod 32", "#dbe8f6"), (3, "MSS", "#e8f5e9"), (24, "keyed hash of addresses, ports, and t", "#fff8e1")]
    x = 40
    for bits, lab, fill in segs:
        w = bits * 15.8
        p.rect(x, 306, w, 30, fill, INK, 1.4, rx=3, step=3)
        p.text(x + w / 2, 326, lab, 12, INK, step=3)
        p.text(x + w / 2, 352, f"{bits} bits", 11.5, MUTED, step=3)
        x += w
    for i, ln in enumerate(L["a_res"]):
        p.text(36, 376 + i * 18, ln, 12.5, INK, anchor="start", step=3)
    # B: fragments or oversized calls
    p.rect(608, 52, 554, 352, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, L["b_title"], 15, INK, "bold", anchor="start")
    p.badge(4, 1136, 76, step=4, color=PURPLE)
    lim = 1008
    p.poly([(lim, 100), (lim, 300)], "none", RED, 2, step=4, dash=True)
    p.text(lim, 318, L["b_limit"], 12, RED, "bold", step=4)
    for r, (lab, blocks, verdict, vc) in enumerate(L["b_rows"]):
        y = 112 + r * 64
        p.text(626, y + 20, lab, 13, INK, "bold", anchor="start", step=4)
        for x0, w, col, dy in blocks:
            p.rect(760 + x0, y + 4 + dy, w, 24, col, col, 1, rx=3, step=4, opacity=0.8)
        p.text(760, y + 50, verdict, 12.5, vc, "bold", anchor="start", step=4)
    for i, ln in enumerate(L["b_res"]):
        p.text(626, 360 + i * 18, ln, 12.5, INK, anchor="start", step=4)
    # C: a loop that no one feeds
    p.rect(18, 420, 572, 334, "#f4f6f8", "#52606d", 2, rx=12)
    p.text(36, 448, L["c_title"], 15, INK, "bold", anchor="start")
    p.icon("attacker", 74, 580, 50, L["c_att"], None, step=5, label_color=RED, label_size=13)
    p.icon(L["c_icon"], 300, 580, 54, L["c_a"], L["c_a_sub"], step=5, label_size=13)
    p.icon(L["c_icon"], 520, 580, 54, L["c_b"], L["c_b_sub"], step=5, label_size=13)
    p.arrow([(74, 552), (74, 500), (520, 500), (520, 546)], L["c_q"], RED, step=5, size=12)
    p.badge(5, 96, 520, step=5, color=RED)
    p.arrow([(334, 556), (486, 556)], L["c_loop1"], ORANGE, step=5, size=12)
    p.arrow([(486, 598), (334, 598)], L["c_loop2"], ORANGE, step=5, size=12)
    for i, ln in enumerate(L["c_res"]):
        p.text(36, 700 + i * 18, ln, 12.5, INK, anchor="start", step=5)
    # D: floods that miss every cache
    p.rect(608, 420, 554, 334, "#ffffff", INK, 2, rx=12)
    p.text(626, 448, L["d_title"], 15, INK, "bold", anchor="start")
    p.icon("bot", 664, 520, 50, L["d_bots"], L["d_bots_sub"], step=6, label_color=RED, label_size=13)
    p.icon("user", 664, 640, 44, L["d_users"], None, step=6, label_size=13)
    p.icon("server", 870, 640, 52, L["d_res_n"], None, step=6, label_size=13)
    p.icon("server", 1086, 520, 56, L["d_auth"], None, step=6, label_size=13)
    if L["d_via_app"]:
        p.arrow([(694, 512), (870, 512), (870, 606)], L["d_q1"], RED, step=6, size=12, label_at=0.3)
    else:
        p.arrow([(694, 512), (1052, 512)], L["d_q1"], RED, step=6, size=12)
    p.badge(6, 712, 530, step=6, color=RED)
    p.arrow([(690, 632), (840, 632)], L["d_q3"], BLUE, step=6, size=12)
    p.arrow([(900, 640), (1086, 640), (1086, 584)], L["d_q2"], ORANGE, step=6, size=12, label_at=0.42)
    for i, ln in enumerate(L["d_res"]):
        p.text(626, 700 + i * 18, ln, 12.5, INK, anchor="start", step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Three jobs for a hash beyond integrity: commit and reveal, ratchet keys forward, and the deduplication leak.
# One drawing, two label sets: the cybersecurity book uses ch02_hash_apps; the Bedrock book uses bk_hash_apps.

LABELS = {
    "ch02_hash_apps": {
        "title": "Hash functions as building blocks: commit and reveal, ratchet keys forward, and the deduplication leak",
        "z1": "Commit, then reveal: coin flipping by telephone", "a": "Alice", "a_sub": "calls heads",
        "b": "Bob", "b_sub": "flips the coin",
        "m1": "commit C = H(r || call)", "m2": "the coin: tails", "m3": "open: send r and the call",
        "hide": "C reveals nothing about the call", "bind": "no second opening gives the same C",
        "abort_t": "An abort must count as a loss",
        "abort": "if a refusal to open means a rerun,\nAlice wins 3 games in 4",
        "z2": "Ratchet keys forward: a KDF chain that erases each old chain key",
        "fs_t": "Forward security", "fs": "mk0 to mk2 stay safe:\nHMAC cannot run backward",
        "pcs_t": "No post-compromise security", "pcs": "ck3 yields mk3 and every later key\nuntil a fresh DH exchange",
        "z3": "Cross-user deduplication leaks whether a file exists",
        "v": "Victim", "srv": "Storage with\nclient-side dedup", "att": "Attacker",
        "v_msg": "letter with PIN 7351", "a_msg": "hashes of 10,000 guesses", "reply": "duplicate: PIN is 7351",
        "fix_t": "Fixes", "fix": ["server-side or per-user dedup", "proof of ownership (Merkle challenge)",
                                 "convergent encryption still leaks equality"],
    },
    "bk_hash_apps": {
        "title": "Three hash lessons for a Bedrock application: commit to a test set, rotation is not forward security, caches can leak",
        "z1": "Commit, then reveal: fix an evaluation set before you score a model", "a": "Your team",
        "a_sub": "holds the test set", "b": "Reviewers", "b_sub": "see scores later",
        "m1": "publish C = H(r || test set)", "m2": "they name the model to test", "m3": "reveal r, the set, and scores",
        "hide": "C hides the set until scoring", "bind": "no one can swap the set after the scores",
        "abort_t": "Keep r long and random",
        "abort": "without r, a short or guessable\nset can be found from C",
        "z2": "Forward security deletes old keys; KMS rotation keeps them",
        "fs_t": "A ratchet erases the past", "fs": "mk0 to mk2 stay safe:\nHMAC cannot run backward",
        "pcs_t": "KMS rotation keeps every version", "pcs": "old ciphertext stays readable;\nrotation is not forward security",
        "z3": "A shared prompt cache leaks through timing, as deduplication does",
        "v": "Tenant A", "srv": "Prompt cache\nshared by tenants", "att": "Tenant B",
        "v_msg": "prompt with a secret prefix", "a_msg": "guessed prefixes", "reply": "fast reply = cache hit",
        "fix_t": "Fixes", "fix": ["start each tenant's prefix with a", "per-tenant random value",
                                 "keep secrets out of cached prefixes"],
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 712, L["title"],
            "Three lanes. The first shows a commit and reveal protocol, the second a KDF chain that gives forward "
            "security, and the third shows how a shared deduplicating store or cache leaks what another user stored.")
    # lane 1: commitments
    p.zone(18, 52, 1144, 200, L["z1"], color=BLUE, fill="#eef5fc")
    p.icon("user", 90, 150, 60, L["a"], L["a_sub"], step=1)
    p.icon("user2", 520, 150, 60, L["b"], L["b_sub"], step=2)
    p.arrow([(128, 112), (478, 112)], L["m1"], BLUE, step=1)
    p.badge(1, 164, 96, step=1, color=BLUE)
    p.arrow([(478, 152), (128, 152)], L["m2"], ORANGE, step=2)
    p.badge(2, 466, 136, step=2, color=ORANGE)
    p.arrow([(128, 196), (478, 196)], L["m3"], GREEN, step=3)
    p.badge(3, 164, 180, step=3, color=GREEN)
    p.text(612, 112, "Hiding", 14, GREEN, "bold", anchor="start", step=3)
    p.text(612, 132, L["hide"], 13, INK, anchor="start", step=3)
    p.text(612, 170, "Binding", 14, GREEN, "bold", anchor="start", step=3)
    p.text(612, 190, L["bind"], 13, INK, anchor="start", step=3)
    p.rect(886, 92, 262, 120, "#fdeeee", RED, 2, rx=10, step=3)
    p.text(902, 120, L["abort_t"], 13.5, RED, "bold", anchor="start", step=3)
    p.icon("warning", 920, 166, 32, step=3)
    for i, line in enumerate(L["abort"].split("\n")):
        p.text(944, 160 + i * 18, line, 12.5, INK, anchor="start", step=3)
    # lane 2: forward-secure key rotation
    p.zone(18, 266, 1144, 210, L["z2"], color=PURPLE, fill="#f5f0fb")
    p.text(36, 306, "each step: ck(i+1) = HMAC(ck(i), 0x02), and message key mk(i) = HMAC(ck(i), 0x01)", 12.5,
           INK, anchor="start", step=4)
    xs = [40, 190, 340, 490]
    for i, x in enumerate(xs):
        erased = i < 3
        p.box(x, 326, 116, 40, f"ck{i} (erased)" if erased else "ck3", step=4,
              kind="plain" if erased else "process", size=13, style="bold", color=MUTED if erased else INK)
        p.arrow([(x + 58, 368), (x + 58, 398)], None, PURPLE, step=4)
        p.box(x, 402, 116, 36, f"mk{i}", step=4, kind="ok" if erased else "danger", size=13, style="bold")
        if i < 3:
            p.arrow([(x + 118, 346), (x + 148, 346)], None, PURPLE, step=4)
    p.badge(4, 40, 326, step=4, color=PURPLE)
    p.icon("attacker", 700, 346, 52, "Break-in", None, step=5, label_color=RED, label_size=13)
    p.arrow([(670, 346), (610, 346)], "steals ck3", RED, step=5, size=12)
    p.badge(5, 728, 312, step=5, color=RED)
    p.text(790, 332, L["fs_t"], 14, GREEN, "bold", anchor="start", step=5)
    for i, line in enumerate(L["fs"].split("\n")):
        p.text(790, 352 + i * 17, line, 12.5, INK, anchor="start", step=5)
    p.text(790, 404, L["pcs_t"], 14, RED, "bold", anchor="start", step=5)
    for i, line in enumerate(L["pcs"].split("\n")):
        p.text(790, 424 + i * 17, line, 12.5, INK, anchor="start", step=5)
    # lane 3: deduplication or a shared cache
    p.zone(18, 490, 1144, 206, L["z3"], color=ORANGE, fill="#fff6ec")
    p.icon("user", 84, 600, 56, L["v"], None, step=6)
    p.icon("database", 440, 596, 64, L["srv"], None, step=6)
    p.icon("attacker", 790, 600, 56, L["att"], None, step=7, label_color=RED)
    p.arrow([(118, 588), (402, 588)], L["v_msg"], BLUE, step=6, size=12.5)
    p.badge(6, 130, 572, step=6, color=BLUE)
    p.arrow([(756, 578), (478, 578)], L["a_msg"], ORANGE, step=7, size=12.5)
    p.badge(7, 744, 562, step=7, color=RED)
    p.arrow([(478, 616), (756, 616)], L["reply"], RED, step=7, size=12.5, label_dy=18)
    p.text(870, 548, L["fix_t"], 14, GREEN, "bold", anchor="start", step=7)
    for i, line in enumerate(L["fix"]):
        p.text(870, 572 + i * 20, line, 12.5, INK, anchor="start", step=7)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Four tests and the failures each finds: regression, fuzzing, spike, and soak, run against a small label service
# (ch09) or against a Bedrock agent, its action group Lambda handler, its quota, and its conversation history (bk).

LABELS = {
    "ch09_test_types": {
        "title": "Four tests, four kinds of failure: regression, fuzzing, spike, and soak",
        "mode": "ch09",
    },
    "bk_test_types": {
        "title": "Four tests for a Bedrock agent: golden prompts, fuzzed action calls, a spike, and long sessions",
        "mode": "bk",
    },
}
T = dict(size=12.5, color=INK)


def axes(p, x0, y0, w, h, xmax, ymax, xt, yt, xlab, ylab, step):
    """Axes with the origin at (x0, y0); returns a function from data to page coordinates."""
    p.raw(f'<polyline points="{x0},{y0 - h} {x0},{y0} {x0 + w},{y0}" fill="none" stroke="{MUTED}" '
          f'stroke-width="1.6"/>', step)
    for v, lab in xt:
        X = x0 + w * v / xmax
        p.raw(f'<line x1="{X:.1f}" y1="{y0}" x2="{X:.1f}" y2="{y0 + 5}" stroke="{MUTED}" stroke-width="1.4"/>', step)
        p.text(X, y0 + 19, lab, 12, MUTED, anchor="middle", step=step)
    for v, lab in yt:
        Y = y0 - h * v / ymax
        p.raw(f'<line x1="{x0 - 5}" y1="{Y:.1f}" x2="{x0}" y2="{Y:.1f}" stroke="{MUTED}" stroke-width="1.4"/>', step)
        p.text(x0 - 9, Y + 4, lab, 12, MUTED, anchor="end", step=step)
    p.text(x0 + w / 2, y0 + 38, xlab, 12, MUTED, anchor="middle", step=step)
    p.text(x0 - 40, y0 - h - 14, ylab, 12, MUTED, anchor="start", step=step)
    return lambda x, y: (x0 + w * x / xmax, y0 - h * y / ymax)


def line(p, pts, color, step, width=2.6, dash=False):
    d = ' stroke-dasharray="7 5"' if dash else ""
    p.raw(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{color}" '
          f'stroke-width="{width}"{d} stroke-linejoin="round"/>', step)


def draw(name):
    L = LABELS[name]
    bk = L["mode"] == "bk"
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, a regression suite of known cases that all pass. Top right, a fuzzer that "
            "mutates inputs, checks each result, and finds failures that become regression cases. Bottom left, a "
            "spike test with a sudden burst above capacity. Bottom right, a soak test where a slow growth only "
            "shows after hours or many turns.")

    # ---------- 1: regression ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "Regression: repeat known cases on every change", 15, INK, "bold", anchor="start")
    if bk:
        rows = [("Refund 42.50 on order A1B2C3D4", "refunds"), ("Refund 900 on order A1B2C3D4", "asks again"),
                ("Refund with no order number", "asks again"), ("Fuzz finding: an amount of nan", "asks again")]
        notes = ["Rerun when the model, the prompt, a guardrail, or the", "handler changes, and check answers with code.",
                 "Finds a change that breaks known behavior, such as a", "new model version that skips the refund limit."]
        miss = "Misses every request that nobody has written down."
    else:
        rows = [("Ada, quantity 2, total 1000 cents", "label"), ("Lin, quantity 1", "label"),
                ("No name field", "rejected"), ("Issue 112: a field shorter than its length", "rejected")]
        notes = ["4 of 4 pass, so nothing already known has come back.", "",
                 "Finds a fixed bug that returns: regreSSHion was a 2006", "OpenSSH bug reintroduced in October 2020."]
        miss = "Misses every failure that nobody has written a case for."
    p.text(44, 112, "known case", 12.5, MUTED, "bold", anchor="start", step=1)
    p.text(420, 112, "expected", 12.5, MUTED, "bold", anchor="start", step=1)
    for j, (case, want) in enumerate(rows):
        y = 124 + j * 42
        p.rect(30, y, 548, 34, "#ffffff", "#c3cad3", 1.2, rx=6, step=1)
        p.text(44, y + 22, case, **T, anchor="start", step=1)
        p.text(420, y + 22, want, **T, anchor="start", step=1)
        p.icon("check", 550, y + 17, 26, None, None, step=1)
    for k, t in enumerate(notes):
        if t:
            p.text(40, 316 + k * 18 + (8 if k >= 2 else 0), t, **T, anchor="start", step=1)
    p.text(40, 404, miss, 12.5, MUTED, anchor="start", step=1)
    p.badge(1, 562, 80, step=1, color=BLUE)

    # ---------- 2: fuzzing ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "Fuzzing: mutate inputs, check every result" if not bk else
           "Fuzzing: mutate the events the agent sends to Lambda", 15, INK, "bold", anchor="start")
    flow = [("document", "seed event" if bk else "seed inputs"), ("gear", "mutate"),
            ("code", "handler" if bk else "parser"), ("eye", "oracle"), ("bug", "failures")]
    xs = [668, 782, 896, 1010, 1112]
    for j, ((ic, lab), x) in enumerate(zip(flow, xs)):
        p.icon(ic, x, 124, 44, None, None, step=2)
        p.text(x, 162, lab, 12.5, INK, "bold", anchor="middle", step=2)
        if j < len(xs) - 1:
            p.arrow([(x + 28, 124), (xs[j + 1] - 28, 124)], step=2, width=2)
    if bk:
        bars = [("naive handler", 2647 / 3000, "2,647 of 3,000 events fail", RED),
                ("checked handler", 0, "0 of 3,000 events fail", GREEN)]
        fails = ["Approved 1,616 bad requests: a renamed function, a", "repeated parameter, an amount of nan, -1, or 0",
                 "Raised KeyError 815 times, ValueError 155, TypeError 61"]
        back = "Each failing event becomes a golden case"
    else:
        bars = [("random bytes", 0, "0 of 5,000 parse, 1 failure", MUTED),
                ("structure-aware", 2058 / 5000, "2,058 of 5,000 parse, 4 failures", BLUE)]
        fails = ["IndexError: a lone last byte has no length byte", "ZeroDivisionError: a quantity of 0",
                 "Secret in the label: a name of {cfg[api_key]}", "KeyError: a mangled template field"]
        back = "Each failing input joins the regression suite"
    for j, (lab, frac, txt, col) in enumerate(bars):
        y = 192 + j * 34
        p.text(626, y + 15, lab, 12.5, INK, "bold", anchor="start", step=2)
        if frac:
            p.rect(752, y, 170 * frac, 22, col, col, 1, rx=3, step=2)
        p.text(752 + 170 * frac + 10, y + 15, txt, **T, anchor="start", step=2)
    for k, t in enumerate(fails):
        p.text(626, 284 + k * 20, t, **T, anchor="start", step=2)
    p.text(630, 396, back, 12.5, BLUE, "bold", anchor="start", step=3)
    p.arrow([(624, 391), (566, 391)], color=BLUE, step=3, width=2.4)
    p.badge(2, 1132, 80, step=2, color=RED)
    p.badge(3, 948, 391, step=3, color=BLUE)

    # ---------- 4: spike ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "Spike: a sudden burst of traffic" if not bk else "Spike: a sudden burst above the quota",
           15, INK, "bold", anchor="start")
    if bk:
        f = axes(p, 88, 686, 300, 150, 30, 100, [], [], "time", "requests a minute", 4)
        quota = f(0, 40)[1]
        pts = [f(0, 22), f(10, 22), f(10, 92), f(13, 92), f(13, 22), f(30, 22)]
        p.rect(f(10, 0)[0], f(0, 92)[1], f(13, 0)[0] - f(10, 0)[0], quota - f(0, 92)[1], RED, RED, 0, rx=0,
               step=4, opacity=0.18)
        line(p, [(88, quota), (388, quota)], RED, 4, 2, dash=True)
        p.text(f(21, 0)[0], quota - 7, "quota", 12, RED, "bold", anchor="start", step=4)
        line(p, pts, BLUE, 4)
        p.text(f(13.6, 0)[0], f(0, 80)[1], "throttled", 12, RED, "bold", anchor="start", step=4)
        side = ["Throttled calls get", "ThrottlingException; the", "SDK retries with backoff.", "",
                "InvocationThrottles counts", "them in CloudWatch; the", "count depends on the", "SDK's retry settings."]
        foot = ["Finds a missing backoff, retry storms, and a quota", "too small for launch day."]
    else:
        f = axes(p, 88, 686, 300, 150, 30, 400, [(0, "0"), (10, "10"), (20, "20"), (30, "30 s")],
                 [(0, "0"), (200, "200"), (400, "400")], "time", "requests a second", 4)
        cap = f(0, 80)[1]
        line(p, [(88, cap), (388, cap)], RED, 4, 2, dash=True)
        p.text(f(21, 0)[0], cap - 7, "capacity 80", 12, RED, "bold", anchor="start", step=4)
        line(p, [f(0, 40), f(10, 40), f(10, 400), f(12, 400), f(12, 40), f(30, 40)], BLUE, 4)
        side = ["p99 latency: 50 ms", "before, 1,298 ms during", "", "541 of 801 burst", "requests rejected",
                "", "Normal again 2.5 s", "after the burst"]
        foot = ["4 workers at 50 ms a request give a capacity of 80 a second.",
                "Finds where the service sheds load and how fast it recovers."]
    for k, t in enumerate(side):
        if t:
            p.text(436 if not bk else 426, 520 + k * 18, t, **T, anchor="start", step=4)
    for k, t in enumerate(foot):
        p.text(40, 770 + k * 18, t, **T, anchor="start", step=4)
    p.badge(4, 562, 476, step=4, color=ORANGE)

    # ---------- 5: soak ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    if bk:
        p.text(626, 476, "Soak: long sessions resend the whole history", 15, INK, "bold", anchor="start")
        f = axes(p, 680, 686, 280, 150, 30, 16000, [(1, "1"), (10, "10"), (20, "20"), (30, "30")],
                 [(0, "0"), (8000, "8,000"), (16000, "16,000")], "conversation turn", "input tokens a request", 5)
        full = [f(n, 50 + 500 * n) for n in range(1, 31)]
        trim = [f(n, 550 + 500 * min(n - 1, 4)) for n in range(1, 31)]
        line(p, full, RED, 5)
        line(p, trim, GREEN, 5)
        p.text(*f(9, 10500), "full history", 12, RED, "bold", anchor="start", step=5)
        p.text(*f(16, 3700), "last 4 turns", 12, GREEN, "bold", anchor="start", step=5)
        side = ["Turn 1 sends 550 input", "tokens; turn 30 sends", "15,050.", "", "30 turns send 234,000",
                "in all, or 71,500 when", "only the last 4 turns go."]
        foot = ["Converse keeps no history, so the application resends it.",
                "Example: a 400-token system prompt, 150-token questions,", "and 350-token answers."]
        sx = 990
    else:
        p.text(626, 476, "Soak: a steady load for many hours", 15, INK, "bold", anchor="start")
        f = axes(p, 680, 686, 280, 150, 8, 2600, [(0, "0"), (2, "2"), (4, "4"), (6, "6"), (8, "8 h")],
                 [(0, "0"), (1024, "1 GiB"), (2048, "2 GiB")], "hours at 40 requests a second", "memory", 5)
        lim = f(0, 2048)[1]
        line(p, [(680, lim), (960, lim)], RED, 5, 2, dash=True)
        p.text(964, lim + 4, "limit", 12, RED, "bold", anchor="start", step=5)
        oom = (2048 - 300) / 281.25
        line(p, [f(0, 300), f(oom, 2048)], BLUE, 5)
        p.circle(*f(0.5, 441), 6, "#ffffff", BLUE, 2.4, step=5)
        p.icon("cross", *f(oom, 2048), 26, None, None, step=5)
        side = ["Each request keeps 2 KB", "in a cache that never", "evicts.", "",
                "A 30-minute test sees", "441 MiB and passes.", "", "Out of memory at 6.2 h."]
        foot = ["Finds leaks of memory, connections, and disk, and slow", "drift that a short test never reaches."]
        sx = 1004
    for k, t in enumerate(side):
        if t:
            p.text(sx, 520 + k * 18, t, **T, anchor="start", step=5)
    for k, t in enumerate(foot):
        p.text(630, 770 + k * 18 - (18 if len(foot) == 3 else 0), t, **T, anchor="start", step=5)
    p.badge(5, 1132, 476, step=5, color=PURPLE)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

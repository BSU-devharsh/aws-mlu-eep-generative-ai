import os
"""Four rate limiters on the same burst (fixed window, sliding window, token bucket, leaky bucket), each allowing 10
requests a minute, and a quota beside them. The tick marks come from the simulation below, not from a sketch.
One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")
from collections import deque

arrivals = [float(t) for t in range(50, 70)] + [float(t) for t in range(70, 180, 5)]

def fixed_window(ts, limit=10, size=60):
    counts, out = {}, []
    for t in ts:
        w = int(t // size)
        ok = counts.get(w, 0) < limit
        counts[w] = counts.get(w, 0) + ok
        out.append(ok)
    return out

def sliding_log(ts, limit=10, size=60):
    log, out = deque(), []
    for t in ts:
        while log and log[0] <= t - size:
            log.popleft()
        ok = len(log) < limit
        if ok:
            log.append(t)
        out.append(ok)
    return out

def token_bucket(ts, capacity=10, rate=10 / 60):
    tokens, last, out = capacity, 0.0, []
    for t in ts:
        tokens = min(capacity, tokens + (t - last) * rate)
        last = t
        ok = tokens >= 1
        tokens -= ok
        out.append(ok)
    return out

def leaky_bucket(ts, queue_size=10, interval=6.0):
    """Requests wait in a queue that forwards one every `interval` seconds; a full queue refuses."""
    forwarded, out, next_free = [], [], 0.0
    pending = deque()                                  # forward times of requests still waiting
    for t in ts:
        while pending and pending[0] <= t:
            pending.popleft()
        if len(pending) >= queue_size:
            out.append(None)
            continue
        send = max(t, next_free)
        next_free = send + interval
        pending.append(send)
        out.append(send)
    return out

LABELS = {
    "ch10_rate_limiters": "One burst, four limiters at 10 requests a minute, and a quota",
    "bk_rate_limiters": "One burst, four limiters at 10 requests a minute, and a quota in front of Bedrock",
}
QUOTA = {
    "ch10_rate_limiters": ["A quota caps the total per day, week, or month, as in an API Gateway usage plan.",
                           "It stops a slow, steady caller that every per-minute limiter above lets through."],
    "bk_rate_limiters": ["Bedrock adds per-model quotas on tokens per minute and tokens per day, shared by every",
                         "caller in the account and Region; a usage plan quota counts requests, not tokens."],
}
DESC = ("Five numbered lanes on one time axis from 0 to 240 seconds, then a quota panel. Every limiter allows 10 "
        "requests a minute. Step 1, arrivals: 42 requests, a burst of 20 from second 50 to second 69 that crosses "
        "the minute boundary at 60, then one every 5 seconds. Step 2, a fixed window of calendar minutes admits all "
        "20 burst requests, twice the limit in 20 seconds, then refuses everything else until second 120; 30 "
        "admitted in all. Step 3, a sliding window admits 10 of the burst and never more than 10 in any 60 seconds; "
        "22 admitted. Step 4, a token bucket of 10 that refills one token every 6 seconds admits 13 of the burst and "
        "then about one request every 6 seconds; 30 admitted. Step 5, a leaky bucket queues up to 10 requests and "
        "forwards one every 6 seconds, so its output is smooth but queued requests wait up to 60 seconds; 31 "
        "forwarded. Step 6, a quota panel. ")
TAIL = {"ch10_rate_limiters": "A quota caps the total per day, week, or month and stops a slow, steady caller that the per-minute limiters let through.",
        "bk_rate_limiters": "Bedrock adds per-model quotas on tokens per minute and tokens per day, shared by every caller in the account and Region, while a usage plan quota counts requests."}


def draw(name):
    p = Fig(1180, 622, LABELS[name], DESC + TAIL[name])
    x0, x1, T = 250, 1150, 240.0
    X = lambda t: x0 + (x1 - x0) * t / T
    a = arrivals
    lanes = [
        (1, "Arrivals", INK, [(t, "in") for t in a], "42 requests: a burst of 20 across second 60, then one every 5 s"),
        (2, "Fixed window", ORANGE, [(t, "ok" if ok else "no") for t, ok in zip(a, fixed_window(a))],
         "all 20 of the burst pass: twice the limit in 20 s; 30 admitted"),
        (3, "Sliding window", BLUE, [(t, "ok" if ok else "no") for t, ok in zip(a, sliding_log(a))],
         "never more than 10 in any 60 s; 22 admitted"),
        (4, "Token bucket", GREEN, [(t, "ok" if ok else "no") for t, ok in zip(a, token_bucket(a))],
         "a burst of 13, then about one every 6 s; 30 admitted"),
        (5, "Leaky bucket", PURPLE, [(f, "out") if f is not None else (t, "no") for t, f in zip(a, leaky_bucket(a))],
         "forwards one every 6 s; queued requests wait up to 60 s; 31 forwarded"),
    ]
    y = 60
    for k in range(0, 241, 30):
        p.text(X(k), y + 6, f"{k} s", 12, MUTED)
    for st, title, c, marks, note in lanes:
        y += 74
        p.text(18, y + 4, title, 15, c, "bold", anchor="start", step=st)
        p.rect(x0, y - 1, x1 - x0, 2, "#c9d0d8", "#c9d0d8", 0.5, rx=0, step=st)
        if title == "Fixed window":
            for b in (60, 120):
                p.rect(X(b) - 1, y - 22, 2, 30, MUTED, MUTED, 0.5, rx=0, step=st)
        for t, kind in marks:
            col = {"in": INK, "ok": GREEN, "out": PURPLE, "no": RED}[kind]
            h = 9 if kind == "no" else 16
            p.rect(X(t) - 1.6, y - h, 3.2, h, col, col, 0.5, rx=1, step=st)
        p.text(x0, y + 24, note, 13, INK, anchor="start", step=st)
        p.badge(st, 196, y - 2, step=st, color=c if c != INK else BLUE)
    p.text(x0 + 560, y + 50, "tall green or purple: passed; short red: refused", 12.5, MUTED, anchor="start")
    y6 = y + 70
    p.rect(18, y6, 1144, 88, "#fbfbfd", MUTED, 2, rx=12, step=6)
    p.icon("hourglass", 56, y6 + 44, 44, step=6)
    p.text(96, y6 + 34, QUOTA[name][0], 14, INK, "bold", anchor="start", step=6)
    p.text(96, y6 + 60, QUOTA[name][1], 14, INK, anchor="start", step=6)
    p.badge(6, 1136, y6 + 26, step=6)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

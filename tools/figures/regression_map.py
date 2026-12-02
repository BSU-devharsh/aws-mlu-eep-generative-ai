import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Regression models on synthetic incident data: least squares with one feature and many, how ridge, lasso, and
# elastic net reshape correlated coefficients, polynomial fits, logistic regression, and poisoning with TRIM.
import numpy as np

LABELS = {
    "ch17_regression_map": "Regression models in security: what each fits, what each penalty does, and how they fail",
    "bk_regression_map": "Regression models at a glance: least squares, penalties, polynomials, and logistic regression",
}
GRAY = "#9aa5b1"

# ---- the same data as the chapter's demo (seed 11, same draw order) ----
rng = np.random.default_rng(11)
n = 200
detect = rng.normal(0, 1, n); contain = detect + rng.normal(0, 0.1, n)
records = rng.normal(0, 1, n); mfa = rng.normal(0, 1, n); noise = rng.normal(0, 1, (n, 4))
X = np.column_stack([detect, contain, records, mfa, noise]); X = (X - X.mean(0)) / X.std(0)
y = 2 * X[:, 0] + 2 * X[:, 1] + 5 * X[:, 2] - 3 * X[:, 3] + rng.normal(0, 2, n); yc = y - y.mean()
ols = lambda A, b: np.linalg.lstsq(A, b, rcond=None)[0]
w1, w = ols(X[:, [2]], yc), ols(X, yc)


def enet(alpha, rho):
    wv = np.zeros(8)
    for _ in range(500):
        for j in range(8):
            z = X[:, j] @ (yc - X @ wv + X[:, j] * wv[j]) / n
            wv[j] = np.sign(z) * max(abs(z) - alpha * rho, 0) / (1 + alpha * (1 - rho))
    return wv


COEF = [("least squares", "no penalty", w), ("ridge", "L2: sum of w squared",
                                              np.linalg.solve(X.T @ X + 100 * np.eye(8), X.T @ yc)),
        ("lasso", "L1: sum of |w|", enet(0.5, 1.0)), ("elastic net", "half L1, half L2", enet(0.5, 0.5))]
xs = np.sort(rng.uniform(-2, 2, 20)); xt = rng.uniform(-2, 2, 500)
f = lambda x: 1 + 2 * x - 1.5 * x ** 2
ys = f(xs) + rng.normal(0, 1, 20); _ = f(xt) + rng.normal(0, 1, 500)
V = lambda x, d: np.vander(x, d + 1, increasing=True)
fit = lambda d: np.linalg.solve(V(xs, d).T @ V(xs, d), V(xs, d).T @ ys)
m = 400
links, mismatch, age = rng.normal(0, 1, m), rng.integers(0, 2, m), rng.normal(0, 1, m)
Z = np.column_stack([np.ones(m), links, mismatch, age])
lab = (rng.random(m) < 1 / (1 + np.exp(-Z @ np.array([-1.0, 1.5, 2.0, -1.0])))).astype(float)
beta = np.zeros(4)
for _ in range(25):
    p = 1 / (1 + np.exp(-Z @ beta))
    beta += np.linalg.solve(Z.T @ (Z * (p * (1 - p))[:, None]), Z.T @ (lab - p))
xc = rng.uniform(0, 10, 92); yclean = 3 * xc + 5 + rng.normal(0, 2, 92)
xp = rng.uniform(9, 10, 8); yp = rng.uniform(-30, -20, 8)
xa, ya = np.r_[xc, xp], np.r_[yclean, yp]
D = lambda x: np.column_stack([np.ones(len(x)), x])
keep = np.arange(100)
for _ in range(20):
    th = ols(D(xa[keep]), ya[keep]); keep = np.argsort((ya - D(xa) @ th) ** 2)[:92]
pois = ols(D(xa), ya)


def frame(p, x0, y0, w_, h_, xr, yr, xl, yl, step):
    p.raw(f'<line x1="{x0}" y1="{y0 + h_}" x2="{x0 + w_}" y2="{y0 + h_}" stroke="{MUTED}" stroke-width="1.4"/>'
          f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0 + h_}" stroke="{MUTED}" stroke-width="1.4"/>', step)
    p.text(x0 + w_ / 2, y0 + h_ + 18, xl, 11.5, MUTED, step=step)
    p.raw(f'<text x="{x0 - 10}" y="{y0 + h_ / 2}" font-family="{FONT}" font-size="11.5" fill="{MUTED}" '
          f'text-anchor="middle" transform="rotate(-90 {x0 - 10} {y0 + h_ / 2})">{yl}</text>', step)
    return lambda x, yv: (x0 + (x - xr[0]) / (xr[1] - xr[0]) * w_, y0 + h_ - (yv - yr[0]) / (yr[1] - yr[0]) * h_)


def dots(p, T, xv, yv, col, r=2.4, step=None, op=0.55):
    p.raw("".join(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r}" fill="{col}" fill-opacity="{op}"/>'
                  for a, b in (T(u, v) for u, v in zip(xv, yv))), step)


def path(p, T, xv, yv, col, step, dash=False, width=2.4, yr=None):
    segs, cur = [], []
    for u, v in zip(xv, yv):
        if yr and not (yr[0] <= v <= yr[1]):
            if len(cur) > 1: segs.append(cur)
            cur = []; continue
        cur.append(T(u, v))
    if len(cur) > 1: segs.append(cur)
    d = ' stroke-dasharray="6 4"' if dash else ""
    for s in segs:
        p.raw(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in s)}" fill="none" stroke="{col}" '
              f'stroke-width="{width}"{d}/>', step)


def draw(name):
    p = Fig(1180, 800, LABELS[name],
            "Four panels on synthetic incident data. Top left, a simple regression on records exposed reaches R "
            "squared 0.57 and a multiple regression on 8 features reaches 0.94. Top right, the coefficients of "
            "least squares, ridge, lasso, and elastic net for 8 features, where ridge splits two near-duplicate "
            "features evenly, lasso keeps one and zeroes five, and elastic net keeps both and zeroes three. Bottom "
            "left, on 20 points a degree-2 polynomial follows the true curve while degree 9 swings wildly. Bottom "
            "right, logistic regression keeps probabilities between 0 and 1, and 8 poisoned points drag a "
            "least-squares slope from 2.93 to 0.58 while TRIM recovers 2.93.")

    # ---------- 1: least squares ----------
    p.rect(18, 52, 560, 350, "#ffffff", INK, 2, rx=12)
    p.text(36, 80, "Least squares: one feature, then many", 15, INK, "bold", anchor="start")
    T = frame(p, 66, 130, 210, 200, (-3, 3), (-25, 25), "records exposed (scaled)", "incident cost", 1)
    dots(p, T, X[:, 2], yc, BLUE, step=1)
    path(p, T, np.array([-3, 3]), w1[0] * np.array([-3, 3]), ORANGE, 1, width=2.6, yr=(-25, 25))
    p.text(171, 112, "simple: records only", 13, BLUE, "bold", step=1)
    p.text(171, 376, f"slope {w1[0]:.2f}, R² 0.57", 12.5, INK, step=1)
    T = frame(p, 336, 130, 210, 200, (-25, 25), (-25, 25), "predicted cost", "actual cost", 1)
    dots(p, T, X @ w, yc, PURPLE, step=1)
    path(p, T, np.array([-25, 25]), np.array([-25, 25]), ORANGE, 1, width=2.6)
    p.text(441, 112, "multiple: 8 features", 13, PURPLE, "bold", step=1)
    p.text(441, 376, "R² 0.94 on the same costs", 12.5, INK, step=1)
    p.badge(1, 552, 76, step=1)

    # ---------- 2: penalties ----------
    p.rect(596, 52, 566, 350, "#f7f9fb", MUTED, 2, rx=12)
    p.text(614, 80, "Penalties reshape the coefficients", 15, INK, "bold", anchor="start")
    p.text(1110, 80, "blue positive, red negative", 12, MUTED, anchor="end", step=2)
    cols = ["detect", "contain", "records", "mfa", "n1", "n2", "n3", "n4"]
    cx = [776 + k * 50 for k in range(8)]
    for k, c in enumerate(cols):
        p.text(cx[k], 112, c, 11.5, MUTED, "bold", step=2)
    for r, (meth, pen, v) in enumerate(COEF):
        yy = 146 + r * 56
        p.text(614, yy - 3, meth, 13, INK, "bold", anchor="start", step=2)
        p.text(614, yy + 14, pen, 11, MUTED, anchor="start", step=2)
        for k in range(8):
            if abs(v[k]) < 1e-12:
                p.text(cx[k], yy + 5, "0", 13, GRAY, "bold", step=2)
            else:
                col = BLUE if v[k] > 0 else RED
                p.circle(cx[k], yy, 3 + 3.2 * abs(v[k]), col, col, 1, step=2, opacity=0.8)
    p.text(879, 362, "Ridge splits the near-duplicates detect and contain; lasso keeps", 12, INK, step=2)
    p.text(879, 381, "one and zeroes five; elastic net keeps both and zeroes three.", 12, INK, step=2)
    p.badge(2, 1136, 76, step=2)

    # ---------- 3: polynomial ----------
    p.rect(18, 420, 560, 362, "#f7f9fb", MUTED, 2, rx=12)
    p.text(36, 448, "Polynomial regression is linear in its coefficients", 15, INK, "bold", anchor="start")
    yr = (-11, 5)
    T = frame(p, 66, 470, 330, 220, (-2.1, 2.1), yr, "x", "y", 3)
    g = np.linspace(-2.05, 2.05, 300)
    path(p, T, g, f(g), GRAY, 3, dash=True, width=2)
    path(p, T, g, V(g, 9) @ fit(9), RED, 3, width=2.4, yr=yr)
    path(p, T, g, V(g, 2) @ fit(2), GREEN, 3, width=2.8, yr=yr)
    dots(p, T, xs, ys, INK, r=3.4, step=3, op=0.9)
    leg = [(GRAY, "true curve, degree 2"), (GREEN, "degree 2 fit: test RMSE 1.05"),
           (RED, "degree 9 fit: test RMSE 11.77")]
    for i, (c, t) in enumerate(leg):
        p.raw(f'<line x1="414" y1="{514 + i * 34}" x2="440" y2="{514 + i * 34}" stroke="{c}" stroke-width="3"/>', 3)
        p.text(414, 534 + i * 34, t, 11.5, INK, anchor="start", step=3)
    p.text(414, 640, "x and x² are two", 12, INK, anchor="start", step=3)
    p.text(414, 658, "more columns, so", 12, INK, anchor="start", step=3)
    p.text(414, 676, "least squares applies", 12, INK, anchor="start", step=3)
    p.text(36, 748, "Degree 9 fits the 20 points better (RMSE 0.73) but new points far worse;", 12.5, INK,
           anchor="start", step=3)
    p.text(36, 768, "a ridge penalty of 1 cuts its test RMSE to 4.51.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 552, 444, step=3)

    # ---------- 4: logistic and poisoning ----------
    p.rect(596, 420, 566, 362, "#ffffff", INK, 2, rx=12)
    p.text(614, 448, "Logistic regression classifies; poisoning bends a line", 15, INK, "bold", anchor="start")
    s = Z @ beta
    T = frame(p, 640, 490, 210, 190, (-5, 6), (-0.08, 1.08), "linear score", "P(phishing)", 4)
    sub = np.arange(0, m, 5)
    dots(p, T, s[sub], lab[sub], BLUE, r=2.6, step=4)
    g = np.linspace(-5, 6, 200)
    path(p, T, g, 1 / (1 + np.exp(-g)), ORANGE, 4, width=2.8)
    p.text(745, 476, "logistic regression", 13, ORANGE, "bold", step=4)
    p.text(745, 722, "probabilities stay in (0, 1)", 12, INK, step=4)
    p.text(745, 740, f"mismatch: odds × {np.exp(beta[2]):.1f}", 12, INK, step=4)
    T = frame(p, 914, 490, 220, 190, (0, 10.5), (-32, 40), "x", "y", 4)
    dots(p, T, xc, yclean, BLUE, r=2.6, step=4)
    dots(p, T, xp, yp, RED, r=3.6, step=4, op=0.95)
    path(p, T, np.array([0, 10.5]), D(np.array([0, 10.5])) @ pois, RED, 4, dash=True, width=2.4)
    path(p, T, np.array([0, 10.5]), D(np.array([0, 10.5])) @ th, GREEN, 4, width=2.6)
    p.text(1024, 476, "8% poisoned points", 13, RED, "bold", step=4)
    p.text(1024, 722, f"least squares: slope {pois[1]:.2f}", 12, RED, "bold", step=4)
    p.text(1024, 740, f"TRIM: slope {th[1]:.2f}, true 3", 12, GREEN, "bold", step=4)
    p.text(879, 768, "TRIM refits on the points with the smallest residuals and drops all 8.", 12, INK, step=4)
    p.badge(4, 1136, 444, step=4)
    p.save(OUT + name)


if __name__ == "__main__":
    for nme in LABELS:
        draw(nme)
    print("ok", round(w1[0], 2), round(pois[1], 2), round(th[1], 2))

import os
"""Finding poison at scale: a tight, unusual cluster in embedding space, two detectors in activation space, why a
spot check and random deletion fail, and the limits. Numbers come from the chapter's seeded demo; the scatter in
Step 2 is a sketch. One figure for the textbook, one for the Bedrock book."""
import sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_poison_scale": "Finding poison at scale: tight clusters and outliers, not spot checks or random deletion",
    "bk_poison_scale": "Finding poison in a Bedrock customization or RAG corpus: clusters, not spot checks",
}
DESC = ("Six numbered panels. Step 1, poison hides in averages: 50 poisoned samples among 10,050, or 0.5 percent, "
        "leave clean accuracy at 0.995 while the trigger works 76 percent of the time. Step 2, a sketch of embedding "
        "space: ordinary documents spread across topics, while 100 templated poison documents and 40 copies of a "
        "cookie banner form two tight clusters; flagging documents whose 10th nearest neighbor is closer than a "
        "quarter of the median distance, 1.48 against 5.93, flags 140 documents, all 100 poison and all 40 banner "
        "copies and no ordinary documents, so a reviewer checks 2 clusters instead of 20,140 documents. Step 3, "
        "in activation space, activation clustering with 2-means splits the clean class 47 to 53 percent, above its "
        "35 percent cut, and misses all 50 poisoned samples when they are 1 percent of the class, while a spectral "
        "signature puts 47 of the 50 in its top 75 scores. Step 4, a random review sample probably misses the poison: "
        "with 100 poison documents in 20,140, a sample of 100 contains one only 39 percent of the time and a sample "
        "of 500 92 percent; with 20, the chances are 9.5 and 39.5 percent, and finding one is not finding all. Step "
        "5, deleting 20 percent at random removed 1,995 samples but only 13 poisoned ones, and the backdoor still "
        "worked 74 percent of the time, while removing the spectral signature's 75 removed 47 poisoned samples and "
        "cut the backdoor to 4 percent at clean accuracy 0.998. Step 6, limits: adaptive attacks can suppress the "
        "separation, clean-label poison can sit inside the class, and benign duplicates look tight too, so a person "
        "reviews each flagged cluster, and provenance and hashes still come first.")


def panel(p, x, y, w, h, st, c, ic, title):
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=st)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=st)
    p.icon(ic, x + 32, y + 42, 38, step=st)
    p.text(x + 60, y + 48, title, 15.5, c, "bold", anchor="start", step=st)
    p.badge(st, x + w - 22, y + 26, step=st, color=c)


def lines(p, x, y, rows, st, size=13.5, gap=21):
    for t in rows:
        bold = t.startswith("*")
        p.text(x, y, t.lstrip("*"), size, INK, "bold" if bold else "normal", anchor="start", step=st)
        y += gap
    return y


def hbar(p, x, y, frac, label, st, color, width=190):
    p.rect(x, y - 12, width, 16, "#eef1f4", "#eef1f4", 0.5, rx=3, step=st)
    p.rect(x, y - 12, max(width * frac, 3), 16, color, color, 0.5, rx=3, step=st)
    p.text(x + width + 10, y + 1, label, 13, INK, anchor="start", step=st)


def draw(name):
    p = Fig(1180, 800, LABELS[name], DESC)
    w, gap = 370, 17
    X = [18 + k * (w + gap) for k in range(3)]
    y1, y2, h = 52, 420, 350

    # 1 averages
    panel(p, X[0], y1, w, h, 1, RED, "bug", "Poison hides in averages")
    lines(p, X[0] + 16, y1 + 92, ["50 poisoned samples in 10,050", "(0.5 percent), trigger added,", "labeled as the target class"], 1)
    p.rect(X[0] + 16, y1 + 166, w - 32, 34, "#fdecec", RED, 1.2, rx=6, step=1)
    p.text(X[0] + 28, y1 + 188, "clean accuracy 0.995", 13.5, INK, anchor="start", step=1)
    p.rect(X[0] + 16, y1 + 210, w - 32, 34, "#fdecec", RED, 1.2, rx=6, step=1)
    p.text(X[0] + 28, y1 + 232, "trigger works 76% of the time", 13.5, INK, "bold", anchor="start", step=1)
    lines(p, X[0] + 16, y1 + 282, ["A routine evaluation passes, so", "detection has to look at the data"], 1, size=13)

    # 2 embedding sketch
    panel(p, X[1], y1, w, h, 2, ORANGE, "search", "A tight, unusual cluster")
    rnd = random.Random(3)
    bx, by, bw, bh = X[1] + 16, y1 + 76, w - 32, 150
    p.rect(bx, by, bw, bh, "#fbfbfd", "#d6dbe1", 1, rx=6, step=2)
    for cx, cy in ((60, 45), (165, 95), (235, 45), (300, 118)):
        for _ in range(30):
            px = bx + cx + rnd.gauss(0, 16); py = by + cy + rnd.gauss(0, 12)
            if bx + 6 < px < bx + bw - 6 and by + 6 < py < by + bh - 6:
                p.circle(px, py, 2.6, "#9aa5b1", "#9aa5b1", 0.5, step=2)
    for _ in range(14):
        p.circle(bx + 316 + rnd.gauss(0, 2.2), by + 36 + rnd.gauss(0, 2.2), 2.8, RED, RED, 0.5, step=2)
    for _ in range(8):
        p.circle(bx + 26 + rnd.gauss(0, 1.6), by + 128 + rnd.gauss(0, 1.6), 2.8, BLUE, BLUE, 0.5, step=2)
    p.text(bx + 330, by + 62, "poison", 12, RED, "bold", anchor="end", step=2)
    p.text(bx + 40, by + 132, "banner copies", 12, BLUE, "bold", anchor="start", step=2)
    lines(p, X[1] + 16, y1 + 252, ["Flag documents whose 10th neighbor is", "much closer than usual: 140 flagged,",
                                   "*100 poison, 40 banner copies, 0 others;", "*review 2 clusters, not 20,140 documents"],
          2, size=13, gap=20)

    # 3 activation detectors
    panel(p, X[2], y1, w, h, 3, PURPLE, "nodes", "Activation space: two detectors")
    lines(p, X[2] + 16, y1 + 92, ["Class-1 activations; poison is 1 percent", "of the class"], 3, size=13)
    p.text(X[2] + 16, y1 + 150, "Activation clustering, 2-means", 13.5, PURPLE, "bold", anchor="start", step=3)
    lines(p, X[2] + 16, y1 + 174, ["splits clean data 47 to 53 percent, above", "its 35 percent cut: 0 of 50 found"], 3, size=13, gap=19)
    p.text(X[2] + 16, y1 + 236, "Spectral signature, top 75 scores", 13.5, PURPLE, "bold", anchor="start", step=3)
    lines(p, X[2] + 16, y1 + 260, ["47 of 50 found"], 3, size=13)
    lines(p, X[2] + 16, y1 + 306, ["Know what each method assumes"], 3, size=13)

    # 4 spot check
    panel(p, X[0], y2, w, h, 4, BLUE, "checklist", "A spot check probably misses")
    p.text(X[0] + 16, y2 + 90, "Chance a random sample holds any poison", 13.5, INK, "bold", anchor="start", step=4)
    p.text(X[0] + 16, y2 + 120, "100 poison in 20,140", 13, MUTED, anchor="start", step=4)
    hbar(p, X[0] + 16, y2 + 146, 0.393, "sample 100: 39%", 4, BLUE, 150)
    hbar(p, X[0] + 16, y2 + 172, 0.920, "sample 500: 92%", 4, BLUE, 150)
    p.text(X[0] + 16, y2 + 206, "20 poison in 20,140", 13, MUTED, anchor="start", step=4)
    hbar(p, X[0] + 16, y2 + 232, 0.095, "sample 100: 9.5%", 4, BLUE, 150)
    hbar(p, X[0] + 16, y2 + 258, 0.395, "sample 500: 39.5%", 4, BLUE, 150)
    lines(p, X[0] + 16, y2 + 300, ["Finding one is not finding all, and", "clean-label poison looks correct"], 4, size=13, gap=19)

    # 5 deletion
    panel(p, X[1], y2, w, h, 5, GREEN, "gear", "Random deletion keeps it")
    p.text(X[1] + 16, y2 + 90, "Retrain after removing data", 13.5, INK, "bold", anchor="start", step=5)
    p.rect(X[1] + 16, y2 + 108, w - 32, 82, "#fdecec", RED, 1.2, rx=6, step=5)
    lines(p, X[1] + 28, y2 + 132, ["*Random 20 percent: 1,995 removed,", "13 of them poison; backdoor 74%"], 5, size=13, gap=20)
    p.text(X[1] + 28, y2 + 176, "clean accuracy 0.996", 13, MUTED, anchor="start", step=5)
    p.rect(X[1] + 16, y2 + 204, w - 32, 82, "#eaf6ec", GREEN, 1.2, rx=6, step=5)
    lines(p, X[1] + 28, y2 + 228, ["*Spectral top 75: 75 removed,", "47 of them poison; backdoor 4%"], 5, size=13, gap=20)
    p.text(X[1] + 28, y2 + 272, "clean accuracy 0.998", 13, MUTED, anchor="start", step=5)
    lines(p, X[1] + 16, y2 + 318, ["Remove what the evidence points to"], 5, size=13)

    # 6 limits
    panel(p, X[2], y2, w, h, 6, INK, "warning", "Limits")
    lines(p, X[2] + 16, y2 + 92, ["*Adaptive attacks can suppress the", "*separation (Qi and colleagues, 2023)",
                                  "", "Clean-label poison can sit inside", "the class it attacks", "",
                                  "Benign duplicates look tight too:", "a person reviews each cluster", "",
                                  "Provenance and hashes come first"], 6, size=13, gap=20)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

import os
"""Tokens, not letters; classic text normalization; and a finite context window. The token pieces and stems come
from running tiktoken 0.14.0 and NLTK 3.10.4. One figure for the textbook, one for the Bedrock book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_tokens_window": "Tokens, not letters: tokenization, text normalization, and a finite context window",
    "bk_tokens_window": "Tokens, not letters, and a finite context window in a Bedrock application",
}
API = {"ch17_tokens_window": "A hosted API rejects it with an error",
       "bk_tokens_window": "Bedrock rejects it: ValidationException"}
DESC = ("Six numbered panels. Step 1, the question How many r letters are in strawberry? becomes 8 tokens, and "
        "strawberry after a space is a single token, so the model sees token IDs, not letters; on its own, "
        "strawberry splits into st, raw, and berry in the o200k_base encoding. Step 2, the reliable count comes from "
        "code or a tool: 'strawberry'.count('r') returns 3. Step 3, classic stop-word removal turns The attachment is "
        "not malicious into attachment malicious, because the scikit-learn list of 318 words includes not and never. "
        "Step 4, stemming cuts suffixes by rule: caring becomes care with Porter and car with Lancaster, university "
        "and universe both become univers, while a lemmatizer maps caring as a verb to care and better as an "
        "adjective to good. Step 5, a chat longer than the context window: ")
DESC_T = {"ch17_tokens_window": "a hosted API rejects it with an error, ",
          "bk_tokens_window": "Bedrock rejects it with a ValidationException, "}
DESC2 = ("an application that drops the oldest messages loses the system rule, and one that pins the system prompt and "
         "trims the oldest turns keeps it. Step 6, where things are lost: catastrophic forgetting and model collapse "
         "happen in training and change the weights, while the context limit happens at inference and changes "
         "nothing in the model.")


def panel(p, x, y, w, h, st, c, ic, title):
    p.rect(x, y, w, h, "#ffffff", c, 2.2, rx=12, step=st)
    p.rect(x, y, w, 8, c, c, 1, rx=4, step=st)
    p.icon(ic, x + 32, y + 42, 38, step=st)
    p.text(x + 60, y + 48, title, 15.5, c, "bold", anchor="start", step=st)
    p.badge(st, x + w - 22, y + 26, step=st, color=c)


def chips(p, x, y, pieces, st, color, fill):
    for t in pieces:
        w = text_width(t, 13.5) + 14
        p.rect(x, y - 17, w, 25, fill, color, 1.4, rx=6, step=st)
        p.text(x + 7, y, t, 13.5, INK, anchor="start", step=st)
        x += w + 6
    return x


def draw(name):
    p = Fig(1180, 740, LABELS[name], DESC + DESC_T[name] + DESC2)
    w, gap = 370, 17
    X = [18 + k * (w + gap) for k in range(3)]
    y1, y2, h = 52, 392, 318
    # 1 tokens
    panel(p, X[0], y1, w, h, 1, BLUE, "code", "Text becomes tokens")
    p.text(X[0] + 16, y1 + 92, "How many r letters are in strawberry?", 13.5, INK, anchor="start", step=1)
    xx = chips(p, X[0] + 16, y1 + 130, ["How", " many", " r", " letters"], 1, BLUE, "#e8f0fb")
    chips(p, X[0] + 16, y1 + 164, [" are", " in", " strawberry", "?"], 1, BLUE, "#e8f0fb")
    p.text(X[0] + 16, y1 + 206, "8 tokens; strawberry with its space is 1", 13.5, INK, "bold", anchor="start", step=1)
    p.text(X[0] + 16, y1 + 240, "alone, o200k_base splits it:", 13.5, INK, anchor="start", step=1)
    chips(p, X[0] + 16, y1 + 276, ["st", "raw", "berry"], 1, BLUE, "#e8f0fb")
    # 2 count in code
    panel(p, X[1], y1, w, h, 2, GREEN, "checklist", "Count letters in code")
    for j, t in enumerate(["The model never sees the letters", "inside a token, so it must recall", "the spelling it learned.",
                           "", "A tool or code counts exactly:"]):
        p.text(X[1] + 16, y1 + 92 + j * 21, t, 13.5, INK, anchor="start", step=2)
    p.rect(X[1] + 16, y1 + 206, w - 32, 34, "#1f2933", "#1f2933", 1, rx=6, step=2)
    p.text(X[1] + 28, y1 + 228, ">>> 'strawberry'.count('r')", 13.5, "#e6edf3", anchor="start", step=2)
    p.text(X[1] + 28, y1 + 270, "3", 15, GREEN, "bold", anchor="start", step=2)
    p.text(X[1] + 50, y1 + 270, "every time", 13.5, INK, anchor="start", step=2)
    # 3 stop words
    panel(p, X[2], y1, w, h, 3, ORANGE, "warning", "Stop words can carry meaning")
    p.text(X[2] + 16, y1 + 92, "The attachment is not malicious", 13.5, INK, anchor="start", step=3)
    p.text(X[2] + 16, y1 + 124, "remove scikit-learn's 318 stop words:", 13.5, MUTED, anchor="start", step=3)
    chips(p, X[2] + 16, y1 + 162, ["attachment", "malicious"], 3, RED, "#fdecea")
    for j, t in enumerate(["not and never are on the list, so", "the label flips. Fine for a spam", "bag of words, wrong before an",
                           "LLM, which needs every token"]):
        p.text(X[2] + 16, y1 + 206 + j * 21, t, 13.5, INK, anchor="start", step=3)
    # 4 stemming vs lemmas
    panel(p, X[0], y2, w, h, 4, PURPLE, "gear", "Stems versus lemmas")
    rows = [("word", "Porter", "Lancaster", "lemma"), ("caring", "care", "car", "care (verb)"),
            ("university", "univers", "univers", "university"), ("universe", "univers", "univers", "universe"),
            ("better", "better", "bet", "good (adj.)")]
    cx = [16, 108, 186, 270]
    for j, r in enumerate(rows):
        for k, t in enumerate(r):
            red = (j in (1, 4) and k == 2) or (j in (2, 3) and k in (1, 2))
            p.text(X[0] + cx[k], y2 + 92 + j * 26, t, 13.5, RED if red else (PURPLE if j == 0 else INK),
                   "bold" if j == 0 or red else "normal", anchor="start", step=4)
    p.text(X[0] + 16, y2 + 240, "Stemmers cut by rule and can", 13.5, INK, anchor="start", step=4)
    p.text(X[0] + 16, y2 + 261, "merge words; a lemmatizer uses", 13.5, INK, anchor="start", step=4)
    p.text(X[0] + 16, y2 + 282, "a dictionary and the part of speech", 13.5, INK, anchor="start", step=4)
    # 5 context window
    panel(p, X[1], y2, w, h, 5, BLUE, "document", "Past the context window")
    bx, by = X[1] + 16, y2 + 82
    segs = [("rule", 44, ORANGE)] + [(f"t{i}", 30, "#9aa5b1") for i in range(1, 9)]
    x = bx
    for lab, sw, c in segs:
        p.rect(x, by, sw - 3, 24, c, c, 1, rx=3, step=5)
        p.text(x + (sw - 3) / 2, by + 16, lab, 11.5, "#ffffff", "bold", step=5)
        x += sw
    wx = bx + 104 - 1.5                                   # the oldest-first trim keeps t3 to t8, as in the demo
    p.rect(wx - 3, by - 6, x - wx + 3, 36, "none", RED, 2, rx=4, dash=True, step=5)
    p.text(wx, by + 48, "window: 120 tokens; chat: 154", 12.5, RED, anchor="start", step=5)
    outs = [(API[name], INK), ("Drop oldest messages: rule lost", RED), ("Pin the system prompt: rule kept", GREEN)]
    for j, (t, c) in enumerate(outs):
        p.text(bx, y2 + 176 + j * 34, t, 13.5, c, "bold", anchor="start", step=5)
    p.text(bx, y2 + 284, "Count tokens before you send", 13.5, INK, anchor="start", step=5)
    # 6 training vs inference
    panel(p, X[2], y2, w, h, 6, GREEN, "clock", "Where things are lost")
    items = [("Training time", ORANGE, ["catastrophic forgetting: new", "fine-tuning overwrites old skills",
                                         "model collapse: training on model", "output loses the rare cases first"]),
             ("Inference time", BLUE, ["the context limit: text outside", "the window is never read; the", "weights do not change"])]
    yy = y2 + 92
    for title, c, lines in items:
        p.text(X[2] + 16, yy, title, 14, c, "bold", anchor="start", step=6)
        yy += 22
        for t in lines:
            p.text(X[2] + 16, yy, t, 13.5, INK, anchor="start", step=6)
            yy += 20
        yy += 12
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

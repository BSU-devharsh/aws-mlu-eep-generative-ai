import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# Vector databases: what they store and answer, how HNSW trades recall for speed, why hybrid search adds keywords,
# and why embeddings need the protection of their documents (ch17) or how a Bedrock knowledge base applies it (bk).

LABELS = {
    "ch17_vectordb": {
        "title": "Vector databases: nearest neighbors fast, keywords alongside, and embeddings that leak their text",
        "d_mode": "protect",
    },
    "bk_vectordb": {
        "title": "Vector stores behind a Bedrock knowledge base: HNSW, hybrid search, and embeddings that leak",
        "d_mode": "bedrock",
    },
}


def draw(name):
    L = LABELS[name]
    p = Fig(1180, 840, L["title"],
            "Four panels. Top left, a vector database stores embeddings of document chunks and returns the nearest "
            "ones to a query embedding, while joins, graph traversal, and exact keyword match belong to other "
            "stores. Top right, an HNSW index descends from sparse upper layers to the full bottom layer, and "
            "searching wider raises recall. Bottom left, keyword and dense rankings fused by reciprocal rank fusion. "
            "Bottom right, why embeddings need the same protection as their documents.")
    # ---------- A: what it does ----------
    p.rect(18, 52, 572, 380, "#f7f9fb", "#52606d", 2, rx=12)
    p.text(36, 80, "What a vector database does", 15, INK, "bold", anchor="start")
    p.icon("document", 80, 140, 46, "chunks", step=1)
    p.icon("chip", 250, 140, 46, "embedding model", step=1)
    p.icon("database", 460, 140, 50, "vector index", step=1)
    p.arrow([(108, 140), (222, 140)], None, BLUE, step=1)
    p.arrow([(278, 140), (430, 140)], "one vector per chunk", BLUE, step=1)
    p.icon("user-laptop", 80, 262, 46, "question", step=2)
    p.arrow([(108, 262), (222, 262)], None, GREEN, step=2)
    p.icon("chip", 250, 262, 46, "same model", step=2)
    p.arrow([(276, 246), (436, 164)], None, GREEN, step=2)
    p.text(372, 226, "nearest 10, fast", 12, GREEN, "bold", anchor="start", step=2)
    p.text(40, 338, "Its job: store embeddings and find the most similar ones", 12.5, INK, "bold", anchor="start",
           step=2)
    p.text(40, 360, "quickly, with approximate nearest neighbor search.", 12.5, INK, "bold", anchor="start", step=2)
    p.text(40, 386, "Joins belong to a relational database, graph traversal to a graph", 12.5, INK, anchor="start",
           step=2)
    p.text(40, 404, "store, and exact keyword match to a search engine.", 12.5, INK, anchor="start", step=2)
    p.badge(1, 36, 112, step=1, color=BLUE)
    p.badge(2, 36, 234, step=2, color=GREEN)

    # ---------- B: HNSW ----------
    p.rect(608, 52, 554, 380, "#ffffff", INK, 2, rx=12)
    p.text(626, 80, "HNSW: express lanes on top, every vector at the bottom", 15, INK, "bold", anchor="start")
    layers = {2: [740, 990], 1: [720, 810, 900, 990, 1080], 0: [715, 760, 805, 850, 895, 945, 990, 1035, 1080, 1125]}
    ys = {2: 120, 1: 180, 0: 240}
    on_path = {(2, 740, 990), (1, 990, 1080), (0, 1035, 1080)}
    for l, xs in layers.items():
        p.rect(700, ys[l] - 18, 444, 36, "#f4f6f8", "#c3cad3", 1, rx=8, step=3, bg=True)   # a lane: arrows cross it
        p.text(690, ys[l] + 4, f"layer {l}", 11.5, MUTED, anchor="end", step=3)
        for a, b in zip(xs, xs[1:]):
            if (l, a, b) in on_path:     # the red search path draws this edge itself
                continue
            p.poly([(a, ys[l]), (b, ys[l])], "none", "#9aa5b1", 1.4, step=3)
        for x in xs:
            p.circle(x, ys[l], 7, "#c8d8ee", "#4a6fa5", 1.6, step=3)
    p.arrow([(748, 120), (982, 120)], None, RED, step=3)
    p.arrow([(990, 128), (990, 172)], None, RED, step=3)
    p.arrow([(998, 180), (1072, 180)], None, RED, step=3)
    p.arrow([(1080, 188), (1080, 232)], None, RED, step=3)
    p.arrow([(1072, 240), (1044, 240)], None, RED, step=3)
    p.circle(1035, 240, 9, "#fdecea", RED, 2.4, step=3)
    p.text(1035, 290, "nearest", 12, RED, "bold", step=3)
    p.text(630, 312, "Demo, 4,000 vectors: ef 10 gives recall 0.90 with 117 distances;", 12.5, INK, anchor="start",
           step=3)
    p.text(630, 330, "ef 40 gives 0.998 with 188; exact search computes 4,000.", 12.5, INK, anchor="start", step=3)
    p.text(630, 362, "Each vector keeps a few links (M); a search keeps the ef best", 12.5, INK, anchor="start",
           step=3)
    p.text(630, 380, "candidates. Wider means more recall and more time.", 12.5, INK, anchor="start", step=3)
    p.badge(3, 1132, 80, step=3, color=RED)

    # ---------- C: hybrid ----------
    p.rect(18, 448, 572, 374, "#ffffff", INK, 2, rx=12)
    p.text(36, 476, "Hybrid search: keywords and meaning, fused", 15, INK, "bold", anchor="start")
    p.box(40, 498, 528, 40, "patch for CVE-2024-3400", step=4, kind="plain", size=13, style="bold")
    p.text(52, 562, "Keyword (BM25): d7, the only document with that identifier", 12.5, INK, anchor="start", step=4)
    p.text(52, 580, "Dense: d2, d7, d8, all about software updates in general", 12.5, INK, anchor="start", step=4)
    p.text(52, 598, "Fused (RRF): d7 first", 12.5, GREEN, "bold", anchor="start", step=4)
    p.box(40, 620, 528, 40, "install not permitted", step=4, kind="plain", size=13, style="bold")
    p.text(52, 684, "Keyword (BM25): no match, since no document uses these words", 12.5, INK, anchor="start", step=4)
    p.text(52, 702, "Dense: d2, d3, d6, which mean the same thing in other words", 12.5, INK, anchor="start", step=4)
    p.text(52, 720, "Fused (RRF): d2, d3, d6", 12.5, GREEN, "bold", anchor="start", step=4)
    p.text(40, 760, "RRF adds 1 / (60 + rank) from each list, so a document near", 12.5, INK, anchor="start", step=4)
    p.text(40, 778, "the top of either list rises, without comparing raw scores.", 12.5, INK, anchor="start", step=4)
    p.badge(4, 562, 476, step=4, color=ORANGE)

    # ---------- D ----------
    p.rect(608, 448, 554, 374, "#f4f6f8", "#52606d", 2, rx=12)
    if L["d_mode"] == "protect":
        p.text(626, 476, "Protect embeddings like the documents", 15, INK, "bold", anchor="start")
        rows = [("attacker", "Vec2Text recovered 92 percent of 32-token inputs", "exactly from their embeddings"),
                ("search", "The demo's toy embedding gives back every word", "of a sentence about a patient"),
                ("lock", "Encrypt the index, filter every query by the", "caller's permissions, log reads"),
                ("trash", "Deleting a document must delete its chunks,", "vectors, and cached answers too")]
        foot = "An embedding is the document in another form."
    else:
        p.text(626, 476, "Around a Bedrock knowledge base", 15, INK, "bold", anchor="start")
        rows = [("search", "overrideSearchType HYBRID on OpenSearch Serverless,", "Aurora PostgreSQL, or MongoDB Atlas"),
                ("idcard", "A metadata filter for the caller's tenant on every", "Retrieve call, set by code, not the model"),
                ("lock", "A customer managed KMS key on the vector store,", "and IAM that names the knowledge base"),
                ("attacker", "Vec2Text recovered 92 percent of 32-token inputs,", "so a vector store is a copy of the documents")]
        foot = "Retrieval returns only what the caller may already read."
    for j, (ic, a, b) in enumerate(rows):
        y = 504 + j * 66
        p.icon(ic, 652, y + 10, 36, None, None, step=5)
        p.text(684, y + 4, a, 12.5, INK, anchor="start", step=5)
        p.text(684, y + 22, b, 12.5, INK, anchor="start", step=5)
    p.text(630, 790, foot, 12.5, GREEN, "bold", anchor="start", step=5)
    p.badge(5, 1132, 476, step=5, color=GREEN)
    p.save(OUT + name)


if __name__ == "__main__":
    for nm in LABELS:
        draw(nm)
    print("ok")

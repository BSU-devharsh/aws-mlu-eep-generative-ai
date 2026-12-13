import os
"""Keeping tenants apart in one RAG system: a pooled index with a server-built filter, a namespace or partition per
tenant, and a silo per tenant, with the bugs that leak across each. One figure for each book."""
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "")

LABELS = {
    "ch17_tenant_rag": "Keeping tenants apart in RAG: a pooled filter, a namespace per tenant, or a silo per tenant",
    "bk_tenant_rag": "Keeping tenants apart in Bedrock Knowledge Bases: pool, bridge, and silo",
}
COLS = {
    "ch17_tenant_rag": [
        ("Pool: one shared index", ORANGE, "database",
         ["Every tenant's chunks in one index,", "each tagged with a tenant ID;", "the server adds tenant = A",
          "to every query"],
         ["Leaks if the filter is missing,", "fails open, or untagged", "chunks slip through"],
         "Cheapest; isolation is one line of code"),
        ("Namespace or partition", BLUE, "rack",
         ["One store, a namespace or", "partition per tenant; a query", "reaches only the namespace",
          "the server routes it to"],
         ["Leaks if the route comes from", "the request; tenants still share", "the store, its key, and capacity"],
         "Pinecone namespaces; Milvus partitions"),
        ("Silo: an index per tenant", GREEN, "lock",
         ["Separate index, storage, key,", "and role for each tenant; the", "role for A cannot read",
          "the index of B"],
         ["A wrong route fails with", "access denied instead of", "returning B's chunks"],
         "Strongest; costs the most per tenant"),
    ],
    "bk_tenant_rag": [
        ("Pool: one knowledge base", ORANGE, "database",
         ["One bucket, knowledge base, and", "index; a .metadata.json file", "tags each document; the server",
          "adds tenantId = A"],
         ["Leaks if the filter is missing,", "fails open, or untagged", "documents slip through"],
         "Cheapest; no API forgets a tenant"),
        ("Bridge: a knowledge base each", BLUE, "rack",
         ["An S3 prefix, knowledge base, and", "vector index per tenant in a", "shared collection; a table",
          "maps tenant to knowledge base"],
         ["Leaks if the mapping is wrong;", "one KMS key for all tenants,", "so no per-tenant encryption"],
         "Up to 100 tenants in the AWS post"),
        ("Silo: everything per tenant", GREEN, "lock",
         ["Own bucket, knowledge base,", "OpenSearch Serverless collection,", "and KMS key; IAM keeps",
          "roles to one tenant"],
         ["A wrong route fails with", "AccessDenied instead of", "returning B's chunks"],
         "Strongest; 100 knowledge bases per account"),
    ],
}
DESC = ("Five numbered parts. Step 1, a user of tenant A signs in, and the server takes the tenant from the verified "
        "token, never from the request body. ")
DESC_C = {
    "ch17_tenant_rag": ("Step 2, the pool pattern keeps every tenant's chunks in one index, tagged with a tenant ID, "
                        "and the server adds a tenant equals A filter to every query; it leaks if the filter is "
                        "missing, fails open, or untagged chunks slip through, and it is the cheapest. Step 3, a "
                        "namespace or partition per tenant inside one store, as with Pinecone namespaces or Milvus "
                        "partitions, lets a query reach only the namespace the server routes it to; it leaks if the "
                        "route comes from the request, and tenants still share the store, its key, and capacity. "
                        "Step 4, a silo gives each tenant its own index, storage, key, and role, so a wrong route "
                        "fails with access denied; it is the strongest and costs the most. "),
    "bk_tenant_rag": ("Step 2, the pool pattern uses one bucket, knowledge base, and index, with a .metadata.json file "
                      "tagging each document and a server-built tenantId filter; it leaks if the filter is missing, "
                      "fails open, or untagged documents slip through, and no API forgets a tenant. Step 3, the bridge "
                      "pattern gives each tenant an S3 prefix, a knowledge base, and a vector index in a shared "
                      "collection, mapped in a table; it leaks if the mapping is wrong and shares one KMS key. Step 4, "
                      "the silo pattern gives each tenant its own bucket, knowledge base, OpenSearch Serverless "
                      "collection, and KMS key, with IAM keeping roles to one tenant, so a wrong route fails with "
                      "AccessDenied. "),
}
TAIL = ("Step 5, for every pattern: a canary chunk per tenant queried as every other tenant in continuous integration, "
        "a log of the filter used on each retrieval, and an offboarding plan that reaches the vectors as well as the "
        "source files.")


def draw(name):
    p = Fig(1180, 694, LABELS[name], DESC + DESC_C[name] + TAIL)
    # step 1
    p.rect(18, 50, 1144, 70, "#f4f8fd", BLUE, 2, rx=12, step=1)
    p.icon("user", 58, 85, 46, step=1)
    p.text(96, 80, "A user of tenant A signs in; the server takes the tenant from the verified token,", 15, INK, "bold",
           anchor="start", step=1)
    p.text(96, 104, "never from the request body, and builds the route or filter itself", 15, INK, anchor="start", step=1)
    p.badge(1, 1136, 74, step=1)
    for k in range(3):
        p.arrow([(18 + 187 + k * 387, 120), (18 + 187 + k * 387, 150)], step=2 + k)
    w, gap, y = 370, 17, 150
    for k, (title, c, ic, how, risk, note) in enumerate(COLS[name]):
        x = 18 + k * (w + gap)
        st = k + 2
        p.rect(x, y, w, 356, "#ffffff", c, 2.2, rx=12, step=st)
        p.rect(x, y, w, 8, c, c, 1, rx=4, step=st)
        p.icon(ic, x + 34, y + 44, 40, step=st)
        p.text(x + 62, y + 50, title, 15.5, c, "bold", anchor="start", step=st)
        p.badge(st, x + w - 22, y + 26, step=st, color=c)
        # chunks picture: A blue squares, B orange squares, mixed or split
        cy = y + 86
        if k == 0:
            seq = "ABABBAAB"
            for j, t in enumerate(seq):
                col = "#3b7dd8" if t == "A" else "#e08a3c"
                p.rect(x + 24 + j * 40, cy, 30, 30, col, col, 1, rx=5, step=st)
                p.text(x + 39 + j * 40, cy + 20, t, 13, "#ffffff", "bold", step=st)
        else:
            for j, t in enumerate("AAAA"):
                p.rect(x + 24 + j * 36, cy, 28, 30, "#3b7dd8", "#3b7dd8", 1, rx=5, step=st)
                p.text(x + 38 + j * 36, cy + 20, t, 13, "#ffffff", "bold", step=st)
            dash = k == 1
            for j, t in enumerate("BBBB"):
                p.rect(x + 196 + j * 36, cy, 28, 30, "#e08a3c", "#e08a3c", 1, rx=5, step=st)
                p.text(x + 210 + j * 36, cy + 20, t, 13, "#ffffff", "bold", step=st)
            p.rect(x + 18, cy - 8, 156, 46, "none", c, 2, rx=6, dash=dash, step=st)
            p.rect(x + 190, cy - 8, 156, 46, "none", c, 2, rx=6, dash=dash, step=st)
        yy = y + 160
        for t in how:
            p.text(x + 16, yy, t, 13.5, INK, anchor="start", step=st)
            yy += 20
        yy += 12
        p.text(x + 16, yy, "Risk", 13.5, RED, "bold", anchor="start", step=st)
        yy += 22
        for t in risk:
            p.text(x + 16, yy, t, 13.5, INK, anchor="start", step=st)
            yy += 20
        p.text(x + 16, y + 338, note, 13, c, "bold", anchor="start", step=st)
    # step 5
    y5 = 526
    p.rect(18, y5, 1144, 150, "#fbfbfd", MUTED, 2, rx=12, step=5)
    p.text(38, y5 + 32, "For every pattern", 16, INK, "bold", anchor="start", step=5)
    items = [("checklist", "Canary tests", ["a canary chunk per tenant,", "queried as every other", "tenant in CI"]),
             ("logbook", "Retrieval log", ["the tenant and the filter", "used on each retrieval,", "or the fact there was none"]),
             ("trash", "Offboarding", ["delete vectors and caches,", "not just the source files;",
                                       "check what RETAIN keeps" if name == "bk_tenant_rag" else "then verify they are gone"])]
    for i, (ic, t, body) in enumerate(items):
        x = 40 + i * 380
        p.icon(ic, x + 22, y5 + 82, 40, step=5)
        p.text(x + 52, y5 + 70, t, 14.5, INK, "bold", anchor="start", step=5)
        for j, s in enumerate(body):
            p.text(x + 52, y5 + 92 + j * 19, s, 13.5, INK, anchor="start", step=5)
    p.badge(5, 1136, y5 + 26, step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for n in LABELS:
        draw(n)
    print("ok")

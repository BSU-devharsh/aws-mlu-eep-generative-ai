---
title: "Retrieval-Augmented Generation"
---

# Chapter 3: Retrieval-Augmented Generation

This chapter covers retrieval-augmented generation, the most common way to give a model knowledge it was not trained on. It explains grounding, walks through the RAG workflow from chunking to reranking, shows how to keep retrieval healthy over time, and extends RAG to images.

## Why it matters

Chapter 2 ended with a problem: you cannot fit all your knowledge into a prompt,
and even if you could, the model's training data is frozen and may be wrong.
**Retrieval-Augmented Generation (RAG)** is the dominant solution. It grounds a
model in external, up-to-date data by retrieving the relevant pieces and feeding
them into the prompt, no training required. This chapter covers grounding, the
RAG workflow and architecture, the vector databases and chunking that make it
work, and how RAG extends to images through multimodal embeddings.

## Grounding a model

Grounding is a set of techniques that make an LLM's output consistent with
established facts (mitigating hallucinations), common-sense reasoning, real-world
context, and user intent. It can be achieved through prompt engineering
(in-context learning), fine-tuning, RAG, and tools (with agents).

### Fine-tuning vs. RAG

Both adapt a model to a domain, but differently. **Fine-tuning** continues
pre-training on high-quality data, changing the model's weights to create a new,
specialized model. It needs relatively few but very high-quality examples
(~100-1,000), suits data that changes about annually, and on Bedrock requires no
code (upload CSVs to S3 and configure). Its weaknesses: poor fit for fast-changing
data (stock prices), inability to fix fundamental limitations like math, a
maintenance burden, and possible erosion of responsible-AI mitigations, requiring
re-evaluation for drift.

{ref}`Table 3.4 <tbl-3-finetune-rag>` compares the two approaches on four aspects: why you would use each, how it works, the value only it gives, and an example.

```{list-table} Table 3.4: Fine-tuning versus retrieval-augmented generation
:header-rows: 1
:widths: 22 39 39
:name: tbl-3-finetune-rag

* - Aspect
  - Fine-tuning
  - RAG
* - **Rationale**
  - Create a task-specific LLM.
  - Provide the LLM with task-specific context.
* - **How**
  - Adapt weights via gradient updates (training).
  - Retrieve relevant data from external sources while prompting.
* - **Unique value**
  - Retain knowledge *within* the model.
  - Retrieve current or fluctuating data.
* - **Example**
  - Fine-tune on academic content to build a virtual tutor.
  - Ask "Is it a good time to buy a company's stock?"
```

{ref}`Figure 3.6 <fig-bk-finetune-vs-rag>` draws the same comparison. On the left, step 1 takes roughly 100 to
1,000 high-quality examples, step 2 trains the base model on them, and step 3 yields a new, specialized model whose
weights have changed: the knowledge lives inside the model, which suits a virtual tutor trained on course content but
fits fast-changing data poorly and needs re-evaluation for drift. On the right, step 4 retrieves current data, step 5
adds it to the prompt of the same model, whose weights stay unchanged, and step 6 notes the trade: current or
fluctuating data with cited sources, but answers no better than the retrieval, as for a question about whether to buy
a stock now. Step 7 notes that fine-tuning on Bedrock needs no code: upload the training data to S3 and configure the
job.

```{figure} ../_static/figures/bk_finetune_vs_rag.*
:name: fig-bk-finetune-vs-rag
:alt: Fine-tuning trains a base model on 100 to 1,000 examples into a new specialized model, while RAG feeds current data into the prompt of the same unchanged model
:width: 95%
:align: center
:class: anim-fig

Figure 3.6: Fine-tuning changes the model; RAG changes what the model sees
```

## Retrieval-Augmented Generation

RAG is an **in-context learning** technique that gives an LLM knowledge beyond its
training, with no training or fine-tuning. It has three steps:

1. **Retrieve** data from an external source.
2. **Augment** the prompt's context with the retrieved data.
3. **Generate** a response with the LLM, based on the prompt plus retrieved data.

The data can come from internal documents, logs, company policies, and more.

## The RAG workflow

A RAG system has an indexing side that prepares documents ahead of time and a query side that retrieves from them at answer time. The subsections below follow both sides, step by step.

### Document chunking

Long documents are split into **chunks** that fit the LLM's context window;
vectorized representations of those chunks are stored in a vector database. When
chunking, mind three knobs: **overlap** (for continuity between chunks), **chunk
size** (too small loses context, too large overflows the window), and
**separators**. LangChain offers text splitters such as `CharacterTextSplitter`,
`MarkdownHeaderTextSplitter`, and `RecursiveCharacterTextSplitter`.

### Vector database and similarity search

Retrieval requires fast fetching of relevant content. You store **embeddings** of
all chunks in a **vector database**, then convert the user's query to a vector and
perform a **similarity search** to find the closest chunks. (Embeddings and vector
databases were introduced in the {doc}`../primer/ai-and-tools-reference`.)

### Rerankers and recall

Recall is the LLM's ability to find the right information from everything
retrieved. One way to improve it is to retrieve *more* documents, but not all are
equally relevant. **Rerankers** are specialized models that score the relevance of
each document to the query, much more accurate than embedding models but slower.
This motivates **two-stage retrieval**: first retrieve candidates with embeddings,
then re-rank them for relevance.

### RAG architecture end to end

Putting it together, a query flows through five stages:

1. **Generate a query for retrieval** (a clean query, stripped of verbose prompt
   scaffolding like role-setting and output instructions).
2. **Convert the query to an embedding** using a common embedding model.
3. **Retrieve relevant info** from the vector database via similarity search.
4. **Augment** the prompt with the retrieved results.
5. **Generate** the final response with the LLM.

{ref}`Figure 3.7 <fig-bk-rag>` draws both halves. Indexing runs once and again on every update: step 1 takes documents
such as policies, manuals, and logs, step 2 splits them into chunks with a chosen size, overlap, and separators, step
3 embeds each chunk with an embedding model, and step 4 stores the vectors in a vector database. Answering runs for
every question: step 5 takes the question, step 6 cleans it into a retrieval query and embeds it with the same model,
step 7 runs a similarity search for the top k chunks in the same vector store, step 8 reranks them to keep the most
relevant, step 9 augments the prompt with those chunks, and step 10 generates a grounded answer. Step 11 previews the
worked example below, in which the bot retrieves *Return policy: 15 days after purchase* and cites it instead of
guessing.

```{figure} ../_static/figures/bk_rag.*
:name: fig-bk-rag
:alt: RAG in two parts, indexing documents into chunks, embeddings, and a vector database, then answering a question by a cleaned query, similarity search, rerank, augment, and generate
:width: 95%
:align: center
:class: anim-fig

Figure 3.7: Retrieval-augmented generation: index once, then retrieve, augment, generate
```

```{admonition} Worked example: a return-policy bot
:class: note
A user asks "What is the company's return policy?" The system generates a
retrieval query ("Amazon's return policy in the USA"), embeds it, retrieves the
matching passage ("Return policy: 15 days after purchase..."), augments the prompt
with that passage, and the LLM composes a grounded answer, citing real policy
text rather than guessing.
```

### Knowledge graphs and GraphRAG

Similarity search finds passages that sound like the question. It struggles when the answer depends on relationships spread across many documents, such as which suppliers of a failed part also serve another plant. **GraphRAG** adds a **knowledge graph**, a store of entities and the relationships between them, to retrieval. Amazon Bedrock Knowledge Bases has offered GraphRAG since March 2025: during ingestion a foundation model extracts entities and relationships from your documents, and the service stores the graph alongside the embeddings in Amazon Neptune Analytics ([AWS](https://aws.amazon.com/about-aws/whats-new/2025/03/amazon-bedrock-knowledge-bases-graphrag-generally-available)). At query time it runs a vector search for the relevant chunks, then follows graph links to related entities and passages, which gives the model connected context and makes the answer easier to trace. The current limits include Amazon S3 as the only data source and no options to customize how the graph is built ([AWS documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-build-graphs.html)). The {doc}`../primer/ai-concepts-assistants-effort` places knowledge graphs in the wider family of symbolic and semantic AI.

```{admonition} Security view
:class: warning
Everything retrieval returns enters the prompt, so a document can carry instructions as well as facts. A poisoned page in the knowledge base can tell the model to ignore its rules or to send data somewhere, which is **indirect prompt injection**. Treat retrieved text as data: filter retrieval by the user's own permissions so the model never sees documents the user may not read, keep write access to the knowledge base as tight as write access to code, and check the output before it leaves. The companion textbook covers these controls ([The Output Channel as an Exfiltration Path](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#the-output-channel-as-an-exfiltration-path)) and when to use RAG instead of fine-tuning from a security point of view ([Choosing Between RAG and Fine-Tuning](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#choosing-between-rag-and-fine-tuning-knowledge-versus-behavior)).
```

### Inside the vector store: HNSW, hybrid search, and embeddings that leak

A vector database indexes embeddings and answers similarity queries with approximate nearest neighbor algorithms such as HNSW; its primary function is storing embeddings and finding the most similar vectors quickly {cite}`malkov2020hnsw`. Keyword search, joins, and graph traversal belong to other stores, though hybrid systems may add keyword search alongside, and GraphRAG above adds a graph store for the relationships. The {doc}`../primer/tokens-and-embeddings` explains how an HNSW index works. A knowledge base leaves two decisions to you: whether retrieval should also match keywords, and how to protect the vectors.

{ref}`Figure 3.8 <fig-bk-vectordb>` has four panels. Steps 1 and 2 show what a vector database does: document
chunks pass through an embedding model into a vector index, one vector per chunk, and a question embedded by the same
model returns the nearest 10 quickly, while joins belong to a relational database, graph traversal to a graph store,
and exact keyword match to a search engine. Step 3 is an HNSW search, which crosses the sparse top layer, drops to
layer 1, and then reaches the full bottom layer and the nearest vector; in a demo on 4,000 vectors, ef 10 gives recall
0.90 with 117 distances and ef 40 gives 0.998 with 188, against 4,000 for exact search. Step 4 is hybrid search: keyword
search alone finds the one document with the identifier CVE-2024-3400, dense search alone finds paraphrases that share
no words with the query, and reciprocal rank fusion, which adds 1 / (60 + rank) from each list, combines them. Step 5
lists the settings around a Bedrock knowledge base: overrideSearchType set to HYBRID on OpenSearch Serverless, Aurora
PostgreSQL, or MongoDB Atlas, a metadata filter for the caller's tenant on every Retrieve call, set by code rather than
the model, a customer managed KMS key on the vector store with IAM that names the knowledge base, and the reminder that
Vec2Text recovered 92 percent of 32-token inputs, so a vector store is a copy of the documents.

```{figure} ../_static/figures/bk_vectordb.*
:name: fig-bk-vectordb
:alt: Four panels. Steps 1 and 2, document chunks pass through an embedding model into a vector index, and a question embedded by the same model returns the nearest 10 quickly, while joins belong to a relational database, graph traversal to a graph store, and exact keyword match to a search engine. Step 3, an HNSW search crosses the sparse top layer, drops to layer 1, then to the full bottom layer and the nearest vector, and in a demo ef 10 gives recall 0.90 with 117 distances and ef 40 gives 0.998 with 188, against 4,000 for exact search. Step 4, keyword search finds a CVE identifier that dense search misses, dense search finds a paraphrase that keyword search misses, and reciprocal rank fusion combines them. Step 5, around a Bedrock knowledge base, set overrideSearchType to HYBRID on OpenSearch Serverless, Aurora PostgreSQL, or MongoDB Atlas, add a metadata filter for the caller's tenant to every Retrieve call in code, encrypt the vector store with a customer managed KMS key, and remember that Vec2Text recovered 92 percent of 32-token inputs, so a vector store is a copy of the documents
:width: 95%
:align: center
:class: anim-fig

Figure 3.8: Vector stores behind a Bedrock knowledge base: HNSW, hybrid search, and embeddings that leak
```

#### Hybrid search for identifiers

Embedding models capture meaning, and they often carry little signal for an exact identifier such as a CVE number, an order number, or an error code, so a query about one patch lands near every document about patching. Keyword search with BM25 finds the identifier at once but misses paraphrases {cite}`robertson2009bm25`. Hybrid search runs both and merges the rankings; reciprocal rank fusion, which adds 1/(60 + rank) from each list, is a common way to merge them {cite}`cormack2009rrf`. In Bedrock Knowledge Bases, set overrideSearchType to HYBRID in the vector search configuration of a Retrieve or RetrieveAndGenerate call, and Bedrock queries both the vector embeddings and the raw text. Hybrid search works with Amazon RDS, Amazon OpenSearch Serverless, and MongoDB vector stores that contain a filterable text field, and if you set nothing, Bedrock picks the strategy ([query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html)).

#### Embeddings are copies of the documents

The primer showed that Vec2Text recovered 92 percent of 32-token inputs exactly from their embeddings {cite}`morris2023embeddings`, and an earlier attack recovered 50 to 70 percent of the input words from sentence embeddings {cite}`song2020leakage`. Protect a vector store like the bucket it was built from. Encrypt it with a customer managed KMS key, allow bedrock:Retrieve only on the knowledge bases a role needs, and confine every query to what the caller may read. With your own vector store, put a tenant key in each document's metadata file and add a filter for it to every Retrieve call, taking the tenant from the caller's verified token rather than from the question or the model. Where tenants must never share an index, give each its own knowledge base. A Bedrock Managed Knowledge Base can instead filter by the document access control lists it crawls from the source, if you pass the user's verified email address as userContext in each Retrieve call. AWS describes this as ACL-aware filtering, not authorization, so your application must still authenticate the user ([ACL-aware retrieval](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-retrieve-acl.html)). A managed knowledge base's metadata filters accept equals, greaterThan, lessThan, in, and notIn, but not startsWith or stringContains ([query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html)). Deletion must reach the vectors too: after a document leaves the data source, sync the knowledge base, and the ingestion job reports the removal in numberOfDocumentsDeleted.

The function below runs a hybrid search confined to one tenant and returns nothing if a result from another tenant ever appears.

```python
import boto3

agent_rt = boto3.client("bedrock-agent-runtime")
KB_ID = "KB12345678"          # a knowledge base whose vector store has a filterable text field

def search(question, tenant, k=8):
    """Hybrid search confined to one tenant. The tenant comes from the caller's verified token, never from the
    question or from the model, and every document carries a tenant key in its metadata file."""
    resp = agent_rt.retrieve(
        knowledgeBaseId=KB_ID,
        retrievalQuery={"text": question},
        retrievalConfiguration={"vectorSearchConfiguration": {
            "numberOfResults": k,
            "overrideSearchType": "HYBRID",                       # vectors plus the raw text
            "filter": {"equals": {"key": "tenant", "value": tenant}}}})
    hits = resp["retrievalResults"]
    stray = [h for h in hits if h.get("metadata", {}).get("tenant") != tenant]
    if stray:                                                     # the filter should make this impossible
        raise RuntimeError(f"{len(stray)} result(s) from outside tenant {tenant}; returning nothing")
    return [(h["content"]["text"], h["location"]["s3Location"]["uri"], h.get("score")) for h in hits]
```

The check after the call is defense in depth. If a later change drops the filter, the function fails closed instead of putting another tenant's text into the prompt. The companion textbook builds an HNSW index, fuses BM25 and dense rankings, and inverts a toy embedding in code ([Vector Databases](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#vector-databases-approximate-nearest-neighbor-search-hybrid-retrieval-and-embedding-inversion)).

#### Check your understanding: what a vector database is for

Try this question before you open the answer. What is the primary function of a vector database?

- **A.** Storing entities and following the relationships between them
- **B.** Storing log files and finding lines that match a keyword exactly
- **C.** Storing embeddings and finding the most similar ones quickly
- **D.** Storing related tables and joining their rows on a shared key

```{admonition} Answer
:class: dropdown
**C.** A vector database indexes embeddings and answers similarity queries with approximate nearest neighbor
algorithms such as HNSW. Following relationships belongs to a graph store, and joins belong to a relational database.
Exact keyword search belongs to a search engine, though hybrid systems may add it alongside vector search.
```

#### Check your understanding: protecting embeddings

Try this question before you open the answer. Why should the embeddings of sensitive documents be protected like the
documents themselves?

- **A.** They hold a compressed copy of each file that any tool can unzip
- **B.** They cannot be encrypted at rest without breaking the search
- **C.** They are returned to the user next to the text of each answer
- **D.** Meaningful parts of the original text can be recovered from them

```{admonition} Answer
:class: dropdown
**D.** Embedding inversion does this: Vec2Text recovered 92 percent of 32-token inputs exactly from their embeddings,
so a vector store is in effect a copy of its documents. An embedding is not a compressed file, vector stores can be
encrypted at rest, and a search returns text passages, not embeddings.
```

## Keeping retrieval healthy: golden queries, retrieval shift, and embedding drift

A RAG system can fail without any error message. A document is replaced, an index rebuild drops a shard, or users start asking about a topic the knowledge base never covered, and the answers quietly get worse. Three cheap checks catch most of this.

- **Golden queries** are test queries whose correct source document you know. Run them after every index rebuild or restore and track recall@k, the share whose correct document appears in the top k results.
- **Retrieval shift** compares which documents come back for your most common queries today with a saved baseline. A sudden change for a handful of popular queries, with nothing changed in the source collection, is a sign that someone has planted documents tuned to those queries, one of the poisoning risks described in Module 2.
- **Embedding drift** compares the distribution of incoming query embeddings with a baseline window. A large shift means users are asking about something new, which may need new content rather than a new model.

The code below runs all three on random vectors that stand in for real embeddings. One document is silently replaced, an attacker plants three documents tuned to each of six popular queries, and in a later week users shift toward a new topic.

```python
import numpy as np

rng = np.random.default_rng(3)
docs = rng.normal(size=(200, 16))
docs /= np.linalg.norm(docs, axis=1, keepdims=True)

def top_k(index, q, k=5):
    return list(np.argsort(index @ q)[::-1][:k])

# 1. Golden queries: queries whose correct document is known
golden = {i: docs[i] + rng.normal(scale=0.15, size=16) for i in range(0, 200, 20)}
def golden_recall(index):
    return np.mean([doc_id in top_k(index, q) for doc_id, q in golden.items()])

print(f"golden-query recall@5, clean index:    {golden_recall(docs):.2f}")
poisoned = docs.copy()
poisoned[40] = rng.normal(size=16)            # one document silently replaced
poisoned[40] /= np.linalg.norm(poisoned[40])
print(f"golden-query recall@5, tampered index: {golden_recall(poisoned):.2f}")

# 2. Retrieval shift: overlap of top-5 results for common queries, before and after
common = [rng.normal(size=16) for _ in range(30)]
injected = poisoned.copy()
for q in common[:6]:                           # attacker plants 3 documents tuned to each of 6 popular queries
    q = q / np.linalg.norm(q)
    for _ in range(3):
        d = q + rng.normal(scale=0.05, size=16)
        injected = np.vstack([injected, d / np.linalg.norm(d)])
overlap = [len(set(top_k(docs, q)) & set(top_k(injected, q))) / 5 for q in common]
print(f"mean top-5 overlap across 30 common queries: {np.mean(overlap):.2f}")
print(f"queries whose results changed by 40% or more: {sum(o <= 0.6 for o in overlap)}")

# 3. Embedding drift: distance between this week's and the baseline's mean query embedding
topic, new_topic = rng.normal(size=16), rng.normal(size=16)
baseline = topic + rng.normal(scale=1.0, size=(500, 16))
this_week = topic + rng.normal(scale=1.0, size=(500, 16))
shifted = 0.6 * topic + 0.4 * new_topic + rng.normal(scale=1.0, size=(500, 16))  # users start asking about a new topic
def drift(a, b):
    ma, mb = a.mean(0), b.mean(0)
    return 1 - ma @ mb / (np.linalg.norm(ma) * np.linalg.norm(mb))
print(f"drift (cosine distance of means), normal week:  {drift(baseline, this_week):.2f}")
print(f"drift (cosine distance of means), shifted week: {drift(baseline, shifted):.2f}")
```

```text
golden-query recall@5, clean index:    1.00
golden-query recall@5, tampered index: 0.90
mean top-5 overlap across 30 common queries: 0.87
queries whose results changed by 40% or more: 6
drift (cosine distance of means), normal week:  0.00
drift (cosine distance of means), shifted week: 0.34
```

Golden-query recall fell from 1.00 to 0.90 because the one replaced document was a golden query's answer. The planted documents left the average overlap high, 0.87, which is why the per-query count matters: exactly the six targeted queries changed by 40 percent or more. Drift between two normal weeks is essentially zero, while the shifted week moves to 0.34. On Amazon Bedrock, the RAG evaluation jobs described in Module 2 can score retrieval relevance and coverage with an LLM judge; these checks are the cheap, continuous complement you run between those jobs. The cybersecurity textbook's section on [monitoring and responding to AI incidents](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#monitoring-and-responding-to-ai-incidents) covers what to do when one of them fires.

## Keeping tenants apart: pool, bridge, and silo knowledge bases

The search function above confines one shared knowledge base to one tenant with a metadata filter. That is one of three designs AWS's architects describe for a multi-tenant application on Bedrock Knowledge Bases, named after the silo, pool, and bridge isolation patterns of AWS's software-as-a-service guidance ([AWS Machine Learning Blog](https://aws.amazon.com/blogs/machine-learning/multi-tenant-rag-with-amazon-bedrock-knowledge-bases/)). {ref}`Figure 3.9 <fig-bk-tenant-rag>` compares them, starting from the one fact all three depend on: the server takes the tenant from the verified token, never from the request body (Step 1).

In the **pool** pattern (Step 2), every tenant shares one S3 bucket, one knowledge base, and one index, a `.metadata.json` file beside each document carries its `tenantId`, and the server adds the filter to every Retrieve call. It is the cheapest, tenants share capacity, and no managed API forgets a tenant; offboarding means deleting its objects and syncing. Its isolation is filter-level and logical, not enforced by IAM: if the code that builds the filter fails open, other tenants' documents come back, and documents indexed without the attribute can bypass the filter ([AWS Architecture Blog](https://aws.amazon.com/blogs/architecture/secure-multi-tenant-rag-with-amazon-bedrock-and-verified-permissions/)). That post therefore restricts who can write the metadata files, keeps untagged documents out of ingestion, and recommends a separate knowledge base per tenant, with IAM boundaries, across customers.

In the **bridge** pattern (Step 3), each tenant gets an S3 prefix, its own knowledge base, and its own vector index inside a shared OpenSearch Serverless collection, and a table maps each tenant to its knowledge base. A wrong mapping is the failure to fear, and because the bucket and collection are shared, one KMS key covers every tenant, so there is no per-tenant encryption. In the **silo** pattern (Step 4), each tenant gets its own bucket, knowledge base, collection, and KMS key, so IAM can keep each role to one tenant and a wrong route fails with AccessDenied. The post notes that a silo costs a collection per tenant and cites a limit of 100 knowledge bases per account. For every pattern (Step 5), seed a canary document per tenant and query as the others in CI, log the filter on every retrieval as the next section describes, and check what offboarding leaves behind; a data source whose data deletion policy is RETAIN leaves its vectors in the store when you delete it.

```{figure} ../_static/figures/bk_tenant_rag.*
:name: fig-bk-tenant-rag
:alt: Five numbered parts. Step 1, a user of tenant A signs in, and the server takes the tenant from the verified token, never from the request body, and builds the route or filter itself. Step 2, the pool pattern uses one bucket, knowledge base, and index, with a metadata file tagging each document and a server-built tenantId filter; it leaks if the filter is missing, fails open, or untagged documents slip through, and no API forgets a tenant. Step 3, the bridge pattern gives each tenant an S3 prefix, a knowledge base, and a vector index in a shared collection, mapped in a table; it leaks if the mapping is wrong, and one KMS key covers all tenants. Step 4, the silo pattern gives each tenant its own bucket, knowledge base, OpenSearch Serverless collection, and KMS key, with IAM keeping roles to one tenant, so a wrong route fails with AccessDenied; it is the strongest, with a limit of 100 knowledge bases per account. Step 5, for every pattern, canary tests in CI, a retrieval log of the tenant and filter, and offboarding that deletes vectors and caches and checks what RETAIN keeps.
:width: 95%
:align: center
:class: anim-fig

Figure 3.9: Keeping tenants apart in Bedrock Knowledge Bases: pool, bridge, and silo
```

The snippet builds the Retrieve request for each pattern from the tenant claim in a verified token: a server-built filter for the pool, a looked-up knowledge base for the bridge, and a tenant role plus knowledge base for the silo. A token without the claim is refused rather than searched without a filter. It calls no API.

```python
# Build the Retrieve request for each isolation pattern from the tenant in the verified token. No API calls.
POOL_KB = "KBPOOL0001"
BRIDGE_KBS = {"acme": "KBACME0001", "globex": "KBGLBX0001"}          # stands in for the tenantKbConfig table
SILO_ROLES = {"acme": "arn:aws:iam::111122223333:role/rag-acme",      # each role can reach one tenant's resources
              "globex": "arn:aws:iam::111122223333:role/rag-globex"}

def retrieve_request(pattern, claims, question):
    tenant = claims.get("custom:tenant")              # from the verified JWT, never from the request body
    if not tenant:
        raise PermissionError("token has no tenant claim; refusing instead of searching without a filter")
    req, role = {"retrievalQuery": {"text": question}}, None
    if pattern == "pool":
        req["knowledgeBaseId"] = POOL_KB
        req["retrievalConfiguration"] = {"vectorSearchConfiguration": {
            "numberOfResults": 5, "filter": {"equals": {"key": "tenantId", "value": tenant}}}}
    elif pattern == "bridge":
        req["knowledgeBaseId"] = BRIDGE_KBS[tenant]   # a KeyError fails closed for an unknown tenant
    elif pattern == "silo":
        req["knowledgeBaseId"] = f"KB-{tenant}"
        role = SILO_ROLES[tenant]                     # call Retrieve with credentials for this role only
    return role, req

for pattern in ("pool", "bridge", "silo"):
    role, req = retrieve_request(pattern, {"custom:tenant": "acme"}, "refund policy")
    print(f"{pattern:6} role={role}\n       {req}")
try:
    retrieve_request("pool", {"sub": "user-17"}, "refund policy")
except PermissionError as err:
    print("missing claim:", err)
```

```text
pool   role=None
       {'retrievalQuery': {'text': 'refund policy'}, 'knowledgeBaseId': 'KBPOOL0001', 'retrievalConfiguration': {'vectorSearchConfiguration': {'numberOfResults': 5, 'filter': {'equals': {'key': 'tenantId', 'value': 'acme'}}}}}
bridge role=None
       {'retrievalQuery': {'text': 'refund policy'}, 'knowledgeBaseId': 'KBACME0001'}
silo   role=arn:aws:iam::111122223333:role/rag-acme
       {'retrievalQuery': {'text': 'refund policy'}, 'knowledgeBaseId': 'KB-acme'}
missing claim: token has no tenant claim; refusing instead of searching without a filter
```

The three requests differ in where isolation lives: in a filter value for the pool, in which knowledge base is named for the bridge, and in which credentials make the call for the silo. Only the silo turns a mistake into a refusal from AWS rather than from your own code, and every pattern refuses a token that has no tenant claim. The companion textbook runs the leaking and safe versions of each design with canary documents ([Keeping tenants apart](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#keeping-tenants-apart-in-one-rag-system-a-pooled-filter-a-namespace-per-tenant-or-a-silo)).

### Check your understanding: pool, bridge, or silo

Try this question before you open the answer. A software company serves hospitals whose contracts forbid any shared
encryption key or shared index with other customers. Which Bedrock knowledge base pattern fits?

- **A.** A bridge, with a separate knowledge base in one shared collection
- **B.** A pool, with a filter on the hospital's ID in every retrieval call
- **C.** A silo, with a separate index and a separate key for each hospital
- **D.** A pool, with a separate embedding model chosen for each hospital

```{admonition} Answer
:class: dropdown
**C.** Only the silo gives each tenant its own index and KMS key, and its IAM boundary makes a routing mistake fail
instead of leaking. The bridge shares one collection and one key, the pool shares one index and relies on a filter,
and the embedding model has nothing to do with isolation.
```

## Retrieval telemetry: who got which documents, under what filter

The checks above watch the index. After a suspected leak, an investigator asks a different question: which documents
came back for which user, and did the access filter run? Only **retrieval telemetry**, an event your application
writes after every Retrieve call, can answer it. The OWASP entry for vector and embedding weaknesses lists detailed,
immutable logs of retrieval activities as a mitigation beside permission-aware retrieval
([LLM08:2025](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/)). The companion textbook
works the same case in runnable code
([Retrieval telemetry](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#retrieval-telemetry-which-documents-came-back-for-whom-and-under-what-filter)).
{ref}`Figure 3.10 <fig-bk-retrieval-telemetry>` follows one request and the records it leaves.

```{figure} ../_static/figures/bk_retrieval_telemetry.*
:name: fig-bk-retrieval-telemetry
:alt: Three rows of numbered steps. Step 1, Alice, whose groups are all and eng, asks a RAG application to summarize the salary bands. Step 2, the application resolves her identity to her groups, but the summarize route never passes the access filter. Step 3, the knowledge base returns chunk d2, which only the hr group may read. Step 4, the model receives the chunk text. Step 5, the answer quotes the salary bands and looks like a good answer. Step 6 shows the four records the request leaves. The answer itself names no document. The API audit log, like a CloudTrail data event that is off by default, says only that the application's role called Retrieve on kb-1. The model invocation log, also off by default, holds the prompt text but no document ID, label, or end user. The retrieval event, which the application must write itself, records the user alice, her groups, the route, the filter as none, and d2 with its allowed group hr, so a rule can flag a leak. Step 7, three detections that only retrieval events support. A leak is a returned chunk whose groups do not meet the user's. A scope violation is an untrusted external email that reaches the model with finance data, the pattern behind EchoLeak. Silent denial is a user whose name resolves to no groups getting zero results again and again. Step 8, the fields to log, which are the trace ID, the verified end user and groups, the filter or none, index version and top k, each document ID with its labels, source, and score, and which chunks went to the model. The OpenTelemetry retrieval span covers top k, document IDs, and the query, so add the user, the filter, and the labels yourself.
:width: 95%
:align: center
:class: anim-fig

Figure 3.10: One request, four records: only the retrieval event shows who got which documents, and under what filter
```

In steps 1 to 5, a route that forgot the metadata filter returns a chunk only the hr group may read, and the model
quotes it fluently. Step 6 shows why the AWS logs cannot catch this on their own. Each one is accurate; none joins
the end user to the documents and the filter.

- **Model invocation logging** records model inputs and outputs for Converse, ConverseStream, InvokeModel, and
  InvokeModelWithResponseStream, is disabled by default, and does not cover Retrieve
  ([Monitor model invocation](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html)).
  It holds the chunk text, but no document ID, access label, or end user.
- **CloudTrail** records Retrieve and RetrieveAndGenerate only as data events for the AWS::Bedrock::KnowledgeBase
  resource type, which you enable with advanced event selectors and which cost extra
  ([Monitor Amazon Bedrock API calls using CloudTrail](https://docs.aws.amazon.com/bedrock/latest/userguide/logging-using-cloudtrail.html)).
  Its userIdentity element names the IAM identity that made the request, which is usually your application's role
  ([CloudTrail userIdentity element](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-user-identity.html)).
- **Knowledge base logs** track the status of files during ingestion jobs, not queries
  ([Monitor knowledge bases using CloudWatch Logs](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-bases-logging.html)).
- **The Retrieve response** returns each result's content, document ID, location, metadata, and score, but nothing
  that says which filter ran ([Retrieve](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html)).
  Your code built the filter, so your code must log it.

Managed knowledge bases add ACL-aware retrieval: you pass a user context and the service returns only documents that
user may read. AWS states that this is ACL-aware filtering, not a security boundary, because the service does not
authenticate end users, and that if the email you pass differs from the one in a data source, ACL matching fails
silently and the user receives no results from that source
([Access Control Lists awareness enablement](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-acl.html)).
A steady run of empty results for one user, step 7's silent denial, is visible only in retrieval events.

**Write the event next to the call.** The snippet builds the filter from the verified user's groups with the
listContains and orAll operators of the Retrieve filter
([RetrievalFilter](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_RetrievalFilter.html)),
then turns a Retrieve-shaped response into an event and flags any result whose allowed groups do not meet the
user's. The response here comes from a route that skipped the filter.

```python
import json

def acl_filter(groups):
    """Metadata filter: keep chunks whose allowed_groups list contains one of the user's groups."""
    clauses = [{"listContains": {"key": "allowed_groups", "value": g}} for g in sorted(groups)]
    return clauses[0] if len(clauses) == 1 else {"orAll": clauses}

def retrieval_event(trace_id, user, groups, kb_id, flt, response):
    """The record no AWS log keeps: who asked, which filter ran, and what came back."""
    results = [{"document_id": r["documentId"], "score": r["score"],
                "allowed_groups": r["metadata"].get("allowed_groups", []),
                "source": r["metadata"].get("source")} for r in response["retrievalResults"]]
    return {"trace_id": trace_id, "user": user, "groups": sorted(groups), "knowledge_base": kb_id,
            "filter": flt, "results": results,
            "violations": [r["document_id"] for r in results if not set(r["allowed_groups"]) & set(groups)]}

# In the application: flt = acl_filter(groups); response = client.retrieve(knowledgeBaseId=KB,
#   retrievalQuery={"text": q}, retrievalConfiguration={"vectorSearchConfiguration":
#   {"numberOfResults": 5, "filter": flt}}). Here, a Retrieve-shaped response from a route that skipped the filter:
response = {"retrievalResults": [
    {"documentId": "salary-bands-2027", "score": 0.81, "metadata": {"allowed_groups": ["hr"], "source": "intranet"}},
    {"documentId": "expense-policy", "score": 0.42, "metadata": {"allowed_groups": ["all"], "source": "intranet"}}]}
groups = {"all", "eng"}
print("filter the route should have sent:", json.dumps(acl_filter(groups)))
event = retrieval_event("t2", "alice@example.com", groups, "KB12345678", None, response)
print({k: event[k] for k in ("trace_id", "user", "groups", "knowledge_base", "filter")})
for r in event["results"]:
    print("  ", r)
print("violations:", event["violations"])
```

```text
filter the route should have sent: {"orAll": [{"listContains": {"key": "allowed_groups", "value": "all"}}, {"listContains": {"key": "allowed_groups", "value": "eng"}}]}
{'trace_id': 't2', 'user': 'alice@example.com', 'groups': ['all', 'eng'], 'knowledge_base': 'KB12345678', 'filter': None}
   {'document_id': 'salary-bands-2027', 'score': 0.81, 'allowed_groups': ['hr'], 'source': 'intranet'}
   {'document_id': 'expense-policy', 'score': 0.42, 'allowed_groups': ['all'], 'source': 'intranet'}
violations: ['salary-bands-2027']
```

The event names the user, her groups, and the missing filter, and its violation list catches the hr-only document
even though the answer looked normal. Log document IDs and labels rather than chunk text, give the event the same
trace ID as the model call, and send it to append-only storage. The OpenTelemetry conventions for generative AI now
define a retrieval span with top k and, as opt-in attributes, the query and the returned document IDs and scores; add
the user, the filter, and the labels as your own attributes
([retrieval conventions](https://github.com/open-telemetry/semantic-conventions-genai)). Record each chunk's source
as well: a rule that flags untrusted chunks, such as external email, entering one prompt with confidential ones
catches the scope violation behind EchoLeak, CVE-2025-32711, in Microsoft 365 Copilot
([MSRC](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-32711)).

### Check your understanding: who got the document?

Try this question before you open the answer. A Bedrock application with a knowledge base calls `Retrieve` with its
own IAM role and a metadata filter built from each user's groups. Model invocation logging and CloudTrail data events
for the knowledge base are both on. A manager asks whether a contractor received a confidential document last Tuesday.
Which record can answer?

- **A.** The CloudTrail data event for `Retrieve`, with the IAM role that made the call
- **B.** The model invocation log, with the full prompt text and the model's answer
- **C.** An event from the application itself, with the user and the document IDs
- **D.** The knowledge base's application log, with the status of each ingestion job

```{admonition} Answer
:class: dropdown
**C.** Only the application knows which person a request came from and which filter it built, and only its own event
ties them to the returned document IDs. CloudTrail names the IAM identity that made the request, here the
application's role. The model invocation log holds the prompt text without document IDs, labels, or the end user. The
knowledge base's application log tracks ingestion jobs, not queries.
```

## Who sends the embedding requests, and which log shows them?

Retrieval telemetry records what a search returned. One step earlier, an embedding model turns every question and every document into a vector. OWASP lists unusual volume at this step as a warning sign in its 2026 entry on [vector and embedding weaknesses](https://genai.owasp.org/llm2026/llm092026-vector-and-embedding-weaknesses/). Somebody may be harvesting your knowledge base, collecting pairs of text and vector, or probing for one document. It may also be your own index job.

{ref}`Figure 3.11 <fig-bk-embed-logs>` shows in Step 1 which log records the call and in Step 2 what to ask about each caller.

```{figure} ../_static/figures/bk_embed_logs.*
:name: fig-bk-embed-logs
:alt: Two numbered panels. Step 1, two ways to call an embedding model and what is recorded. On the endpoint bedrock-runtime, CloudTrail records the call as a management event by default, and model invocation logging can store the text once you turn it on. On the endpoint bedrock-mantle, the call is a data event that you must turn on and pay for, and model invocation logging does not cover it. Step 2, three questions for every caller. Is it a registered job, does a search belong to each call, and how many different documents came back.
:width: 95%
:align: center
:class: anim-fig

Figure 3.11: Embedding calls on two Bedrock endpoints, and three questions for every caller
```

**The endpoint decides what you see.** Bedrock has two endpoints for inference, and their records differ.

- On `bedrock-runtime`, an embedding call is an `InvokeModel` call. AWS CloudTrail records it as a management event, which is on by default and free. The event names the role and the model ([CloudTrail for Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/logging-using-cloudtrail.html)).
- On `bedrock-mantle`, the call goes to `/v1/embeddings`. CloudTrail records it as the data event `CreateInference`. Data events are off by default and cost money, and the event source has another name, so an old filter does not find them ([CloudTrail for bedrock-mantle](https://docs.aws.amazon.com/bedrock/latest/userguide/logging-cloudtrail-mantle.html)).
- Model invocation logging can store the text itself. It is off by default and covers only `bedrock-runtime` ([model invocation logging](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html)).

If your team uses only one endpoint, deny the other one with IAM. If it uses both, turn the data events on.

**Compare calls with searches.** Your application knows how many searches it made. An embedding call without a search needs a registered job as its reason. The snippet compares the two for three roles. The records are invented, and no AWS call is made.

```python
# Who sends embedding requests, and which log would show it? No AWS calls: the records are made up, with real field names.
from collections import defaultdict

ROLE = "arn:aws:sts::111122223333:assumed-role/"
def runtime(role, n):                                     # bedrock-runtime: a management event, on by default
    return [{"eventSource": "bedrock.amazonaws.com", "eventName": "InvokeModel", "arn": ROLE + role,
             "requestParameters": {"modelId": "amazon.titan-embed-text-v2:0"}}] * n
def mantle(role, n):                                      # bedrock-mantle: a data event, off by default
    return [{"eventSource": "bedrock-mantle.amazonaws.com", "eventName": "CreateInference", "arn": ROLE + role,
             "requestParameters": {"model": "an-embedding-model"}}] * n

calls = (runtime("rag-app", 2_100) + runtime("nightly-index", 9_000) + runtime("intern-laptop", 3_800)
         + mantle("intern-laptop", 6_500))
searches = {"rag-app": 2_100}                             # from the application's own retrieval events
jobs = {"nightly-index": 9_200}                           # registered jobs, and the chunks changed that night

def report(data_events_on):
    seen = defaultdict(int)
    for e in calls:
        if e["eventSource"] == "bedrock.amazonaws.com" or data_events_on:
            seen[e["arn"].rsplit("/", 1)[1]] += 1
    for role, n in sorted(seen.items()):
        lone = n - searches.get(role, 0)                  # embedding calls that no search explains
        if role in jobs:
            note = "expected" if n <= 1.1 * jobs[role] else "job ran wild"
        else:
            note = "ALARM, no search and no job explains them" if lone > 500 else "expected"
        print(f"   {role:14}{n:>7,} calls{lone:>8,} without a search   {note}")

print("CloudTrail as it comes, management events only"); report(False)
print("with data events for bedrock-mantle turned on"); report(True)
```

```text
CloudTrail as it comes, management events only
   intern-laptop   3,800 calls   3,800 without a search   ALARM, no search and no job explains them
   nightly-index   9,000 calls   9,000 without a search   expected
   rag-app         2,100 calls       0 without a search   expected
with data events for bedrock-mantle turned on
   intern-laptop  10,300 calls  10,300 without a search   ALARM, no search and no job explains them
   nightly-index   9,000 calls   9,000 without a search   expected
   rag-app         2,100 calls       0 without a search   expected
```

The nightly job makes the most calls and is fine, because about as many chunks had changed. The laptop role is the problem. With the default settings you see 3,800 of its calls. With data events turned on you see 10,300, so the larger part was hidden. Nothing in the first report says that something is missing.

**What these logs do not prove.** They hold no model weights. They do not explain a slow answer, because the search and the text generation take time as well. They also say nothing about encryption. For that, look at the KMS key of the vector store and at the TLS settings of the client. If you store the prompts, encrypt the log too. The companion textbook runs a week with seven callers and shows how a patient thief stays below every limit on volume
([unusual embedding requests](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#unusual-embedding-requests-harvesting-probing-or-a-night-job)).

### Check your understanding: the quiet laptop

A company moves its RAG application from `bedrock-runtime` to `bedrock-mantle`. The next day the dashboard for embedding calls, which reads CloudTrail management events, drops to zero. Users notice no change. What explains this?

- **A.** The calls are now data events, which CloudTrail records only after they are turned on
- **B.** The new endpoint answers from a cache, so the application makes no embedding calls
- **C.** CloudTrail needs a few days before it can show the calls of a new Bedrock endpoint
- **D.** The embedding model was switched off, and the application now sends plain text only

```{admonition} Answer
:class: dropdown
**A.** Inference on `bedrock-mantle` is a data event, off by default, and its event source has a different name. The application still searches, so the embedding calls still happen, and only the record is missing. Turn on data events and update the filter before the move, and set an alarm for a dashboard that drops to zero.
```

## One question, many right answers: filters for country, date, and source

Ask a search index how many days of emergency supplies a household should keep, and it returns three days, a week, ten days, and a
blogger's thirty. Each of the first three is right, for somebody. France and the United Kingdom advise about three days, Sweden and Norway up to a week
([The Vibes](https://www.thevibes.com/articles/world/129067/thirty-three-countries-urge-households-to-stockpile-essential-supplies-for-emergencies)),
and Germany ten days if possible
([Civilian Survival Handbook](https://civiliansurvivalhandbook.com/articles/europe-72-hour-preparedness/)). Norway itself used to say three days and raised the number in
2024 ([Sovereign Canadian](https://www.sovereigncanadian.com/food-water/governments-stockpiling-food-emergency-preparedness-2026/)). A model that receives
all of these passages may pick one, average them, or blend them into a sentence that is true nowhere. Tax rules, medicine labels, visa
rules, and school calendars have the same shape.

The companion textbook explains the advice itself and whether it is related to the cyberattacks of late 2026
([Offline fallbacks](https://book.com.puter.tips/chapters/05_risk/chapter05.html#offline-fallbacks-72-hour-supplies-cash-and-paper-records)). For a
Bedrock application the work is in retrieval, because similarity search cannot tell the passages apart. They say nearly the same thing
in nearly the same words. Four rules fix it.

1. **Put the facts that decide the answer into metadata** when a document is ingested: country, issuer, whether the issuer is official, the
   date, and whether a newer version has replaced it.
2. **Let code build the filter** from the user's profile, as in the tenant filter earlier in this chapter. If the country is missing, ask. Do not
   guess it from the language, because German is spoken in several countries with different advice.
3. **Answer with the issuer and the date**, so that a reader can check the answer next year.
4. **Say so when nothing passes.** An empty result is an answer too: no official source for this country, please ask the national agency.

{ref}`Figure 3.12 <fig-bk-country-filter>` follows one question. Step 1 asks it, Step 2 settles the country in code, and Step 3 filters the search. In
Step 4 the model answers from what is left. Step 5 is the step that is easy to forget: advice about an outage has to survive the outage, so
the application offers a printed card with a date.

```{figure} ../_static/figures/bk_country_filter.*
:name: fig-bk-country-filter
:alt: Five numbered steps. Step 1, a user asks how many days of supplies to keep, and 3, 7, or 10 could each be right. Step 2, code takes the country from the profile or asks the user, and never guesses it from the language. Step 3, the search keeps only passages that pass every filter, the user's own country, a government body as issuer, and still in force, so Norway's old three days and a blogger's thirty are left out. Step 4, the model answers from those with issuer and date, and if nothing is left it says so and points to the national agency. Step 5, a printed card with a date, because the assistant is offline when it is needed most.
:width: 95%
:align: center
:class: anim-fig

Figure 3.12: One question with several right answers, filtered by country, issuer, and date before the model sees it
```

```python
# One question, many right answers: a Retrieve filter in the form Bedrock Knowledge Bases accept, tested on toy data.
# No AWS calls: matches() evaluates the two operators used here, and the passages stand in for a small index.
PASSAGES = [dict(zip(("country", "issuer", "official", "in_force", "year", "text"), row)) for row in (
    ("NO", "DSB", True, False, 2018, "Be ready for 3 days."),      # replaced in 2024
    ("NO", "DSB", True, True, 2024, "Be ready for a week."),
    ("SE", "MCF", True, True, 2024, "Be ready for a week."),
    ("DE", "BBK", True, True, 2025, "Be ready for 10 days, if possible."),
    ("GB", "UK Government", True, True, 2026, "Be ready for 3 days."),
    ("GB", "a blog", False, True, 2026, "Store 30 days!"),
)]

def build_filter(country):                     # code builds this from the user's profile, never from the model's text
    return {"andAll": [{"equals": {"key": "country", "value": country}},
                       {"equals": {"key": "official", "value": True}},
                       {"equals": {"key": "in_force", "value": True}}]}

def matches(passage, flt):
    if "andAll" in flt:
        return all(matches(passage, f) for f in flt["andAll"])
    return passage[flt["equals"]["key"]] == flt["equals"]["value"]

def answer(country):
    if country is None:
        return "Which country are you in? The advice differs."
    found = [p for p in PASSAGES if matches(p, build_filter(country))]
    if not found:
        return f"I have no official source for {country}. Please check your national civil protection agency."
    if len({p["text"] for p in found}) > 1:
        return "My sources disagree, so a person needs to review them."
    p = found[0]
    return f"{p['text']} ({p['issuer']}, {p['year']})"

print("no filter, everything the search could return:")
print("  ", sorted({p["text"] for p in PASSAGES}))
print("with the filter:")
for country in ("NO", "SE", "DE", "GB", "FR", None):
    print(f"   {str(country):<6}{answer(country)}")
```

```text
no filter, everything the search could return:
   ['Be ready for 10 days, if possible.', 'Be ready for 3 days.', 'Be ready for a week.', 'Store 30 days!']
with the filter:
   NO    Be ready for a week. (DSB, 2024)
   SE    Be ready for a week. (MCF, 2024)
   DE    Be ready for 10 days, if possible. (BBK, 2025)
   GB    Be ready for 3 days. (UK Government, 2026)
   FR    I have no official source for FR. Please check your national civil protection agency.
   None  Which country are you in? The advice differs.
```

The filter dictionary has the form that the Retrieve call takes in its vector search configuration
([query configurations](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html)), so the test and the application can share it. Norway gets the new
answer only because someone marked the old page as replaced. That is an ingestion job, not a model skill, and it needs an owner. France gets no answer in this toy index, which is
better than Germany's.

**When the answer moves every minute.** Some questions have no stable document at all. In December 2026 the shares of Xerox more than doubled in five
trading days after a report that companies were printing records, while the company itself had announced nothing
([Stock Analysis](https://stockanalysis.com/news/xerox-kodak-surge-cyberattack-paper-microfilm/)). A knowledge base that was synced last week cannot
answer a question about today's price, and a passage that explains a rise is a reporter's reading of it, not a proven cause. Send such
questions to a live data tool, show the time of the figure, name who gives the explanation, and do not let the assistant recommend a trade.

### Check your understanding: the wrong country's advice

Try this question before you open the answer. A family in Norway asks a preparedness assistant how long its supplies
should last. The assistant says three days and cites an official Norwegian page. The advice was raised to a week
in 2024. Which change fixes the cause?

- **A.** Return more results for each question, so that both pages reach the model
- **B.** Switch to a larger model, whose training data includes the newer advice
- **C.** Filter out pages that were replaced, so that only advice in force is found
- **D.** Tell the model in its prompt to be careful with any number that it gives

```{admonition} Answer
:class: dropdown
**C.** The country and the issuer were right, and the page was old, so the index has to know that it was replaced, and
someone has to own that job. More results hand the model a conflict to settle by chance. A larger model still answers
from the passage it receives. A prompt cannot tell it which page is in force.
```

## Which banks were attacked? Let the model extract, and let code count

A user asks a news assistant which banks faced cyberattacks this month. One newspaper lists seven Indian banks
([Inshorts, citing Mint](https://inshorts.com/en/news/r9ohnuwi-1)), another lists seven with a different member
([Sakshi Post](https://www.sakshipost.com/news/technology/digital-banking-danger-seven-banks-face-cybersecurity-challenges-484399)), and a third lists ten for the whole year
([The420](https://the420.in/indian-banks-cyber-incidents-2026/)). The banks themselves reported different things: an attempt, a service closed as a
precaution, a data leak, and unauthorized transactions. The companion textbook sorts them
([Seven banks in one headline](https://book.com.puter.tips/chapters/14_incident_response/chapter14.html#seven-banks-in-one-headline-what-each-one-reported)). A model
that reads all of this and writes one sentence can turn an attempt into a breach, add up two lists, or repeat a claim that the bank has denied.

The filter of the previous section picks the right passage. Here every passage is needed, so the work is split differently. **The model reads, and code decides and
counts.** Five steps do it.

1. **Keep the report** with its date and source.
2. **Let the model extract one record for each bank and effect**: bank, effect, status, source, and the sentence that supports it, copied word for word. Structured output
   gives the record a fixed form ({doc}`01-langchain-modules`).
3. **Check each record in code.** The copied sentence has to stand in the report, and the report has to name the bank. If the sentence says denied, attempted, or suspected, the status may not say
   confirmed. Map every spelling to one name, so that no bank is counted twice.
4. **Count in code** for one definition at a time, such as money moved or service stopped.
5. **Answer with the number, the definition, the date, and the sources.** A count without them cannot be compared with another one.

{ref}`Figure 3.13 <fig-bk-extract-count>` shows the five steps and what the third one does with three records.

```{figure} ../_static/figures/bk_extract_count.*
:name: fig-bk-extract-count
:alt: Five numbered steps from left to right and a panel below. Step 1, reports arrive with a date and a source. Step 2, the model extracts one record for each bank and must copy the sentence that supports it. Step 3, code checks that the sentence stands in the report, that the status word fits it, and that the bank is known. Step 4, code counts the accepted records for the question that was asked. Step 5, the answer gives the number, the definition, the date, and the sources. The panel shows three records. For CSB Bank the sentence says detected unauthorised transactions, and the record is accepted. For State Bank of India the record says confirmed, but the report says that the bank denied the claim, so the record goes to a person. For a bank that no report names, the sentence is missing and the record is rejected.
:width: 95%
:align: center
:class: anim-fig

Figure 3.13: The model extracts records with their supporting sentences, and code checks and counts them
```

```python
"""Which banks were attacked? The model extracts records with a copied sentence; code checks them and counts. No AWS calls."""
REPORTS = {  # source id: (date, text), shortened from public reports of December 2026
    "r1": ("2026-12-24", "CSB Bank detected unauthorised transactions in certain customer accounts. Paused services are back."),
    "r2": ("2026-12-14", "Kotak Mahindra Bank said its services were down for 19 hours. It has found no loss so far."),
    "r3": ("2026-12-10", "State Bank of India denied reports that its website had been defaced."),
    "r4": ("2026-12-22", "Punjab & Sind Bank detected an attempted cyber security incident and found no financial loss.")}
FIELDS = ("bank", "effect", "status", "source", "quote")
EXTRACTED = [dict(zip(FIELDS, row)) for row in (         # stands for the model's structured output
    ("CSB Bank", "money moved", "confirmed", "r1", "detected unauthorised transactions in certain customer accounts"),
    ("CSB Bank", "service stopped", "confirmed", "r1", "Paused services are back"),
    ("Kotak Mahindra Bank", "service stopped", "confirmed", "r2", "services were down for 19 hours"),
    ("State Bank of India", "website defaced", "confirmed", "r3", "denied reports that its website had been defaced"),
    ("Punjab & Sind Bank", "none reported", "attempted", "r4", "detected an attempted cyber security incident"),
    ("Example Bank", "money moved", "confirmed", "r2", "customers lost money during the outage"))]
CAUTION = {"denied": "denied", "attempted": "attempted", "suspected": "suspected"}   # word in the text: status it allows

def check(rec):
    text = REPORTS[rec["source"]][1]
    if rec["quote"] not in text or rec["bank"] not in text:
        return "rejected", "the sentence is not in the report"
    for word, allowed in CAUTION.items():
        if word in rec["quote"] and rec["status"] != allowed:
            return "to a person", f"the text says {word}, the record says {rec['status']}"
    return "accepted", ""

accepted = []
for rec in EXTRACTED:
    verdict, why = check(rec)
    accepted += [rec] if verdict == "accepted" else []
    print(f"{rec['bank']:<21}{rec['effect']:<17}{verdict:<13}{why}")

def count(effect):
    found = sorted({r["bank"] for r in accepted if r["effect"] == effect and r["status"] == "confirmed"})
    return f"{len(found)} ({', '.join(found)}), confirmed, in {len(REPORTS)} reports up to {max(d for d, _ in REPORTS.values())}"

print()
for effect in ("money moved", "service stopped"):
    print(f"{effect}: {count(effect)}")
```

```text
CSB Bank             money moved      accepted     
CSB Bank             service stopped  accepted     
Kotak Mahindra Bank  service stopped  accepted     
State Bank of India  website defaced  to a person  the text says denied, the record says confirmed
Punjab & Sind Bank   none reported    accepted     
Example Bank         money moved      rejected     the sentence is not in the report

money moved: 1 (CSB Bank), confirmed, in 4 reports up to 2026-12-24
service stopped: 2 (CSB Bank, Kotak Mahindra Bank), confirmed, in 4 reports up to 2026-12-24
```

Two of six records did not pass. The State Bank of India record copied a real sentence and drew the opposite conclusion from it, which the status check caught. The record for Example Bank rests on a sentence
that no report contains. Punjab & Sind Bank stays in the data as an attempt and does not enter either count.

The check has limits. A copied sentence proves that the words exist and not that the model chose the right effect, and a list of three caution words misses others, such as alleged. Let a person review a
sample of the accepted records, and add the words that the sample brings up. The reports can also be wrong or out of date, so run the extraction again when a bank files an
update, and let the newer record replace the older one.

### Check your understanding: a count that nobody can compare

Try this question before you open the answer. An assistant reads forty news reports and answers that nine banks were breached this month. A reviewer finds that three of them had reported
attempts only, and that one is counted twice under two names. Which change fixes the cause?

- **A.** Ask the model to think step by step before it gives the final number
- **B.** Give the model all forty reports again and take the most common count
- **C.** Store checked records with a status and one name per bank, and count in code
- **D.** Show the user a note that numbers from the assistant may not be accurate

```{admonition} Answer
:class: dropdown
**C.** The error is in the data behind the number: a status that was lost and a name that was not unified. Checked records keep both, and code counts them the same way every
time. More reasoning or a repeated count works on the same unsorted text, and a note tells the user about the problem without fixing it.
```

## Did the same people do it? Let code check every link

The next question to the news assistant is harder: is one group behind all these attacks? On December 28, 2026, one summary counted ten Indian banks in two weeks and
said that no common link had been found ([Inshorts](https://inshorts.com/en/news/10-indian-banks-hit-by-cyberattacks-during-christmas-fortnight-1798448875872)). A second counted at least eight
([Moneycontrol](https://www.moneycontrol.com/news/business/banks/8-banks-in-14-days-what-s-behind-the-string-of-cyber-incidents-at-axis-bank-kotak-and-others-14112310.html)). A third counted eleven institutions and
also found no evidence of one coordinated attack
([Moneylife](https://www.moneylife.in/article/axis-bank-saraswat-bank-latest-as-cyberattacks-hit-11-indian-financial-institutions-in-14-days/82584.html)). A model that reads ten reports about one topic
from two weeks can easily write *coordinated campaign*, because the words fit the story. No report contains that fact.

The companion textbook explains why close dates prove so little
([Fourteen notices in fifteen days](https://book.com.puter.tips/chapters/14_incident_response/chapter14.html#fourteen-notices-in-fifteen-days-one-campaign-or-many)). The rise can come from more
reporting, and a shared clue counts only if unrelated incidents hardly ever have it. The assistant needs that rule in code. It extends the previous section: there, code checked single facts, and here it checks
claims about **two records at once**.

1. **Store the clues with each incident record**: addresses, accounts, vendors, and file hashes, each copied from the report.
2. **Ask the model to name the shared clue** for every link that it proposes. A link without a clue is an opinion. Structured output with one field for each part does this.
3. **Check two things in code.** The clue has to stand in both records. It also has to be rare, so count how often it appears in logs or reports that have nothing to do with the case.
4. **Search the draft for words that claim a link**, such as *coordinated* or *campaign*, and hold the draft if the checked links do not cover all the incidents that it speaks about.
5. **Write the rest as unknown, with a date.** *No link is known as of December 29* stays true if a link turns up later.

A person decides about the links that pass. The check removes claims without evidence, and it cannot prove who the attacker is.

{ref}`Figure 3.14 <fig-bk-link-claims>` shows the steps and four proposed links.

```{figure} ../_static/figures/bk_link_claims.*
:name: fig-bk-link-claims
:alt: Four numbered steps from left to right and a panel below. Step 1, incident records arrive, each with the clues that it contains. Step 2, the model writes a draft and must name the shared clue for every link that it claims. Step 3, code checks that the clue stands in both records and how often unrelated logs contain it. Step 4, the answer names possible links with their clue and says for the rest that no link is known as of a date. The panel shows four proposed links. Bank A and Bank B, the same payee account, is a possible link. Bank B and Bank C, the same address, is weak because 31 percent of unrelated logs contain it. Bank A and Bank C, an address that only one record contains, is no link. Bank C and Bank D, the same week, is no link.
:width: 95%
:align: center
:class: anim-fig

Figure 3.14: The model has to name the clue behind every link, and code checks whether both records contain it and whether it is rare
```

```python
"""May the summary say that two incidents are linked? The model proposes links; code checks the shared clue. No AWS calls."""
from datetime import date

RECORDS = {  # incident id: (who, clues that the record contains); invented names, addresses reserved for documentation
    "i1": ("Bank A", {"address 203.0.113.7", "payee account 7731"}),
    "i2": ("Bank B", {"address 198.51.100.20", "payee account 7731"}),
    "i3": ("Bank C", {"address 198.51.100.20"}),
    "i4": ("Bank D", set())}
SEEN_ELSEWHERE = {"address 203.0.113.7": 0.00, "address 198.51.100.20": 0.31, "payee account 7731": 0.00}   # share of unrelated logs
LINK_WORDS = ("coordinated", "campaign", "same attacker", "linked")

DRAFT = "Four banks were hit in a coordinated campaign this week."                   # stands for the model's text
PROPOSED = [("i1", "i2", "payee account 7731"), ("i2", "i3", "address 198.51.100.20"),
            ("i1", "i3", "address 203.0.113.7"), ("i3", "i4", "same week")]          # stands for its structured output

def check(a, b, clue, limit=0.01):
    if not all(clue in RECORDS[i][1] for i in (a, b)):
        return "no link", "the clue does not stand in both records"
    if SEEN_ELSEWHERE.get(clue, 1.0) > limit:
        return "weak", f"{SEEN_ELSEWHERE.get(clue, 1.0):.0%} of unrelated logs have it too"
    return "possible link", "rare, and in both records"

kept = []
for a, b, clue in PROPOSED:
    verdict, why = check(a, b, clue)
    kept += [(a, b, clue)] if verdict == "possible link" else []
    print(f"{RECORDS[a][0]} and {RECORDS[b][0]}  {clue:<23}{verdict:<15}{why}")

named = {i for a, b, _ in kept for i in (a, b)}
too_strong = [w for w in LINK_WORDS if w in DRAFT.lower()] if len(named) < len(RECORDS) else []
print(f"\ndraft:  {DRAFT}\n        held, no clue covers all {len(RECORDS)} for: {', '.join(too_strong)}")
links = "; ".join(f"{RECORDS[a][0]} and {RECORDS[b][0]} share {c}, a possible link" for a, b, c in kept)
rest = " and ".join(RECORDS[i][0] for i in RECORDS if i not in named)
print(f"answer: {len(RECORDS)} banks reported incidents. {links}. No link is known for {rest} as of {date(2026, 12, 29)}.")
```

```text
Bank A and Bank B  payee account 7731     possible link  rare, and in both records
Bank B and Bank C  address 198.51.100.20  weak           31% of unrelated logs have it too
Bank A and Bank C  address 203.0.113.7    no link        the clue does not stand in both records
Bank C and Bank D  same week              no link        the clue does not stand in both records

draft:  Four banks were hit in a coordinated campaign this week.
        held, no clue covers all 4 for: coordinated, campaign
answer: 4 banks reported incidents. Bank A and Bank B share payee account 7731, a possible link. No link is known for Bank C and Bank D as of 2026-12-29.
```

Four links were proposed and one passed. Bank A and Bank B share a payee account that nobody else's records contain. The address that connects Bank B and Bank C looks like evidence until you see that 31 percent of
unrelated logs contain it too, as you would expect from a popular proxy service. The third link names an address that stands in only one record, a mistake that is easy to miss when a person reads quickly. *Same week* is not a clue in
any record, so code rejects it.

The words *coordinated campaign* never reach the user, because one possible link covers two of four banks. In your system, put this check behind the model and in front of the user, next to the contextual grounding check
of Module 2. That check scores whether the source supports an answer. This one asks a narrower question that a score can miss: which clue, in which two records, and how rare?

The share of unrelated logs is the weak point of the method. The numbers here are invented. In practice, take them from your own logs and from shared threat reports, update them, and treat a clue that you have never counted as
common. The code does that with the default value 1.0.

**Read silence as silence.** Clues are not the only thing that a model fills in. Ten of the December notices are letters to the stock exchanges. The letter of Bank of Maharashtra reports an incident and does not mention money, while
the police put the theft at that bank at 92.5 crore rupees
([what ten letters state](https://book.com.puter.tips/chapters/14_incident_response/chapter14.html#what-ten-letters-state-and-what-they-leave-out)). A model that writes *money moved: no* because the letter does not mention money has turned silence into a fact.
Give every field three values, *yes*, *no*, and *not stated*. Require a sentence copied from the source for *yes* and for *no*, and let code set *not stated* when the sentence is missing or does not stand in the source. In that set of letters, six of ten say nothing
about money. With only *yes* and *no*, the record would hold six entries without evidence, and at least one of them would be wrong.

### Check your understanding: ten reports and one word

Try this question before you open the answer. A security assistant summarizes ten incident reports from one week and calls them a coordinated campaign. None of the reports says so. Which change fixes the
cause?

- **A.** Give the assistant more reports from the same week, so that a pattern becomes easier to see
- **B.** Have the model name the shared clue for each link, and let code look for it in both records
- **C.** Lower the temperature, so that the assistant writes the same summary for the same ten reports
- **D.** Add a sentence to the end of each summary that the assistant can make mistakes about attackers

```{admonition} Answer
:class: dropdown
**B.** The word claims a link, and no evidence was asked for. A named clue can be checked in both records, and a missing one stops the claim. More reports from the same week add more close dates, a low
temperature repeats the same unsupported word, and a warning at the end leaves it in the text.
```

## Multimodal embeddings and multimodal RAG

RAG extends beyond text. Multimodal models face three classic challenges:
**representation** (efficiently encoding different modalities without redundancy),
**alignment** (relating elements across modalities, an image and its caption), and
**translation** (mapping one modality to another, where relationships are often
open-ended). **Multimodal embeddings** solve this by placing different modalities
in one **joint embedding space**, where similar objects, whether text or image,
sit close together and the model preserves semantic similarity within and across
modalities.

This enables **cross-modal retrieval**. Rather than describing every image in text
and doing lexical search (which fails when similar content lacks similar words),
**multimodal RAG** uses the same embedding model for both the vector database and
the query, so images can be used for retrieval, for prompting, or both.

```{admonition} AWS in practice
:class: note
Amazon Bedrock Knowledge Bases provides managed RAG: you connect a data source,
Bedrock handles chunking, embedding (with Titan or other embedding models), vector
storage, and retrieval, and returns answers with **citations** (the explainability
feature from Module 2). Titan multimodal embeddings power the cross-modal
retrieval above.
```

## In the news

RAG has become the default pattern for grounding enterprise LLMs, and the frontier
has moved to **agentic RAG**, systems that decide *when* and *what* to retrieve,
and **rerankers** and hybrid (keyword plus vector) search to boost precision.
Long-context models complement rather than replace RAG: retrieval keeps cost down
and provides the citations that make answers auditable.

## Hands-on labs

Implement RAG and multimodal RAG on Amazon Bedrock in
{doc}`labs/Lab-3/lab3a-retrieval_augmented_generation` and
{doc}`labs/Lab-3/lab3b-multimodal_rag`.

## Key takeaways

The points below summarize how to build and maintain a RAG system.

- **Embedding calls are a signal**: compare them with searches and registered jobs, and check that the endpoint you use is
  logged at all, because `bedrock-mantle` inference reaches CloudTrail only as data events.
- **Grounding** aligns outputs with fact and context; **RAG** does it by retrieving
  external data into the prompt, with no training.
- RAG is **retrieve, augment, generate**, built on **chunking**, a **vector
  database**, **similarity search**, and optionally **rerankers**.
- **Fine-tuning** bakes knowledge into weights (slow-changing data); **RAG** fetches
  current data at query time.
- **Multimodal embeddings** put text and images in one space, enabling **multimodal
  RAG**.
- **GraphRAG** adds a knowledge graph of entities and relationships to vector
  search. Retrieved text is untrusted input: filter it by the user's permissions
  and guard against indirect prompt injection.
- A **vector database** stores embeddings and finds the most similar ones fast with
  approximate nearest neighbor indexes such as HNSW. Turn on **hybrid** search when
  queries carry identifiers, and protect the vectors like the documents, because
  embedding inversion recovers much of the text.
- Keep tenants apart with a **pool** (one knowledge base and a server-built tenant filter), a **bridge** (a
  knowledge base per tenant in a shared collection), or a **silo** (everything per tenant behind its own IAM role);
  take the tenant from the verified token, refuse tokens without it, and test with canary documents.
- Only a **retrieval event** your application writes shows which documents came back
  for which user and whether the access filter ran. Log the verified user, the
  filter, and each document ID with its labels and source on every Retrieve call.
- When one question has **several right answers**, filter by country, issuer, and date in code before the model sees the
  passages, show the issuer and the date, and say so when nothing official is left.
- When an answer is **a count over many reports**, let the model extract records with a copied sentence and a status, and let code
  check and count them. Give the number with its definition, its date, and its sources.
- Before an assistant writes that **two incidents are linked**, make it name the shared clue, and let code check that the clue
  stands in both records and is rare elsewhere. Without one, write that no link is known as of the date.
- Store what a source leaves out as **not stated**, never as *no*. Ask for a copied sentence behind every *yes* and every *no*.

Next, we let models act, not just retrieve, with agents.

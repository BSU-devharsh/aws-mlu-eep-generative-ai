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

{ref}`Figure 3.3 <fig-bk-finetune-vs-rag>` draws the same comparison. On the left, step 1 takes roughly 100 to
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

Figure 3.3: Fine-tuning changes the model; RAG changes what the model sees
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

{ref}`Figure 3.4 <fig-bk-rag>` draws both halves. Indexing runs once and again on every update: step 1 takes documents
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

Figure 3.4: Retrieval-augmented generation: index once, then retrieve, augment, generate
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

{ref}`Figure 3.5 <fig-bk-vectordb>` has four panels. Steps 1 and 2 show what a vector database does: document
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

Figure 3.5: Vector stores behind a Bedrock knowledge base: HNSW, hybrid search, and embeddings that leak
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

- **A.** Joining tables from several relational databases
- **B.** Following relationships between entities in a graph
- **C.** Storing embeddings and finding the most similar vectors quickly
- **D.** Running exact keyword queries over log files

```{admonition} Answer
:class: dropdown
**C.** A vector database indexes embeddings and answers similarity queries with approximate nearest neighbor algorithms such as HNSW. Joins (A) belong to a relational database and graph traversal (B) to a graph store. Exact keyword search (D) belongs to a search engine, though hybrid systems may add it alongside vector search.
```

#### Check your understanding: protecting embeddings

Try this question before you open the answer. Why should the embeddings of sensitive documents be protected like the documents themselves?

- **A.** Embeddings take more storage than the documents
- **B.** Embedding inversion techniques can recover meaningful parts of the original text
- **C.** Embeddings cannot be encrypted at rest
- **D.** Hybrid search returns the embeddings to the user

```{admonition} Answer
:class: dropdown
**B.** Vec2Text recovered 92 percent of 32-token inputs exactly from their embeddings, so a vector store is in effect a copy of its documents. Size (A) is not the issue, vector stores can be encrypted (C), and hybrid search returns text passages, not embeddings (D).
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

## Retrieval telemetry: who got which documents, under what filter

The checks above watch the index. After a suspected leak, an investigator asks a different question: which documents
came back for which user, and did the access filter run? Only **retrieval telemetry**, an event your application
writes after every Retrieve call, can answer it. The OWASP entry for vector and embedding weaknesses lists detailed,
immutable logs of retrieval activities as a mitigation beside permission-aware retrieval
([LLM08:2025](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/)). The companion textbook
works the same case in runnable code
([Retrieval telemetry](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#retrieval-telemetry-which-documents-came-back-for-whom-and-under-what-filter)).
{ref}`Figure 3.6 <fig-bk-retrieval-telemetry>` follows one request and the records it leaves.

```{figure} ../_static/figures/bk_retrieval_telemetry.*
:name: fig-bk-retrieval-telemetry
:alt: Three rows of numbered steps. Step 1, Alice, whose groups are all and eng, asks a RAG application to summarize the salary bands. Step 2, the application resolves her identity to her groups, but the summarize route never passes the access filter. Step 3, the knowledge base returns chunk d2, which only the hr group may read. Step 4, the model receives the chunk text. Step 5, the answer quotes the salary bands and looks like a good answer. Step 6 shows the four records the request leaves. The answer itself names no document. The API audit log, like a CloudTrail data event that is off by default, says only that the application's role called Retrieve on kb-1. The model invocation log, also off by default, holds the prompt text but no document ID, label, or end user. The retrieval event, which the application must write itself, records the user alice, her groups, the route, the filter as none, and d2 with its allowed group hr, so a rule can flag a leak. Step 7, three detections that only retrieval events support. A leak is a returned chunk whose groups do not meet the user's. A scope violation is an untrusted external email that reaches the model with finance data, the pattern behind EchoLeak. Silent denial is a user whose name resolves to no groups getting zero results again and again. Step 8, the fields to log, which are the trace ID, the verified end user and groups, the filter or none, index version and top k, each document ID with its labels, source, and score, and which chunks went to the model. The OpenTelemetry retrieval span covers top k, document IDs, and the query, so add the user, the filter, and the labels yourself.
:width: 95%
:align: center
:class: anim-fig

Figure 3.6: One request, four records: only the retrieval event shows who got which documents, and under what filter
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

Try this question before you open the answer. A Bedrock RAG application calls Retrieve with its own IAM role and a
metadata filter built from each user's groups. Model invocation logging and CloudTrail data events for the knowledge
base are both on. A manager asks whether a contractor received a confidential document last Tuesday. Which record can
answer?

- **A.** The CloudTrail data event for Retrieve
- **B.** The model invocation log
- **C.** A retrieval event the application wrote with the verified end user, the filter, and the returned document IDs
- **D.** The knowledge base application logs

```{admonition} Answer
:class: dropdown
**C.** Only the application knows which person a request came from and which filter it built, and only its own
event ties them to the returned document IDs. CloudTrail (A) names the IAM identity that made the request, here the
application's role, and the model invocation log (B) holds the prompt text without document IDs, labels, or the end
user. The knowledge base application logs (D) track ingestion jobs, not queries.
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
- Only a **retrieval event** your application writes shows which documents came back
  for which user and whether the access filter ran. Log the verified user, the
  filter, and each document ID with its labels and source on every Retrieve call.

Next, we let models act, not just retrieve, with agents.

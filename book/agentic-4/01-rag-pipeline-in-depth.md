---
title: "Chapter 1: The RAG Pipeline in Depth"
---

(bk-ag4-pipeline)=
# Chapter 1: The RAG Pipeline in Depth

{doc}`../module-3/03-retrieval-augmented-generation` introduced retrieval-augmented generation: chunking, vector
search, rerankers, HNSW, and hybrid search. This chapter follows the first half of the course's Agentic RAG module
and goes one level deeper into each stage an agent depends on: parsing, chunking strategies, embeddings, vector
stores on AWS, exact and approximate search, and the Bedrock Knowledge Bases APIs.

## Why it matters

An agent can only reason over what retrieval hands it. Most poor RAG answers trace back to an early stage: a table
lost in parsing, a fact split across two chunks, an index tuned for speed at the cost of recall, or the right chunk
buried in the middle of a long context.

## Why RAG, and when not

The course lists four limits of a model on its own: it lacks specialized or proprietary knowledge, its knowledge stops
at a training cutoff, it can state plausible falsehoods, and it cannot say where a statement came from. RAG addresses
all four by retrieving relevant passages at query time and adding them to the prompt, a form of in-context learning.
Traditional RAG works well for single-fact lookups, summaries of one document, and questions answered by one or two
passages from a clean, well-indexed source. The next chapter covers what agents add when that is not enough.

## Parsing

**Parsing** cleans, extracts, and prepares content from raw files, such as PDF, HTML, Word documents, images, and
audio, into a faithful, machine-usable form, usually as an asynchronous job before any query arrives. Tables, figures,
and layout are where naive text extraction fails. Bedrock Knowledge Bases offers advanced parsing with foundation
models or Bedrock Data Automation for such documents.

## Chunking

Long documents retrieve poorly as single units, so they are split into **chunks**, retrieval-sized pieces that are
embedded, indexed, and returned on their own. Amazon Bedrock Knowledge Bases supports five strategies for text
([Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking.html)):

- **Default:** chunks of about 300 tokens that keep sentences whole.
- **Fixed-size:** a maximum number of tokens per chunk and an overlap percentage.
- **Hierarchical:** large parent chunks for context and small child chunks for precise matching.
- **Semantic:** boundaries placed where the meaning shifts between sentences, with a buffer of neighboring sentences
  and a breakpoint percentile threshold.
- **No chunking:** each document is one chunk, for documents you have already split.

The course also shows **recursive** chunking, which tries a list of separators such as paragraphs, then sentences,
until pieces fit, and **sentence** splitting. There is no universal best size. Small chunks of about 50 to 150 tokens
suit precise fact lookup but enlarge the index; large chunks of 2,000 tokens or more suit summarization and code but
fill the context window quickly. Overlaps of 10 to 20 percent are a common starting point. For audio and video the
equivalent is **segmentation**; with Amazon Nova multimodal embeddings, Bedrock splits media into segments of 1 to 30
seconds, 5 by default.

## Embeddings

An **embedding** is a vector that captures meaning, so that related texts sit close together and **cosine
similarity**, the cosine of the angle between two vectors, measures how alike they are. RAG systems embed whole chunks
as sentence or passage embeddings, not single words. **Multimodal** embedding models map text, images, audio, and
video into one shared space, so a text query can retrieve an image ({doc}`../module-3/03-retrieval-augmented-generation`).
Embeddings also learn the biases of their training text: Bolukbasi and colleagues found analogies such as *man is to
computer programmer as woman is to homemaker* in widely used word embeddings
([NeurIPS 2016](https://dl.acm.org/doi/10.5555/3157382.3157584)). Retrieval that ranks by similarity can carry that
bias into what an agent reads.

## Storing and indexing vectors

**Indexing** builds search-optimized structures over the stored vectors: an inverted index for exact word matching,
or graph- and cluster-based structures for similarity search. The course lists AWS vector stores and when each fits:

- **Amazon Aurora PostgreSQL** with the pgvector extension, for teams already on PostgreSQL or relational data.
- **Amazon DocumentDB**, for JSON documents stored alongside their embeddings.
- **Amazon Neptune**, for GraphRAG that combines vector similarity with graph traversal.
- **Amazon OpenSearch Service**, for low-latency, high-throughput search, including hybrid search.
- **Amazon S3 Vectors**, generally available since December 2, 2025, which stores up to two billion vectors per index
  and which AWS says reduces the total cost to upload, store, and query vectors by up to 90 percent
  ([What's New](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-s3-vectors-generally-available)).

## Exact and approximate search

**Exact k-nearest-neighbor (kNN)** search compares the query with every vector, so it never misses but slows as the
index grows. **Approximate nearest neighbor (ANN)** search compares only a promising fraction. **HNSW** builds a layered
graph and walks from a sparse top layer down to the nearest neighbors. **IVFFlat** clusters the vectors, then searches
only the clusters whose centers are nearest the query; in pgvector, `lists` sets the number of clusters and `probes`
the number searched. The snippet below compares exact search with an IVF index on 20,000 vectors.

```python
# Exact k-nearest-neighbor search versus an IVF (inverted file) index, the idea behind IVFFlat in pgvector. IVF
# clusters the vectors, then searches only the nprobe clusters whose centroids are nearest the query. Recall@10 is
# the share of the true 10 nearest neighbors that the index returns. 20,000 random clustered vectors, no AWS calls.
import numpy as np
from sklearn.cluster import KMeans

rng = np.random.default_rng(0)
centers = rng.normal(size=(50, 64))
X = (centers[rng.integers(0, 50, 20_000)] + 1.5 * rng.normal(size=(20_000, 64))).astype(np.float32)
X /= np.linalg.norm(X, axis=1, keepdims=True)            # unit vectors: dot product = cosine similarity
queries = X[rng.choice(len(X), 200, replace=False)] + 0.05 * rng.normal(size=(200, 64)).astype(np.float32)

exact = np.argsort(-(queries @ X.T), axis=1)[:, :10]     # brute force: compare with every vector
km = KMeans(n_clusters=100, n_init=1, random_state=0).fit(X)
lists = [np.where(km.labels_ == c)[0] for c in range(100)]

for nprobe in [1, 5, 10, 25]:
    hits, scanned = 0, 0
    for q, truth in zip(queries, exact):
        probe = np.argsort(-(km.cluster_centers_ @ q))[:nprobe]
        cand = np.concatenate([lists[c] for c in probe])
        top = cand[np.argsort(-(X[cand] @ q))[:10]]
        hits += len(set(top) & set(truth)); scanned += len(cand)
    print(f"nprobe {nprobe:2d}: recall@10 {hits / (10 * len(queries)):.3f}, "
          f"vectors compared {scanned / len(queries) / len(X):.1%} of the index")
```

```text
nprobe  1: recall@10 0.631, vectors compared 1.1% of the index
nprobe  5: recall@10 0.955, vectors compared 4.9% of the index
nprobe 10: recall@10 0.977, vectors compared 9.8% of the index
nprobe 25: recall@10 0.992, vectors compared 24.8% of the index
```

Searching one cluster of 100 compared about 1 percent of the vectors but found only 63 percent of the true neighbors.
Five clusters found 95.5 percent while comparing about 5 percent. The number of clusters searched is the recall dial:
measure recall on your own queries and set it, rather than accepting a default. HNSW generally gives better recall for
a given speed and IVFFlat builds faster and uses less memory.

## Retrieval and the Bedrock APIs

Retrieval returns the top *k* chunks, and three optional steps improve them: **reranking** with a stronger model,
**fusion** of several result lists, such as keyword and vector search or several rewrites of the query, often with
reciprocal rank fusion, and **summarization** to compress what is passed on. Order and number matter: models use
information at the start and end of a long context better than in the middle, so more chunks is not always better.

Amazon Bedrock Knowledge Bases manages the pipeline: data source, chunking strategy, embedding model, and vector store.
The `Retrieve` API returns chunks, and `RetrieveAndGenerate` also generates the answer. The course's code samples need
two fixes. In `Retrieve`, `retrievalQuery` is the one required field, and `numberOfResults` and
`rerankingConfiguration` belong inside `vectorSearchConfiguration`, not directly under `retrievalConfiguration`
([API reference](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Retrieve.html)). In
`RetrieveAndGenerate`, the parameter is `retrieveAndGenerateConfiguration`, not `retrievalAndGenerateConfiguration`.

```python
import boto3

client = boto3.client("bedrock-agent-runtime")
response = client.retrieve(
    knowledgeBaseId="KB_ID",                                   # placeholder
    retrievalQuery={"text": "What is the refund window?"},
    retrievalConfiguration={"vectorSearchConfiguration": {"numberOfResults": 5}},
)
```

{ref}`Figure AG4.1 <fig-bk-ag4-pipeline>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag4_pipeline.*
:name: fig-bk-ag4-pipeline
:alt: Six numbered cards. Step 1, parsing extracts clean text, tables, and images from PDF, HTML, and other files, often asynchronously. Step 2, chunking splits the text into retrieval-sized pieces; Bedrock Knowledge Bases offers default, fixed-size, hierarchical, semantic, and no chunking, and audio and video are segmented by time. Step 3, an embedding model turns each chunk into a vector, and cosine similarity compares vectors; embeddings can carry social bias. Step 4, vector stores on AWS include Aurora PostgreSQL, DocumentDB, Neptune for GraphRAG, OpenSearch, and S3 Vectors, which AWS says cuts vector costs by up to 90 percent. Step 5, exact kNN compares every vector, while HNSW and IVFFlat search a fraction; in the chapter's run, IVF with 5 of 100 clusters found 95.5 percent of the true neighbors while comparing 4.9 percent of the vectors. Step 6, retrieval returns the top k chunks, optionally reranked, fused, or summarized, through the Retrieve or RetrieveAndGenerate API.
:width: 95%
:align: center
:class: anim-fig

Figure AG4.1: The RAG pipeline in depth: parse, chunk, embed, index, and retrieve
```

### Check your understanding: chunk size

Try this question before you open the answer. A support bot answers precise questions such as *What is the warranty on
model X200?* from long manuals. Which chunking choice fits best?

- **A.** One chunk per manual, so the model always sees the full context of the product
- **B.** Chunks of about 5,000 tokens, so each one holds a complete section of the manual
- **C.** Chunks that split at a fixed character count, so all embeddings cover equal text
- **D.** Small chunks grouped under larger parent chunks, so a match lands on the exact passage

```{admonition} Answer
:class: dropdown
**D.** Precise lookups need small, focused chunks, and hierarchical chunking adds the parent for context. A whole
manual or a 5,000-token chunk buries one fact among many, so its embedding matches the question poorly, and a fixed
character count cuts sentences and tables apart.
```

### Check your understanding: the recall dial

Try this question before you open the answer. A vector search uses an IVFFlat index, which groups vectors into
clusters and searches only some of them. Results come back fast, but users report that obvious matches are missing.
What should you check first?

- **A.** How many clusters each query searches, compared with an exact search
- **B.** Whether the model's temperature is low enough for it to use every passage
- **C.** Whether the chunk overlap is large enough to repeat each sentence twice
- **D.** Whether the embedding dimension matches the context window of the model

```{admonition} Answer
:class: dropdown
**A.** Searching too few clusters misses neighbors that sit in the next cluster over. Temperature affects generation,
not retrieval. Overlap can matter, but it does not explain why an exact match in the index is skipped, and embedding
dimension and context window are unrelated.
```

## Key takeaways

- Parse carefully: tables and layout are where text extraction fails, and Bedrock offers advanced parsing.
- Bedrock Knowledge Bases chunks by default at about 300 tokens and also offers fixed-size, hierarchical, semantic, and
  no chunking; pick the size for the question type.
- Embeddings make meaning measurable with cosine similarity and carry their training data's biases.
- Choose a vector store for the workload, from Aurora PostgreSQL to S3 Vectors, and treat ANN settings as a recall dial
  to measure.
- Order and number of retrieved chunks matter; fix the course's `Retrieve` and `RetrieveAndGenerate` parameter names
  before running its samples.

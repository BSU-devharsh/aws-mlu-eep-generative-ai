---
title: "Chapter 2: Agentic RAG and Its Evaluation"
---

(bk-ag4-agentic)=
# Chapter 2: Agentic RAG and Its Evaluation

Traditional RAG retrieves once and answers. **Agentic RAG** puts an agent in charge of retrieval: it decides what to
search, where, and how many times, and checks what it found before it answers. This chapter follows the second half of
the course's Agentic RAG module: what agents add, the tools that connect them to knowledge, and how to evaluate both
the retrieval and the answer.

## Why it matters

Many real questions need facts from more than one place, or a search phrased differently from the question. A single
retrieval with the user's words cannot handle them, and an agent that retrieves freely can also retrieve too much, from
the wrong place, or without checking. Evaluation tells the two apart.

## What agentic RAG adds

The course compares the two approaches on four points.

- **Query:** traditional RAG searches with the user's prompt as written; an agent **reformulates** it, for example by
  extracting entities or splitting it into sub-questions.
- **Sources:** traditional RAG has one knowledge base; an agent chooses among **several**, such as a knowledge base, a
  database, an API, or the web.
- **Retrieval:** traditional RAG retrieves once; an agent retrieves **dynamically**, deciding after each result whether
  it needs more, which allows **multi-hop** questions.
- **Validation:** traditional RAG does not check its results; an agent can **validate** that the retrieved passages
  support its answer and cite them.

Agentic RAG also treats an agent's **memory** as one more retrieval source. The snippet below answers a two-hop
question both ways over four short documents.

```python
# Traditional RAG versus agentic RAG on a two-hop question. Traditional RAG retrieves once with the user's words.
# The agent retrieves, reads the result, reformulates the query with what it learned, retrieves again, and checks
# that its answer appears in a retrieved passage before answering with citations. TF-IDF retrieval; no AWS calls.
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs = {"d1": "The founder of Nimbus Robotics is Lena Ortiz, who started it in 2014 to build warehouse robots.",
        "d2": "Lena Ortiz was born in Tucson, Arizona, and studied mechanical engineering.",
        "d3": "Nimbus Robotics opened a second factory in Ohio in 2021.",
        "d4": "Tucson hosts an annual robotics fair for high school teams."}
ids, texts = list(docs), list(docs.values())
vec = TfidfVectorizer().fit(texts)
def retrieve(query, k=1):
    scores = cosine_similarity(vec.transform([query]), vec.transform(texts))[0]
    return [ids[i] for i in scores.argsort()[::-1][:k]]

question = "What is the hometown of the founder of Nimbus Robotics?"
print("traditional:", retrieve(question), "-> names the founder, not where she is from")

hop1 = retrieve(question)                                      # agent, step 1
founder = re.search(r"is ([A-Z]\w+ [A-Z]\w+)", docs[hop1[0]]).group(1)
hop2 = retrieve(f"{founder} born")                             # step 2: reformulated query
city = re.search(r"born in (\w+)", docs[hop2[0]]).group(1)
supported = city in docs[hop2[0]]                              # step 3: self-check against the source
print(f"agentic: {hop1} -> founder {founder!r} -> query {founder + ' born'!r} -> {hop2}")
print(f"answer: {city} (supported: {supported}; sources {hop1 + hop2})")
```

```text
traditional: ['d1'] -> names the founder, not where she is from
agentic: ['d1'] -> founder 'Lena Ortiz' -> query 'Lena Ortiz born' -> ['d2']
answer: Tucson (supported: True; sources ['d1', 'd2'])
```

Traditional retrieval found the passage that names the founder, which does not say where she is from. The agent read
that passage, searched again with the founder's name, found the birthplace, checked that the answer appears in the
source, and cited both documents. The course also lists checks that improve traditional RAG without an agent: a
similarity floor, a cross-encoder reranker with a threshold, coverage of the query's key entities, removal of
near-duplicate chunks, and consistency across paraphrases of the query.

## Connecting agents to knowledge

Agents reach knowledge through tools. With Strands Agents, the `retrieve` tool queries a Bedrock knowledge base, the
`use_aws` tool calls AWS services, file tools read and edit local files, and MCP servers expose further sources
({doc}`../agentic-1/03-orchestration-mcp-and-landscape`). Browser tools and **computer use**, where the agent controls
a mouse and keyboard, reach sources that have no API. Each of these widens what the agent can read and change, so
give each the narrowest access it needs; file-editing tools in particular should be limited to a working folder.

```{admonition} Security view
:class: warning
Everything an agent retrieves is untrusted input. A poisoned document in a knowledge base, a web page, or a database
row can carry instructions that the agent then follows, which is indirect prompt injection
({doc}`../agentic-2/03-responsible-agents`). Keep retrieved text in the data channel, filter it with guardrails, and
require approval before the agent acts on what it read.
```

## Evaluating retrieval

RAG combines retrieval and generation, so evaluate each part and then the whole. Retrieval uses search metrics over a
labeled set of queries and relevant chunks:

- **Precision at k:** the share of the top *k* results that are relevant.
- **Recall at k:** the share of all relevant chunks that appear in the top *k*.
- **Mean reciprocal rank (MRR):** one over the rank of the first relevant result, averaged over queries.
- **Normalized discounted cumulative gain (NDCG):** relevant results count less the lower they rank, divided by the
  best possible score.

The snippet below computes all four for two result lists that contain the same relevant chunks in different positions,
and checks NDCG against scikit-learn.

```python
# Retrieval metrics for one query with three relevant chunks (r1, r2, r3) and two ranked result lists:
# precision@5 and recall@5 ignore order; MRR rewards the first relevant hit; NDCG@5 discounts relevant hits by
# log2 of their rank. The NDCG is checked against scikit-learn. No AWS calls.
import numpy as np
from sklearn.metrics import ndcg_score

relevant = {"r1", "r2", "r3"}
runs = {"A": ["r1", "x1", "r2", "x2", "x3"], "B": ["x1", "x2", "x3", "r1", "r2"]}

def metrics(ranked, k=5):
    rel = [1 if d in relevant else 0 for d in ranked[:k]]
    mrr = next((1 / (i + 1) for i, r in enumerate(rel) if r), 0.0)
    dcg = sum(r / np.log2(i + 2) for i, r in enumerate(rel))
    ideal = sum(1 / np.log2(i + 2) for i in range(min(len(relevant), k)))
    return sum(rel) / k, sum(rel) / len(relevant), mrr, dcg / ideal

for name, ranked in runs.items():
    p, r, mrr, ndcg = metrics(ranked)
    true = [[1 if d in relevant else 0 for d in ranked] + [1]]  # the missing r3 sits just outside the top 5
    check = ndcg_score(true, [list(range(6, 0, -1))], k=5)
    print(f"run {name}: precision@5 {p:.2f} | recall@5 {r:.2f} | MRR {mrr:.2f} | NDCG@5 {ndcg:.3f} "
          f"(scikit-learn {check:.3f})")
```

```text
run A: precision@5 0.40 | recall@5 0.67 | MRR 1.00 | NDCG@5 0.704 (scikit-learn 0.704)
run B: precision@5 0.40 | recall@5 0.67 | MRR 0.25 | NDCG@5 0.384 (scikit-learn 0.384)
```

Precision and recall cannot tell the two runs apart; MRR and NDCG can, because run A ranks a relevant chunk first. When
an agent passes only the top few chunks on, rank-aware metrics are the ones that predict answer quality. The course
also mentions **perplexity**, a measure of how surprised a language model is by a text, as an internal metric for
generated answers.

## Evaluating answers and systems

Generation metrics compare the answer with the retrieved context and, when one exists, a reference answer:
**faithfulness** to the context, **relevance** to the question, **correctness** and **completeness** against the
reference, **coverage** of the needed context, and **helpfulness**, **coherence**, **harmfulness**, **stereotyping**,
and appropriate **refusal**. Track latency and cost alongside quality.

**RAGAS** is an open-source framework for these metrics, introduced by Es and colleagues
([arXiv:2309.15217](https://arxiv.org/abs/2309.15217)). Its core metrics are faithfulness, answer relevancy, context
precision, and context recall, judged by an LLM, which can be a Bedrock model. The course calls them reference-free;
faithfulness and answer relevancy are, but context recall compares the retrieved context with a reference answer, so
it needs one. On AWS, **Amazon Bedrock evaluations** run retrieval-only or retrieve-and-generate evaluations of a
knowledge base or your own RAG system, with an LLM judge scoring metrics such as context relevance, context coverage,
correctness, completeness, and faithfulness. Test robustness with paraphrased and noisy queries, and fairness by
checking that answer quality holds across groups and dialects.

{ref}`Figure AG4.2 <fig-bk-ag4-agentic>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag4_agentic.*
:name: fig-bk-ag4-agentic
:alt: Six numbered cards. Step 1, traditional RAG retrieves once with the user's words from one source and does not check the result, which works for single-fact lookups. Step 2, agentic RAG reformulates the query, chooses among sources, and retrieves again as it learns; in the chapter's two-hop example the agent finds the founder, then searches for her birthplace. Step 3, before answering, the agent checks that the answer appears in a retrieved passage and cites its sources. Step 4, tools connect agents to knowledge, Bedrock knowledge bases, AWS services, file systems, MCP servers, browsers, and computer use. Step 5, retrieval metrics such as precision, recall, MRR, and NDCG reward relevant chunks ranked high. Step 6, generation metrics such as faithfulness, relevance, and correctness use RAGAS or Bedrock evaluations, along with latency and cost.
:width: 95%
:align: center
:class: anim-fig

Figure AG4.2: Agentic RAG: plan the retrieval, check the answer, and measure both
```

### Check your understanding: when to go agentic

Try this question before you open the answer. Which question most needs agentic RAG rather than one retrieval?

- **A.** *Summarize the parental leave section of the employee handbook in five bullet points.*
- **B.** *How many days does a customer have to return an unopened item bought in a sale?*
- **C.** *Which suppliers in last quarter's late-delivery report are also on the compliance watchlist?*
- **D.** *Quote the paragraph of the supplier contract that covers penalties for late delivery.*

```{admonition} Answer
:class: dropdown
**C.** The supplier question needs two sources, and the second retrieval depends on the result of the first. The
others are each answered from one passage or one document, so a single retrieval is enough.
```

### Check your understanding: rank-aware metrics

Try this question before you open the answer. Two retrievers have the same recall at 5. Your agent passes only the top
two chunks to the model. Which metric best predicts which retriever gives better answers?

- **A.** Recall at 5, which counts relevant chunks among the first five
- **B.** NDCG or MRR, which reward relevant chunks ranked near the top
- **C.** Precision at 20, which counts how many of twenty chunks are relevant
- **D.** Average cosine similarity, which measures how close the chunks are

```{admonition} Answer
:class: dropdown
**B.** Only the top two chunks reach the model, so position matters. Recall at 5 is equal for both and hides the
order, precision at 20 looks far below the cut, and a similarity score is the retriever's own opinion, not a measure
of relevance.
```

## Key takeaways

- Agentic RAG reformulates queries, chooses sources, retrieves as many times as needed, and validates and cites its
  answer.
- Agents reach knowledge through retrieval, AWS, file, MCP, browser, and computer-use tools; give each the narrowest
  access, and treat retrieved text as untrusted.
- Evaluate retrieval with precision, recall, MRR, and NDCG; rank-aware metrics matter when only the top chunks are used.
- Evaluate answers for faithfulness, relevance, correctness, and safety with RAGAS or Bedrock evaluations; context
  recall needs a reference answer.

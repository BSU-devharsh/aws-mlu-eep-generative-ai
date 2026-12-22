---
title: "AG Module 4: Agentic RAG"
---

# AG Module 4: Agentic RAG

This part follows Module 4 of the AWS Machine Learning University course *Agentic AI Learning Path*
([course repository](https://github.com/aws-mlu/aws-mlu-eep-agentic-ai)). It builds on
{doc}`../module-3/03-retrieval-augmented-generation`: first the RAG pipeline in more depth, then what changes when an
agent plans the retrieval, and how to evaluate retrieval and answers. The labs build a vector search agent over a
product catalog and extend it with query tools, external APIs, and MCP; the guided labs build a RAG assistant in Amazon
Quick and a document question-answering app with Kiro. {ref}`Table AG4.1 <tbl-ag4-chapters>` lists the chapters.

```{list-table} Table AG4.1: The chapters of AG Module 4
:header-rows: 1
:widths: 8 40 52
:name: tbl-ag4-chapters

* - No.
  - Chapter
  - What you will learn
* - 1
  - {doc}`01-rag-pipeline-in-depth`
  - Parsing, Bedrock chunking strategies, embeddings and their bias, AWS vector stores, kNN versus HNSW and IVFFlat,
    and the Retrieve and RetrieveAndGenerate APIs.
* - 2
  - {doc}`02-agentic-rag-and-evaluation`
  - Query reformulation, multiple sources, multi-hop retrieval, self-validation, tools for knowledge, and retrieval
    and answer metrics.
* - Labs
  - {doc}`labs-overview`
  - A vector search agent, an autonomous RAG agent with query, API, and MCP tools, a Quick RAG assistant, and a Kiro app.
```

---
title: "AG Module 4 Labs"
---

# AG Module 4 Labs

Module 4 has two code labs in a SageMaker AI notebook and two guided labs. {ref}`Table AG4.2 <tbl-ag4-labs>` lists
them. The code labs are the course's notebooks, copied with `mlu_utils`, images, solution files, and
`requirements.txt`. Their dataset, `data.zip` (about 31 MB: a synthetic catalog of 1,000 products with images and
precomputed text and image embeddings), is not copied into this book; download it from the course repository's
*Module 4 - Agentic RAG/Labs/code-based/SageMaker* folder
([course repository](https://github.com/aws-mlu/aws-mlu-eep-agentic-ai)) and place it next to the notebooks, which
unzip it in their first cells.

```{list-table} Table AG4.2: AG Module 4 labs
:header-rows: 1
:widths: 8 34 58
:name: tbl-ag4-labs

* - Lab
  - Notebook or guide
  - What it covers
* - 4.1
  - {doc}`labs/agrag-lab2-giving-agents-knowledge`
  - Build FAISS indexes over the product catalog's text and image embeddings, wrap them as search tools, give them to a
    Strands agent, and explore where semantic search fails and how context grows.
* - 4.2
  - AWS-MLU-M4-Lab4.2-Amazon Quick hands-on guide (PDF)
  - Build a RAG assistant in Amazon Quick: compare answers without and with a space of documents, build an agent on the
    space, and judge retrieval by its citations.
* - 4.3
  - {doc}`labs/agrag-lab3-agentic-rag`
  - Fix semantic search's limits with parameterized query tools, add weather, Wikipedia, and time tools, let the agent
    orchestrate them, and optionally serve the tools from an MCP server.
* - 4.4
  - AWS-MLU-M4-L4.4-Kiro hands-on guide (PDF)
  - Use Kiro quick specs to build an *Ask the Docs* app with a Strands agent, a BM25 keyword index plus a FAISS vector
    index, and a pinned Bedrock model, all local and in memory.
```

## Notes on running the labs

- **File names.** The notebooks are named lab2 and lab3, while the lesson calls them Labs 4.1 and 4.3; this book uses
  the lesson's numbers.
- **Versions.** `requirements.txt` asks for `strands-agents>=1.70.0`, `boto3>=1.42.68`, and `mcp>=1.26.0`, among
  others. Check which MCP protocol revision the installed `mcp` package implements before you build on sessions
  ({doc}`../agentic-2/02-building-agents`).
- **Hybrid search.** Lab 4.3 shows why pure vector search struggles with exact filters such as prices and counts, and
  the Kiro app pairs BM25 with FAISS for the same reason; {doc}`../module-3/03-retrieval-augmented-generation` explains
  hybrid search on Bedrock.
- **External tools.** The weather and Wikipedia tools in Lab 4.3 send the agent's queries to outside services; do not
  put personal or confidential data in those queries.

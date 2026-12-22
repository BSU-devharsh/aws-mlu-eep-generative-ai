---
title: "AG Module 3 Labs"
---

# AG Module 3 Labs

Module 3 has two code labs in a SageMaker AI notebook and two guided labs. {ref}`Table AG3.2 <tbl-ag3-labs>` lists
them. The code labs are the course's notebooks, copied with `mlu_utils`, images, the instructor's solution files, and
`requirements.txt`; they call Amazon Bedrock. The guided labs are PDF files in the course repository
([course repository](https://github.com/aws-mlu/aws-mlu-eep-agentic-ai)), with Kiro steering and skill files in
`kiro-docs.zip`.

```{list-table} Table AG3.2: AG Module 3 labs
:header-rows: 1
:widths: 8 34 58
:name: tbl-ag3-labs

* - Lab
  - Notebook or guide
  - What it covers
* - 3.1a
  - {doc}`labs/agmac-lab1a-specialized_agents`
  - Five specialized invoice agents: document processing, search, verification, fraud detection, and quality
    assurance, with a visualization of the system.
* - 3.1b
  - {doc}`labs/agmac-lab1b-orchestration_patterns`
  - The same agents as tools, as a swarm, as a graph built with `GraphBuilder`, and as a sequential workflow, then a
    comparison; the `solutions/` folder has answers for each exercise.
* - 3.2
  - AWS-MLU-M3-L3.2-Lab_Guide (PDF)
  - Use Amazon Quick Apps to generate, from a description, a chat app in which an orchestrator routes prompts to
    research, math, and code agents.
* - 3.3
  - AWS-MLU-M3-L3.3-Lab_Guide (PDF)
  - Use Kiro steering files and spec mode to build the same orchestrator and three specialists in code, with a live
    graph of delegation and per-agent output.
```

## Notes on running the labs

- **A large install.** `requirements.txt` pulls in `torch` and `transformers` for a logit demonstration, plus FAISS,
  OpenSearch, the AgentCore SDK and starter toolkit, and MCP. Allow time and disk space, and pin versions for a class.
  It asks only for `strands-agents>=1.0.0`, unlike Module 2's 1.70.0 minimum.
- **Upgrades in the notebook.** The first cell upgrades `boto3` and `botocore` before installing the requirements;
  restart the kernel afterward so the new versions load.
- **Solutions.** The `solutions/` text files hold the answers to the pattern exercises; try each exercise first.

```{admonition} Security view
:class: warning
The Kiro lab's Python coder agent runs code the model writes, and the paper agent calls external APIs. Run the app on
an isolated machine with a narrowly scoped AWS role, and review the steering files before you load them: they are
standing instructions that Kiro follows on every action, so a malicious steering file works like a stored prompt
injection.
```

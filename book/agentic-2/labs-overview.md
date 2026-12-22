---
title: "AG Module 2 Labs"
---

# AG Module 2 Labs

Module 2 has three code labs, run in a SageMaker AI notebook, and two guided labs, one code-free in Amazon Quick and
one in the Kiro development environment. {ref}`Table AG2.3 <tbl-ag2-labs>` lists them. The code labs are the course's
own notebooks, copied with their helper package `mlu_utils`, images, mock data, and `requirements.txt`; they call
Amazon Bedrock and need an AWS account with model access. The guided labs are PDF files in the course repository
([course repository](https://github.com/aws-mlu/aws-mlu-eep-agentic-ai)), summarized here.

```{list-table} Table AG2.3: AG Module 2 labs
:header-rows: 1
:widths: 8 32 60
:name: tbl-ag2-labs

* - Lab
  - Notebook or guide
  - What it covers
* - 2.1
  - {doc}`labs/agapp-lab1-agents_vs_no_agents`
  - The same task three ways: a model with no tools, a hand-coded tool-calling loop with the Converse API, and a
    Strands agent with date and weather tools, compared side by side.
* - 2.2
  - {doc}`labs/agapp-lab2-strands_agents`
  - The Strands agent loop, a `SlidingWindowConversationManager` with a window of 2, sessions saved and restored
    with `FileSessionManager`, system, text, and image prompts, the `file_read`, `file_write`, and `python_repl` tools,
    and two use cases: sentiment analysis of Alexa reviews and an Echo troubleshooting assistant.
* - 2.3
  - {doc}`labs/agapp-lab3-strands_guardrails`
  - Create an Amazon Bedrock guardrail that blocks medical advice, attach it to a Strands agent, and compare an agent
    with full access to mock patient profiles against one restricted to a safer tool set.
* - 2.4
  - AWS-MLU-M2-Lab2.4-Amazon Quick hands-on guide (PDF)
  - Use Amazon Quick Research with the space from Lab 1.1 to build a study research plan, refine it with comments,
    export it, and compare results.
* - 2.5
  - MLU-EEP-M2-L2.4-Lab_Guide_Strands_Agent_Chat_with_Kiro (PDF)
  - Use Kiro's spec mode to build a Flask chat app with a Strands main agent, calculator and Python tools, and a
    paper-search sub-agent that calls the arXiv and Semantic Scholar APIs.
```

## Notes on running the labs

- **Versions.** `requirements.txt` asks for `strands-agents>=1.70.0`, `strands-agents-tools>=0.9.0`, and
  `pandas>=3.1.2`. Version 1.70.0 is the latest `strands-agents` release on PyPI on December 22, 2026, so a fresh
  install today gets it; pin exact versions if you need the labs to behave the same next term.
- **Models.** Labs 2.2 and 2.3 use Amazon Nova Pro (`us.amazon.nova-pro-v1:0`, a cross-Region inference profile).
  Check the model's status in the Amazon Bedrock console or its model card before class.
- **Guardrail cleanup.** Lab 2.3 creates a guardrail in your account and includes a helper to delete it; run it at the
  end so it does not linger.
- **Mock data.** The patient profiles in `data/` are synthetic. Treat the lab as practice for real data: in production
  the restricted agent's narrower tools, not its prompt, keep records from people who should not see them
  ({doc}`03-responsible-agents`).
- **Lab 2.5 naming.** The lesson calls the Kiro lab 2.5 and its guide *Lab1.5*, while the PDF's file name says L2.4.
  The guide also links to the course's Generative AI repository as the full course material; the Agentic AI course is
  the repository above.

```{admonition} Security view
:class: warning
The `python_repl` tool in Lab 2.2 and the Kiro app runs Python code that the model writes. The Kiro guide calls the
REPL sandboxed, but the tool runs the code on the machine where the agent runs. Run these labs in an isolated
environment, such as a SageMaker AI notebook with a narrowly scoped role, not on a laptop that holds other credentials
or data. Kiro asks before it runs commands; read each command before you approve it.
```

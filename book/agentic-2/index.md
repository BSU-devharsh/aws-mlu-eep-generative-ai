---
title: "AG Module 2: Agentic AI Applications"
---

# AG Module 2: Agentic AI Applications

This part follows Module 2 of the AWS Machine Learning University course *Agentic AI Learning Path*
([course repository](https://github.com/aws-mlu/aws-mlu-eep-agentic-ai)). Where {doc}`../agentic-1/index` asked
whether and how far to trust an agent, this module builds one: how agents reason and plan, how to give them sessions,
memory, and controlled flows, how to defend them against agent-specific attacks, and how to evaluate and observe them,
ending with coding agents and spec-driven development. The labs build agents with Strands Agents and Amazon Bedrock
Guardrails, and the code-free labs use Amazon Quick Research and Kiro. {ref}`Table AG2.1 <tbl-ag2-chapters>` lists the
chapters.

```{list-table} Table AG2.1: The chapters of AG Module 2
:header-rows: 1
:widths: 8 40 52
:name: tbl-ag2-chapters

* - No.
  - Chapter
  - What you will learn
* - 1
  - {doc}`01-reasoning-and-planning`
  - Where LLMs slip, chain-of-thought, plan-and-execute versus ReAct, reflection, and reasoning models.
* - 2
  - {doc}`02-building-agents`
  - Framework and model choice, complexity and precision, sessions, state, memory, flow control, MCP messages, and
    four frameworks.
* - 3
  - {doc}`03-responsible-agents`
  - Real agent failures, attack vectors, the SHIELD framework, segmentation, baselines, and tool design.
* - 4
  - {doc}`04-evaluating-agents`
  - Datasets, evaluators, traces and OpenTelemetry, online evaluation, and spec-driven development with coding agents.
* - Labs
  - {doc}`labs-overview`
  - Agent versus no agent, Strands agents with memory, agents with guardrails, Quick Research, and Kiro spec mode.
```

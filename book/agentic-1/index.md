---
title: "AG Module 1: Agentic AI Essentials"
---

# AG Module 1: Agentic AI Essentials

This part follows Module 1 of the AWS Machine Learning University course *Agentic AI Learning Path*
([course repository](https://github.com/aws-mlu/aws-mlu-eep-agentic-ai)). It starts where
{doc}`../module-3/04-agents` leaves off. That chapter showed how an agent calls tools through ReAct, the Converse API,
MCP, and Amazon Bedrock AgentCore. This module steps back to the decisions around an agent: what makes a system an
agent, when an agent is the right design and when it is not, how to keep an agent responsible and measure how well it
works, and how several agents work together. The explanations, figures, and snippets are written for this book, and
each chapter notes where the course slides need a correction. {ref}`Table AG1.1 <tbl-ag1-chapters>` lists the
chapters.

```{list-table} Table AG1.1: The chapters of AG Module 1
:header-rows: 1
:widths: 8 40 52
:name: tbl-ag1-chapters

* - No.
  - Chapter
  - What you will learn
* - 1
  - {doc}`01-from-llms-to-agents`
  - What an agent adds to an LLM, the classic and AWS definitions, the five steps, a worked rescheduling task, and
    when not to build an agent.
* - 2
  - {doc}`02-responsible-agents-and-evaluation`
  - The agentic AI lifecycle, risks that come with actions, likelihood times severity, the spectrum of autonomy,
    human checkpoints, security basics, and system, task, and tool metrics.
* - 3
  - {doc}`03-orchestration-mcp-and-landscape`
  - Single agents, orchestrators, and routers, why MCP turns N times M connectors into N plus M, and the frameworks
    and platforms from Amazon Quick to Amazon Bedrock AgentCore.
* - Lab
  - {doc}`labs-overview`
  - The course's code-free lab: a study planning chat agent in Amazon Quick.
```

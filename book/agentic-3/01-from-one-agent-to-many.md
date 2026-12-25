---
title: "Chapter 1: From One Agent to Many"
---

(bk-ag3-why-multi)=
# Chapter 1: From One Agent to Many

{doc}`../agentic-1/03-orchestration-mcp-and-landscape` introduced orchestrators and routers. This module, Module 3
of the course, asks when several agents beat one and how to design, secure, evaluate, and run them. This chapter
covers the first question: why a single agent degrades as it grows, what a multi-agent system is, and when to build
one and when not to.

## Why it matters

Multi-agent systems are easy to draw and hard to run. Every agent you add brings another prompt, another context, and
another hand-off that can lose information. Splitting work is worth it only when a single agent's context has become
the bottleneck.

## How a single agent outgrows itself

The course tells the story of a refund assistant. It starts with a refund policy, a customer lookup, order history,
and a date tool. Then it must process refunds and print shipping labels, so it gains shipping, inventory, and refund
calculation tools. Then it must recommend replacements, and then report damaged products to vendors. Each feature
adds tools and context, and eventually the agent, and the team, are confused. The fix is to split the tools by theme
into specialist agents: an FAQ agent, a refund and shipping agent, a recommendation agent, and a damage assessment
agent.

Why not just use a better model? Reasoning keeps improving; the course's point is that **context** is now the bigger
problem. Context windows overflow, long contexts degrade as they grow, facts get lost in the middle of long inputs,
parts of the context conflict, and much of it is irrelevant to the current step. Anthropic calls managing this
**context engineering** ([Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).

Tool choice is a prediction like any other. The model scores each tool with a logit, and softmax turns the scores into
probabilities. The snippet below holds the right tool's score fixed and adds distractors that score a little lower.

```python
# Why more tools can mean worse tool choice: the model scores each tool with a logit, and softmax turns the
# scores into probabilities. Hold the right tool's logit fixed and add distractor tools whose logits are only
# somewhat lower, and the right tool's share shrinks. A toy model of attention dilution; real models are more complex.
import numpy as np

rng = np.random.default_rng(7)
right = 4.0                                              # logit of the correct tool
for n in [3, 10, 30, 50, 100]:
    distractors = rng.normal(loc=1.5, scale=0.8, size=n - 1)
    logits = np.concatenate([[right], distractors])
    p = np.exp(logits - logits.max()); p /= p.sum()
    print(f"{n:3d} tools: P(correct tool) = {p[0]:.2f} | best distractor {p[1:].max():.2f}")
```

```text
  3 tools: P(correct tool) = 0.84 | best distractor 0.09
 10 tools: P(correct tool) = 0.57 | best distractor 0.14
 30 tools: P(correct tool) = 0.34 | best distractor 0.06
 50 tools: P(correct tool) = 0.16 | best distractor 0.07
100 tools: P(correct tool) = 0.10 | best distractor 0.05
```

With greedy decoding the right tool still wins every time in this toy model, but its margin collapses: from 0.84 with
3 tools to 0.10 with 100. Any sampling, or any small shift in the scores from a reworded prompt, then picks a wrong
tool more often. Tool descriptions and parameters also take up context, so large tools with many parameters cost more.
The course suggests about 3 to 10 tools per agent, or fewer than 50 behind an optimized MCP server, and testing your
own case; it shows a Kiro warning that recommends 50 or fewer enabled MCP tools.

## When one agent is not enough

The course lists the signs: the context is too large or contradictory, memory degrades as it grows, many tools are
chosen unreliably or in the wrong order, one system prompt governs every tool so any change ripples everywhere, the
agent can call any tool at any time, there is no outside critic, and one team must own everything. Specialist agents
each keep a small, clean context and pass on only what the next agent needs.

AWS describes a **multi-agent system** as multiple agents that interact to solve problems or reach shared goals;
the agents may be alike or different in design, and they may collaborate, coordinate, or compete ([What are AI agents?](https://aws.amazon.com/what-is/ai-agents/)).
The benefits the course lists are specialists that behave more reliably, less sensitive data exposed to each agent,
teams that can develop agents in parallel, modular updates and scaling, agents specialized for different input and
output types, and a model and parameters chosen per agent. The course's cases for splitting are specialized domains,
specialized input formats, several teams, data that must be kept apart for security, and independent updates.

## When not to build one

The course is candid about the costs. Passing context between agents is still hard, agents interact in unexpected
ways, debate between agents is inefficient, tracing gets harder, and every agent adds overhead. It cites Cognition's
*Don't Build Multi-Agents* (June 12, 2025), which argues that subagents fail when they see a summary instead of the
full trace, because actions carry implicit decisions and conflicting decisions produce bad results
([Cognition](https://cognition.ai/blog/dont-build-multi-agents)). Ten months later the same author reported that a
narrower class of multi-agent system does work: agents contribute intelligence, such as research or review, while
writes stay single-threaded ([Cognition, April 22, 2026](https://cognition.ai/blog/multi-agents-working)). That is
a useful rule: parallel agents that read and report are safer than parallel agents that change things.

{ref}`Figure AG3.1 <fig-bk-ag3-why-multi>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag3_why_multi.*
:name: fig-bk-ag3-why-multi
:alt: Six numbered cards. Step 1, a refund bot gains features one at a time, refunds, shipping labels, replacements, damage reports, until one agent holds a dozen tools. Step 2, the model scores tools with logits and softmax; in the chapter's toy model, the right tool's probability falls from 0.84 with 3 tools to 0.10 with 100. Step 3, context problems, overflow, context rot, needles in a haystack, conflicts, and irrelevant text; keep an agent to a handful of tools. Step 4, split the tools by theme into specialist agents that each keep a small, clean context. Step 5, benefits, reliability, less sensitive data per agent, teams that work in parallel, and a model per agent. Step 6, costs, context passing, unexpected interactions, harder tracing, and overhead; start with one agent and keep writes single-threaded.
:width: 95%
:align: center
:class: anim-fig

Figure AG3.1: From one agent to many: when context becomes the bottleneck
```

### Check your understanding: when to split

Try this question before you open the answer. Which situation most justifies moving from one agent to several?

- **A.** It answers questions from one policy document, and users complain that the answers are slow
- **B.** It makes arithmetic mistakes when an invoice has more than ten lines
- **C.** It handles one workflow well, and the company expects to add more workflows next year
- **D.** It has 40 tools owned by three teams, and it often picks the wrong tool

```{admonition} Answer
:class: dropdown
**D.** Too many tools, unreliable tool choice, and separate owners are the signs that a split pays off. Slow answers
from one document are a retrieval problem, arithmetic calls for a calculator tool, and future growth is a reason to
design cleanly, not to run several agents today.
```

## Key takeaways

- A single agent degrades as features add tools and context; context engineering, not reasoning, is now the main limit.
- Tool choice is a softmax over logits; more similar tools flatten the odds, so keep each agent to a handful of tools
  and test.
- Multi-agent systems trade cleaner, specialized contexts for hand-offs, overhead, and harder tracing.
- Start with one agent. When you split, let parallel agents read and report while writes stay in one place.

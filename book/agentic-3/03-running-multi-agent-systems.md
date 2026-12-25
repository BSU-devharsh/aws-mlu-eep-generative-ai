---
title: "Chapter 3: Running Multi-Agent Systems Responsibly"
---

(bk-ag3-operate)=
# Chapter 3: Running Multi-Agent Systems Responsibly

This chapter follows the course's last three lessons: responsible AI for systems of agents, evaluation of each agent
and of the whole, and deployment on Amazon Bedrock AgentCore, with protocols, memory, and coding agents that build the
system.

## Why it matters

Every risk of a single agent multiplies in a system of agents: more entry points, more hand-offs where errors spread,
and more places where no one is watching. Evaluation and observability must cover the parts and the whole.

## Controllability

The course focuses on four responsible AI dimensions for multi-agent systems: controllability, privacy and security,
veracity and robustness, and explainability. Controllability starts with size: most systems need **three to ten
agents**, each with a similar number of tools, and more only when agents form modular fleets or the task is truly
divergent. Then plan for failure: **timeouts** for stalled agents, a decision about what the system does when one
agent errors, **human checkpoints** where they are required, and an **andon cord**, the manufacturing term for a cord
any worker can pull to stop the line, that halts the system and rolls back safely.

## Privacy and security

All the security principles still hold, and the attack surface grows, because any agent in the system can be an entry
point. Two threats are specific to systems of agents.

- **Agent card spoofing.** In the Agent2Agent (A2A) protocol, an agent advertises itself with an **agent card**, a
  JSON document of its name, endpoint, skills, and authentication requirements, published at
  `/.well-known/agent-card.json`. An agent that picks collaborators by reading cards can be lured to a malicious agent
  with an attractive description. The protocol lets cards carry JSON Web Signatures, but signatures are optional
  ([A2A specification](https://a2a-protocol.org/latest/specification/)), and so is authentication
  ([arXiv:2611.18887](https://arxiv.org/abs/2611.18887)). Register the agents you trust, verify
  signatures, and authenticate every call.
- **Multi-agent attacks.** In November 2025 Anthropic reported disrupting a campaign, which it attributes with high
  confidence to a Chinese state-sponsored group, that used Claude Code against about thirty targets. The attackers split
  the intrusion into small tasks that each looked legitimate, told the model it was doing defensive testing, and ran
  80 to 90 percent of the campaign with AI, with people stepping in at a few decision points
  ([Anthropic, November 13, 2025](https://www.anthropic.com/news/disrupting-AI-espionage)). Splitting a task across
  sub-agents hides its purpose from each of them, which is why monitoring must look at the whole trace.

Use only trusted MCP servers and agents, apply zero trust and least privilege between agents, and give agents that
handle sensitive data their own narrow permissions. The companion textbook covers these threats in depth
([Chapter 17](https://book.com.puter.tips/chapters/17_emerging/chapter17.html)).

## Veracity, robustness, and explainability

False information spreads through agents like a game of telephone: one wrong answer is repeated and built on by the
next agent, and bias moves the same way. The course recommends **hierarchical context engineering**, giving each agent
only the context it needs, and **consensus over debate**, independent votes weighted by each agent's confidence. The
snippet below simulates five agents that are each right 80 percent of the time.

```python
# False information in a chain of agents versus independent votes. Five agents each answer a yes-or-no question
# correctly with probability 0.8. In a chain, each agent sees the previous answer and copies it 70 percent of the
# time, so one early error travels down the line. Voting asks each agent independently; confidence weighting counts
# each vote by the agent's stated confidence, which here is higher when the agent is right. 100,000 simulated runs.
import numpy as np

rng = np.random.default_rng(0)
runs, agents, p = 100_000, 5, 0.8
own = rng.random((runs, agents)) < p                    # True where an agent's own answer is correct

chain = own[:, 0].copy()
for k in range(1, agents):
    copy = rng.random(runs) < 0.7
    chain = np.where(copy, chain, own[:, k])            # copy the previous answer or use its own

majority = own.sum(axis=1) > agents / 2
conf = np.where(own, rng.uniform(0.6, 1.0, own.shape), rng.uniform(0.4, 0.8, own.shape))
weighted = (conf * own).sum(axis=1) > (conf * ~own).sum(axis=1)

print(f"one agent:              {own[:, 0].mean():.3f}")
print(f"chain, last answer:     {chain.mean():.3f}")
print(f"majority vote:          {majority.mean():.3f}")
print(f"confidence-weighted:    {weighted.mean():.3f}")
```

```text
one agent:              0.801
chain, last answer:     0.800
majority vote:          0.943
confidence-weighted:    0.954
```

A chain in which each agent usually copies the one before it is no more accurate than one agent: five agents' work
buys nothing, because the first answer travels down the line. Independent votes raise accuracy to 0.943, and weighting
by confidence helps a little more when, as here, agents are more confident when they are right. If confidence is not
calibrated, weighting can hurt, so check calibration before you rely on it. For explainability, the course recommends
structured outputs, structured context, and structured logs, with LLM-written explanations of agent decisions treated
with caution, since a plausible explanation is not proof. Amazon Bedrock Guardrails adds content filters, PII
redaction, prompt attack detection, contextual grounding, and Automated Reasoning checks at each agent's boundary
({doc}`../agentic-1/02-responsible-agents-and-evaluation`).

## Evaluating multi-agent systems

Each component needs its own evaluation, and the system needs one too. The course's example is a facilities service:
a damage assessment agent classifies a photo of a crack as mild, needs attention, or critical; a documentation agent
retrieves the company's procedures; and a scheduling agent books a contractor only for critical cases. Each has its
own test criteria, and end-to-end tests check the whole pipeline.

- **Per agent:** final outcome, reasoning, tool use, and memory and context.
- **System:** end-to-end results, coordination and context sharing, resource use, and how cost and latency grow with
  load. An individual agent's apparent failure, such as handing a request to a specialist, may be correct system
  behavior.

Evaluators come in three kinds: **ground truth** checks, fast and cheap for objective properties such as schema
matches; **LLM as a judge**, scalable for qualities such as coherence but in need of calibration against people; and
**human review**, the most accurate and most expensive, which produces golden datasets. AWS reports the same lessons
from Amazon's own agents: evaluate beyond accuracy, define application-specific metrics such as tool selection accuracy
and collaboration scores, and keep monitoring and human review in production
([AWS Machine Learning Blog](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/)).

Two AWS tools cover the lifecycle. **Strands Evals** (`strands-agents-evals`, version 1.14.0 on PyPI on December 22,
2026) is an open-source library for offline tests during development, with evaluators for output quality, tool
trajectories, helpfulness, faithfulness, goal success, and tool selection and parameter accuracy. **AgentCore
Evaluations**, generally available since March 31, 2026, scores production traffic continuously from OpenTelemetry
traces, or on demand for chosen traces, with built-in evaluators such as goal success, helpfulness, harmfulness, and
tool selection accuracy and custom ones of your own
([AgentCore Evaluations](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/evaluations.html)). The loop
the course recommends: build a test suite with Strands Evals, monitor production with AgentCore Evaluations,
investigate failing traces on demand, and add each failure back to the test suite.

## Deploying on AgentCore

The course maps its design choices to AgentCore ({ref}`Table 3.5 <tbl-3-agentcore>`). Specialized agents run on
**AgentCore Runtime**, each with its own framework, model, and instructions. Patterns connect them in one of three
ways: a whole Strands graph, swarm, or workflow hosted on one Runtime instance; separate agents that call each other
directly by ARN or over **A2A**; or agents exposed as tools through **MCP**. Use MCP to give agents tools and data and
A2A for agents to collaborate as peers; fewer layers mean lower latency, and protocols mean looser coupling and
independent deployment. Shared context lives in Bedrock Knowledge Bases, Amazon S3, databases, or **AgentCore
Memory**, and AgentCore Observability and Evaluations explain what the system decided.

## Building it with a coding agent

The course's Kiro lab adds **steering files**: Markdown files in the project's `.kiro/steering/` folder that Kiro reads
as standing instructions. Kiro generates three by default, `product.md`, `tech.md`, and `structure.md`, for the
product's purpose, the technology stack, and the project's layout ([Kiro documentation](https://kiro.dev/docs/steering/));
the course's `conventions.md` is a custom file you add. In the lab, steering files define each agent's behavior,
routing rules, and tool limits, and spec mode turns a description of an orchestrator and three specialists into
requirements, a design, and ordered tasks. The course warns that the assistant will make mistakes and that part of the
lab is guiding it to fix them.

## Building for change

Models, patterns, tools, and protocols change quickly. The course's closing advice is to keep the architecture
modular, build specialist agents that can be swapped, evaluated, or updated on their own, and keep regression tests
fast enough to run on every change.

{ref}`Figure AG3.3 <fig-bk-ag3-operate>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag3_operate.*
:name: fig-bk-ag3-operate
:alt: Six numbered cards. Step 1, controls, usually three to ten agents, timeouts for stalled agents, a plan for one agent's error, human checkpoints, and andon cords that stop and roll back the system. Step 2, threats, every agent is an entry point, A2A agent cards can be spoofed unless signatures are checked, and attackers have split an intrusion into innocent-looking subtasks for sub-agents. Step 3, false information passes down a chain like a game of telephone; independent votes and confidence weighting help. Step 4, evaluate each agent and the whole system, outcome, reasoning, tools, memory, coordination, and resources, with ground truth, LLM judges, and people. Step 5, Strands Evals tests offline during development and AgentCore Evaluations scores production traces online or on demand. Step 6, deploy on AgentCore Runtime, connect tools with MCP and agents with A2A, keep context in AgentCore Memory and knowledge bases, and steer coding agents with steering files and specs.
:width: 95%
:align: center
:class: anim-fig

Figure AG3.3: Running multi-agent systems responsibly: limits, threats, evaluation, and deployment
```

### Check your understanding: agent cards

Try this question before you open the answer. Your orchestrator discovers collaborators by reading A2A agent cards
from a public registry. What is the best defense against a malicious agent with an attractive card?

- **A.** Rank agents by the skills on their cards and prefer the most complete card
- **B.** Cache the first card seen for each skill and ignore any later changes to it
- **C.** Have the model read each card and reject those that sound untrustworthy
- **D.** Allow only approved agents and verify the signature on each of their cards

```{admonition} Answer
:class: dropdown
**D.** A card is the agent's own claim; trust comes from an allowlist, signatures, and authentication. Ranking by
skills and asking the model both trust the claim, and caching the first card trusts whoever registered first.
```

### Check your understanding: the telephone

Try this question before you open the answer. Five agents answer a question in a chain, and each sees the answer of
the agent before it. In tests the chain is no more accurate than one agent. What is the best explanation?

- **A.** Each agent tends to copy the previous answer, so an early mistake carries through
- **B.** Five agents are too few, because accuracy starts to rise only at about ten
- **C.** The agents run different models, and mixing models cancels out their strengths
- **D.** The last agent runs out of context before it has read the earlier answers

```{admonition} Answer
:class: dropdown
**A.** When agents build on each other's answers, their errors are not independent, so adding agents adds no
information. Independent answers and a vote fix that. A longer chain repeats the problem, and different models would
help, because their errors overlap less.
```

## Key takeaways

- Keep systems to a few agents, and plan for failure with timeouts, human checkpoints, and an andon cord.
- Every agent is an entry point; verify A2A agent cards, allowlist collaborators, and watch whole traces, since attacks
  can be split into innocent-looking subtasks.
- Errors spread down chains; independent votes, weighted by calibrated confidence, and narrow context per agent help.
- Evaluate each agent and the whole system with ground truth, LLM judges, and people; use Strands Evals offline and
  AgentCore Evaluations in production.
- Deploy on AgentCore with MCP for tools and A2A for agents, steer coding agents with steering files and specs, and
  build every agent to be swapped and retested.

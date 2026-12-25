---
title: "Chapter 2: Designing Multi-Agent Systems"
---

(bk-ag3-design)=
# Chapter 2: Designing Multi-Agent Systems

Designing a multi-agent system comes down to four decisions, in the course's order: how to specialize the agents,
which collaboration pattern to use, how the agents share context, and how they reach decisions. This chapter works
through each with the course's invoice-processing example.

## Why it matters

The pattern you choose fixes most of the others: who controls the path, how context moves, where a critic fits, and
how you test it. Choosing it from the task, not from fashion, is most of the design work.

## Start from the lifecycle

The course places this design inside the nine-phase lifecycle of {doc}`../agentic-1/02-responsible-agents-and-evaluation`
and adds six focus areas: clarify each agent's intent and scope; design for composition and collaboration; architect
for multiple tenants with central governance and role-based access; build trust through identity, guardrails, and
observability; manage the lifecycle with CI/CD, prompt versioning, and telemetry; and tie the agents to the business
case.

## Specialize the agents

The course's use case processes invoices: extract line items, search for related records, detect fraud, verify the
tax ID, and check quality. Specialize each agent by **role**, the **type** of tools it uses, its **task**, and its
**access**. The course's example card is a data analysis agent with SQL tools whose task is to critique the other
agents' output, with read-only access. Lab 3.1a builds five agents of this kind: document processing, search,
verification, fraud detection, and quality assurance. Give write access only to the agent that must write.

## Choose a pattern

The course compares five patterns, which Strands Agents provides through its agents-as-tools, swarm, graph, and
workflow features:

- **Sequential workflow:** agents run in a fixed order. Use it for simple tasks that need high control and no
  iteration.
- **Parallel workflow:** independent agents run at the same time and their results are combined. Use it when steps
  share inputs but not outputs.
- **Agents as tools:** an orchestrator calls specialist agents as if they were tools. Use it when the task needs some
  flexibility and a central router.
- **Swarm:** any agent can hand off to any other. Use it for exploratory or creative work, debates, and simulations;
  its path is the least predictable.
- **Graph:** nodes and edges, including conditional edges and cycles, are fixed in advance. Use it for complex tasks
  with known branches and dependencies.

The snippet below runs one invoice through three of them, with plain functions standing in for agents.

```python
# One invoice, three multi-agent patterns. Each "agent" is a plain function standing in for a specialist. A
# sequential workflow runs every agent in a fixed order; agents as tools lets an orchestrator call only the agents
# it needs; a graph fixes the paths in advance, with a conditional edge to verification when fraud is suspected.
invoice = {"id": "INV-7", "vendor": "Acme", "tax_id": "12-3456789", "total": 9800, "lines": 3}

def extract(inv):  return f"{inv['lines']} line items"
def search(inv):   return f"vendor {inv['vendor']} found"
def fraud(inv):    return "suspicious" if inv["total"] > 5000 else "clear"
def verify(inv):   return "tax ID valid" if inv["tax_id"].count("-") == 1 else "tax ID invalid"
def qa(results):   return "approved" if "tax ID invalid" not in results else "rejected"

def sequential(inv):
    r = [f(inv) for f in (extract, search, fraud, verify)]
    return ["extract", "search", "fraud", "verify", "qa"], qa(r)

def agents_as_tools(inv, question):
    plan = {"How many line items?": [extract], "Is the vendor real?": [search]}[question]   # orchestrator's choice
    return [f.__name__ for f in plan], plan[0](inv)

def graph(inv):
    path, r = ["extract", "fraud"], [extract(inv), fraud(inv)]
    if r[-1] == "suspicious":                           # conditional edge
        path.append("verify"); r.append(verify(inv))
    path.append("qa")
    return path, qa(r)

print("sequential:     ", *sequential(invoice))
print("agents as tools:", *agents_as_tools(invoice, "How many line items?"))
print("graph:          ", *graph(invoice))
print("graph, small:   ", *graph(dict(invoice, total=400)))
```

```text
sequential:      ['extract', 'search', 'fraud', 'verify', 'qa'] approved
agents as tools: ['extract'] 3 line items
graph:           ['extract', 'fraud', 'verify', 'qa'] approved
graph, small:    ['extract', 'fraud', 'qa'] approved
```

The sequential workflow ran all five steps, even for a question that needed one. Agents as tools ran only the
extractor for a question about line items. The graph sent the large invoice through verification and skipped it for
the small one, a choice made in the graph's design, not by a model. Lab 3.1b builds all of these with Strands and
compares them.

## Share context

How context moves depends on the pattern. In a workflow, each agent passes its output to the next. With agents as
tools, each specialist returns its result to the orchestrator. In a swarm, agents hand the conversation to each other.
A **blackboard** is a shared store that agents read from and write to, which many frameworks build in and which you
can also build yourself. The course cites Terrarium, which revives the blackboard, an early multi-agent design, as
a testbed for studying safety, privacy, and security attacks on LLM agents that share one
([arXiv:2510.14312](https://arxiv.org/abs/2510.14312)): a shared store is also a shared attack surface.

Decide what each hand-off carries. The course's checklist: what details are critical, what is redundant, what can be
discarded, what belongs in shared memory, and whether any errors are unresolved. Put these rules in the prompt, or
better, in a structured output schema that every agent returns, so hand-offs are checked rather than hoped for.

## Decide how agents decide

When agents disagree, the system needs a rule. The course illustrates with a shopping choice, one lemon for 1.25
dollars, ten for 10 dollars, or a bottle of juice for 3.97 dollars, where the right answer depends on what you
optimize for. It names three strategies:

- **Multi-agent debate (MAD):** agents argue opposing views until one wins.
- **Collaborative:** each agent contributes research or input toward a shared goal.
- **Hybrid with a critic:** a critic agent looks for inconsistencies, reasoning errors, and missing information, and
  the others revise. The course recommends this one.

Debate is less useful than it sounds. Choi, Zhu, and Li separated multi-agent debate into its two ingredients, several
agents and rounds of debate, across seven benchmarks, and found that majority voting alone accounts for most of the
gains; they prove that debate by itself does not improve expected correctness
([Debate or Vote, NeurIPS 2025](https://neurips.cc/virtual/2025/poster/116557)). Collect independent answers first,
vote, and use a critic to check the result.

{ref}`Figure AG3.2 <fig-bk-ag3-design>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag3_design.*
:name: fig-bk-ag3-design
:alt: Six numbered cards. Step 1, specialize agents by role, with a type of tools, a task, and an access level, such as a read-only data analysis agent that critiques the others. Step 2, sequential and parallel workflows run fixed steps for simple, controllable tasks. Step 3, agents as tools let an orchestrator call only the specialists it needs. Step 4, swarms let any agent hand off to any other, for exploratory tasks, and graphs fix the paths and branches in advance for complex, conditional tasks. Step 5, context sharing depends on the pattern, passed along a workflow, returned to an orchestrator, or written to a shared blackboard, with a rule for what to summarize and what to drop. Step 6, decisions, debate rarely beats a simple vote; collaborative pooling and a hybrid with a critic agent are the course's recommendations.
:width: 95%
:align: center
:class: anim-fig

Figure AG3.2: Designing a multi-agent system: roles, patterns, context, and decisions
```

### Check your understanding: choosing a pattern

Try this question before you open the answer. An insurance claim always goes through intake and document checks;
claims over 10,000 dollars also need a fraud review, and fraud findings go to a human investigator. Which pattern
fits?

- **A.** A swarm in which any agent can hand the claim to any other agent
- **B.** An orchestrator that picks the next agent from the conversation so far
- **C.** A single agent that holds the intake, document, and fraud tools
- **D.** A graph with a conditional edge to fraud review and a human node

```{admonition} Answer
:class: dropdown
**D.** The branches are known in advance and one depends on a threshold, which is what a graph's conditional edges are
for. A swarm and an open-ended orchestrator leave the path to the model, so a claim could skip its fraud review, and
one agent with every tool gives up the separation of duties.
```

### Check your understanding: debate or vote

Try this question before you open the answer. Three agents disagree about a factual answer. Research on multi-agent
debate by Choi and colleagues found that voting accounts for most of its gains. What is the most cost-effective first
step?

- **A.** Run a fixed ten rounds of debate, then accept the answer from the last round
- **B.** Let the agents debate until all three agree, however many rounds that takes
- **C.** Accept the answer whose agent gives the longest and most detailed reasoning
- **D.** Take a majority vote of their answers, then have a critic check the winner

```{admonition} Answer
:class: dropdown
**D.** Voting accounts for most of debate's gains at a fraction of the cost, and a critic catches what the vote
misses. More rounds do not by themselves raise the expected correctness, agents can agree on a wrong answer, and long
reasoning is not the same as right reasoning.
```

## Key takeaways

- Specialize each agent by role, tool type, task, and access, and keep write access narrow.
- Pick the pattern from the task: workflows for fixed steps, agents as tools for central flexibility, swarms for
  exploration, graphs for known branches.
- Decide what each hand-off carries and enforce it with structured outputs.
- Prefer independent answers, a vote, and a critic over long debates.

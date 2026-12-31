---
title: "Chapter 3: Orchestration, MCP, and the Landscape"
---

(bk-ag1-orchestration)=
# Chapter 3: Orchestration, MCP, and the Landscape

One agent with a few tools covers many tasks. Larger systems split work across agents and connect to many tools. This
chapter follows the course's third lesson: the two patterns for several agents, why a shared protocol for tools
matters, and the frameworks and platforms for building and running agents, from code-free to code-first.

## Why it matters

Each new agent and each new tool adds connections to build, secure, and test. The pattern you pick decides who
controls a conversation, and the protocol you use decides whether a tool you build once works in every application.
Picking a framework then decides how much of this you write yourself.

## Patterns for more than one agent

A **single agent** has its own tools and knowledge bases and talks to the user directly. Start there; add agents only
when one prompt and one tool list can no longer do the job well.

In the **orchestrator** pattern, also called supervisor, one agent splits a request into subtasks, sends each to a
specialist agent, and combines their answers. The course's example posts social media content in several languages,
with one agent per language. The specialists' descriptions are what the orchestrator reads when it chooses, so write
them as carefully as tool descriptions.

In the **decentralized** pattern, a **router** agent hands the conversation to one specialist, such as an order agent,
a billing agent, or a returns agent, and that specialist answers the user directly. Agents can hand off to each other
without a central controller. The snippet below is the simplest router: keyword scores, with a hand-off to a person
when nothing matches.

```python
# Integration counts and routing. Without a shared protocol, N agent apps and M tools need N x M custom connectors;
# with MCP each app runs one client and each tool one server, so N + M. Then an orchestrator routes requests to
# specialist agents by keyword, the simplest form of the router pattern. No AWS calls.
for n, m in [(3, 5), (10, 20), (50, 200)]:
    print(f"{n:3d} apps x {m:3d} tools: custom {n * m:6d} connectors | with MCP {n + m:4d} components")

SPECIALISTS = {"billing": ["invoice", "refund", "charge"], "travel": ["flight", "hotel", "trip"],
               "it": ["password", "laptop", "vpn"]}
def route(request):
    words = request.lower().split()
    scores = {name: sum(w.strip("?.,") in keys for w in words) for name, keys in SPECIALISTS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "human"          # nothing matched: hand off instead of guessing

for r in ["I need a refund for a double charge", "Book a hotel near the conference",
          "My VPN password expired", "Can you approve my promotion?"]:
    print(f"{route(r):8s} <- {r}")
```

```text
  3 apps x   5 tools: custom     15 connectors | with MCP    8 components
 10 apps x  20 tools: custom    200 connectors | with MCP   30 components
 50 apps x 200 tools: custom  10000 connectors | with MCP  250 components
billing  <- I need a refund for a double charge
travel   <- Book a hotel near the conference
it       <- My VPN password expired
human    <- Can you approve my promotion?
```

A real router asks a model to classify the request, but the shape is the same: pick one specialist or fall back to a
person rather than guess. Module 3 of the course builds both patterns with Strands Agents.

## Why MCP: from N times M to N plus M

Without a shared protocol, each of N applications needs its own connector to each of M tools: N times M pieces of
custom code. The **Model Context Protocol (MCP)** puts one standard between them: each application runs an MCP client,
each tool is wrapped once as an MCP server, and the total is N plus M. The snippet above prints the difference: 10
applications and 20 tools need 200 connectors without MCP and 30 components with it. The course labels the axes
inconsistently, calling them M models and N tools on one slide and N models on the next; the counts are the same
either way.

MCP's parts are hosts, clients, and servers. The host is the application, such as a chat app, an IDE, or Amazon
Quick; it runs one client per server; and a server offers tools, resources, and prompts. The course lists three
benefits: one standard for every integration, tools the agent discovers at run time, and portability across
frameworks. {doc}`../module-3/04-agents` covers MCP's transports and how MCP tools meet Converse tool use.

The course compares MCP with HTTP in a table. One row says MCP is *stateless content delivery with state tracking*.
That matches the current specification, dated July 28, 2026, which calls MCP a stateless protocol: every request
carries its protocol version and client capabilities, and state that must span requests, such as a long-running task,
is named by an identifier the client sends each time
([MCP specification, Overview](https://modelcontextprotocol.io/specification/2026-07-28/basic)). Earlier revisions,
including the one dated November 25, 2025, were stateful, with an initialize handshake that set up a session. The
table's other rows use terms MCP does not: MCP identifies resources by URIs rather than *content references*, its
operations are JSON-RPC 2.0 methods such as `tools/call`, and its errors are JSON-RPC error codes rather than HTTP-style
status codes.

```{admonition} Security view
:class: warning
N plus M also means every application trusts every server it connects to. A server's tool descriptions go straight
into the model's context, so connect only servers you trust, pin and review their definitions, and give each the
narrowest credentials it needs. A description can also change how the model uses the tools of another server, which is
called tool shadowing, so do not load a server you barely know next to one that can send mail or move money.
```

{ref}`Figure AG1.3 <fig-bk-ag1-orchestration>` shows the patterns, the integration counts, and the landscape that
follows.

```{figure} ../_static/figures/bk_ag1_orchestration.*
:name: fig-bk-ag1-orchestration
:alt: Six numbered cards. Step 1, a single agent has its own tools and knowledge bases and talks to the user. Step 2, an orchestrator, or supervisor, agent splits a request into subtasks, sends each to a specialist agent, and combines the answers; the specialists' descriptions guide its choice. Step 3, in the decentralized pattern a router hands the conversation to one specialist, which answers the user directly. Step 4, without a shared protocol, N applications and M tools need N times M custom connectors, for example 10 by 20 is 200. Step 5, with the Model Context Protocol each application runs a client and each tool runs one server, so 10 plus 20 is 30 components. Step 6, frameworks and platforms, low-code tools such as Amazon Quick, code-first frameworks such as Strands Agents, LangGraph, and CrewAI, and Amazon Bedrock AgentCore to run agents built with any of them.
:width: 95%
:align: center
:class: anim-fig

Figure AG1.3: Orchestration patterns, MCP, and where agents run
```

### Check your understanding: integration counts

Try this question before you open the answer. A company has 4 agent applications and 12 internal tools. How many
integrations does it maintain without a shared protocol, and how many MCP components with one?

- **A.** 16 and 48
- **B.** 48 and 16
- **C.** 48 and 48
- **D.** 16 and 16

```{admonition} Answer
:class: dropdown
**B.** Without a protocol, each application connects to each tool: 4 times 12 is 48. With MCP, each application runs a
client and each tool is one server: 4 plus 12 is 16.
```

## Frameworks and platforms

The course sorts the landscape into four groups.

- **No-code and low-code tools** for prototypes and automating known business processes: Amazon Quick chat agents and
  PartyRock from Amazon, and n8n, Langflow, and Flowise.
- **Code-first frameworks** for custom behavior and production scale: Strands Agents, LangGraph, CrewAI, and AutoGen.
  Microsoft has since moved AutoGen into maintenance mode, with bug fixes and security patches but no new features,
  and points new work to Microsoft Agent Framework, which combines AutoGen and Semantic Kernel and reached version
  1.0 in April 2026 ([Visual Studio Magazine](https://visualstudiomagazine.com/articles/2026/04/06/microsoft-ships-production-ready-agent-framework-1-0-for-net-and-python.aspx)).
- **Specialized frameworks** for narrower jobs, such as multi-agent systems.
- **Platform services** that run agents in production. **Amazon Bedrock AgentCore** runs agents built with any
  framework and model and adds managed runtime, memory, identity, a gateway for tools, and observability
  ({doc}`../module-3/04-agents`).

**Amazon Quick** is the code-free workspace the course's labs use. AWS launched it as Amazon Quick Suite on October 9,
2025 ([AWS News Blog](https://aws.amazon.com/blogs/aws/reimagine-the-way-you-work-with-ai-agents-in-amazon-quick-suite)),
and AWS now calls it Amazon Quick ([What's New, January 2026](https://aws.amazon.com/about-aws/whats-new/2026/01/3p-agent-in-quick)).
Its parts include spaces that hold files and data, chat agents, Flows, Automate, Index, and Research.

Two AWS tools bring agents into software development. **Strands Agents** is AWS's open-source, model-agnostic SDK
for building agents in Python, covered in {doc}`../module-3/01-langchain-modules`. **Kiro**, which the course calls
*Amazon Kiro*, is AWS's agentic development environment built around spec-driven development: from a prompt it
writes requirements, a design, and a list of tasks that map back to the requirements, then implements the tasks. AWS
announced Kiro in preview in July 2025 and made it generally available on November 17, 2025, with a command-line
version and team sign-in through AWS IAM Identity Center
([SiliconANGLE](https://siliconangle.com/2025/11/17/aws-launches-kiro-general-availability-team-features-cli-support/);
[Kiro blog](https://kiro.dev/blog/general-availability/)). The speaker notes on the course's Kiro slide repeat the
notes for Strands Agents, so use the slide text, not the notes, for Kiro.

## Three use cases

The course closes with three examples that combine the module's ideas. A **laptop support assistant** answers from a
knowledge base, runs diagnostic and repair tools, and hands off to a technician when it cannot fix the problem. A
**product review helper** runs on events: it reads new reviews, classifies sentiment and topic, sends critical issues
to the right team, and drafts replies. A **text-to-SQL agent** turns a question about business data into SQL, runs it,
and explains the result; models read tables poorly as text, so the agent writes code and lets a database do the
counting. Each one has the parts this module covered: tools, a reason to use an agent, a point where a person steps in,
and metrics to watch.

### Check your understanding: choosing a pattern

Try this question before you open the answer. A help desk has separate agents for orders, billing, and returns, and
each can answer the customer fully on its own. Which pattern fits best?

- **A.** An orchestrator that calls all three agents for every request and merges their answers
- **B.** A router that hands each conversation to one specialist, which answers the customer directly
- **C.** One agent that holds the instructions and the tools of all three specialists
- **D.** A pipeline that passes each request through orders, then billing, then returns

```{admonition} Answer
:class: dropdown
**B.** Each request needs one specialist, and each can answer alone, so routing avoids the cost and latency of calling
all three. An orchestrator fits tasks that combine several specialists' work. One agent may work at first but grows a
prompt and a tool list past what a model handles well, and a pipeline makes every customer wait for two agents that
have nothing to add.
```

## Key takeaways

- Start with one agent. Use an orchestrator when a task needs several specialists' work combined, and a router when
  each request needs one specialist.
- MCP turns N times M custom connectors into N plus M components; each server you connect is also code you trust.
- The current MCP specification, dated July 28, 2026, is stateless per request; revisions through November 25, 2025
  used a stateful session, and the course's comparison table uses terms MCP does not.
- Pick a framework by how much control you need: Amazon Quick for code-free agents, Strands Agents or LangGraph for
  code-first ones, and Amazon Bedrock AgentCore to run them. AutoGen is in maintenance mode, and Kiro is AWS's
  spec-driven development environment.

---
title: "Chapter 2: Building and Customizing Agents"
---

(bk-ag2-building)=
# Chapter 2: Building and Customizing Agents

This chapter follows the course's lesson on building an agent: choosing a framework and model, matching the design
to how complex and how precise the task must be, keeping context through sessions, state, and memory, controlling the
agent's flow, connecting tools over MCP, and comparing four frameworks.

## Why it matters

Most of an agent's behavior is set by choices made before the first prompt: which framework runs the loop, what the
agent remembers, how many steps it may take, and where a person must approve. These choices are also where most
security and cost problems start.

## The building steps

The course lists five steps: choose the framework, define the tools and knowledge bases, select the model, choose the
execution technique, and run the agent. Framework choice depends on the project's complexity, from one tool to many
agents; on modularity and tool integrations; on memory, scalability, performance, and monitoring; and on security
features. Model choice depends on how well the model performs on agentic tasks, whether it is a reasoning model
({doc}`01-reasoning-and-planning`), speed, and cost. Agents use many more tokens than single prompts, and a larger
model is slower per step but may need fewer steps.

## Complexity and precision

The course borrows a two-by-two matrix from the CrewAI documentation. **Complexity** is how many steps and how varied
the tasks are; **precision** is how exact, predictable, and repeatable the output must be.

- **Low complexity, low precision:** a few steps, high variation in output, easiest to build, such as brainstorming.
- **Low complexity, high precision:** few steps with a strict output structure, such as data extraction into a fixed
  schema.
- **High complexity, low precision:** many steps and components, the most variation, such as creative multi-step
  content.
- **High complexity, high precision:** many steps with strict validation at each, such as enterprise workflows; the
  hardest to build and to test.

High precision calls for structured outputs, validation between steps, and fewer free choices for the model
({doc}`../module-3/04-agents`).

## Sessions, state, and the agent loop

A **session** starts at the first interaction and holds the context for those that follow: the conversation, the
agent's state, and its tools. The agent's **state** includes the system prompt, past interactions and tool results,
its status, such as ready, executing, or error, and user preferences and credentials. Some frameworks treat session
and state as one thing.

A **single-pass** agent plans and runs the steps in one go, which suits linear tasks. When the next step depends on
the last result, or a step can fail, the agent needs the **agent loop**: reason, act, observe, update the session, and
repeat until done. Strands Agents runs this loop for you ({doc}`../module-3/01-langchain-modules`).

## Memory

Memory carries information beyond one model call. **Short-term memory** is the current session held in the context
window: recent turns, tool results, and state. It is limited by the window, and models use very long contexts less
well, so frameworks trim it; Strands' default `SlidingWindowConversationManager` keeps the most recent messages.
**Long-term memory** is an external store that lasts across sessions. The course divides it into three kinds:

- **Episodic** memory records what happened, such as traces and tool logs, so the agent can answer *What were the
  mean and standard deviation of the dataset we used yesterday?*
- **Semantic** memory holds facts and concepts, such as a user's profile, and personalizes answers.
- **Procedural** memory holds rules for doing a task, such as the rubric for a classification.

Long-term memory can be updated in the **hot path**, so the new memory is available at once but every turn is slower,
or in the **background**, so turns stay fast but new memories arrive later. The snippet below shows a sliding window
for short-term memory and the three long-term stores, with one hot-path update and two background updates.

```python
# Short-term and long-term memory for an agent. Short-term memory is the recent conversation, trimmed to a window
# like a sliding-window conversation manager. Long-term memory has three stores: episodic (what happened, from
# traces), semantic (facts about the user), and procedural (rules for doing a task). Updates can run in the hot path
# (available at once, adds latency) or in the background (no added latency, available after the next flush).
from collections import deque

class Memory:
    def __init__(self, window=4):
        self.short = deque(maxlen=window)                 # oldest turns fall off when the window is full
        self.episodic, self.semantic, self.procedural = [], {}, {}
        self.pending = []                                 # background updates wait here

    def turn(self, role, text):
        self.short.append(f"{role}: {text}")

    def remember(self, kind, item, hot_path=False):
        (self._apply if hot_path else self.pending.append)((kind, item))

    def _apply(self, update):
        kind, item = update
        if kind == "episodic": self.episodic.append(item)
        elif kind == "semantic": self.semantic.update(item)
        else: self.procedural.update(item)

    def flush(self):                                      # the background job
        for u in self.pending: self._apply(u)
        n, self.pending = len(self.pending), []
        return n

m = Memory(window=4)
for i in range(1, 7):
    m.turn("user" if i % 2 else "agent", f"turn {i}")
print("short-term window:", list(m.short))
m.remember("semantic", {"Andy birthday": "March 3"}, hot_path=True)
m.remember("episodic", "2026-12-21: computed mean 4.2, std 1.1 on sales.csv")
m.remember("procedural", {"classify": "answer Yes, No, or Maybe using the rubric"})
print("before flush:", m.semantic, m.episodic, m.procedural)
print("background updates applied:", m.flush())
print("after flush: ", m.semantic, m.episodic, m.procedural)
```

```text
short-term window: ['user: turn 3', 'agent: turn 4', 'user: turn 5', 'agent: turn 6']
before flush: {'Andy birthday': 'March 3'} [] {}
background updates applied: 2
after flush:  {'Andy birthday': 'March 3'} ['2026-12-21: computed mean 4.2, std 1.1 on sales.csv'] {'classify': 'answer Yes, No, or Maybe using the rubric'}
```

The window kept only the last four turns, the hot-path fact was there at once, and the other two appeared only after
the background flush. The course names four long-term memory systems: A-MEM, which links memory notes into a network
in the style of a Zettelkasten, with tags, context, and links to related notes; Mem0; MemGPT; and AgentX. On AWS,
AgentCore Memory provides short-term and long-term memory as a managed service ({doc}`../module-3/04-agents`).

```{admonition} Security view
:class: warning
Long-term memory turns a single successful injection into a lasting one, because the poisoned note is read back in
later sessions. Write to memory only through validated operations, keep users' memories separate, and let users see
and delete what is stored ({doc}`03-responsible-agents`).
```

## Controlling the flow

The course lists what to decide about an agent's flow:

- **Execution:** linear or cyclic, how many loops are allowed, and which prompting strategy runs it.
- **Moderation:** how errors are handled, what is validated automatically, and what a person validates.
- **Tools:** which tools the agent may call directly, which need procedural knowledge, whether it may call several at
  once, and which need the user's sign-in.
- **Session and state:** whether the agent may read or change the conversation history and see its own or other
  agents' state.
- **Human in the loop:** a person approves before the agent updates or deletes data, asks for personal or sensitive
  information, uses certain tools or knowledge bases, or makes a decision that belongs to an expert.

Enforce these limits in code around the model, not in the prompt, so a persuasive input cannot lift them.

## MCP in more detail

{doc}`../agentic-1/03-orchestration-mcp-and-landscape` introduced the Model Context Protocol. The course adds its
message types and connection lifecycle. The message types still hold: **requests** that expect a response,
**results** for success, **errors** for failure, and **notifications**, one-way messages with no response. The
lifecycle the course describes, where the client sends an `initialize` request and the server answers before normal
messages begin, is the lifecycle of revisions up to November 25, 2025. The current revision, dated July 28, 2026,
removed it: every request carries its own protocol version and client capabilities, and servers must not rely on
earlier requests on the same connection ([MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic)).
Check which revision your SDK and servers implement before you design around sessions.

The course's cautions remain current. MCP standardizes access, but servers can still carry prompt injection and tool
poisoning, the ecosystem is young, and every connected server's tool definitions take up context, so many servers at
once cost tokens and can hurt the model's choice of tool.

## Four frameworks

{ref}`Table AG2.2 <tbl-ag2-frameworks>` compares the four frameworks the course reviews, with the course's claims
updated where they have changed.

```{list-table} Table AG2.2: Four agent frameworks and platforms
:header-rows: 1
:widths: 18 42 40
:name: tbl-ag2-frameworks

* - Framework
  - What it is
  - Notes and corrections
* - Amazon Bedrock Agents
  - A fully managed service with standard agent flows, sessions, and guardrails.
  - Now called Agents Classic and closed to new customers since July 30, 2026; AWS points new work to AgentCore. The
    course says its memory is short-term only; it also offers session-summary memory kept for 1 to 365 days across
    sessions ([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-memory.html)).
* - Amazon Bedrock AgentCore
  - Managed services to run and operate agents built with any framework and model, with managed memory.
  - The course lists six modules; the book's {ref}`Table 3.5 <tbl-3-agentcore>` lists nine, adding Code Interpreter,
    Policy, and Evaluations.
* - Strands Agents
  - AWS's open-source, model-driven SDK: the model plans and picks tools, with session managers and conversation
    managers for memory.
  - The course's Agentic AI labs require `strands-agents` 1.70.0 or later.
* - CrewAI
  - An open-source framework for teams of role-playing agents, with built-in memory options.
  - The course says it is built on LangChain; CrewAI describes itself as built from scratch, independent of LangChain
    ([PyPI](https://pypi.org/project/crewai/0.114.0/)).
* - LangGraph
  - Agents as graphs of nodes and edges, including cycles, for full control over the flow.
  - The most customizable of the four, with a steeper learning curve.
```

{ref}`Figure AG2.2 <fig-bk-ag2-building>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag2_building.*
:name: fig-bk-ag2-building
:alt: Six numbered cards. Step 1, a session starts at the first interaction and holds the conversation, the agent's state, and its tools. Step 2, short-term memory is the recent conversation inside the context window, trimmed by a sliding window, and long-term memory is an external store that lasts across sessions. Step 3, long-term memory comes in three kinds, episodic for what happened, semantic for facts, and procedural for rules, updated in the hot path or in the background. Step 4, the agent flow sets how many loops are allowed, which tools need credentials, and where a person must approve, such as before deleting data. Step 5, MCP connects tools; its message types are requests, results, errors, and notifications, and since the July 28, 2026 revision each request carries its own version and capabilities with no initialize handshake. Step 6, frameworks, Strands Agents, LangGraph, and CrewAI, and Amazon Bedrock AgentCore to run them; Bedrock Agents is now Agents Classic, closed to new customers.
:width: 95%
:align: center
:class: anim-fig

Figure AG2.2: Building an agent: session, memory, flow, tools, and framework
```

### Check your understanding: which memory

Try this question before you open the answer. A user asks the agent, *Use the same chart style as last week's sales
report.* Which kind of memory holds what the agent needs?

- **A.** Short-term memory
- **B.** Episodic memory
- **C.** Procedural memory
- **D.** Semantic memory

```{admonition} Answer
:class: dropdown
**B.** Last week's report is a past event, recorded in episodic memory. Short-term memory holds only the current
session. Procedural memory holds standing rules, and semantic memory holds general facts, such as the names of the
regions, not a record of what was done in one session.
```

### Check your understanding: the MCP lifecycle

Try this question before you open the answer. An MCP server implements the July 28, 2026 revision of the Model Context
Protocol. A client sends a `tools/call` request on a connection where it sent no earlier request. What should the
server do?

- **A.** Reject it with an error, because the client never sent an `initialize` request
- **B.** Process it with the protocol version and capabilities in the request's own metadata
- **C.** Process it with the capabilities that the client declared on its last connection
- **D.** Hold it and ask the client to open a session before the call goes ahead

```{admonition} Answer
:class: dropdown
**B.** In the July 2026 revision each request is self-contained, and servers must not rely on earlier requests on the
same connection. Requiring `initialize` or a session describes the older, stateful lifecycle, and reusing the last
connection's capabilities relies on state that the protocol says not to infer.
```

## Key takeaways

- Choose the framework, tools, model, and execution technique together, and match the design to the task's complexity
  and required precision.
- A session holds conversation, state, and tools; the agent loop updates it after every step.
- Short-term memory lives in the context window; long-term memory is episodic, semantic, or procedural, updated in the
  hot path or in the background.
- Put loop limits, tool access, and human approvals in code around the model.
- MCP's message types are unchanged, but the July 28, 2026 revision removed the initialize handshake; check which
  revision your stack implements.
- Bedrock Agents is now Agents Classic and closed to new customers, CrewAI does not build on LangChain, and AgentCore
  has more services than the course lists.

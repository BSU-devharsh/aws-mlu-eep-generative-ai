---
title: "LangChain Modules"
---

# Chapter 1: LangChain Modules

This chapter introduces LangChain, the framework of the book's Module 3 labs, and Strands Agents, the framework of the course's current labs. It covers LangChain's core modules, prompt templates, output parsers, and chains, the memory that lets an application remember earlier turns, and how a Strands agent does the same work with a model, tools, and an agent loop.

## Why it matters

A single prompt is rarely a whole application. Real systems combine prompts,
models, output parsing, external data, memory, and control flow. **LangChain** is
one of the most popular frameworks for stitching these pieces together. This
chapter introduces LangChain, explains why it exists, and walks through its core
modules, prompt templates, output parsers, chains, and memory, which the rest of
Module 3 builds on.

## What is LangChain?

LangChain is a framework for developing applications powered by language models.
Its appeal rests on modular components, flexibility and scalability, and a long
list of third-party integrations. People use it for text generation,
summarization, conversational chatbots, code understanding, retrieval augmented
generation (RAG), and reasoning agents.

Four motivations explain why it caught on:

- **Prompt, don't train.** Capable existing LLMs can be adapted with prompts and
  scripts, which is cheaper and faster than training or fine-tuning, and
  compatible with existing APIs.
- **Standard interface.** Common interfaces let you switch between a growing set
  of models and providers without rewriting your application.
- **Orchestration.** As applications grow complex, LangChain connects components
  into controlled flows, looping until a goal is met, persisting data across
  stages, and including humans in the loop.
- **Observability and evaluation.** Tracing lets you observe outputs at every
  stage, test parts of an application without running the whole workflow, and
  measure latency, performance, and cost.

## Core modules

Three modules do most of the work in a LangChain application: a prompt template builds the input, the model generates, and an output parser shapes the result. Chains connect them.

### Prompt templates

A **prompt template** is a parameterized, reusable recipe for an LLM, a
pre-defined string with slots for instructions, context, and examples. It is
model-agnostic and reusable:

```python
# "Plan a three-day itinerary for a trip to {city}." with city = "Paris"
```

### Output parsers

Output parsers convert an LLM's raw text into structured formats, for example
`StrOutputParser`, `JsonOutputParser`, `XMLOutputParser`, and
`BooleanOutputParser`. They are essential when downstream code needs the output in
a specific shape.

### Chains and LCEL

Chains build complex applications by composing modules into a sequence of
calls to an LLM, a tool, and so on. The recommended way to write them is the
**LangChain Expression Language (LCEL)**, which composes components with a simple
pipe syntax and provides streaming, parallel execution, retries and fallbacks,
access to intermediate steps, and input/output schemas.

```python
# A simple LLM chain: prompt template -> model -> output parser
prompt_template = PromptTemplate.from_template("Tell me a {content_type} about {topic}.")
chain = prompt_template | llm | StrOutputParser()
chain.invoke({"content_type": "bedtime story", "topic": "a cat"})
# >> Once upon a time, there was a little black cat named Midnight...
```

You can connect multiple chains into a workflow, for instance a screenwriter chain
feeding a movie-critic chain feeding a social-media-manager chain, by matching
each chain's output variables to the next chain's inputs.

## Memory

LLMs are **stateless**: without a component to persist context, the model is
unaware of prior interactions. Ask it your name in a second prompt and it cannot
answer. **Memory** fixes this by maintaining information the LLM can refer to,
remembering past interactions and persisting context, roles, and rules. An
application with memory **retrieves** prior context, adds it to the prompt, gets a
response, and **writes** the new exchange back to memory.

The simplest form is **conversational (buffer) memory**, which stores every
interaction for perfect recall:

```python
memory = ConversationBufferMemory()
memory.save_context({"input": "Hi"}, {"output": "What's up?"})
memory.load_memory_variables({})
# >> {'history': 'Human: Hi\nAI: What's up?'}
```

Storing *everything* eventually overflows the context window, the problem Chapter
2 solves with smarter memory strategies.

{ref}`Figure 3.1 <fig-bk-langchain-chain>` shows a chain and its memory working together on one call.

The top row is the chain `prompt_template | llm | StrOutputParser()`. Step 1, input variables, content_type
set to bedtime story and topic set to a cat, fill the prompt template to make the prompt. Step 2, a chat model on
Amazon Bedrock generates a reply. Step 3, the output parser, StrOutputParser, returns the reply as a plain string. The
bottom row is memory, which the chain needs because the model itself is stateless: in step 4, before a call, the
application retrieves the conversation history and adds it to the prompt, and in step 5, after the call, it writes
the new exchange back, so the next call knows what came before.

```{figure} ../_static/figures/bk_langchain_chain.*
:name: fig-bk-langchain-chain
:alt: An LCEL chain in which input variables fill a prompt template, a chat model on Amazon Bedrock generates a reply, and an output parser returns a string, while memory retrieves the conversation history into the prompt before the call and writes the new exchange back after it
:width: 95%
:align: center
:class: anim-fig

Figure 3.1: A LangChain chain written with LCEL, and the memory that carries context between calls
```

```{admonition} AWS in practice
:class: note
LangChain integrates with Amazon Bedrock through `langchain-aws`, so the chains and
memory above run on Bedrock models (Titan, Nova, Claude, Llama, and others) behind
LangChain's standard interface. Switching models is a one-line change, exactly the
"standard interface" benefit.
```

(bk-strands-agents)=
## Strands Agents: the course's current framework

The current release of the course builds its Module 3 chat, retrieval, and agent labs with the **Strands Agents SDK**
instead of LangChain, keeping LangChain only for document loading and retrieval, and its first lesson now introduces
Strands. AWS released Strands as an open source SDK on May 16, 2025, describing it as a
model-driven way to build agents in a few lines of code
([AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/introducing-strands-agents-an-open-source-ai-agents-sdk/)).
This book keeps the LangChain chapter above and its labs, and adds the course's current editions of all eight Module 3
labs, listed in {doc}`labs-overview`.

A Strands agent has three parts: a **model**, such as Amazon Nova Lite on Amazon Bedrock through `BedrockModel`,
**tools**, and an **agent loop**, plus an optional system prompt. Where a LangChain chain fixes the order of its steps
in code, a Strands agent lets the model decide: in each pass of the loop the model either answers or asks for a tool,
Strands runs the tool and hands the result back, and the loop repeats until the model answers. The course calls this
cycle *think, act, observe*. Any Python function becomes a tool with the `@tool` decorator, and its docstring and type
hints become the specification the model reads, so a clear docstring matters as much as the code. The pieces of the
LangChain section map onto Strands as follows:

- **Prompt templates** become ordinary Python strings and a `system_prompt`.
- **Output parsers** become **structured output**: pass a Pydantic class as `structured_output_model` and read a
  validated object from `result.structured_output`
  ([Strands structured output](https://strandsagents.com/docs/user-guide/concepts/agents/structured-output/)).
- **Chains** become either plain Python functions that call the agent in sequence, as Lab 1 does, or tools that the
  model orders for itself.
- **Memory** becomes the agent's own message history, `agent.messages`, managed by a **conversation manager**:
  `SlidingWindowConversationManager` is the default and keeps recent messages, `NullConversationManager` keeps
  everything, and `SummarizingConversationManager` summarizes older turns
  ([Strands conversation management](https://strandsagents.com/docs/user-guide/concepts/agents/conversation-management/)).

Two points in the course's Strands lesson need care. It says agents are stateless by default, then shows the same
agent remembering a name on its second call. The model is stateless, but a Strands `Agent` object keeps the
conversation in `agent.messages` across calls, which is why the second call works; a new `Agent` object starts empty.
The lesson's examples also use the model ID of Claude 3.5 Sonnet v2, which Amazon Bedrock's model lifecycle page moved
to Legacy on January 30, 2026, with an end-of-life date of July 30, 2026, in the Regions it lists
([Amazon Bedrock model lifecycle](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html)); the labs
use `amazon.nova-lite-v1:0`. The course pins `strands-agents==1.63.0`; the latest release on PyPI on December 22, 2026 is
1.70.0, which the course's Agentic AI labs require as a minimum ({doc}`../agentic-2/labs-overview`). Because the default model of an `Agent` created without one has changed between releases, pass a
model ID explicitly and check it against the lifecycle page.

{ref}`Figure 3.2 <fig-bk-strands-agent-loop>` follows a Strands agent in six steps. Steps 1 to 3 are its parts, its
tools, and its loop, steps 4 and 5 are structured output and memory, and step 6 is versions and models.

```{figure} ../_static/figures/bk_strands_agent_loop.*
:name: fig-bk-strands-agent-loop
:alt: Six numbered cards. Step 1, a Strands agent has three parts, a model such as Amazon Nova Lite on Amazon Bedrock, tools, and an agent loop, plus an optional system prompt. Step 2, the tool decorator turns a Python function into a tool, and its docstring and type hints become the specification the model reads. Step 3, in the agent loop the model either answers or asks for a tool, Strands runs the tool and returns the result, and the loop repeats, and in the snippet a weather question takes three model calls and two tool calls. Step 4, structured output passes a Pydantic class as structured_output_model and returns a validated object. Step 5, the agent object keeps the conversation in agent.messages, trimmed by a sliding window by default, so a second question can use the first, and the model itself is stateless. Step 6, the course pins strands-agents 1.63.0 and its labs call Nova Lite, so pass a model ID, since the default changes between releases, and the slides' Claude 3.5 Sonnet v2 ID reached end of life on Bedrock in 2026.
:width: 95%
:align: center
:class: anim-fig

Figure 3.2: Strands Agents: a model, tools, and an agent loop
```

The snippet below shows what the SDK does for you, in plain Python with no Strands install and no AWS calls: a
decorator builds a tool specification from a function's docstring and type hints, an agent loop lets a scripted
stand-in for the model call two tools before answering, the agent keeps its message history between calls, and a
sliding window of two messages makes it forget.

```python
# What a Strands agent does, in plain Python: a decorator turns a typed, documented function into a tool spec, a
# loop lets the model call tools until it answers, the agent keeps its message history, and a sliding window trims it.
# A scripted stand-in plays the model, so this runs offline with no AWS calls.
import inspect, json

TOOLS = {}

def tool(fn):                                          # like strands.tool: the docstring and type hints become a spec
    hints = {k: v.__name__ for k, v in fn.__annotations__.items() if k != "return"}
    TOOLS[fn.__name__] = {"fn": fn, "spec": {"name": fn.__name__, "description": inspect.getdoc(fn),
                                              "inputSchema": {"properties": hints}}}
    return fn

@tool
def get_weather(city: str) -> str:
    """Get today's weather for a city."""
    return {"Paris": "18 C, light rain", "Austin": "31 C, sunny"}.get(city, "unknown")

@tool
def convert_c_to_f(celsius: int) -> str:
    """Convert a temperature from Celsius to Fahrenheit."""
    return f"{celsius * 9 / 5 + 32:.0f} F"

def scripted_model(messages, specs):                    # stands in for the LLM: picks a tool or answers
    last = messages[-1]["content"]
    if last.startswith("What's the weather"):
        return {"tool": "get_weather", "input": {"city": last.split(" in ")[1].rstrip("?")}}
    if last.startswith("tool get_weather"):
        return {"tool": "convert_c_to_f", "input": {"celsius": int(last.split(": ")[1].split(" ")[0])}}
    if last.startswith("tool convert_c_to_f"):
        weather = messages[-2]["content"].split(": ")[1]
        return {"text": f"It is {weather} ({last.split(': ')[1]})."}
    if "I'm " in last:
        return {"text": "Nice to meet you, " + last.split("I'm ")[1]}
    names = [m["content"].split("I'm ")[1].rstrip(".") for m in messages if "I'm " in m["content"]]
    return {"text": f"Your name is {names[-1]}." if names else "I don't know your name yet."}

class Agent:
    def __init__(self, window_size=None):
        self.messages, self.window_size = [], window_size   # history lives on the agent object
    def __call__(self, prompt):
        self.messages.append({"role": "user", "content": prompt})
        steps = 0
        while True:                                      # the agent loop: think, act, observe, repeat
            reply = scripted_model(self.messages, [t["spec"] for t in TOOLS.values()])
            steps += 1
            if "text" in reply:
                self.messages.append({"role": "assistant", "content": reply["text"]})
                break
            result = TOOLS[reply["tool"]]["fn"](**reply["input"])
            self.messages.append({"role": "user", "content": f"tool {reply['tool']}: {result}"})
        if self.window_size:                             # a sliding window keeps only recent messages
            self.messages = self.messages[-self.window_size:]
        return reply["text"], steps

print(json.dumps(TOOLS["get_weather"]["spec"]))
agent = Agent()
print(agent("What's the weather in Paris?"))
print(agent("Hi, I'm Andy."), "->", agent("What is my name?"), "| messages kept:", len(agent.messages))
short = Agent(window_size=2)
short("Hi, I'm Andy."); short("What's the weather in Austin?")
print("window of 2 messages:", short("What is my name?"))
```

```text
{"name": "get_weather", "description": "Get today's weather for a city.", "inputSchema": {"properties": {"city": "str"}}}
('It is 18 C, light rain (64 F).', 3)
('Nice to meet you, Andy.', 1) -> ('Your name is Andy.', 1) | messages kept: 8
window of 2 messages: ("I don't know your name yet.", 1)
```

The tool specification holds exactly what the model sees: the function's name, its docstring, and its typed inputs.
The weather question takes three passes of the loop, two tool calls and a final answer, and the model, not the code,
chose the order. The agent answers the name question because its `messages` list still holds the greeting; with a
window of two messages, the greeting has been trimmed away and the same question fails. In Lab 4, some tools run real
code: `python_repl` from `strands-agents-tools` executes Python that the model writes, so run that lab in an isolated
environment such as a SageMaker AI notebook, never on a machine that holds credentials you would not hand to the model.

### Check your understanding: what the model sees of a tool

Try this question before you open the answer. In Strands, what tells the model when to call a function decorated with
`@tool`?

- **A.** The function's name and docstring, which go into the tool's specification
- **B.** The function's body, which the model reads line by line before it makes a call
- **C.** The order in which the tools were registered, which sets the order of the calls
- **D.** The return value of the last call, which the model compares with each tool's name

```{admonition} Answer
:class: dropdown
**A.** The model sees the specification, not the code, so the docstring must say what the tool does and when to use
it. The model never reads the body, the order of registration sets no order of calls, and earlier results inform the
model but do not describe the tool.
```

### Check your understanding: memory in a Strands agent

Try this question before you open the answer. With the Strands library, you call the same `Agent` object twice: *Hi,
I'm Andy.* and then *What is my name?* Why can it answer?

- **A.** The model stores the names of users it has met in its weights between calls
- **B.** The library writes each name to a local database and looks it up on demand
- **C.** The model provider keeps the session open and remembers the first message
- **D.** The agent object keeps the conversation and sends it with the second call

```{admonition} Answer
:class: dropdown
**D.** The model is stateless, but the agent carries the history in `agent.messages`, managed by a sliding window by
default. A call does not change a model's weights, no database is involved unless you add one, and each request to the
model stands on its own.
```

## In the news

LangChain has expanded from a library into an ecosystem, adding **LangGraph** for
building stateful, multi-step agent workflows as graphs and **LangSmith** for
tracing and evaluation, the "orchestration" and "observability" themes above made
into products. The broader trend is that composing LLM applications from reusable,
observable components has become standard engineering practice rather than an
experiment.

## Key takeaways

The points below summarize the LangChain building blocks used in the rest of this module.

- **LangChain** composes LLM applications from modular, swappable components and
  emphasizes prompting over training.
- Core modules are **prompt templates**, **output parsers**, **chains** (best
  written in **LCEL**), and **memory**.
- LLMs are **stateless**; memory persists context so applications can hold a
  conversation.
- LangChain runs on Amazon Bedrock models through a standard interface.
- **Strands Agents** builds an agent from a **model**, **tools** made with `@tool`, and an **agent loop** in which the
  model chooses the next step; `structured_output_model` replaces output parsers, and `agent.messages` with a
  conversation manager replaces memory classes.
- Pin library versions and pass an explicit, current **model ID**; the course's slides use a Claude 3.5 Sonnet v2 ID
  that reached end of life on Bedrock in 2026.

Next, we use these modules to build conversational applications.

---
title: "Developing Conversational Applications"
---

# Chapter 2: Developing Conversational Applications

This chapter builds a chatbot. It moves from single questions to multi-turn conversation, assembles a chatbot from a chat model, prompt, and memory, and then customizes it with caching, long-conversation handling, and the wider context a conversation needs.

## Why it matters

A chatbot is the most familiar generative-AI application, and it is the natural
first thing to build with LangChain. This chapter takes you from one-off
question-answering to genuine **conversation**: how chat models work, how to
assemble a chatbot from an LLM, a prompt template, and memory, and how to keep
conversations efficient with caching and smarter memory as they grow long.

## From Q&A to conversation

Many LLMs are tuned and optimized for conversation, **instruction-tuned and chat
models**, and can take a *sequence* of messages as input: a **system** message,
plus past **human** and **AI** messages. Amazon Bedrock offers a suite of
chat-optimized models, including Amazon Nova, Anthropic Claude, Meta Llama,
Mistral, and Cohere Command; check each model card for specifics.

LangChain provides **chat prompt templates** built around these message roles:

```python
chat_template = ChatPromptTemplate([
    ("system", "You are a helpful AI bot. Your name is {name}."),
    ("human", "Hello, how are you doing?"),
    ("ai", "I'm doing well, thanks!"),
    ("human", "{user_input}"),
])
prompt = chat_template.invoke({"name": "Andy", "user_input": "What is your name?"})
```

{ref}`Table 3.2 <tbl-3-qa-vs-chat>` sets out the distinction that organizes this chapter, one property per row.

```{list-table} Table 3.2: Question answering versus conversation
:header-rows: 1
:widths: 50 50
:name: tbl-3-qa-vs-chat

* - Question-Answering (Q&A)
  - Conversation
* - Context is only the latest prompt.
  - Maintains context of all past interactions.
* - Interactions do not persist.
  - Interactions persist by updating the context.
* - No additional modules required.
  - Typically uses a form of memory.
* - Used for standard predictions (content creation).
  - Used for chat applications (like ChatGPT).
```

## Building a chatbot

The simplest chatbot needs just three parts: an **LLM**, a **prompt template**
(defining the bot's role and guidelines), and a **memory module** (to persist
information across turns). The loop is: take user input, combine it with retrieved
memory in the prompt, generate a response, and save the exchange back to memory.

```python
memory = ConversationBufferMemory()
chain = prompt | llm | StrOutputParser()
chat_history = memory.load_memory_variables({}).get("chat_history", "")
response = chain.invoke({"chat_history": chat_history, "input": user_input})
memory.save_context({"input": user_input}, {"output": response})
```

## Customizing chat applications

A working chatbot is only the start. The subsections below cover the changes that make one faster, cheaper, and better at long conversations.

### Caching

Each response consumes cost, compute, and time. **Response caching** stores answers
so that the same or similar prompts return instantly without regenerating,
significantly reducing inference time. Two kinds:

- **In-memory cache**: stored in the application's runtime; fastest, but lost on
  restart.
- **Persistent cache**: stored offline (preferably a database); survives restarts
  and scales better.

Cache deterministic queries (temperature zero); creative responses may be hurt by
caching. Set an expiration so cached answers do not go stale, and size your store
appropriately.

### Prompt caching

Response caching reuses a whole answer. **Prompt caching** reuses part of the work of reading a prompt. Many applications send the same long prefix on every call: a system prompt, tool definitions, a policy manual, or the earlier turns of a conversation. With prompt caching, Amazon Bedrock stores the model's processed state for that prefix at a **cache checkpoint**, and later requests that start with the same prefix read it from the cache instead of processing it again ([AWS documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.html)). AWS reports that this can cut input token costs by up to 90 percent for repeated context ([AWS blog](https://aws.amazon.com/blogs/machine-learning/optimizing-cost-and-latency-with-amazon-bedrock-prompt-caching/)). The model still reads the whole prompt, so the answer does not depend on whether the prefix came from the cache.

Bedrock supports two kinds. With **implicit** caching, the service reuses eligible prefixes without any change to your request. With **explicit** caching, you mark where the reusable prefix ends by adding a `cachePoint` block in the `system`, `messages`, or `tools` field of a Converse request.

```python
response = client.converse(
    modelId=MODEL_ID,
    system=[{"text": LONG_POLICY_MANUAL},          # same on every call
            {"cachePoint": {"type": "default"}}],  # cache everything above
    messages=[{"role": "user", "content": [{"text": question}]}],  # changes per call
)
usage = response["usage"]
print(usage.get("cacheWriteInputTokens", 0), usage.get("cacheReadInputTokens", 0))
```

A few rules decide whether caching pays off. Each model has a minimum prefix length per checkpoint, from 512 to 4,096 tokens depending on the model, and a limit on checkpoints per request, four for Claude models. A cache entry lives for a short time to live, five minutes by default and one hour on some models, and each hit resets the timer. The response's `cacheWriteInputTokens` and `cacheReadInputTokens` fields show whether a call wrote or read the cache. Because the match is on the prefix, put the stable content first and the changing content last; one changed character early in the prompt means a cache miss for everything after it. Prompt caching works with on-demand inference, not with batch inference.

Prompt caching is not memory. The model remembers nothing between calls; you still send the full prompt each time, and the cache only saves the cost of reading it.

### Handling long conversations

LLMs have a finite context window, and naively keeping every message causes three
problems: messages may become redundant or obsolete, costs compound (each new
message carries all the old ones), and eventually the window overflows. Two memory
strategies address this, and {ref}`Table 3.3 <tbl-3-memory>` compares them.

```{list-table} Table 3.3: Two memory strategies for long conversations
:header-rows: 1
:widths: 32 68
:name: tbl-3-memory

* - Strategy
  - How it works
* - **Conversation Buffer Window Memory**
  - Keeps only the last *k* interactions, a sliding window that prevents the
    buffer from growing without bound.
* - **Conversation Summary Memory**
  - Uses an LLM to summarize the history, preserving critical information from
    older messages while staying compact, useful for long conversations.
```

```python
memory = ConversationBufferWindowMemory(k=1)   # keep last 1 exchange
# or
memory = ConversationSummaryMemory(llm=llm)    # summarize the history
```

{ref}`Figure 3.2 <fig-bk-chat-turn>` puts response caching, prompt caching, and memory together in one turn of a chatbot.

Step 1, the user sends a new message. Step 2, the response cache checks whether the same question was asked
before, and on a hit it returns the cached answer at once, which suits deterministic questions. Step 3, on a miss, the
application builds the prompt from a long, fixed system prompt marked as a cached prefix with a cachePoint, the recent
conversation from memory, either the last k turns or a running summary that keeps the window small, and the new
message, which changes every turn. Step 4, the Bedrock Converse API returns the reply and reads the cached prefix at a
lower cost. Step 5, the application writes the exchange into memory and the reply into the cache, with an expiry
time.

```{figure} ../_static/figures/bk_chat_turn.*
:name: fig-bk-chat-turn
:alt: One chatbot turn in which a user message first checks a response cache, returns a cached answer on a hit, and on a miss builds a prompt from a cached system prefix, recent memory, and the new message, calls the Bedrock Converse API, and writes the exchange back to memory and the reply into the cache
:width: 95%
:align: center
:class: anim-fig

Figure 3.2: One chatbot turn with a response cache, conversation memory, and prompt caching
```

### Context is more than chat history

The context you put in a prompt need not be only past interactions; it can include
relevant information, external data, and human feedback. One natural extension is
**chatting with documents**, prompting with the full text of one or more
documents. But this runs straight into the LLM limitations from Module 1:
reliability and bias, the **context-window limit** (for instance, an early Nova Pro
release allowed up to 300,000 tokens), compute and memory cost, and potential
copyright issues. Feeding entire documents does not scale, which is exactly the
motivation for retrieval-augmented generation in the next chapter.

```{admonition} AWS in practice
:class: note
On Amazon Bedrock you build these chatbots from chat-optimized models (Nova,
Claude, Llama, and others) through LangChain's `langchain-aws` integration.
Bedrock also offers managed conversational features, but understanding the memory
and caching mechanics here lets you reason about cost and quality whichever path
you choose.
```

## In the news

Conversational AI has moved from stateless chat toward **persistent memory**:
assistants that remember preferences across sessions, and long-context models that
hold entire documents or codebases at once. Both developments soften, but do not
eliminate, the context-window pressures in this chapter; summarization, windowing,
and retrieval remain essential for cost control even as raw context windows grow.

## Key takeaways

The points below summarize how to build and tune a conversational application.

- **Chat models** consume a sequence of system, human, and AI messages; LangChain's
  **chat prompt templates** structure them.
- A chatbot is an **LLM + prompt template + memory**, looping retrieve, respond,
  and save.
- **Response caching** cuts cost and latency for repeated, deterministic
  queries; **prompt caching** reuses a long, stable prompt prefix across calls
  and bills cached reads at a much lower rate.
- Long conversations need **window** or **summary** memory; stuffing whole
  documents into the prompt does not scale, motivating RAG.

Next, we ground models in external data with retrieval-augmented generation.

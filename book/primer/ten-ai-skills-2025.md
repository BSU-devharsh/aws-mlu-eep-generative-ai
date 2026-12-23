---
title: "Ten Essential AI Skills"
---

# Ten Essential AI Skills

The generative-AI job market rewards a specific cluster of skills. This chapter
explains ten of the most in-demand ones, what each is, when to use it, the tools
associated with it, and a short Python example, and connects each to the deeper
treatment elsewhere in this book. Think of it as a practical map from "skills
employers list" to "chapters that teach them."

```{admonition} About the tools named
:class: note
Each skill lists representative tools. Tool ecosystems change quickly and naming a
tool is not an endorsement; confirm current capabilities and pricing before
adopting one. The Python snippets are illustrative and are not executed during the
book build.
```

## Overview

The ten skills run from directing a single model to running AI systems in production. {ref}`Table P.34 <tbl-p-ten-skills>` names each skill, says what it is, and lists representative tools; the sections after it take the skills one at a time.

```{list-table} Table P.34: Ten AI skills for 2025
:header-rows: 1
:widths: 4 26 40 30
:name: tbl-p-ten-skills

* - No.
  - Skill
  - What it is
  - Representative tools
* - 1
  - **Prompt Engineering**
  - The difference between average output and answers you can act on.
  - ChatGPT, Claude, Gemini, Perplexity
* - 2
  - **AI Agents**
  - AI that does not just reply but completes tasks end to end.
  - OpenAI Agents, CrewAI, LangGraph, LangChain
* - 3
  - **Workflow Automation**
  - Plugging your tools together so routine work happens without you.
  - Make, Zapier, n8n, Bardeen
* - 4
  - **Agentic AI**
  - AI that plans, adapts, and self-corrects instead of following a fixed script.
  - OpenAI o1, Claude, Reflexion, DSPy
* - 5
  - **Multimodal AI**
  - AI that works across text, images, audio, and code in one flow.
  - Gemini, Claude 3.5 Sonnet, OpenAI Vision, Stable Audio
* - 6
  - **RAG**
  - Teaching AI to pull from your data instead of making things up.
  - Pinecone, LlamaIndex, Haystack, Elastic
* - 7
  - **AEO / GEO**
  - Optimizing so your brand shows up in AI-generated answers.
  - Searchable, Trakkr.ai, Screaming Frog
* - 8
  - **AI Tool Stacking**
  - Combining tools so they run as one system.
  - Notion AI, ClickUp AI, Airtable AI, Zapier AI
* - 9
  - **AI Content Generation**
  - Producing content at scale without a large team.
  - Descript, Saywhat, OpusClip, ElevenLabs
* - 10
  - **LLM Management**
  - Controlling cost, accuracy, and performance across the AI you use.
  - Arize AI, TruLens, Helicone, Weights & Biases
```

A useful way to see how these relate: skills build from controlling a single model
up to operating a whole AI system, as {ref}`Table P.35 <tbl-p-skill-layers>` shows, with each skill's number in parentheses.

```{list-table} Table P.35: From single prompt to managed system
:header-rows: 1
:widths: 30 70
:name: tbl-p-skill-layers

* - Layer
  - Skills
* - **Direct a model**
  - Prompt Engineering (1), Multimodal AI (5)
* - **Ground and extend it**
  - RAG (6), AI Content Generation (9)
* - **Let it act**
  - AI Agents (2), Agentic AI (4)
* - **Connect and scale**
  - Workflow Automation (3), AI Tool Stacking (8)
* - **Reach and operate**
  - AEO/GEO (7), LLM Management (10)
```

## 1. Prompt Engineering

Every other skill on this list starts with a well-written prompt, so this one comes first.

**What it is:** the craft of writing inputs that turn a capable model into useful,
actionable output. **When to use it:** any time you need AI to think like a
strategist or operator, not a chatbot. **Tools:** ChatGPT, Claude, Gemini,
Perplexity. This is the foundation; see {doc}`../module-1/03-prompt-engineering`
and {doc}`../module-1/04-advanced-prompting-techniques`.

```python
# A structured prompt: instruction + context + input + explicit output format.
prompt = """You are a financial analyst. Summarize the report below.
Return JSON with keys: summary (string), risk_level (low|medium|high).

Report:
{report_text}
"""
# On Amazon Bedrock via LangChain:
from langchain_aws import ChatBedrock
llm = ChatBedrock(model_id="amazon.nova-pro-v1:0")
response = llm.invoke(prompt.format(report_text="Q3 revenue fell 8% ..."))
```

## 2. AI Agents

Once you can direct a model, the next step is to let it act for you with tools.

**What it is:** an AI **tool-using executor**, it carries out a task end to end by
calling tools and APIs, rather than just answering. (Contrast with *Agentic AI*
below, which adds planning and self-evaluation on top.) **When to use it:**
automating jobs you would hand to an intern, lead generation, research,
scheduling. **Tools:** OpenAI Agents, CrewAI, LangGraph, LangChain. Covered in
{doc}`../module-3/04-agents`.

```python
# A minimal LangChain agent with tools (calculator + search).
from langchain.agents import load_tools, initialize_agent, AgentType
tools = load_tools(["llm-math", "wikipedia"], llm=llm)
agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION)
agent.invoke("How old is the current US president in days?")
```

## 3. Workflow Automation

Agents handle one task at a time, and automation makes routine work run on its own schedule.

**What it is:** connecting your tools so routine work happens without you. **When
to use it:** any repeatable task, reporting, onboarding, data entry. **Tools:**
Make, Zapier, n8n, Bardeen. These are mostly no-code platforms; the same logic can
be scripted in Python, which is what makes the skill transferable.

```python
# Example: a scheduled job that summarizes new files and posts the summary.
def automate(new_files):
    for f in new_files:
        text = open(f).read()
        summary = llm.invoke(f"Summarize in 3 bullets:\n{text}")
        notify_channel(summary)   # e.g. webhook to Slack/Teams
# Trigger this on a schedule (cron) or on a file-created event.
```

## 4. Agentic AI

Agentic AI adds planning and self-checking on top of a single agent, so a system can work toward a goal over many steps.

**What it is:** a **planner + executor + self-evaluator**, it plans an approach,
executes it (often using agents and tools), evaluates its own results, and
self-corrects, instead of following a fixed script. Where an *AI agent* (skill 2)
mainly *executes*, agentic AI also *plans* and *critiques*. **When to use it:**
complex, multi-step tasks like research, ops, or QA where flexibility beats rigid
workflows. **Tools:** OpenAI o1, Claude,
Reflexion, DSPy. This builds on agents (skill 2) with reasoning and self-critique;
see the reasoning techniques in {doc}`../module-1/04-advanced-prompting-techniques`
and effort/extended-thinking in {doc}`ai-and-tools-reference`.

```python
# Self-correction loop: act, evaluate, retry (the idea behind Reflexion).
def agentic_solve(task, max_iters=3):
    answer = llm.invoke(task)
    for _ in range(max_iters):
        critique = llm.invoke(f"Critique this answer for errors:\n{answer}")
        if "no issues" in critique.lower():
            break
        answer = llm.invoke(f"Improve the answer given this critique:\n{critique}")
    return answer
```

## 5. Multimodal AI

Much real work involves images, audio, and documents, not just text, and multimodal models handle all of them.

**What it is:** AI that works across text, images, audio, and code in one flow.
**When to use it:** turning a rough idea into a full campaign, copy, visuals,
video, voiceover. **Tools:** Gemini, Claude, GPT-6, Stable Audio;
{doc}`model-types-and-tools` compares current choices for each kind of media. Covered in Module 1's {doc}`../module-1/05-multimodal-prompting` and
Module 3's {doc}`../module-3/05-multimodal-applications` (each module numbers its
chapters independently, so both are a "Chapter 5" within their own module).

```python
# Send an image plus a question to a multimodal model on Bedrock.
import base64
img = base64.b64encode(open("chart.png", "rb").read()).decode()
msg = [{"role": "user", "content": [
    {"image": {"format": "png", "source": {"bytes": img}}},
    {"text": "What trend does this chart show?"}]}]
# llm.invoke(msg) with a multimodal model id (e.g. Claude or Nova).
```

## 6. RAG (Retrieval-Augmented Generation)

A model knows only what it learned in training, and retrieval lets it answer from your own, current data.

**What it is:** teaching AI to pull from your data instead of making things up.
**When to use it:** customer support, sales enablement, internal knowledge, any
case where accuracy matters. **Tools:** Pinecone, LlamaIndex, Haystack, Elastic.
Fully covered in {doc}`../module-3/03-retrieval-augmented-generation`.

```python
# Retrieve relevant chunks from a vector store, then answer from them.
docs = vectorstore.similarity_search(query="refund policy", k=3)
context = "\n".join(d.page_content for d in docs)
answer = llm.invoke(f"Answer using ONLY this context:\n{context}\n\nQ: {query}")
```

## 7. AEO / GEO (Answer & Generative Engine Optimization)

As more people ask AI assistants instead of searching the web, it matters whether those assistants find and cite your content.

**What it is:** SEO for the AI era, making sure your brand shows up in AI-generated
answers. **When to use it:** when prospects start asking ChatGPT instead of Google.
**Tools:** Searchable, Trakkr.ai, Screaming Frog. The skill is to structure content
(clear headings, FAQs, factual snippets, structured data) so retrieval systems and
LLMs surface it, an applied use of the RAG and embeddings ideas in this book.

```python
# Check whether your content is "answer-ready" by testing retrievability.
candidates = ["Our return window is 30 days.", "We value our customers."]
q = "what is the return window?"
ranked = sorted(candidates, key=lambda c: embedding_similarity(q, c), reverse=True)
# The most retrievable snippet is concrete and factual, not vague marketing copy.
```

## 8. AI Tool Stacking

No single tool does everything well, so a common skill is connecting several of them into one flow.

**What it is:** combining your favorite tools so they run as one system. **When to
use it:** to build always-on workflows that cut costs and free up your team.
**Tools:** Notion AI, ClickUp AI, Airtable AI, Zapier AI. The engineering counterpart
is composing services with a standard interface, exactly what LangChain provides;
see {doc}`../module-3/01-langchain-modules`.

```python
# Chain tools into one pipeline: notes -> tasks -> calendar.
notes   = notion.get_page(page_id)
tasks   = llm.invoke(f"Extract action items as a list:\n{notes}")
for t in parse_list(tasks):
    clickup.create_task(t)
    calendar.schedule(t)
```

## 9. AI Content Generation

Content work is where many people first see large time savings, as long as a person still edits the result.

**What it is:** producing content at scale without building a ten-person marketing
team. **When to use it:** daily posts, video edits, podcasts, repurposing
long-form into short. **Tools:** Descript, Saywhat, OpusClip, ElevenLabs. This
applies prompt engineering (skill 1) and multimodal AI (skill 5) to a content
pipeline.

```python
# Repurpose one long article into several short posts.
article = open("post.md").read()
posts = llm.invoke(
    f"Turn this article into 5 short LinkedIn posts, each under 60 words:\n{article}"
)
```

## 10. LLM Management (LLMOps and Observability)

Running AI in production brings the same concerns as any other system: cost, quality, and reliability over time.

**What it is:** controlling cost, accuracy, and performance across the AI you use.
**When to use it:** once AI becomes core to your operations and you need visibility
on ROI. **Tools:** Arize AI, TruLens, Helicone, Weights & Biases. This is the
production discipline behind the evaluation in {doc}`../module-2/01-evaluating-llms`
and the controllability dimension in
{doc}`../module-2/03-dimensions-of-responsible-ai`.

```python
# Log every call's tokens, latency, and cost for monitoring.
import time
def tracked_invoke(prompt):
    t0 = time.time()
    out = llm.invoke(prompt)
    log_metrics(tokens=count_tokens(prompt, out),
                latency=time.time() - t0,
                cost=estimate_cost(prompt, out))
    return out
```

## A simple visualization

Skills are not equally costly to adopt. A quick way to prioritize is to plot each
skill's **effort to learn** against its **impact**, and start with the
high-impact, low-effort quadrant (prompt engineering and RAG are common entry
points). The following snippet produces such a chart; it is illustrative and uses
example values you would replace with your own assessment.

```python
import matplotlib.pyplot as plt

skills = ["Prompt Eng", "Agents", "Workflow", "Agentic", "Multimodal",
          "RAG", "AEO/GEO", "Tool Stacking", "Content Gen", "LLM Mgmt"]
effort = [2, 7, 4, 8, 5, 6, 4, 3, 3, 7]   # 1 (easy) .. 10 (hard)
impact = [9, 8, 6, 7, 7, 9, 5, 6, 7, 8]   # 1 (low)  .. 10 (high)

plt.figure(figsize=(7, 5))
plt.scatter(effort, impact)
for s, e, i in zip(skills, effort, impact):
    plt.annotate(s, (e, i), fontsize=8, xytext=(4, 4), textcoords="offset points")
plt.axvline(5, color="grey", ls="--"); plt.axhline(7, color="grey", ls="--")
plt.xlabel("Effort to learn"); plt.ylabel("Impact")
plt.title("Prioritizing the 10 AI skills (start top-left: high impact, low effort)")
plt.tight_layout(); plt.show()
```

```{admonition} How to read the chart
:class: tip
Treat the upper-left region (high impact, low effort) as your first targets and
the lower-right (low impact, high effort) as the last. Replace the example numbers
with your own ratings for your role; the point is the prioritization method, not
the specific values.
```

## Update: the in-demand AI skills for 2026

A year on, the emphasis shifted from experimenting with tools to **building
integrated, autonomous systems** and applying **human judgment** to them. The
following 2026 list is synthesized from two widely shared summaries (a Gemini AI
roundup and an industry list by Elizaveta Zabrodskaya); it overlaps with the 2025
list above but raises agents, governance, and proof-of-skill to the top.

{ref}`Table P.36 <tbl-p-skills-2026>` lists the 2026 skills in order, each with what it means.

```{list-table} Table P.36: In-demand AI skills for 2026
:header-rows: 1
:widths: 6 30 64
:name: tbl-p-skills-2026

* - No.
  - 2026 skill
  - What it means
* - 1
  - **Agentic AI & orchestration**
  - Building and coordinating autonomous agents that hand off multi-step work to
    each other and use tools with little human direction. ({doc}`../module-3/04-agents`)
* - 2
  - **Advanced / systems prompt engineering**
  - Designing reliable multi-step prompt *systems* and chains (for example
    Role-Task-Context-Reasoning), not one-off questions.
    ({doc}`../module-1/04-advanced-prompting-techniques`)
* - 3
  - **Retrieval-Augmented Generation (RAG)**
  - Connecting LLMs to private/enterprise data and vector databases to cut
    hallucinations and give factual, context-specific answers.
    ({doc}`../module-3/03-retrieval-augmented-generation`)
* - 4
  - **Workflow automation & integration**
  - Using low-code/no-code platforms (Zapier, n8n, Make) to wire AI into everyday
    business apps and automate repetitive tasks.
* - 5
  - **AI tool stacking & model specialization**
  - Choosing the right model for each job and linking tools into a unified,
    AI-native system. ({doc}`ai-and-tools-reference`)
* - 6
  - **Vibe / no-code coding**
  - Building working apps and databases from natural language with tools like
    Cursor, Replit, or Lovable.
* - 7
  - **AI ethics, governance & safety**
  - Auditing AI for data leaks, bias, copyright, and regulatory compliance; writing
    usage playbooks. ({doc}`../module-2/02-foundations-of-responsible-ai`)
* - 8
  - **AI-powered content generation**
  - Scaling multimedia content (scripts, AI voices, avatar video, shorts) through
    end-to-end automated pipelines.
* - 9
  - **LLM observability, evaluation & QA**
  - Monitoring cost, quality, and impact; testing outputs for safety and accuracy
    on edge cases. ({doc}`../module-2/01-evaluating-llms`)
* - 10
  - **Human-AI collaboration & critical thinking**
  - Fact-checking, editing, and "translating" complex AI for non-technical
    stakeholders, the adaptive skills that AI cannot replace.
```

```{admonition} The 2026 throughline: prove it by building
:class: tip
The recurring career advice in these 2026 lists is that **employers reward
hands-on proof and business outcomes, not familiarity**. Pick one skill, spend a
short, focused effort building a concrete artifact (a 3-agent workflow, a RAG
assistant over 10 company PDFs, a 5-prompt content chain, an evaluation report on
20 edge cases), and show the measurable result. This book's labs are designed to
give you exactly those build opportunities.
```

```{admonition} Sources (2026 list)
:class: seealso
Synthesized with credit from a Gemini AI "top AI skills 2026" summary and from
"AI Skills in Demand 2026: The 10 Skills Companies Actually Want" by Elizaveta
Zabrodskaya
(<https://www.linkedin.com/pulse/ai-skills-demand-2026-10-companies-actually-want-zabrodskaya-91qof/>).
Skill lists and market data change quickly; treat specific figures as
illustrative and verify against current sources.
```

## Key takeaways

The points below summarize the ten skills and how they fit together.

- The ten skills form a ladder: **direct a model** (prompt engineering, multimodal)
  -> **ground it** (RAG, content) -> **let it act** (agents, agentic AI) ->
  **connect and scale** (workflow automation, tool stacking) -> **reach and
  operate** (AEO/GEO, LLM management).
- Most map directly onto chapters in this book, so you can go from a one-line skill
  to a hands-on lab.
- Tools come and go; the underlying skills, prompting, retrieval, orchestration,
  evaluation, are durable, which is why this book teaches the concepts alongside a
  concrete stack.
```{admonition} Source
:class: seealso
The ten-skill framing is adapted from a widely shared "10 AI Skills You Need to
Know in 2025" infographic by Chris Donnelly. Explanations, code, and cross-links
are original to this book.
```

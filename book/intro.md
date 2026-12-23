# Generative AI with Amazon Bedrock

Welcome to **Generative AI with Amazon Bedrock**, an online textbook that turns a
hands-on Generative AI curriculum into a structured, readable learning path. The
book moves from the fundamentals of generative models, through the responsible
use of large language models, and on to building real applications with
foundation models. Each chapter pairs theory with worked examples and links
directly to runnable Jupyter lab notebooks that use Amazon Bedrock.

This material is adapted from the AWS Machine Learning University Educator Enablement Program (EEP) curricula:
*Machine Learning through Application*, *Application of Deep Learning to Text and Image Data*, the Generative AI
curriculum, and the *Agentic AI Learning Path*. It reorganizes the original slide decks and lab notebooks into a
continuous narrative so that concepts build on one another from the first page to the last.

## Who this book is for

You will get the most out of this book if you are comfortable reading Python,
have access to an AWS account, and have a basic grounding in machine learning.
None of the chapters assume prior experience with generative AI specifically.
The prerequisites are deliberately light:

- Basic Python programming.
- An AWS account with permissions to use Amazon Bedrock.
- Familiarity with Jupyter notebooks.
- Basic machine learning concepts.
- Light familiarity with natural language processing and computer vision ideas.

## How the book is organized

The book is divided into parts that follow the AWS Machine Learning University courses, from classical machine
learning to agents. Each part contains chapters of explanation followed by a set of labs.

{ref}`Figure I.1 <fig-bk-book-roadmap>` shows the reading order, including the primer that comes before the parts and
the appendices that follow them.

Step 1 is the primer, on AI literacy, AI concepts, tokens and embeddings, model types, and the tools for each task. Step 2 is ML Modules 1 to 3, from *Machine
Learning through Application*, which build classical machine learning from data preparation to responsible ML. Step 3
is DL Modules 1 to 3, from *Application of Deep Learning to Text and Image Data*: neural networks, natural language
processing, and computer vision. Step 4 is Modules 1 to 3 on generative AI: the fundamentals of large language models
and prompting, responsible AI including evaluation and safety, and applications such as retrieval-augmented
generation. Step 5 is AG Modules 1 to 5, from the *Agentic AI Learning Path*: agent essentials, agentic applications,
multi-agent collaboration, agentic RAG, and building with agents. Step 6 is the labs in every part, Jupyter notebooks,
most of which send API calls to a foundation model on Amazon Bedrock. Step 7 is the appendices, on the AI security
exams and how every chapter maps to Bloom's taxonomy, ABET student outcomes, and the career readiness competencies of
the National Association of Colleges and Employers ({doc}`appendix-outcomes-mapping`). Figures and tables are numbered
by part: I for this introduction, P for the primer, ML, DL, and AG followed by a number for those modules, 1 to 3 for
the generative AI modules and their labs, and A and B for the appendices.

```{figure} _static/figures/bk_book_roadmap.*
:name: fig-bk-book-roadmap
:alt: Seven cards run left to right in reading order. Step 1, the primer covers AI literacy, tools, tokens, and embeddings. Step 2, ML Modules 1 to 3 build classical machine learning, from data to responsible ML. Step 3, DL Modules 1 to 3 cover neural networks, natural language processing, and computer vision. Step 4, Modules 1 to 3 cover generative AI, large language models and prompting, responsible AI, and applications such as retrieval-augmented generation. Step 5, AG Modules 1 to 5 cover agentic AI, agent essentials, applications, multi-agent collaboration, agentic RAG, and building with agents. Step 6, labs in every part are Jupyter notebooks, most of which call foundation models on Amazon Bedrock. Step 7, the appendices map the book to AI security exams and to learning outcomes.
:width: 95%
:align: center
:class: anim-fig

Figure I.1: How the book is organized, from AI literacy to agents on Amazon Bedrock
```

{ref}`Table I.1 <tbl-intro-modules>` lists the parts with the focus and the outcome of each.

```{list-table} Table I.1: The parts of the book, their focus, and their outcomes
:header-rows: 1
:widths: 18 52 30
:name: tbl-intro-modules

* - Part
  - Focus
  - Outcome
* - **ML Modules 1-3**
  - Machine Learning through Application: what ML is, preparing data, building and tuning models, and responsible
    ML with fairness metrics and mitigation.
  - Build, evaluate, and audit classical ML models.
* - **DL Modules 1-3**
  - Application of Deep Learning to Text and Image Data: neural networks, natural language processing, and computer
    vision.
  - Train and fine-tune neural networks for text and images.
* - **Module 1**
  - Fundamentals of Generative AI: foundation models, the transformer
    architecture, prompt engineering, advanced prompting, and multimodal models.
  - Understand how LLMs work and how to prompt them well on Amazon Bedrock.
* - **Module 2**
  - Responsible Generative AI: evaluating LLMs, principles and dimensions of
    responsible AI, security and safety.
  - Evaluate, secure, and responsibly deploy generative models.
* - **Module 3**
  - Building Applications with Foundation Models: LangChain, chatbots, retrieval
    augmented generation, agents, and multimodal applications.
  - Build production-style generative AI applications.
* - **AG Modules 1-5**
  - Agentic AI Learning Path: agent essentials, reasoning and planning, multi-agent collaboration, agentic RAG, and
    building, evaluating, and deploying agents.
  - Design, secure, evaluate, and deploy agents and multi-agent systems.
```

## Companion book on AI security

This book shows how to build with generative AI. Its companion, the open textbook *Cybersecurity: Theory, Practice, and Ethics* by the same author ([book.com.puter.tips](https://book.com.puter.tips/)), shows how these systems are attacked and how to defend them. Where a chapter here explains how something works, a **Security view** note or a link points to the matching section there.

{ref}`Table I.2 <tbl-intro-companion>` pairs each topic with the page here that builds it and the section of the
companion book that secures it.

```{list-table} Table I.2: Topics shared with the companion book on AI security
:header-rows: 1
:widths: 30 30 40
:name: tbl-intro-companion

* - Topic
  - This book
  - Companion book (security)
* - Symbolic, pattern, and semantic AI
  - {doc}`primer/ai-concepts-assistants-effort`
  - [Section 17.3](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#symbolic-pattern-and-semantic-ai-three-ways-to-hold-knowledge)
* - Prompting and its abuse
  - {doc}`module-1/03-prompt-engineering`, {doc}`module-2/04-improving-security-and-safety`
  - [Five threat-modeling lenses, including the OWASP Top 10 for LLM Applications](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#one-system-five-lenses-stride-pasta-maestro-and-the-two-owasp-lists)
* - Evaluating models
  - {doc}`module-2/01-evaluating-llms`
  - [Evaluating models under class imbalance](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#evaluating-models-under-class-imbalance-beyond-accuracy)
* - Tool use, MCP, and agents
  - {doc}`module-3/04-agents`
  - [MCP tool poisoning](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#mcp-tool-poisoning-when-tool-metadata-is-the-attack) and [the output channel as an exfiltration path](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#the-output-channel-as-an-exfiltration-path)
* - Responsible agents, multi-agent systems, and coding agents
  - {doc}`agentic-2/03-responsible-agents`, {doc}`agentic-3/03-running-multi-agent-systems`, {doc}`agentic-5/01-coding-agents-and-agentops`
  - [Multi-agent systems and coding agents](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#multi-agent-systems-and-coding-agents-split-tasks-shield-agent-cards-skills-and-tests-that-prove-nothing) and [the OWASP Top 10 for Agentic Applications](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#the-owasp-top-10-for-agentic-applications-2026)
* - Fairness auditing
  - {doc}`ml-3/index`
  - [Testing a hiring model for adverse impact](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#testing-a-hiring-model-for-adverse-impact-the-four-fifths-rule-and-counterfactual-fairness)
* - Logging and monitoring AI
  - {doc}`module-3/04-agents` (AgentCore Observability)
  - [Protecting AI telemetry](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#protecting-ai-telemetry-redact-before-the-siem)
```

## How to read each chapter

Every chapter follows the same rhythm so you always know where you are:

1. **Why it matters** sets the scene and connects the topic to the previous chapter.
2. **Theory** explains the core ideas, with diagrams and definitions.
3. **AWS in practice** shows how the idea maps to Amazon Bedrock services and tools.
4. **Worked examples** walk through concrete prompts, inputs, and outputs.
5. **In the news** highlights recent developments that put the topic in context.
6. **Hands-on labs** point you to the notebooks where you implement the ideas.
7. **Key takeaways** summarize what to remember before moving on.

## Running the labs

The lab notebooks are designed to run where you have Jupyter configured with AWS
credentials, ideally on Amazon SageMaker using the `conda_python3` kernel, with
an IAM role that may invoke the Bedrock models the labs use (Bedrock no longer
needs a per-model access request). Because the labs call live Bedrock
endpoints, they are rendered in this book for reading but are not executed during
the book build. To run them yourself, open the corresponding notebook from the
source repository in your own AWS environment.

```{tip}
Read the chapter for a lesson first, then open its lab. The chapters give you the
vocabulary and mental model that make the lab code easy to follow.
```

## Acknowledgment: use of AI

This adaptation was prepared with help from Claude, an AI assistant made by Anthropic. Claude helped research and
draft new sections, write the code examples and the scripts that draw the figures, and check references and builds.
The author chose the topics, directed the work, and is responsible for the content, including any errors. If you find
one, please open an issue in the source repository.

## License

The text of this book is licensed under the Creative Commons Attribution-ShareAlike 4.0 International license
(CC BY-SA 4.0), and its sample code under the MIT No Attribution license (MIT-0). The book adapts material from the
AWS Machine Learning University Generative AI curriculum, Copyright Amazon.com, Inc. or its affiliates, which is
released under the same two licenses. The LICENSE, LICENSE-SAMPLECODE, and LICENSE-SUMMARY files in the
[source repository](https://github.com/BSU-devharsh/aws-mlu-eep-generative-ai) hold the full terms and the
adaptation notice.

Let's begin with the fundamentals.

---

<div class="web-only" style="text-align: center; margin-top: 2rem;">
<p><strong>Readers around the world</strong></p>
<a href="https://info.flagcounter.com/YObD"><img src="https://s01.flagcounter.com/countxl/YObD/bg_FFFFFF/txt_000000/border_CCCCCC/columns_3/maxflags_12/viewers_3/labels_0/pageviews_1/flags_0/percent_0/" alt="Flag Counter" border="0"></a>
</div>

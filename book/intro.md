# Generative AI with Amazon Bedrock

Welcome to **Generative AI with Amazon Bedrock**, an online textbook that turns a
hands-on Generative AI curriculum into a structured, readable learning path. The
book moves from the fundamentals of generative models, through the responsible
use of large language models, and on to building real applications with
foundation models. Each chapter pairs theory with worked examples and links
directly to runnable Jupyter lab notebooks that use Amazon Bedrock.

This material is adapted from the AWS Machine Learning University Early Talent
(EEP) Generative AI curriculum. It reorganizes the original slide decks and lab
notebooks into a continuous narrative so that concepts build on one another from
the first page to the last.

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

The book is divided into three modules. Each module contains several chapters of
explanation followed by a set of labs.

{ref}`Figure I.1 <fig-bk-book-roadmap>` shows the reading order, including the primer that comes before the modules and the appendices that follow them.

Step 1 is the primer, on AI literacy, tools, classical machine learning, tokens, and embeddings. The machine learning modules that follow the primer, from the AWS Machine Learning University course
*Machine Learning through Application*, build classical ML from the ground up before the generative AI modules begin. Step 2 is Module 1, the fundamentals of
large language models and prompting. Step 3 is Module 2, responsible AI, including evaluation and safety. Step 4 is
Module 3, applications such as retrieval-augmented generation and agents. Step 5 is the labs in every module, Jupyter
notebooks that send API calls to a foundation model on Amazon Bedrock. Step 6 is the appendices, on the AI security
exams and how every chapter maps to Bloom's taxonomy, ABET
student outcomes, and the career readiness competencies of the National Association of Colleges and Employers
({doc}`appendix-outcomes-mapping`). Figures and tables are numbered by part: I for this introduction, P for the
primer, ML followed by a number for the machine learning modules, 1 to 3 for the generative AI modules and their labs, and A and B for the appendices.

```{figure} _static/figures/bk_book_roadmap.*
:name: fig-bk-book-roadmap
:alt: Reading order of the book, from the primer through Modules 1, 2, and 3 to the appendices, with labs in every module in which a Jupyter notebook sends API calls to a foundation model on Amazon Bedrock
:width: 95%
:align: center
:class: anim-fig

Figure I.1: How the book is organized, from AI literacy to applications on Amazon Bedrock
```

{ref}`Table I.1 <tbl-intro-modules>` lists the three modules with the focus and the outcome of each.

```{list-table} Table I.1: The three modules, their focus, and their outcomes
:header-rows: 1
:widths: 18 52 30
:name: tbl-intro-modules

* - Module
  - Focus
  - Outcome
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

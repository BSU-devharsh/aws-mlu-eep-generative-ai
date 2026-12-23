---
title: "Appendix: Mapping This Book to Bloom's Taxonomy, ABET Outcomes, and Career Readiness"
---

# Appendix: Mapping This Book to Bloom's Taxonomy, ABET Outcomes, and Career Readiness

This appendix maps every chapter, lab set, and appendix of the book to three frameworks: the levels of Bloom's
revised taxonomy that its activities develop, the student outcomes of ABET, the accreditor of computing programs,
and the career readiness competencies of the National Association of Colleges and Employers (NACE). Instructors can
use it to show outcome coverage for accreditation, to align assessments with the intended cognitive level, and to
show students which work gives them evidence of the competencies employers look for. The primer chapter on the
Make America AI-Ready initiative summarizes the ABET and Bloom alignment by outcome ({doc}`primer/make-america-ai-ready`);
this appendix gives the chapter-by-chapter view and adds NACE. The companion cybersecurity textbook maps its own
chapters the same way ([Appendix D](https://book.com.puter.tips/chapters/appendix_d/appendix_d.html)). The
mappings are the author's judgment of where each chapter's readings, worked examples, check questions, snippets,
and labs give practice, not an endorsement by ABET or NACE.

## ABET student outcomes for computing programs

ABET once stood for the Accreditation Board for Engineering and Technology; since 2005 the organization has used
only the acronym, because it now accredits computing and applied science programs as well
([ABET](https://abet.org/faq)). The six outcomes below come from the Criteria for Accrediting Computing Programs
effective for reviews in the 2026-2027 cycle
([ABET](https://www.abet.org/?p=32471)). Outcomes 1 to 5 are the General Criteria for baccalaureate computing
programs, and outcome 6 is the one the Computer Science Program Criteria add. {ref}`Table B.1 <tbl-d-abet>` lists
them; the chapter mapping refers to them by number.

```{list-table} Table B.1: ABET student outcomes for computing programs, 2026-2027 cycle
:header-rows: 1
:widths: 8 92
:name: tbl-d-abet

* - No.
  - Graduates of the program will have an ability to
* - 1
  - Analyze a complex computing problem and apply principles of computing and other relevant disciplines to
    identify solutions.
* - 2
  - Design, implement, and evaluate a computing-based solution to meet a given set of computing requirements in
    the context of the program's discipline.
* - 3
  - Communicate effectively in a variety of professional contexts.
* - 4
  - Recognize professional responsibilities and make informed judgments in computing practice based on legal and
    ethical principles.
* - 5
  - Function effectively as a member or leader of a team engaged in activities appropriate to the program's
    discipline.
* - 6
  - Apply computer science theory and software development fundamentals to produce computing-based solutions
    (Computer Science Program Criteria).
```

Three variations matter. A cybersecurity program's outcome 6 asks instead for applying security principles and
practices to maintain operations in the presence of risks and threats. Associate degree programs, such as those at
community colleges, use associate-level General Criteria that reword outcome 1 to a broadly defined problem in the
program's domain, drop the word evaluate from outcome 2, and drop the words or leader from outcome 5. And the same
2026-2027 document carries proposed program criteria for artificial intelligence, machine learning, and similarly
named computing programs, still under review and comment, which a program built on this book should watch
([ABET](https://www.abet.org/2026-2027_cac_criteria)).

## Bloom's revised taxonomy

The revised taxonomy of Anderson, Krathwohl, and colleagues (2001) orders six cognitive processes from the simplest
to the most demanding ([Krathwohl, 2002](https://doi.org/10.1207/s15430421tip4104_2)). The chapter mapping refers
to them by number.

1. **Remember**: retrieve, recall, or recognize information, such as the terms in a chapter's key takeaways.
2. **Understand**: explain ideas in your own words, such as why a model hallucinates.
3. **Apply**: use a procedure in a new situation, such as running a snippet or a lab with your own prompts.
4. **Analyze**: break material into parts and relate them, such as comparing retrieval with fine-tuning.
5. **Evaluate**: judge against criteria, such as scoring model outputs or choosing a guardrail setting.
6. **Create**: put parts together into something new, such as a chatbot, a RAG system, or an agent.

## NACE career readiness competencies

NACE defines career readiness as a foundation from which to demonstrate the core competencies that prepare college
graduates for success in the workplace and for lifelong career management. Its eight competencies are career and
self-development, communication, critical thinking, equity and inclusion, leadership, professionalism, teamwork, and
technology. NACE marks equity and inclusion as currently under review, so check its current wording before you
assess it ([NACE](https://www.naceweb.org/career-readiness/competencies/career-readiness-defined)). The section on
career readiness in Module 2, Chapter 4 explains what employers report about each competency and which work from
this book shows it ({doc}`module-2/04-improving-security-and-safety`).

## Chapter mapping

{ref}`Table B.2 <tbl-d-map>` maps each part of the book to the ABET outcomes it addresses, the Bloom levels its
activities target, and the NACE competencies it gives practice in.

```{list-table} Table B.2: Chapters mapped to ABET outcomes, Bloom levels, and NACE competencies
:header-rows: 1
:widths: 34 12 18 36
:name: tbl-d-map

* - Part of the book
  - ABET outcomes
  - Bloom levels
  - NACE competencies
* - Primer: AI Literacy and Responsible Use
  - 3, 4
  - 1, 2, 3
  - Technology, professionalism, communication
* - Primer: AI Concepts, Assistants, and Effort Levels
  - 1
  - 1, 2
  - Technology, critical thinking
* - Primer: Tokens and Embeddings
  - 1, 6
  - 2, 3, 4
  - Critical thinking, technology
* - Primer: Model Types and Choosing a Tool for Each Task
  - 1, 2, 4
  - 2, 3, 5
  - Critical thinking, technology, professionalism
* - Primer: AI and Tools Reference
  - 1
  - 1, 2
  - Technology, career and self-development
* - Primer: AI, ML, and AWS AI Services
  - 1, 2, 6
  - 2, 3, 4
  - Technology, critical thinking
* - Primer: Ten Essential AI Skills
  - 2, 6
  - 2, 3
  - Technology, career and self-development
* - Primer: A Practical AI Workflow
  - 2, 3
  - 3, 6
  - Technology, communication, critical thinking
* - Primer: Make America AI-Ready alignment
  - 4
  - 2
  - Career and self-development
* - ML 1.1 Machine Learning, Data, and Types of Problems
  - 1, 2
  - 1, 2, 3, 5
  - Critical thinking, technology
* - ML 1.2 The ML Lifecycle, Notebooks, and AutoML
  - 1, 2, 6
  - 2, 3, 4
  - Technology, critical thinking
* - ML Module 1 labs
  - 2, 6
  - 3
  - Technology
* - ML 2.1 Exploratory Data Analysis
  - 1, 6
  - 2, 3, 4
  - Critical thinking, technology
* - ML 2.2 Basic Feature Engineering
  - 1, 2, 6
  - 3, 4
  - Technology, critical thinking
* - ML 2.3 Decision Trees
  - 1, 6
  - 2, 3, 4
  - Critical thinking, technology
* - ML 2.4 Optimization, Regression, and Regularization
  - 1, 2, 6
  - 2, 3, 4
  - Technology, critical thinking
* - ML 2.5 Hyperparameter Tuning
  - 1, 2, 6
  - 3, 4, 5
  - Critical thinking, technology
* - ML 2.6 Ensemble Methods
  - 1, 2, 6
  - 2, 3, 4
  - Technology, critical thinking
* - ML Module 2 labs
  - 2, 6
  - 3, 4
  - Technology
* - ML 3.1 Responsible ML and Fairness
  - 1, 4
  - 1, 2, 4
  - Equity and inclusion, critical thinking
* - ML 3.2 Designing Fair Models and Measuring Data Bias
  - 1, 4
  - 2, 3, 4
  - Equity and inclusion, critical thinking
* - ML 3.3 Fairness Criteria
  - 1, 4, 6
  - 2, 4, 5
  - Equity and inclusion, critical thinking
* - ML 3.4 Bias Mitigation
  - 1, 2, 4, 6
  - 3, 4, 5
  - Equity and inclusion, technology
* - ML Module 3 labs
  - 2, 4, 6
  - 3, 4
  - Technology, equity and inclusion
* - DL 1.1 Neural Networks, Layers, and Activations
  - 1, 6
  - 2, 3
  - Technology, critical thinking
* - DL 1.2 Training Neural Networks
  - 1, 2, 6
  - 3, 4
  - Technology, critical thinking
* - DL 1.3 Architectures and Weight Sharing
  - 1, 6
  - 2, 4
  - Critical thinking, technology
* - DL Module 1 labs
  - 2, 6
  - 3
  - Technology
* - DL 2.1 Text Data and Natural Language Processing
  - 1, 6
  - 2, 4
  - Critical thinking, technology
* - DL 2.2 Processing Text into Features
  - 1, 2, 6
  - 3, 4
  - Technology, critical thinking
* - DL 2.3 Word Embeddings
  - 1, 6
  - 2, 4
  - Critical thinking, technology
* - DL 2.4 Recurrent Neural Networks
  - 1, 2, 6
  - 2, 3, 4
  - Technology, critical thinking
* - DL 2.5 Attention and Transformers
  - 1, 6
  - 2, 4
  - Critical thinking, technology
* - DL Module 2 labs
  - 2, 6
  - 3
  - Technology
* - DL 3.1 Images as Data
  - 1, 6
  - 1, 2, 3
  - Technology, critical thinking
* - DL 3.2 Convolution, Padding, and Stride
  - 1, 6
  - 3, 4
  - Critical thinking, technology
* - DL 3.3 Convolutional Neural Networks
  - 1, 2, 6
  - 3, 4
  - Technology, critical thinking
* - DL 3.4 Residual Networks and Batch Normalization
  - 1, 6
  - 2, 4
  - Critical thinking, technology
* - DL 3.5 Modern CNN Architectures
  - 1, 6
  - 2, 4, 5
  - Critical thinking, technology
* - DL 3.6 Transfer Learning
  - 1, 2, 6
  - 3, 5
  - Technology, critical thinking
* - DL Module 3 labs
  - 2, 6
  - 3
  - Technology
* - 1.1 Introduction to Generative AI
  - 1
  - 1, 2
  - Technology
* - 1.2 Foundation Models and Large Language Models
  - 1, 6
  - 2, 3, 4
  - Critical thinking, technology
* - 1.3 Prompt Engineering
  - 1, 2, 6
  - 3, 4
  - Critical thinking, technology, communication
* - 1.4 Advanced Prompting Techniques
  - 1, 6
  - 3, 4, 5
  - Critical thinking
* - 1.5 Multimodal Prompting
  - 1, 2
  - 2, 3
  - Technology
* - Module 1 labs
  - 2, 6
  - 3, 6
  - Technology
* - 2.1 Evaluating LLMs
  - 1, 2, 3
  - 4, 5
  - Critical thinking, communication, teamwork
* - 2.2 Foundations of Responsible AI
  - 3, 4
  - 2, 5
  - Professionalism, equity and inclusion, critical thinking
* - 2.3 Dimensions of Responsible AI
  - 1, 4
  - 4, 5
  - Equity and inclusion, critical thinking, professionalism
* - 2.4 Improving Security and Safety
  - 1, 2, 4, 5
  - 3, 4, 5, 6
  - Critical thinking, professionalism, teamwork, leadership, technology, communication
* - Module 2 labs
  - 2, 4, 6
  - 3, 5
  - Technology, professionalism, equity and inclusion
* - 3.1 LangChain Modules
  - 2, 6
  - 2, 3
  - Technology
* - 3.2 Developing Conversational Applications
  - 2, 6
  - 3, 6
  - Technology, communication
* - 3.3 Retrieval-Augmented Generation
  - 1, 2, 6
  - 3, 4, 6
  - Technology, critical thinking
* - 3.4 Agents
  - 1, 2, 4, 6
  - 3, 4, 5, 6
  - Technology, critical thinking, professionalism
* - 3.5 Multimodal Applications
  - 2, 6
  - 3, 6
  - Technology
* - Module 3 labs
  - 2, 5, 6
  - 3, 6
  - Technology, teamwork
* - AG 1.1 From LLMs to Agents
  - 1, 2, 6
  - 1, 2, 4, 5
  - Critical thinking, technology
* - AG 1.2 Responsible Agents and Evaluation
  - 1, 2, 4, 6
  - 3, 4, 5
  - Critical thinking, professionalism, technology
* - AG 1.3 Orchestration, MCP, and the Landscape
  - 1, 2, 6
  - 2, 3, 4, 5
  - Technology, critical thinking
* - AG Module 1 labs
  - 2, 3, 5
  - 3, 5, 6
  - Technology, communication, teamwork
* - AG 2.1 Reasoning and Planning
  - 1, 6
  - 2, 4, 5
  - Critical thinking, technology
* - AG 2.2 Building and Customizing Agents
  - 1, 2, 6
  - 3, 4, 6
  - Technology, critical thinking
* - AG 2.3 Building Agents Responsibly
  - 1, 2, 4, 6
  - 3, 4, 5
  - Critical thinking, professionalism, technology
* - AG 2.4 Evaluating Agents and Building with Coding Agents
  - 1, 2, 3, 6
  - 3, 4, 5, 6
  - Technology, critical thinking, communication
* - AG Module 2 labs
  - 2, 4, 6
  - 3, 5, 6
  - Technology, professionalism
* - AG 3.1 From One Agent to Many
  - 1, 6
  - 2, 4, 5
  - Critical thinking, technology
* - AG 3.2 Designing Multi-Agent Systems
  - 1, 2, 6
  - 3, 4, 6
  - Technology, critical thinking, teamwork
* - AG 3.3 Running Multi-Agent Systems Responsibly
  - 1, 2, 4, 6
  - 3, 4, 5
  - Critical thinking, professionalism, technology
* - AG Module 3 labs
  - 2, 5, 6
  - 3, 4, 6
  - Technology, teamwork
* - AG 4.1 The RAG Pipeline in Depth
  - 1, 2, 6
  - 2, 3, 4
  - Technology, critical thinking
* - AG 4.2 Agentic RAG and Its Evaluation
  - 1, 2, 6
  - 3, 4, 5
  - Technology, critical thinking
* - AG Module 4 labs
  - 2, 6
  - 3, 5, 6
  - Technology
* - AG 5.1 Coding Agents, AgentOps, and the Risks of AI-Generated Code
  - 1, 2, 4, 6
  - 3, 4, 5
  - Critical thinking, professionalism, technology
* - AG 5.2 Spec-Driven Development, Agent Skills, and Deployment
  - 1, 2, 3, 6
  - 3, 4, 6
  - Technology, communication, teamwork
* - AG Module 5 labs
  - 2, 5, 6
  - 3, 6
  - Technology, teamwork
* - Appendix A: Mapping This Book to AI Security Exams
  - 4
  - 1, 2
  - Career and self-development
```

## Coverage, and checking a course of your own

Every ABET outcome and every Bloom level appears in Table B.2, but not evenly. Outcomes 1, 2, and 6 and the
technology competency run through almost every chapter. Outcomes 3 and 4, communication, and professionalism
concentrate in the AI Literacy primer and Module 2. Outcome 5, teamwork, and leadership depend on how the labs are
run: the book's own activities give them practice mainly in the evaluation and security chapters of Module 2, so a
course that needs them should assign the Module 3 labs to teams and run the tabletop exercise in Module 2, Chapter 4.
Equity and inclusion comes from the fairness material in Module 2 and Appendix A, and NACE has it under review.

A course built from part of the book can miss outcomes the whole book covers. The snippet checks a selection of
chapters against all three frameworks and names the chapters that would fill each missing ABET outcome. It uses a
subset of Table B.2 and makes no AWS call.

```python
# Each chapter: (ABET outcomes, Bloom levels 1-6, NACE competencies), as in Table B.2
NACE8 = ["Career and self-development", "Communication", "Critical thinking", "Equity and inclusion",
         "Leadership", "Professionalism", "Teamwork", "Technology"]
MAP = {
    "Primer: AI Literacy": ({3, 4}, {1, 2, 3}, {"Technology", "Professionalism", "Communication"}),
    "1.1 Introduction to Generative AI": ({1}, {1, 2}, {"Technology"}),
    "1.2 Foundation Models and LLMs": ({1, 6}, {2, 3, 4}, {"Critical thinking", "Technology"}),
    "1.3 Prompt Engineering": ({1, 2, 6}, {3, 4}, {"Critical thinking", "Technology", "Communication"}),
    "1.4 Advanced Prompting": ({1, 6}, {3, 4, 5}, {"Critical thinking"}),
    "1.5 Multimodal Prompting": ({1, 2}, {2, 3}, {"Technology"}),
    "Module 1 labs": ({2, 6}, {3, 6}, {"Technology"}),
    "2.1 Evaluating LLMs": ({1, 2, 3}, {4, 5}, {"Critical thinking", "Communication", "Teamwork"}),
    "2.2 Foundations of Responsible AI": ({3, 4}, {2, 5}, {"Professionalism", "Equity and inclusion", "Critical thinking"}),
    "2.4 Improving Security and Safety": ({1, 2, 4, 5}, {3, 4, 5, 6},
        {"Critical thinking", "Professionalism", "Teamwork", "Leadership", "Technology", "Communication"}),
}
course = ["1.1 Introduction to Generative AI", "1.2 Foundation Models and LLMs", "1.3 Prompt Engineering",
          "1.4 Advanced Prompting", "1.5 Multimodal Prompting", "Module 1 labs"]

def gaps(chosen):
    abet = set().union(*(MAP[c][0] for c in chosen))
    bloom = set().union(*(MAP[c][1] for c in chosen))
    nace = set().union(*(MAP[c][2] for c in chosen))
    return sorted({1, 2, 3, 4, 5, 6} - abet), sorted({1, 2, 3, 4, 5, 6} - bloom), [n for n in NACE8 if n not in nace]

def fillers(kind, item, chosen):
    k = {"abet": 0, "bloom": 1, "nace": 2}[kind]
    return [c for c in MAP if c not in chosen and item in MAP[c][k]]

for name, chosen in [("Module 1 only", course), ("Module 1 plus 2.1 and 2.4", course + ["2.1 Evaluating LLMs",
                     "2.4 Improving Security and Safety"])]:
    a, b, n = gaps(chosen)
    print(f"{name}: ABET outcomes missing {a or 'none'}; Bloom levels missing {b or 'none'}")
    print(f"  NACE missing: {', '.join(n) or 'none'}")
    for o in a:
        print(f"  outcome {o} is covered by: {', '.join(fillers('abet', o, chosen))}")
```

```text
Module 1 only: ABET outcomes missing [3, 4, 5]; Bloom levels missing none
  NACE missing: Career and self-development, Equity and inclusion, Leadership, Professionalism, Teamwork
  outcome 3 is covered by: Primer: AI Literacy, 2.1 Evaluating LLMs, 2.2 Foundations of Responsible AI
  outcome 4 is covered by: Primer: AI Literacy, 2.2 Foundations of Responsible AI, 2.4 Improving Security and Safety
  outcome 5 is covered by: 2.4 Improving Security and Safety
Module 1 plus 2.1 and 2.4: ABET outcomes missing none; Bloom levels missing none
  NACE missing: Career and self-development, Equity and inclusion
```

Module 1 alone reaches every Bloom level, from definitions to the labs, but misses outcomes 3, 4, and 5, because its
chapters are about using models rather than communicating, judging, or working as a team. Adding the evaluation and
security chapters of Module 2 closes all six outcomes and leaves only career and self-development and equity and
inclusion among the NACE competencies, which the primer chapters and Module 2, Chapter 2 cover.

## Check your understanding

1. A two-week workshop uses only the Module 1 chapters and labs. An accreditation reviewer asks where students meet
   ABET outcome 4. What do you add?
2. A student says the book's labs prove teamwork. When is that true?
3. Why should a program check equity and inclusion before assessing it against the NACE framework?

```{admonition} Answers
:class: dropdown
1. A chapter mapped to outcome 4, such as the AI Literacy primer, Module 2, Chapter 2 on the foundations of responsible AI, or Module 2, Chapter 4 on security and safety, with an assessment that asks for a judgment based on legal and ethical principles.
2. Only when the lab is run by a team with named roles and shared work, as with the Module 3 labs assigned to groups, or the practice loop in Module 2, Chapter 4 run with one group attacking and another defending. Done alone, a lab shows technology and critical thinking, not teamwork.
3. NACE marks the competency as currently under review, so its wording may change, and a program should follow its institution's guidance before it assesses students against it.
```

## Key takeaways

- Table B.2 maps every part of the book to ABET outcomes 1 to 6 (Computer Science), Bloom's six levels, and NACE's
  eight competencies, using the ABET criteria for the 2026-2027 cycle.
- Outcomes 1, 2, and 6 and the technology competency are everywhere; outcomes 3, 4, and 5, professionalism, teamwork,
  and leadership come mainly from Module 2 and from labs run in teams.
- Check any course built from part of the book against all three frameworks, and check NACE's current wording for
  equity and inclusion before assessing it.

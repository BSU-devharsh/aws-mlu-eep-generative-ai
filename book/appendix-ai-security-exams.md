---
title: "Appendix: Mapping This Book to AI Security Exams"
---

# Appendix: Mapping This Book to Three AI Security Exams

Three professional credentials now test AI security on their own. CompTIA SecAI+ is aimed at practitioners who secure AI systems and use AI in security work. ISACA Advanced in AI Security Management (AAISM) is aimed at security managers who already hold the Certified Information Security Manager (CISM) or Certified Information Systems Security Professional (CISSP) credential. ISC2 is piloting an AI security certification of its own. This appendix maps each exam outline to the chapters of this book, so a reader preparing for one of them can find the material that serves each objective.

The mapping is built from the three public exam outlines, which the tables paraphrase. It does not draw on any commercial study guide or review manual. Exam vendors revise their outlines, so confirm each detail against the vendor's current page before you sit an exam. The companion textbook *Cybersecurity: Theory, Practice, and Ethics* maps the same three outlines to its own chapters in [Appendix C](https://book.com.puter.tips/chapters/appendix_c/appendix_c.html), with the attack and defense detail that this book leaves to it.

## The three exams at a glance

{ref}`Figure A.1 <fig-bk-ai-exam-weights>` puts the three outlines side by side. Step 1 is CompTIA SecAI+, whose largest domain, Securing AI Systems, carries 40 percent of the exam. Step 2 is ISACA AAISM, which spreads its weight across governance, risk, and controls. Step 3 is the ISC2 pilot, with six domains of nearly equal weight. Step 4 is the key: each segment is colored by the part of this book that is the main home of that domain, and most of the weight lands on Module 2.

```{figure} _static/figures/bk_ai_exam_weights.*
:name: fig-bk-ai-exam-weights
:alt: Three horizontal bars split by domain weight. CompTIA SecAI+ has 1.0 AI concepts at 17 percent, 2.0 securing AI systems at 40 percent, 3.0 AI-assisted security at 24 percent, and 4.0 governance, risk, and compliance at 19 percent. ISACA AAISM has governance and program management at 31 percent, risk management at 31 percent, and technologies and controls at 38 percent. The ISC2 pilot has six domains from 10 to 19 percent. Segments are colored by the book module that serves them, mostly Module 2.
:width: 100%
:align: center
:class: anim-fig

Figure A.1: Three AI security exams by domain weight, and the module of this book that serves each domain
```

{ref}`Table A.1 <tbl-c-exams>` gives the facts of each exam as the vendors published them by December 2026.

```{list-table} Table A.1: The three AI security exams
:header-rows: 1
:widths: 16 28 28 28
:name: tbl-c-exams

* - Item
  - CompTIA SecAI+
  - ISACA AAISM
  - ISC2 AI security (pilot)
* - Exam code or status
  - CY0-001, version 1
  - Advanced in AI Security Management
  - Pilot; the credential has no final name yet
* - Available since
  - February 17, 2026
  - August 19, 2025
  - Outline released October 26, 2026; pilot from mid-December 2026 to January 24, 2027
* - Questions and time
  - Up to 60 multiple-choice and performance-based questions in 60 minutes
  - 90 multiple-choice questions in 2.5 hours
  - 160 multiple-choice questions in 3 hours
* - Entry requirement
  - None; 3 to 4 years in IT with 2 years of hands-on security recommended
  - An active CISM or CISSP
  - Four years of related work proposed
* - Domains
  - 4
  - 3
  - 6
```

## How to read the tables

Each table lists an exam's topics in brief and the sections of this book that teach them. A number such as 2.4 names a chapter, here Module 2, Chapter 4, and links to it, and AG1.2 names AG Module 1, Chapter 2; the words in parentheses are short forms of section titles inside that chapter. The Coverage column says Full when the listed sections teach every topic in the row and Partial when it teaches some but not all of them. Since December 2026 every row reads Full; the companion textbook carries the deeper attack and defense material behind each row.

## CompTIA SecAI+

SecAI+ weights its four domains at 17 percent for basic AI concepts, 40 percent for securing AI systems, 24 percent for AI-assisted security, and 19 percent for governance, risk, and compliance. {ref}`Table A.2 <tbl-c-secai>` maps its sixteen objectives.

```{list-table} Table A.2: CompTIA SecAI+ objectives mapped to this book
:header-rows: 1
:widths: 8 42 40 10
:name: tbl-c-secai

* - Objective
  - Topic, in brief
  - Where this book covers it
  - Coverage
* - 1.1
  - AI types and techniques: generative, statistical, and deep learning models, transformers, generative adversarial networks, large and small language models; training, validation, and fine-tuning; prompting styles
  - {doc}`Primer: AI concepts <primer/ai-concepts-assistants-effort>`; {doc}`1.2 <module-1/02-foundation-models-and-llms>` (Six basics behind a Bedrock choice; How a model learns; Quantization; PEFT; The transformer architecture); {doc}`1.3 <module-1/03-prompt-engineering>` (In-context learning); {doc}`1.4 <module-1/04-advanced-prompting-techniques>`
  - Full
* - 1.2
  - Data security for AI: cleansing, verification, lineage, integrity, provenance, augmentation, and balancing; structured, semi-structured, and unstructured data; watermarking; retrieval-augmented generation, vector stores, and embeddings
  - {doc}`1.2 <module-1/02-foundation-models-and-llms>` (Six basics: data and balancing); {doc}`2.4 <module-2/04-improving-security-and-safety>` (Admitting a dataset; Watermarking); {doc}`2.1 <module-2/01-evaluating-llms>` (Measuring a classifier when one class is rare); {doc}`3.3 <module-3/03-retrieval-augmented-generation>`; {doc}`Primer: tokens and embeddings <primer/tokens-and-embeddings>`
  - Full
* - 1.3
  - Security across the AI life cycle, from business case and data collection through evaluation, deployment, validation, monitoring, and feedback; human-centered design and human oversight
  - {doc}`2.2 <module-2/02-foundations-of-responsible-ai>` (Responsibility spans the whole lifecycle); {doc}`2.1 <module-2/01-evaluating-llms>` (Drift); {doc}`3.4 <module-3/04-agents>` (Shadow mode, confirmation, and sampling); {doc}`AG1.2 <agentic-1/02-responsible-agents-and-evaluation>` (The agentic AI lifecycle; Measuring an agent)
  - Full
* - 2.1
  - Threat-modeling resources for AI: the OWASP lists for LLM and machine learning, the MIT AI Risk Repository, MITRE's Adversarial Threat Landscape for Artificial-Intelligence Systems (ATLAS), the CVE program's AI work, and general frameworks
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Where to look up threats; The OWASP Top 10 for LLM Applications; Threat modeling a Bedrock application; Vulnerability numbers)
  - Full
* - 2.2
  - Security controls: model guardrails and their testing, and gateway controls such as prompt filtering, rate and token limits, input size caps, modality limits, and endpoint access
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Guardrails; Is the guardrail working?; Denial of service; One gateway for every caller); {doc}`AG1.2 <agentic-1/02-responsible-agents-and-evaluation>` (Responsible design and implementation; Security basics); {doc}`AG2.3 <agentic-2/03-responsible-agents>` (SHIELD; Tool design)
  - Full
* - 2.3
  - Access controls for models, data, agents, and network or API access
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (How a Bedrock request is authenticated; Service-to-service authentication; OAuth and OpenID Connect); {doc}`3.4 <module-3/04-agents>` (Identity posture for agents); {doc}`AG3.3 <agentic-3/03-running-multi-agent-systems>` (Privacy and security: agent cards)
  - Full
* - 2.4
  - Data security controls: encryption in transit, at rest, and in use; anonymization, classification labels, redaction, masking, and minimization
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Envelope encryption; Confidential computing; Pseudonymizing identifiers; k-anonymity; Where your prompts go)
  - Full
* - 2.5
  - Monitoring and auditing: prompts, queries, and responses; log sanitization and protection; response confidence; rate and cost; audits for hallucination, accuracy, bias, and access
  - {doc}`2.1 <module-2/01-evaluating-llms>` (Hallucinations, grounding); {doc}`2.4 <module-2/04-improving-security-and-safety>` (Tamper-evident logs; One gateway for every caller); {doc}`3.3 <module-3/03-retrieval-augmented-generation>` (Retrieval telemetry); {doc}`3.4 <module-3/04-agents>` (Detecting runaway loops); {doc}`AG2.4 <agentic-2/04-evaluating-agents>` (Observability and traces); {doc}`AG3.3 <agentic-3/03-running-multi-agent-systems>` (Evaluating multi-agent systems)
  - Full
* - 2.6
  - Analyze evidence of attacks on AI (backdoors, poisoning, prompt injection, jailbreaks, model theft, denial of service) and choose compensating controls
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Adversarial machine learning; Designing a model API that resists extraction; Recovering after a pipeline compromise; Denial of service); {doc}`AG2.3 <agentic-2/03-responsible-agents>` (Attack vectors); {doc}`AG3.3 <agentic-3/03-running-multi-agent-systems>` (Multi-agent attacks)
  - Full
* - 3.1
  - AI-enabled security tools (editor, browser, and command-line assistants, chatbots, MCP servers) and their uses, from linting and vulnerability analysis to anomaly detection, fraud detection, and summarization
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (AI at a Bedrock team's change gate); {doc}`3.4 <module-3/04-agents>` (The Model Context Protocol); {doc}`2.4 <module-2/04-improving-security-and-safety>` (Triaging a reported phishing email; Linting; AI for security, and security for AI); {doc}`Primer: AI and tools reference <primer/ai-and-tools-reference>`; {doc}`AG5.1 <agentic-5/01-coding-agents-and-agentops>` (The risks of AI-generated code)
  - Full
* - 3.2
  - AI-enhanced attacks: deepfakes, impersonation and disinformation, reconnaissance, social engineering, obfuscation, data correlation, and automated attack generation
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Verifying a message instead of judging it); {doc}`2.2 <module-2/02-foundations-of-responsible-ai>` (The EU AI Act: Article 50)
  - Full
* - 3.3
  - AI-driven automation: low-code and no-code scripting, summarization, ticket handling, AI-assisted change approval, automated deployment and rollback, agents, and AI in continuous integration and delivery pipelines with code scanning and model tests
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (AI at a Bedrock team's change gate; Prompts as configuration items; Keeping setup in code; Linting); {doc}`3.4 <module-3/04-agents>` (Separating initiation from approval; Testing an agent); {doc}`Primer: practical workflow <primer/practical-ai-workflow>`; {doc}`AG5.2 <agentic-5/02-spec-driven-development-and-deployment>` (Specifications; Deploying to AgentCore Runtime)
  - Full
* - 4.1
  - AI governance structures: an AI center of excellence, AI policies and procedures, and AI roles from data scientist to AI auditor
  - {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Governance; Running the AI security program)
  - Full
* - 4.2
  - AI risks: responsible AI principles; bias, data leakage, reputational harm, accuracy, intellectual property, and autonomous systems; shadow IT and shadow AI
  - {doc}`2.2 <module-2/02-foundations-of-responsible-ai>`; {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>`; {doc}`2.2 <module-2/02-foundations-of-responsible-ai>` (Open, fair, and secret); {doc}`2.4 <module-2/04-improving-security-and-safety>` (Concentration risk); {doc}`AG1.2 <agentic-1/02-responsible-agents-and-evaluation>` (Risks that come with actions; Scoring risk and setting autonomy)
  - Full
* - 4.3
  - Compliance impact: the EU AI Act, the AI principles of the Organisation for Economic Co-operation and Development (OECD), ISO AI standards, and the NIST AI RMF; policies on sanctioned and private models and sensitive data; third-party evaluations; data sovereignty
  - {doc}`2.2 <module-2/02-foundations-of-responsible-ai>` (NIST AI RMF; EU AI Act sections); {doc}`2.4 <module-2/04-improving-security-and-safety>` (Assessing Bedrock as a vendor; Regulated data on Bedrock); {doc}`Primer: AI literacy, Part 3 <primer/ai-literacy>`
  - Full
```

## ISACA AAISM

AAISM has three domains: AI Governance and Program Management at 31 percent, AI Risk Management at 31 percent, and AI Technologies and Controls at 38 percent. ISACA also lists 22 tasks that an AI security manager performs, and {ref}`Table A.3 <tbl-c-aaism>` maps each task.

```{list-table} Table A.3: ISACA AAISM tasks mapped to this book
:header-rows: 1
:widths: 6 44 40 10
:name: tbl-c-aaism

* - Task
  - Task, in brief
  - Where this book covers it
  - Coverage
* - 1
  - Set up the AI governance charter, roles, and responsibilities
  - {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Running the AI security program); {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Governance)
  - Full
* - 2
  - Write and maintain AI security policies and procedures
  - {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Running the AI security program); {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Governance)
  - Full
* - 3
  - Run a program for responsible and ethical AI use
  - {doc}`2.2 <module-2/02-foundations-of-responsible-ai>`; {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>`
  - Full
* - 4
  - Manage the AI risk life cycle and its enterprise impact
  - {doc}`2.2 <module-2/02-foundations-of-responsible-ai>` (Assessing the risk of an AI application); {doc}`2.4 <module-2/04-improving-security-and-safety>` (Treating a Bedrock application's risks)
  - Full
* - 5
  - Track the AI threat landscape
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Threat intelligence; The OWASP Top 10 for LLM Applications)
  - Full
* - 6
  - Watch internal and external factors, such as new laws and business changes, that alter AI risk
  - {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Running the AI security program); {doc}`2.2 <module-2/02-foundations-of-responsible-ai>` (Keeping the assessment current)
  - Full
* - 7
  - Test AI systems and manage their vulnerabilities
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Finding and watching exposures; Vulnerability numbers; SSVC; Penetration testing)
  - Full
* - 8
  - Perform impact assessments and meet regulatory requirements
  - {doc}`2.2 <module-2/02-foundations-of-responsible-ai>` (EU AI Act sections; Social scoring)
  - Full
* - 9
  - Set security requirements for vendor AI products and services
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Assessing Bedrock as a vendor; Fourth parties)
  - Full
* - 10
  - Design an AI security architecture
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Threat modeling a Bedrock application; One gateway for every caller); {doc}`3.4 <module-3/04-agents>` (AgentCore; Sandboxing tool code)
  - Full
* - 11
  - Fit AI into the enterprise architecture
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (One gateway for every caller); {doc}`3.4 <module-3/04-agents>` (Amazon Bedrock AgentCore)
  - Full
* - 12
  - Design, implement, and review AI controls
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Guardrails); {doc}`3.4 <module-3/04-agents>` (Switching a capability off)
  - Full
* - 13
  - Inventory and classify AI data and assets
  - {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Running the AI security program); {doc}`2.4 <module-2/04-improving-security-and-safety>` (An AI bill of materials)
  - Full
* - 14
  - Assess data risks across the AI life cycle
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Privacy-preserving machine learning; Where your prompts go)
  - Full
* - 15
  - Investigate and report AI incidents
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (When something goes wrong: five whys and a fishbone)
  - Full
* - 16
  - Handle AI incidents: containment, notification, escalation, eradication, and recovery
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Playbooks and tabletop exercises; Recovering a Bedrock application)
  - Full
* - 17
  - Plan business continuity and disaster recovery for AI
  - {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Running the AI security program); {doc}`2.4 <module-2/04-improving-security-and-safety>` (Chaos testing a Bedrock application)
  - Full
* - 18
  - Define and report AI security metrics
  - {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Running the AI security program); {doc}`2.1 <module-2/01-evaluating-llms>` (More metrics you will meet)
  - Full
* - 19
  - Choose and run AI security tools
  - {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Running the AI security program); {doc}`2.4 <module-2/04-improving-security-and-safety>` (Guardrails); {doc}`3.4 <module-3/04-agents>` (Identity posture for agents)
  - Full
* - 20
  - Apply risk-based human oversight for trust, safety, quality, explainability, and robustness
  - {doc}`3.4 <module-3/04-agents>` (Shadow mode, confirmation, and sampling); {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>`
  - Full
* - 21
  - Deliver AI security awareness training and acceptable use rules
  - {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>` (Running the AI security program); {doc}`Primer: AI literacy, Part 3 <primer/ai-literacy>`
  - Full
* - 22
  - Identify and control AI risks in the software development life cycle
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Secure development practices; Prompts as configuration items)
  - Full
```

## ISC2 AI security certification (pilot)

The ISC2 pilot outline has six domains, and each domain lists six or seven objectives. {ref}`Table A.4 <tbl-c-isc2>` maps the domains to this book. The companion textbook maps each of the 41 objectives one by one.

```{list-table} Table A.4: ISC2 AI security pilot domains mapped to this book
:header-rows: 1
:widths: 6 36 8 50
:name: tbl-c-isc2

* - Domain
  - Title
  - Weight
  - Where this book covers it
* - D1
  - AI Concepts and Security Fundamentals
  - 10%
  - Primer ({doc}`AI concepts <primer/ai-concepts-assistants-effort>`; {doc}`tokens and embeddings <primer/tokens-and-embeddings>`); {doc}`1.1 <module-1/01-introduction-to-generative-ai>`; {doc}`1.2 <module-1/02-foundation-models-and-llms>`; {doc}`2.1 <module-2/01-evaluating-llms>` (Hallucinations, grounding)
* - D2
  - AI Governance, Ethics, Risk, and Compliance
  - 17%
  - {doc}`2.2 <module-2/02-foundations-of-responsible-ai>`; {doc}`2.3 <module-2/03-dimensions-of-responsible-ai>`; {doc}`2.4 <module-2/04-improving-security-and-safety>` (Assessing Bedrock as a vendor; Treating a Bedrock application's risks)
* - D3
  - AI Data Management, Privacy, and Model Security
  - 19%
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Privacy-preserving machine learning; Admitting a dataset; An AI bill of materials; Confidential computing)
* - D4
  - Secure AI Architecture, Engineering, and Identity and Access Management
  - 18%
  - {doc}`3.4 <module-3/04-agents>` (Identity posture for agents; Sandboxing tool code); {doc}`2.4 <module-2/04-improving-security-and-safety>` (Service-to-service authentication; OAuth and OpenID Connect; Guardrails)
* - D5
  - Secure AI Operations and Incident Response
  - 19%
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Playbooks and tabletop exercises; Recovering a Bedrock application); {doc}`3.3 <module-3/03-retrieval-augmented-generation>` (Retrieval telemetry); {doc}`3.4 <module-3/04-agents>` (Detecting runaway loops)
* - D6
  - AI Threats, Testing, and Lifecycle Management
  - 17%
  - {doc}`2.4 <module-2/04-improving-security-and-safety>` (Threat modeling a Bedrock application; Penetration testing; Secure development practices); {doc}`3.4 <module-3/04-agents>` (Testing an agent)
```

## Other AI security and governance credentials

The three exams above test AI security most directly, but readers meet many other AI credentials, and they are not all the same kind. A certification requires a proctored exam and often prior experience or another credential. A certificate is earned by finishing a training program and its assessment. A course awards continuing professional education (CPE) credits and no credential. {ref}`Table A.5 <tbl-c-landscape>` lists the ones readers ask about most, as their issuers described them in December 2026. The companion textbook's [Section C.13](https://book.com.puter.tips/chapters/appendix_c/appendix_c.html#c-13-the-wider-ai-security-and-governance-credential-landscape) gives the same table with the audience for each and its sources.

```{list-table} Table A.5: Other AI security and governance credentials
:header-rows: 1
:widths: 26 24 25 25
:name: tbl-c-landscape

* - Credential
  - Issuer and kind
  - Entry requirement
  - Assessment
* - Advanced in AI Audit (AAIA)
  - ISACA; certification for IT auditors
  - An active CISA or a qualifying audit credential such as a CPA
  - Exam on AI governance and risk, AI operations, and AI auditing tools and techniques ([ISACA](https://www.isaca.org/credentialing/aaia/get-aaia-certified))
* - Advanced in AI Risk (AAIR)
  - ISACA; certification for IT risk professionals, launched April 15, 2026
  - An active CRISC or one of 25 listed credentials
  - Exam on AI risk governance, program management, and life cycle risk ([ISACA](https://www.isaca.org/about-us/newsroom/press-releases/2026/isaca-launches-advanced-in-ai-risk-aair-certification-to-equip-it-risk-professionals))
* - Building AI Strategy Certificate
  - ISC2; certificate, launched July 31, 2025
  - None
  - Six on-demand courses, 16 hours, finished within 60 days ([ISC2](https://www.isc2.org/insights/2025/07/isc2-launches-ai-certificate))
* - Trusted AI Safety Expert (TAISE)
  - Cloud Security Alliance with Northeastern University; certificate, launched October 22, 2025
  - None
  - 10 modules; 60 multiple-choice questions in 120 minutes, 80 percent to pass ([CSA](https://cloudsecurityalliance.org/education/taise))
* - GIAC AI Platform Security (GAIPS)
  - GIAC, with SANS SEC545; certification, on general sale from July 28, 2026
  - None
  - 54 questions in 2 hours, including hands-on tasks, 65 percent to pass ([SANS](https://www.sans.org/cyber-security-certifications/ai-security-platform-security-gaips))
* - GIAC AI Security Automation Engineer (GASAE)
  - GIAC, with SANS SEC598; certification
  - None
  - 82 questions in 3 hours, hands-on format, 70 percent to pass ([SANS](https://www.sans.org/cyber-security-certifications/ai-security-automation-engineer-gasae))
* - GIAC Machine Learning Engineer (GMLE)
  - GIAC, with SANS SEC595; certification in applied machine learning
  - None
  - 82 questions in 3 hours, 65 percent to pass ([SANS](https://www.sans.org/cyber-security-certifications/machine-learning-engineer-gmle))
* - AIS247, AI Security Essentials for Business Leaders
  - SANS; course for managers, 2 CPE credits
  - None
  - No credential exam ([SANS brochure](https://assets.contentstack.io/v3/assets/bltabe50a4554f8e97f/blt1d1127a721c3ad15/6883d118748ddb61b69ba3ff/SANS_Institute_AIS247_Brochure.pdf))
* - Artificial Intelligence Governance Professional (AIGP)
  - IAPP; certification
  - None
  - 100 questions (85 scored) in 2 hours 45 minutes ([IAPP](https://westin.iapp.org/certify/aigp))
* - ISO/IEC 42001 Lead Implementer and Lead Auditor
  - PECB; certifications
  - 5 years of experience, 2 in AI, and 300 hours of AI management system project or audit work
  - Exam on the last day of a 5-day course; 3 hours for the Lead Auditor ([PECB](https://pecb.com/pdf/brochures/4/iso-iec-42001-lead-auditor-4p.pdf))
* - Certified Artificial Intelligence Practitioner (CAIP)
  - CertNexus; certification in machine learning, not AI security
  - None; 1 to 3 years of exposure suggested
  - Exam AIP-210, 80 scored and 10 trial items in 120 minutes ([CertNexus blueprint](https://www.NewHorizons.com/Portals/2/downloads/CertNexus/Caip-blueprint.pdf))
```

Three checks help a reader choose. Match the audience first: AAISM for security managers, AAIA for auditors, AAIR for risk professionals, AIGP and the ISO/IEC 42001 credentials for governance, and SecAI+ and GAIPS for the engineers who build and secure applications like the ones in this book. Then check the kind: the ISC2 certificate and TAISE are certificates and AIS247 is a course, so a requirement for a certification does not count them. Last, check what is tested: GMLE and CAIP test machine learning rather than AI security.

## Check your understanding

1. A team lead holds the CISSP and manages the people who secure a Bedrock application. Which of the three credentials was written for that role, and which domain carries the most weight?
2. SecAI+ objective 2.2 lists gateway controls such as rate limits and token limits beside model guardrails. Why is a guardrail alone not enough to meet it?
3. A contract asks for an AI security certification. Does the ISC2 Building AI Strategy Certificate meet it, and does GIAC GAIPS?

```{admonition} Answers
:class: dropdown
1. ISACA AAISM, which requires an active CISM or CISSP and is aimed at security managers. AI Technologies and Controls is its largest domain at 38 percent.
2. A guardrail judges the content of one model call. The objective also asks for controls in front of every call, such as per-user rate limits, token budgets, input size caps, and modality limits, which bound cost and abuse even when each request passes the content filter.
3. The ISC2 credential is a certificate, earned by finishing six courses, not a certification with a proctored exam, so it does not meet the requirement as written. GAIPS is a GIAC certification with a proctored exam on securing generative AI applications, so it does.
```

## Key takeaways

- Three AI security credentials now exist, at three levels: SecAI+ for practitioners, AAISM for managers who already hold a CISM or CISSP, and an ISC2 credential still in its pilot.
- All three outlines put most of their weight on securing, governing, and operating AI systems, which this book teaches mainly in Module 2.
- Read the exam outlines themselves; the tables here paraphrase them and point to where each topic is taught.
- Many other AI credentials exist. Check each one's audience, whether it is a certification, a certificate, or a course, and whether it tests AI security or machine learning.

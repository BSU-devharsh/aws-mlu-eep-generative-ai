# List of Figures

This list catalogs the main diagrams and illustrations that appear in the book,
grouped by part. Most figures are embedded in the hands-on labs; open the linked
page to view a figure in context. (Decorative logos and interface chrome are
omitted.)

## Primer: AI Literacy

The primer's figures introduce the vocabulary and habits the rest of the book relies on.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`intro`
  - Reading order of the book, from the primer through the three modules and
    their labs to the appendices.
* - {doc}`primer/ai-literacy`
  - Data check to run before pasting text into an AI tool, covering PII, FERPA,
    and HIPAA.
* - {doc}`primer/ai-concepts-assistants-effort`
  - Map of how AI, machine learning, deep learning, NLP, generative AI, LLMs,
    foundation models, frontier models, agentic AI, AGI and superintelligence
    relate.
* - {doc}`primer/ai-concepts-assistants-effort`
  - What changes inside a model at low, medium and high or maximum effort.
* - {doc}`primer/tokens-and-embeddings`
  - Tokens for processing text versus embeddings for comparing meaning.
* - {doc}`primer/tokens-and-embeddings`
  - What a cosine similarity of 0 means: the angle, word counts, learned embeddings,
    and how stores report a 0.
* - {doc}`primer/model-types-and-tools`
  - Six outputs matched to the model types that make them, with one limit of each.
* - {doc}`primer/model-types-and-tools`
  - Three ways to generate: autoregressive, diffusion, and flow matching.
* - {doc}`primer/model-types-and-tools`
  - Six questions that pick a tool: output, freshness, data, rights, test two, and record.
* - {doc}`primer/ai-and-tools-reference`
  - Decision flowchart for choosing a model and effort level.
* - {doc}`primer/aws-ai-services`
  - Decision flow for choosing a task-specific AWS AI service, Amazon Bedrock, or
    Amazon SageMaker AI.
* - {doc}`primer/aws-ai-services`
  - Traditional machine learning pipeline, from raw data to fairness checks.
* - {doc}`primer/practical-ai-workflow`
  - The seven steps of the practical AI workflow, with a feedback loop.
```

## ML Module 1: What Is Machine Learning?

The figures of ML Module 1 contrast hand-written rules with learning and trace the ML lifecycle.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`ml-1/01-what-is-ml`
  - From hand-written rules to a model that learns its rules from data.
* - {doc}`ml-1/02-ml-lifecycle-and-automl`
  - The machine learning lifecycle, and the steps AutoML automates.
```

## ML Module 2: Preparing Data and Building Models

The figures of ML Module 2 walk through exploring a dataset, engineering its features, training trees and regression models, tuning them, and combining them into ensembles.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`ml-2/01-exploratory-data-analysis`
  - Exploratory data analysis, from a first look to findings for feature engineering.
* - {doc}`ml-2/02-feature-engineering`
  - Feature engineering turns every column type into numbers.
* - {doc}`ml-2/03-decision-trees`
  - Building a decision tree: questions, impurity, and information gain.
* - {doc}`ml-2/04-optimization-and-regression`
  - Gradient descent: following the slope of the error down to a good model.
* - {doc}`ml-2/04-optimization-and-regression`
  - The regression family on synthetic incident data: least squares, ridge, lasso,
    elastic net, polynomial fits, logistic regression, and poisoning with TRIM.
* - {doc}`ml-2/05-hyperparameter-tuning`
  - Hyperparameter tuning: choosing settings on validation data, testing once.
* - {doc}`ml-2/06-ensembles`
  - Ensembles: bagging, random forests, boosting, and stacking.
```

## ML Module 3: Responsible Machine Learning

The figures of ML Module 3 trace fairness through the lifecycle, the data, the criteria, and mitigation.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`ml-3/01-responsible-ml-and-fairness`
  - Fairness checks at every stage of the ML lifecycle.
* - {doc}`ml-3/02-fair-design-and-data-bias`
  - Where bias enters the data, and how to measure it before training.
* - {doc}`ml-3/03-fairness-criteria`
  - Three fairness criteria, and why one model rarely meets all of them.
* - {doc}`ml-3/04-bias-mitigation`
  - Mitigating bias before, during, and after training.
```

## DL Module 1: Neural Networks

The figures of DL Module 1 trace a network's forward and backward passes, its training, and its architecture.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`dl-1/01-neural-networks`
  - A neural network: forward pass, loss, and backpropagation.
* - {doc}`dl-1/02-training-neural-networks`
  - Training a network: batch size, and three ways to stop overfitting.
* - {doc}`dl-1/03-architectures-and-weight-sharing`
  - Matching the architecture to the data: weight sharing for images and text.
```

## DL Module 2: Natural Language Processing

The figures of DL Module 2 trace text from a hard input to counted features, learned word vectors, recurrent networks, and transformers.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`dl-2/01-nlp-challenges-and-domains`
  - Natural language processing: why text is hard, and what NLP does with it.
* - {doc}`dl-2/02-processing-text`
  - Processing text into features: cleaning, counting, and weighting.
* - {doc}`dl-2/03-word-embeddings`
  - Word embeddings: dense vectors that place similar words close together.
* - {doc}`dl-2/04-recurrent-neural-networks`
  - Recurrent neural networks: one set of weights carried across time.
* - {doc}`dl-2/05-attention-and-transformers`
  - From encoder-decoder RNNs to attention and transformers.
```

## DL Module 3: Computer Vision

The figures of DL Module 3 trace an image from stored pixels through convolution to complete convolutional networks, deeper architectures, and transfer learning.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`dl-3/01-images-as-data`
  - Images as data: tasks, pixels, channels, and tensors.
* - {doc}`dl-3/02-convolution`
  - Convolution: one small kernel slid across the image.
* - {doc}`dl-3/03-convolutional-neural-networks`
  - Convolutional neural networks: LeNet and the course's labs.
* - {doc}`dl-3/04-residual-networks-and-batch-normalization`
  - Residual networks and batch normalization: making depth safe.
* - {doc}`dl-3/05-modern-architectures`
  - From AlexNet to ConvNeXt: data, compute, and modernized convolutions.
* - {doc}`dl-3/06-transfer-learning`
  - Transfer learning: reuse a pretrained network for a new task.
```

## Module 1: Fundamentals of Generative AI

The Module 1 figures show how models are reached, prompted, and built, along with the diagrams in its labs.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`module-1/01-introduction-to-generative-ai`
  - How a request travels through Amazon Bedrock to models from several
    providers.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Why transformers replaced recurrent networks: sequential steps and path
    length against all-pairs attention, the price of n squared pairs, and the
    scale it needs.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Narrow AI, foundation models, and agentic systems; scaled dot-product attention with a causal mask; and how
    retrieval, fine-tuning, and prompt summaries keep answers current.
* - {doc}`module-1/02-foundation-models-and-llms`
  - The memory hierarchy on a GPU: how model weights climb from storage to the
    tensor cores, and why memory bandwidth caps decode speed.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Inference accelerators compared: GPU and ASIC families, the bandwidth ceiling, batching against the KV
    cache, the serving software, and where the chip shows on AWS.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Processor types, MapReduce, parameter servers, and ring all-reduce, and how mixture-of-experts routing with
    per-batch capacity lets one user's tokens affect another's.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Verifying a model, importing or quantizing it, evaluating it, and signing it
    before deployment.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Why Custom Model Import takes safetensors: how a pickle scanner reads a model
    file, how scanners were evaded, and the safer path.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Recording how a model was built with in-toto and SLSA provenance.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Machine learning and LLMs, the architecture families, the cost of attention
    against a state space model, and mixture-of-experts sizing.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Why plain recurrent networks forget: vanishing and exploding gradients, the LSTM cell state,
    measured gradients, and the remedies.
* - {doc}`module-1/02-foundation-models-and-llms`
  - The PEFT family and QLoRA: where each method trains, NF4, the memory each
    approach needs, and the fine-tuning paths around Bedrock.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Six basics behind a Bedrock choice: model type, size, epochs and validation, compression, prompting styles,
    and data with balancing.
* - {doc}`module-1/02-foundation-models-and-llms`
  - Tokens, not letters, and a finite context window: letter counting, stop words, stems and lemmas, and trimming
    a Converse conversation without losing the system prompt.
* - {doc}`module-1/03-prompt-engineering`
  - The four parts of a prompt and the inference parameters that shape the
    response.
* - {doc}`module-1/03-prompt-engineering`
  - Temperature works on the gaps: dividing the logits by T scales every gap, the softmax sees only the gaps, and
    the top, middle, and bottom shares move in fixed directions.
* - {doc}`module-1/03-prompt-engineering`
  - Why the same Converse request at temperature 0 can return different text: the batch, a split sum, rounding
    order, a near tie, the ripple, and what to do on Amazon Bedrock.
* - {doc}`module-1/03-prompt-engineering`
  - Random, stochastic, aleatoric, and intermittent, each with an example from a
    Bedrock application.
* - {doc}`module-1/03-prompt-engineering`
  - What a 429 from Amazon Bedrock counts: the tokens a request reserves at
    admission, how the error types differ, and the fixes to try.
* - {doc}`module-1/03-prompt-engineering`
  - Why an HTTP 200 from Converse is not always an answer, and where an HTTP 403
    AccessDeniedException comes from.
* - {doc}`module-1/03-prompt-engineering`
  - Labeling a door incident as tailgating or piggybacking: code counts, a Converse
    request with a JSON schema, an evidence check, and a person who decides.
* - {doc}`module-1/03-prompt-engineering`
  - A chatbot's word is the company's word: the Air Canada ruling, a prompt as
    guidance, a hybrid design that enforces limits, and expected variation.
* - {doc}`module-1/04-advanced-prompting-techniques`
  - Chain-of-thought, self-consistency, and tree-of-thought on one question.
* - {doc}`module-1/05-multimodal-prompting`
  - How a multimodal LLM brings images, video, and audio into a language model.
* - {doc}`module-1/labs/Lab-4/lab4b-Tree-of-Thought`
  - Tree-of-Thought reasoning diagram.
* - {doc}`module-1/labs/Lab-5/Lab5-Multimodal`
  - Chatbot architecture; Open LLM Leaderboard; multimodal sample images
    (Amazon packages, ASL, cat-with-laptop, chart data, payment receipt, stacked
    boxes).
```

## Module 2: Responsible Generative AI

The Module 2 figures cover evaluation, governance, and the controls that make a model safer to deploy.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`module-2/01-evaluating-llms`
  - Benchmark contamination: how public scores inflate, two studies, a private held-out set that
    reverses a ranking, and how to keep the set fair.
* - {doc}`module-2/01-evaluating-llms`
  - Red-teaming a Bedrock application over repeated attempts: outcomes judged by content, counts with
    intervals, and settings kept as evidence.
* - {doc}`module-2/01-evaluating-llms`
  - Six kinds of test for a model behind a Bedrock application: invariance, directional, and metamorphic
    pairs beside adversarial robustness, regression, and calibration tests.
* - {doc}`module-2/01-evaluating-llms`
  - Checking that an answer is grounded in its source, and abstaining when it
    is not.
* - {doc}`module-2/01-evaluating-llms`
  - Which property failed: four answers sorted by support and by truth, and what measures what.
* - {doc}`module-2/01-evaluating-llms`
  - Four ways a model goes off track: concept drift, label drift, behavioral
    drift, and model collapse, each with what changes and the matching fix.
* - {doc}`module-2/01-evaluating-llms`
  - Knowing the real and synthetic mix: what it does to retraining, to a test score, and to a manifest's
    declared share.
* - {doc}`module-2/01-evaluating-llms`
  - A review tool for an agent: a match with a seeded generator, its false alarms, and four answers that ask instead
    of accuse.
* - {doc}`module-2/01-evaluating-llms`
  - Regional drift in a Bedrock application: counts per Region, each Region against its own baseline, and
    knowledge base manifests compared across Regions.
* - {doc}`module-2/01-evaluating-llms`
  - Measure, then manage on Bedrock: an alarm past tolerance opens a record, the analysis names the cause, and
    the decision record documents the treatment.
* - {doc}`module-2/01-evaluating-llms`
  - The four evaluation types in Amazon Bedrock: programmatic, human,
    LLM-as-a-judge, and RAG evaluation.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - The NIST AI Risk Management Framework, with Govern across Map, Measure, and
    Manage.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - Keeping an assessment current: impact versus risk, what each framework is, vendor and Bedrock events that
    reopen the assessment, a time-limited exception, and Kirkpatrick's four levels.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - The three lines around a Bedrock application as permissions: who may change what.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - The EU AI Act Article 5(1)(c\) test for prohibited social scoring, and what
    stays legal but regulated.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - EU AI Act Article 50 transparency duties versus Article 15 requirements for
    high-risk systems.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - EU AI Act Article 25: the default roles, three triggers that make another party the
    provider, what the initial provider still owes, and changes that are not triggers.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - EU AI Act Article 53: the copyright policy and the public summary of training content
    that a model provider owes, what stays private, the Bedrock view, and the dates.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - Open, fair, and secret: the OSI Open Source AI Definition, the four fair use
    factors, and trade secret reasonable measures.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - Where the copy came from: a provenance gate for datasets, and the chunks, index, and model that one bad
    source reached.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - Four routes from a book to a model, pirated, scanned, licensed, and public domain, and the record that tells
    them apart.
* - {doc}`module-2/02-foundations-of-responsible-ai`
  - Copyright rules for AI data in the United States, the European Union, the United Kingdom, and India, in force and
    proposed.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - The eight dimensions of responsible AI.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - Machine-checked proofs and Automated Reasoning checks: the statement, untrusted
    provers, a small kernel, proved code, what stays trusted, and the translation into logic.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - Three checks on a model's mathematics: recompute numbers, test statements against definitions, and question
    sources, with a verdict for each claim.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - Ranking the sources behind a model's answer: whether the page says it, who wrote it, how close it is to the
    event, and the decision.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - Screening a Bedrock hiring assistant with the four-fifths rule, and what a
    flag triggers.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - Leaving the group out hides bias: proxies, measuring skew in data, labels, and outcomes with the group
    kept in an audit table, then resampling and a record.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - A job offer assistant that keeps the warning, removes the verdict, and hands a cry for help to a person.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - Global and local explanations, and how to get them from an LLM triage call on
    Bedrock.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - SHAP, LIME, and partial dependence with ICE curves: three answers to three
    different questions.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - Partial dependence and accumulated local effects for the time of a Bedrock call: four answers to one
    question, and the calls that each plot needs.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - Interpretable by design: a small accuracy gap on tabular data, a readable feature that closes a gap, and what
    interpretability does and does not limit.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - Telemetry of your own app: a gate that reads the published notice, and a check in the build.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - A usage log without prompts: what it says about one person, and two reports with a purpose.
* - {doc}`module-2/03-dimensions-of-responsible-ai`
  - The AI security program around a Bedrock account: charter, board and center of excellence,
    roles, an inventory tiered by impact, and key risk indicators.
* - {doc}`module-2/04-improving-security-and-safety`
  - Best-of-N jailbreaking: success that rises with the number of tries, why temperature 0 does not stop it,
    per-user limits, and a near-duplicate monitor.
* - {doc}`module-2/04-improving-security-and-safety`
  - Guardrails on the way into and out of a model.
* - {doc}`module-2/04-improving-security-and-safety`
  - An obfuscated Amazon sign-in lure: what a word filter sees, the cleanup to run before a
    guardrail or a model, the redirect, and the sender.
* - {doc}`module-2/04-improving-security-and-safety`
  - A guardrail as one layer: measuring it on your own traffic, defense in depth past the filter, and the
    joins to assess.
* - {doc}`module-2/04-improving-security-and-safety`
  - Measuring a sensitive information filter with seeded records and decoys: misses by type and format,
    false hits, and the NONE action for testing.
* - {doc}`module-2/04-improving-security-and-safety`
  - Detection under pressure: a threshold set by cost, evasion below it, adversarial training, and why a clean
    backdoor scan is not proof.
* - {doc}`module-2/04-improving-security-and-safety`
  - Harmless text that a content filter blocks, by group of users, and four steps to repair it.
* - {doc}`module-2/04-improving-security-and-safety`
  - Where the ten Gandalf: Agent Breaker attacks enter an agent, and where to stop
    them.
* - {doc}`module-2/04-improving-security-and-safety`
  - How an ordinary resize step silently drops an image's C2PA credential.
* - {doc}`module-2/04-improving-security-and-safety`
  - Copilot, Security Copilot, and securing Copilot beside a Bedrock knowledge base assistant and security
    assistant, with Security Compute Units and Provisioned Throughput as two capacity models.
* - {doc}`module-2/04-improving-security-and-safety`
  - A reported phishing email taken apart: a new sender, two buttons and one page on cloud storage, the link read
    as host, bucket, and object, defanged indicators, and reports to the sender's and the host's providers.
* - {doc}`module-2/04-improving-security-and-safety`
  - Verify, do not judge: Amazon's 2026 scam guidance, its three verification paths and answers, the one-time
    code relay, and a verify tool with a guardrail denied topic in a Bedrock assistant.
* - {doc}`module-2/04-improving-security-and-safety`
  - Threat modeling a Bedrock application, with one threat and one control per
    component.
* - {doc}`module-2/04-improving-security-and-safety`
  - Where to look up threats to a Bedrock application: the OWASP LLM and ML lists, MITRE ATLAS, the MIT AI Risk
    Repository, and the CVE Program.
* - {doc}`module-2/04-improving-security-and-safety`
  - One attack technique in five wordings: rules at the level of indicator, procedure, technique, and tactic.
* - {doc}`module-2/04-improving-security-and-safety`
  - Naming the weakness in a Bedrock finding: CWE-1427 for prompt injection, CWE-1426 and its suggested
    alternatives, and the consequence weakness.
* - {doc}`module-2/04-improving-security-and-safety`
  - Evasion against a Bedrock application at the edge, the guardrail, and your own
    classifiers, and where ATLAS and ATT&CK file it.
* - {doc}`module-2/04-improving-security-and-safety`
  - An open-weight model on Bedrock: white-box PGD, transfer to a fine-tuned copy,
    and the controls the attacker's copy does not have.
* - {doc}`module-2/04-improving-security-and-safety`
  - A flat accuracy curve under FGSM: gradient masking, what does not help, what does,
    and the same lesson for language model guardrails.
* - {doc}`module-2/04-improving-security-and-safety`
  - Poisoned training data: three goals, a clean-label backdoor, a near-constant count of
    poisoned documents, and defenses at each stage.
* - {doc}`module-2/04-improving-security-and-safety`
  - Finding poisoned training records at scale: tight clusters in embedding space, activation clustering and spectral
    signatures, and why spot checks and random deletion miss.
* - {doc}`module-2/04-improving-security-and-safety`
  - Tracing a bad output from a custom model back to its training records: influence, the stand-in and
    similarity options when Bedrock returns only text, and confirmation by a new job.
* - {doc}`module-2/04-improving-security-and-safety`
  - A thin app in front of Bedrock: a release gate, a server-side prompt and model,
    and short-term keys.
* - {doc}`module-2/04-improving-security-and-safety`
  - A model API that resists extraction by returning labels, logging scores,
    and rate-limiting.
* - {doc}`module-2/04-improving-security-and-safety`
  - Extraction and inversion on Bedrock: which model each attack reaches, deduplication and canaries before and
    after tuning, and guardrail filters at run time.
* - {doc}`module-2/04-improving-security-and-safety`
  - Fingerprinting a model imported into Bedrock: hash-chosen pairs, verification after import, and suspect
    copies judged by the chance of a match.
* - {doc}`module-2/04-improving-security-and-safety`
  - Export controls and a Bedrock application: a model suspended by order, cloud access as export, and linking
    accounts that stay under per-key quotas.
* - {doc}`module-2/04-improving-security-and-safety`
  - An AI bill of materials for a Bedrock application: CycloneDX with an ML-BOM and VEX, SPDX 3, the 2026
    minimum elements, and what GetFoundationModel and Amazon Inspector contribute.
* - {doc}`module-2/04-improving-security-and-safety`
  - Training data from a URL manifest: split-view and frontrunning poisoning, a SHA-256 check per item, and
    a hashed training file.
* - {doc}`module-2/04-improving-security-and-safety`
  - Synthetic data for a Bedrock fine-tuning job: memorized records, vanished rare cases, and model collapse.
* - {doc}`module-2/04-improving-security-and-safety`
  - An open dataset as a supply chain: what checks prove, an intake gate, provenance, lineage, and chain of
    custody, and joining the register, inventory, and AIBOM to match an advisory.
* - {doc}`module-2/04-improving-security-and-safety`
  - Checking feedback before a Bedrock fine-tuning job: topic PSI, a human audit, and a new-phrase scan against
    drift, availability poisoning, and a backdoor.
* - {doc}`module-2/04-improving-security-and-safety`
  - Pinning Bedrock prompt versions: a recorded hash of the default variant, a check on load that fails closed,
    and an EventBridge alert on every prompt change.
* - {doc}`module-2/04-improving-security-and-safety`
  - Prompts as code: one reviewed path from a prompt file to a published Bedrock prompt version, and no other
    way to write.
* - {doc}`module-2/04-improving-security-and-safety`
  - How a Bedrock request is signed with SigV4, and what short-term and long-term API
    keys change.
* - {doc}`module-2/04-improving-security-and-safety`
  - What a login proves in a Bedrock application: a trusted path for agent approvals, a relayed
    one-time code, an origin-bound passkey in Cognito, and false matches in 1:n matching.
* - {doc}`module-2/04-improving-security-and-safety`
  - One-time codes in Cognito: TOTP with a shared secret and a 30-second window, SMS and email codes
    and their limits, a resend that must not reset the count, and who else can make a valid code.
* - {doc}`module-2/04-improving-security-and-safety`
  - Authentication and authorization around Bedrock: the four combinations, 403 AccessDeniedException and
    InvalidClientTokenId, and guest access in a Cognito identity pool with its session-policy cap.
* - {doc}`module-2/04-improving-security-and-safety`
  - SCIM into IAM Identity Center for Bedrock users: joiner, mover, and leaver calls, the one-year SCIM
    token, drift, and IAM role sessions that outlive a disabled user.
* - {doc}`module-2/04-improving-security-and-safety`
  - SAML around a Bedrock application: the sign-in, the assertion Cognito checks, signature wrapping,
    parser differentials, and where Cognito and IAM Identity Center sit.
* - {doc}`module-2/04-improving-security-and-safety`
  - OAuth 2.0 and OpenID Connect around a Bedrock agent: PKCE, ID token checks, RFC 9700, and AgentCore inbound
    JWT authorization, session binding, and on-behalf-of exchange.
* - {doc}`module-2/04-improving-security-and-safety`
  - Service-to-service authentication around Bedrock: why IP trust, a shared key, and logging alone
    fail, and scoped IAM roles with VPC Lattice auth policies.
* - {doc}`module-2/04-improving-security-and-safety`
  - Checks that hold in a Bedrock application: tool calls checked per call, stale plans,
    retried actions with a record of intent, and inference through a structured knowledge base.
* - {doc}`module-2/04-improving-security-and-safety`
  - SQL injection through a Bedrock agent: taint through the model into a tool parameter, sqlmap in
    a test stage, model-written SQL limited to views, and bound parameters against an f-string query.
* - {doc}`module-2/04-improving-security-and-safety`
  - Errors from a Bedrock-backed API: what a raw exception reveals and the safe reply with a reference and a
    redacted log.
* - {doc}`module-2/04-improving-security-and-safety`
  - HTTP 201 and 401 around Bedrock: a new conversation and its Location, retries, the 401 challenge, and what
    API Gateway, AgentCore, and Bedrock answer.
* - {doc}`module-2/04-improving-security-and-safety`
  - Classic denial of service in a Bedrock application: SYN cookies at the edge, oversized
    calls, agent loops, and cache-busting prompts that turn into billed model calls.
* - {doc}`module-2/04-improving-security-and-safety`
  - One gateway for every caller of Bedrock: identify, bound the input, pace with a usage plan,
    budget tokens per key, check content and route, then meter, score, and log.
* - {doc}`module-2/04-improving-security-and-safety`
  - One burst through four limiters in front of Bedrock: a fixed window's boundary spike, a sliding window, a
    token bucket, a leaky bucket, and quotas on requests and tokens.
* - {doc}`module-2/04-improving-security-and-safety`
  - Two jobs for randomness in a Bedrock application: a seed you can log, and a
    secret that must come from a cryptographically secure generator.
* - {doc}`module-2/04-improving-security-and-safety`
  - A pseudorandom generator drawn four ways: the stretch, few outputs among all strings, the pad G(k), and
    synchronized and unsynchronized encryption of many messages.
* - {doc}`module-2/04-improving-security-and-safety`
  - A pseudorandom function drawn four ways: a keyed box beside a random function, keys among all functions, a
    PRF chained into a stream, and one-block encryption with a fresh random r.
* - {doc}`module-2/04-improving-security-and-safety`
  - The pseudorandom vocabulary in AWS: which service plays the entropy source,
    DRBG, PRF, MAC, KDF, PRP, and XOF behind a Bedrock application.
* - {doc}`module-2/04-improving-security-and-safety`
  - Where each kind of primitive appears around one Bedrock call: encoding, hash, PRF, PRP, encryption
    scheme, and trapdoor permutation.
* - {doc}`module-2/04-improving-security-and-safety`
  - Four tests behind a Bedrock call: the PRF game, repeated blocks, Base64 bodies, and the SigV4
    canonical form.
* - {doc}`module-2/04-improving-security-and-safety`
  - Security strength of the keys and ciphers around a Bedrock application, why key size and strength
    differ, and what a quantum computer changes.
* - {doc}`module-2/04-improving-security-and-safety`
  - AES in a Bedrock application: one round on the FIPS 197 example, the TLS cipher suite that
    CloudTrail records for each call, and AES-GCM in KMS and the AWS Encryption SDK.
* - {doc}`module-2/04-improving-security-and-safety`
  - Triple DES next to a Bedrock application: the EDE structure and keying options, meet-in-the-middle,
    and where Triple DES still runs, such as AWS Payment Cryptography keys.
* - {doc}`module-2/04-improving-security-and-safety`
  - MD5 and SHA-256 around a Bedrock application: inside each compression function, a real MD5 collision,
    and which hash SigV4 and S3 use.
* - {doc}`module-2/04-improving-security-and-safety`
  - SHA-3 around a Bedrock application: the sponge, the Keccak-f[1600] round, and SHAKE256 in ML-DSA
    signing with KMS.
* - {doc}`module-2/04-improving-security-and-safety`
  - RSA keys in AWS KMS: key generation and CRT decryption, OAEP and PSS as KMS offers them, and the
    NIST IR 8547 retirement dates with the ML-DSA key specs.
* - {doc}`module-2/04-improving-security-and-safety`
  - Elliptic curves around a Bedrock application: the group law, ECDH, ECDSA, and the ECC keys that KMS
    offers for signing and key agreement.
* - {doc}`module-2/04-improving-security-and-safety`
  - A raw Diffie-Hellman tool in front of a KMS key: the request path, the one-question bypass, and three fixes.
* - {doc}`module-2/04-improving-security-and-safety`
  - P-256 in 2026 and a Bedrock application: the seed traced to lrand48, what it does and does not show, and the
    range, twin, and format checks for KMS ECDSA signatures.
* - {doc}`module-2/04-improving-security-and-safety`
  - Envelope encryption around Bedrock: GenerateDataKey and local AES-GCM, Decrypt with a matching context, the
    key hierarchy inside the KMS HSMs, and envelopes for multi-tenant chat transcripts.
* - {doc}`module-2/04-improving-security-and-safety`
  - Three hash lessons for a Bedrock application: commit to an evaluation set, KMS
    rotation is not forward security, and a shared prompt cache can leak through timing.
* - {doc}`module-2/04-improving-security-and-safety`
  - Four places to look at a Bedrock call: the network path, a firewall with TLS inspection, CloudTrail
    tlsDetails, and model invocation logging.
* - {doc}`module-2/04-improving-security-and-safety`
  - KEM/DEM around a Bedrock application: HPKE, ML-KEM keys in KMS with Encapsulate and Decapsulate, and
    hybrid post-quantum TLS recorded in CloudTrail.
* - {doc}`module-2/04-improving-security-and-safety`
  - AI-found lattice results and a Bedrock application: the CIRG review, the government and NIST statements, and
    the AWS steps that follow.
* - {doc}`module-2/04-improving-security-and-safety`
  - The SIKE break seen from AWS: early hybrid TLS in KMS, the 2022 attack, what the hybrid saved, and the steps
    for a Bedrock application.
* - {doc}`module-2/04-improving-security-and-safety`
  - The Crypto Wars and a Bedrock application: export limits, key escrow, FREAK and Logjam, Salt Typhoon, and two
    lessons for TLS clients and KMS key policies.
* - {doc}`module-2/04-improving-security-and-safety`
  - DNS for a Bedrock application: a forged answer meets TLS, the chain of trust of a
    Route 53 signed zone, and four ways to prove that a name does not exist.
* - {doc}`module-2/04-improving-security-and-safety`
  - CPU TEEs and GPU confidential computing: where the trusted boundary ends, attestation before a key
    is released, a control for each data state, and the costs and limits.
* - {doc}`module-2/04-improving-security-and-safety`
  - Recording the accelerator stack for the GPU nodes you run beside Bedrock: toolkit escapes, GPU memory attacks,
    and unknown fields as findings.
* - {doc}`module-2/04-improving-security-and-safety`
  - Gas fire suppression: early detection, the pre-discharge alarm and time delay, a sealed room that holds the
    agent, and the hazards to people and drives.
* - {doc}`module-2/04-improving-security-and-safety`
  - Retained prompts and human abuse review: how long, who reviews, whether you can be exempt, and what four
    providers state.
* - {doc}`module-2/04-improving-security-and-safety`
  - Crypto-shredding Bedrock data with a customer managed key, and how it fails.
* - {doc}`module-2/04-improving-security-and-safety`
  - Tag, encrypt, archive, or delete: how long a deleted record lingers in S3 versions, knowledge base vectors,
    invocation logs, and backups, and where compelled decryption applies.
* - {doc}`module-2/04-improving-security-and-safety`
  - An AI scribe on Bedrock across Germany and the United States: the HIPAA,
    GDPR, and PCI DSS controls it needs together.
* - {doc}`module-2/04-improving-security-and-safety`
  - An AI claims vendor on Bedrock: the BAA chain, a gate before PHI, and a
    minimum necessary prompt.
* - {doc}`module-2/04-improving-security-and-safety`
  - De-identifying a clinical record with HIPAA Safe Harbor before it reaches a
    Bedrock model.
* - {doc}`module-2/04-improving-security-and-safety`
  - A lender's Bedrock assistant under the GLBA Safeguards Rule: invocation logs, encryption keys, and the
    FTC notice within 30 days.
* - {doc}`module-2/04-improving-security-and-safety`
  - Four privacy laws, CCPA, COPPA, BIPA, and GLBA, as one gate in front of a Bedrock model.
* - {doc}`module-2/04-improving-security-and-safety`
  - Before a table reaches Bedrock: a 3-anonymous release, four attacks, and what
    l-diversity and t-closeness check.
* - {doc}`module-2/04-improving-security-and-safety`
  - Pseudonymizing emails with a KMS HMAC key before Bedrock, and differential
    privacy for counts shared with a partner.
* - {doc}`module-2/04-improving-security-and-safety`
  - The label of a training file in Amazon S3: the data owner sets it, and the training role reads only Internal.
* - {doc}`module-2/04-improving-security-and-safety`
  - Data around a Bedrock application: clean first, inferred traits, personalized prices, health data
    outside HIPAA, and finding sensitive data with Macie.
* - {doc}`module-2/04-improving-security-and-safety`
  - Which tool sees what around a Bedrock application: DSPM, CASB, SSPM, CSPM, and DLP on the browser path, the
    model's path, the connector, and the data stores.
* - {doc}`module-2/04-improving-security-and-safety`
  - Federating one slice of a network: SplitML's input side against MergeML's head,
    the feature and label channels, single-key against all-key decryption, and CKKS depth.
* - {doc}`module-2/04-improving-security-and-safety`
  - Before you trust a federated head: data partitions and traffic, collusion and public
    weights, local against global accuracy, and the cost of polynomial ReLU.
* - {doc}`module-2/04-improving-security-and-safety`
  - CKKS next to a Bedrock agent: encoding, encryption, multiplication, relinearization, and rescaling, and
    a private scoring flow in which only the client decrypts.
* - {doc}`module-2/04-improving-security-and-safety`
  - Terraform, Docker Compose, and Prometheus around a Bedrock application, and
    the main security risk at each layer.
* - {doc}`module-2/04-improving-security-and-safety`
  - Linting a Bedrock application: formatters, linters, security and infrastructure
    linters, where each runs, and the risks of the linters themselves.
* - {doc}`module-2/04-improving-security-and-safety`
  - Tags in a Bedrock application: pinning actions and images, and tagging inference
    profiles for cost and access.
* - {doc}`module-2/04-improving-security-and-safety`
  - AI in a Bedrock team's workflow: assistants draft, tools verify, people approve, and AppConfig rolls back
    on a guardrail alarm.
* - {doc}`module-2/04-improving-security-and-safety`
  - Penetration testing your own Bedrock application from Kali or Parrot: rules of engagement, what to
    test, what the AWS policy forbids, and the evidence to keep.
* - {doc}`module-2/04-improving-security-and-safety`
  - Inside PyRIT, pointed at a Bedrock application: seeds, attacks, converters, a custom Converse target,
    scorers, memory, front ends, and the Crescendo and Skeleton Key attacks.
* - {doc}`module-2/04-improving-security-and-safety`
  - When the attacker is an agent: ARTEX against a Bedrock application, on stolen keys, and past prompt
    controls, with rate limits sized to its bursts.
* - {doc}`module-2/04-improving-security-and-safety`
  - The practice loop on your own Bedrock application: attack within the AWS policy, detect in the logs, fix the
    class outside the model, and retest.
* - {doc}`module-2/04-improving-security-and-safety`
  - Assurance that holds up on Bedrock: garak beside PyRIT, seeded review cases, load-time checks, a living threat
    model, and resold keys.
* - {doc}`module-2/04-improving-security-and-safety`
  - Eight career readiness competencies and the Bedrock work that shows each, with employer ratings of
    importance and of new graduates' proficiency.
* - {doc}`module-2/04-improving-security-and-safety`
  - Running a Bedrock application day to day: a logging policy, change types, routing by incident category,
    and a staged return.
* - {doc}`module-2/04-improving-security-and-safety`
  - Tamper-evident logs for a Bedrock application: the CloudTrail digest chain, and
    Certificate Transparency for the application's domain.
* - {doc}`module-2/04-improving-security-and-safety`
  - Audit records from a device over three paths, sent one by one or as mixtures, and what a rateless
    code does and does not answer.
* - {doc}`module-2/04-improving-security-and-safety`
  - A vulnerability register sorted by CVSS versus an exposure register ranked by
    reachable risk, for a Bedrock application.
* - {doc}`module-2/04-improving-security-and-safety`
  - Behavior analytics for Bedrock identities, from CloudTrail data events to
    GuardDuty AI Protection findings.
* - {doc}`module-2/04-improving-security-and-safety`
  - Inside EternalBlue and the same exposure in an AWS account: the size bug, the safe MS17-010 check, SMBv1
    defaults, and security group rules that reach port 445.
* - {doc}`module-2/04-improving-security-and-safety`
  - Hijacked AI capacity: an exposed Ray cluster and a stolen key, signals that disagree, what to
    investigate, and the fixes.
* - {doc}`module-2/04-improving-security-and-safety`
  - Vulnerability numbers around Bedrock: one CVE record with two scores, the CVSS 3.1 formula, EPSS, KEV, and
    LEV, and a ranking of Amazon Inspector findings for agent tools.
* - {doc}`module-2/04-improving-security-and-safety`
  - CVSS, EPSS, KEV, and SSVC together: eight KEV entries, the KEV catalog of December 3, 2026,
    and CISA's SSVC tree as a table of 36 leaves.
* - {doc}`module-2/04-improving-security-and-safety`
  - How fast findings get fixed: counts versus speed, three measures per priority, a closed-only
    MTTR that misleads, and field data.
* - {doc}`module-2/04-improving-security-and-safety`
  - STIX 2.1 and TAXII 2.1 around Bedrock: a bundle as a graph, an indicator, TAXII paging, and a checked
    pipeline that extracts indicators from reports with structured outputs.
* - {doc}`module-2/04-improving-security-and-safety`
  - An emergency patch for the server in front of Bedrock: NemesIIS, the December 10 out-of-band IIS update,
    and the instance role a stolen session could use.
* - {doc}`module-2/04-improving-security-and-safety`
  - AI-assisted attacks on benefits portals: Maryland's BEACON outage mapped to CSF 2.0, and what a Bedrock claims
    assistant must not do alone.
* - {doc}`module-2/04-improving-security-and-safety`
  - Playbooks and tabletop exercises for an incident in a Bedrock application: a CACAO 2.0 workflow, validation,
    the HSEEP ladder, injects, scoring, and AI-specific steps.
* - {doc}`module-2/04-improving-security-and-safety`
  - The five security roles, IPS, EDR, UEBA, SIEM, and SOAR, on AWS, and a playbook that picks the action by the
    credential and asks before it cuts off production.
* - {doc}`module-2/04-improving-security-and-safety`
  - Four scoping questions after a poisoned knowledge base, the AWS record that answers each one, and when to close.
* - {doc}`module-2/04-improving-security-and-safety`
  - Recovering from an AI incident: freezing a compromised pipeline, one timeline in UTC, retention older than
    the poison, and a known-good model and knowledge base.
* - {doc}`module-2/04-improving-security-and-safety`
  - Five whys and a fishbone for a Bedrock incident in which an assistant leaked
    another user's order.
* - {doc}`module-2/04-improving-security-and-safety`
  - An incident summary checked claim by claim: names, events, and wording about AI may not be stronger than the reviewed source.
* - {doc}`module-2/04-improving-security-and-safety`
  - A percentage with a right number and a wrong conclusion, the five facts code asks for, and the answer that goes out.
* - {doc}`module-2/04-improving-security-and-safety`
  - Concentration risk: four processes on one model, and the same processes behind
    the Converse API with a tested fallback.
* - {doc}`module-2/04-improving-security-and-safety`
  - Chaos testing a Bedrock application: FIS Lambda actions for the tools, a chaos flag for the model and the
    knowledge base, and stop conditions on task success.
* - {doc}`module-2/04-improving-security-and-safety`
  - Certificate, attestation, or guidance: ISO/IEC 42001, ISO/IEC 27701, SOC 2, and ISO/IEC
    23894, and the assurance evidence AWS publishes for Amazon Bedrock.
* - {doc}`module-2/04-improving-security-and-safety`
  - How the reports are made: a SOC 2 Type 1 or Type 2 examination, CSA STAR for AI Level 1 and Level 2, and the
    AWS evidence behind Amazon Bedrock.
* - {doc}`module-2/04-improving-security-and-safety`
  - Four claims about a Bedrock application, the record that proves each one, and three traps.
* - {doc}`module-2/04-improving-security-and-safety`
  - Model card versus system card for a Bedrock application.
* - {doc}`module-2/04-improving-security-and-safety`
  - The security poverty line and a small team's Bedrock application: four forces, fixed costs, coping moves, and
    the gaps that need time rather than money.
* - {doc}`module-2/04-improving-security-and-safety`
  - Fourth parties around a Bedrock application: what your customers see behind you,
    where request data goes, shared dependencies, and the controls.
* - {doc}`module-2/04-improving-security-and-safety`
  - FAIR-AIR for a Bedrock application: one loss scenario, a simulated year, and two controls compared.
* - {doc}`module-2/04-improving-security-and-safety`
  - Risk treatments for a Bedrock application: names across frameworks, simulated costs, how a
    policy splits a large loss, and the duties that stay with the organization.
* - {doc}`module-2/04-improving-security-and-safety`
  - An ADR for a Bedrock assistant: the model, the guardrail version, and the triggers to revisit.
* - {doc}`module-2/labs/Lab-3/lab3-robustness`
  - Robustness and guardrails architecture diagrams.
* - {doc}`module-2/labs/Lab-4/lab4b-watermarking`
  - Watermarking illustrations.
* - {doc}`module-2/labs-overview`
  - Retail bot workflow and agent-flow diagrams used across the Module 2 labs.
```

## Module 3: Building Applications with Foundation Models

The Module 3 figures show how applications combine models with chains, agent loops, memory, retrieval, and tools.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`module-3/01-langchain-modules`
  - A LangChain chain written with LCEL, and the memory that carries context
    between calls.
* - {doc}`module-3/01-langchain-modules`
  - Strands Agents: a model, tools, and an agent loop.
* - {doc}`module-3/02-conversational-applications`
  - What belongs in the key of a response cache, and why a rollback has to clear the old answers.
* - {doc}`module-3/02-conversational-applications`
  - One chatbot turn with a response cache, conversation memory, and prompt
    caching.
* - {doc}`module-3/02-conversational-applications`
  - A free serverless backend, a Lambda Function URL in front of a DynamoDB
    table.
* - {doc}`module-3/03-retrieval-augmented-generation`
  - Fine-tuning versus retrieval-augmented generation.
* - {doc}`module-3/03-retrieval-augmented-generation`
  - The RAG workflow, from indexing documents to generating a grounded answer.
* - {doc}`module-3/03-retrieval-augmented-generation`
  - Inside the vector store: what it does, HNSW, hybrid search, and why embeddings
    need the documents' protection.
* - {doc}`module-3/03-retrieval-augmented-generation`
  - Keeping tenants apart in Bedrock Knowledge Bases: pool, bridge, and silo, with the identity they rest on and
    the tests, logs, and offboarding every pattern needs.
* - {doc}`module-3/03-retrieval-augmented-generation`
  - One RAG request and the four records it leaves: only the retrieval event shows
    who got which documents, and under what filter.
* - {doc}`module-3/03-retrieval-augmented-generation`
  - Embedding calls on two Bedrock endpoints: which log shows them, and three questions for every caller.
* - {doc}`module-3/03-retrieval-augmented-generation`
  - One question with several right answers, filtered by country, issuer, and date before the model sees it.
* - {doc}`module-3/03-retrieval-augmented-generation`
  - A question that needs a count: the model extracts records with their sentences, and code checks and counts them.
* - {doc}`module-3/03-retrieval-augmented-generation`
  - A model proposes links between incidents: it has to name the shared clue, and code checks it in both records.
* - {doc}`module-3/04-agents`
  - The ReAct loop of reasoning, acting, and observing.
* - {doc}`module-3/04-agents`
  - The tool loop of the Bedrock Converse API.
* - {doc}`module-3/04-agents`
  - C++ name mangling, the names GCC, Clang, and MSVC emit, how an Itanium name
    reads, and recovering signatures from a stripped library with c++filt.
* - {doc}`module-3/04-agents`
  - Which demangler a Bedrock agent's tool should pick: one class through MSVC-style and MinGW toolchains, the PE
    header, decorated names, the this register, and two vtable layouts.
* - {doc}`module-3/04-agents`
  - Date limits on the calendar, from Y2K to two-digit certificate years in 2050, and the data formats that set
    them.
* - {doc}`module-3/04-agents`
  - The path of a tool call: what strict tool use covers, four gaps behind it, and one gate that parses once and seals.
* - {doc}`module-3/04-agents`
  - A reverse-engineering tool server such as REA behind a Bedrock agent: untrusted results, a gate in code, the
    data terms, and isolation.
* - {doc}`module-3/04-agents`
  - What an agent's browser says about itself: User-Agent tokens, the engine underneath, and a signed identity
    verified by AWS WAF Bot Control.
* - {doc}`module-3/04-agents`
  - An isolated browser for a Bedrock agent: why blocklists and endpoint detection leave a gap, what a microVM session keeps out,
    and what still gets through, including injected instructions, saved profiles, and proxy routes.
* - {doc}`module-3/04-agents`
  - A circuit breaker around a Bedrock agent's tool: closed, open, half-open, and one safe state with the
    kill switch.
* - {doc}`module-3/04-agents`
  - Metering Converse usage per task to catch a runaway loop that stays under every
    limit.
* - {doc}`module-3/04-agents`
  - Controls you can use during an incident: a feature flag to switch a capability off, limits on every run,
    and oversight that can act.
* - {doc}`module-3/04-agents`
  - Separating an agent that proposes a payment from the service that approves
    it.
* - {doc}`module-3/04-agents`
  - An approval that the payment function can verify with AWS KMS, so that a changed table cannot release money.
* - {doc}`module-3/04-agents`
  - A velocity limit in front of a payment tool: one conditional update, a stop, and 111 payments in 17 minutes.
* - {doc}`module-3/04-agents`
  - Four authorities of an agent application, the action that ends each one, and why the order matters.
* - {doc}`module-3/04-agents`
  - Review combinations, not items: five approved grants add up to read and
    exfiltrate.
* - {doc}`module-3/04-agents`
  - The OWASP Top 10 for Agentic Applications mapped to a Bedrock agent's controls: six covered, four gaps.
* - {doc}`module-3/04-agents`
  - Four tests for a Bedrock agent: golden prompts, fuzzed action group events,
    a spike above the quota, and long sessions that resend their history.
* - {doc}`module-3/04-agents`
  - Graduated autonomy for an agent: shadow mode, in the loop, on the loop, and in command,
    with shadow evidence, reviewer time, and sampled review.
* - {doc}`module-3/04-agents`
  - How a seccomp profile filters the system calls of a model or tool server,
    and who sets the filter on AWS.
* - {doc}`module-3/04-agents`
  - Confining an AgentCore Code Interpreter session: network mode, execution role, planted calls, and the
    AI exposure register row.
* - {doc}`module-3/04-agents`
  - Four places agent and tool code can run on AWS, and the kernel an attacker
    must break in each.
* - {doc}`module-3/04-agents`
  - Inside gVisor on an EKS node: runsc, systrap, the Sentry, the Gofer with
    LISAFS and directfs, Falco trace points, and Copy Fail.
* - {doc}`module-3/04-agents`
  - Type 1 and Type 2 hypervisors, the Nitro Hypervisor, Firecracker, and
    AgentCore microVMs under a Bedrock application, and where escapes happen.
* - {doc}`module-3/04-agents`
  - QEMU's three uses beside the microVMs under a Bedrock agent: TCG, user mode, and KVM, the device
    model, least privilege and QMP, and why emulation is not isolation.
* - {doc}`module-3/04-agents`
  - From a container image on your computer to AWS: virtual machine, LXC, Docker, Kubernetes, and who patches the
    kernel.
* - {doc}`module-3/04-agents`
  - How EC2 servers beside Bedrock boot under UEFI with Secure Boot and NitroTPM,
    and what the legacy BIOS default leaves out.
* - {doc}`module-3/04-agents`
  - The identity security posture management loop for a Bedrock account, and
    where ISPM fits beside IGA, ITDR, and AI-SPM.
* - {doc}`module-3/04-agents`
  - Trust nothing by position around a Bedrock agent: attention, assume breach, scoped agents, ABAC tags,
    and a record per identity.
* - {doc}`module-3/04-agents`
  - Syncing Bedrock agents into Microsoft Agent 365: the E5 and E7 license stack, the read-only
    access key, its permissions, and the delete actions to withhold.
* - {doc}`module-3/04-agents`
  - Keeping secrets out of an agent's reach: brokered credentials, runtime injection, revoking every
    credential type, and erasing every copy.
* - {doc}`module-3/05-multimodal-applications`
  - A multimodal agent that looks at a photo, retrieves the manual, and walks
    the user through a fix.
* - {doc}`module-3/labs/Lab-1/lab1-langchain_modules`
  - LangChain module and chain diagrams.
* - {doc}`module-3/labs/Lab-2/lab2-chatbots`
  - Chatbot component diagram.
* - {doc}`module-3/labs/Lab-3/lab3a-retrieval_augmented_generation`
  - RAG architecture diagrams.
* - {doc}`module-3/labs/Lab-4/lab4_agents`
  - Agent-with-tools workflow diagram.
* - {doc}`module-3/labs/Lab-5/lab5a-personalization`
  - Multimodal application illustrations (personalization, product images,
    document pages).
```

## AG Module 1: Agentic AI Essentials

The figures of AG Module 1 follow an agent from the steps it repeats, through the controls that keep it responsible, to the patterns and protocol that connect several agents and many tools.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`agentic-1/01-from-llms-to-agents`
  - How an AI agent works: five steps from request to result.
* - {doc}`agentic-1/02-responsible-agents-and-evaluation`
  - Responsible agents: risks, autonomy, human checkpoints, and evaluation.
* - {doc}`agentic-1/03-orchestration-mcp-and-landscape`
  - Orchestration patterns, MCP, and where agents run.
```

## AG Module 2: Agentic AI Applications

The figures of AG Module 2 follow an agent from how it reasons and plans, through how it is built, to how it is defended and evaluated.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`agentic-2/01-reasoning-and-planning`
  - Reasoning and planning: from fast answers to deliberate plans.
* - {doc}`agentic-2/02-building-agents`
  - Building an agent: session, memory, flow, tools, and framework.
* - {doc}`agentic-2/03-responsible-agents`
  - Building agents responsibly: failures, attack vectors, and SHIELD.
* - {doc}`agentic-2/04-evaluating-agents`
  - Evaluating agents: datasets, evaluators, traces, and online checks.
```

## AG Module 3: Multi-Agent Collaboration

The figures of AG Module 3 follow a system from the point where one agent is no longer enough, through its design, to running it responsibly.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`agentic-3/01-from-one-agent-to-many`
  - From one agent to many: when context becomes the bottleneck.
* - {doc}`agentic-3/02-designing-multi-agent-systems`
  - Designing a multi-agent system: roles, patterns, context, and decisions.
* - {doc}`agentic-3/03-running-multi-agent-systems`
  - A message between two agents on AWS: SQS, SenderId, a KMS code, and what each control proves.
* - {doc}`agentic-3/03-running-multi-agent-systems`
  - A rule store that people write and agents can only read, and what to do with a rule that nobody wrote.
* - {doc}`agentic-3/03-running-multi-agent-systems`
  - Running multi-agent systems responsibly: limits, threats, evaluation, and deployment.
```

## AG Module 4: Agentic RAG

The figures of AG Module 4 trace the retrieval pipeline stage by stage, then show what an agent adds and how to measure it.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`agentic-4/01-rag-pipeline-in-depth`
  - The RAG pipeline in depth: parse, chunk, embed, index, and retrieve.
* - {doc}`agentic-4/02-agentic-rag-and-evaluation`
  - Agentic RAG: plan the retrieval, check the answer, and measure both.
```

## AG Module 5: Building with Agents

The figures of AG Module 5 follow software built with agents, from the tools and their risks to a specification that becomes a deployed service.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`agentic-5/01-coding-agents-and-agentops`
  - Coding agents and AgentOps: tools, architecture, maturity, and risk.
* - {doc}`agentic-5/02-spec-driven-development-and-deployment`
  - From spec to service: requirements, design, tasks, skills, and AgentCore Runtime.
```

## Appendix

The appendix figure compares the weights of three AI security exams.

```{list-table}
:header-rows: 1
:widths: 20 80

* - Location
  - Figure
* - {doc}`appendix-ai-security-exams`
  - Three AI security exams by domain weight, and the module of this book that
    serves each domain.
```

```{admonition} Note
:class: note
Additional generated images and intermediate diagrams appear within individual lab
notebooks as you run them. The diagrams in the chapters are drawn as SVG so they
render cleanly on every device, and most of them build step by step, with numbered
badges that match the order of the steps; press Replay build under a figure to
watch it again.
```

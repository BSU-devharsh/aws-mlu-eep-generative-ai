---
title: "Module 3 Labs"
---

# Module 3 Labs: Building applications

These notebooks build complete generative-AI applications on Amazon Bedrock. The first set uses LangChain, as the
chapters do. The course's current release rebuilt its chat, RAG, and agent labs on the Strands Agents SDK and updated the
others, so the second set, in
{ref}`Table 3.7 <tbl-3-labs-strands>`, gives those Strands editions. Read each chapter first, then work the
corresponding lab in either set.

{ref}`Table 3.6 <tbl-3-labs>` lists each lab, its notebook, and the chapter it connects to.

```{list-table} Table 3.6: The Module 3 labs and the chapters they connect to
:header-rows: 1
:widths: 12 46 42
:name: tbl-3-labs

* - Lab
  - Notebook
  - Connects to
* - 1
  - {doc}`labs/Lab-1/lab1-langchain_modules`
  - Ch. 1: LangChain modules, chains, and memory.
* - 2
  - {doc}`labs/Lab-2/lab2-chatbots`
  - Ch. 2: building interactive chatbots.
* - 3a
  - {doc}`labs/Lab-3/lab3a-retrieval_augmented_generation`
  - Ch. 3: retrieval-augmented generation.
* - 3b
  - {doc}`labs/Lab-3/lab3b-multimodal_rag`
  - Ch. 3: multimodal RAG.
* - 4
  - {doc}`labs/Lab-4/lab4_agents`
  - Ch. 4: building agents with tools.
* - 5a
  - {doc}`labs/Lab-5/lab5a-personalization`
  - Ch. 5: personalization.
* - 5b
  - {doc}`labs/Lab-5/lab5b-troubleshooting`
  - Ch. 5: troubleshooting techniques.
* - 5c
  - {doc}`labs/Lab-5/lab5c-multimodal_agents`
  - Ch. 5: multimodal agents.
```

## The Strands editions

{ref}`Table 3.7 <tbl-3-labs-strands>` lists the course's current editions of the same labs, built with Strands Agents
where they use a framework, and with Amazon Nova models on Amazon Bedrock. {ref}`bk-strands-agents` introduces the SDK. These notebooks pin
`strands-agents==1.63.0`, `strands-agents-tools==0.8.12`, `langchain==1.3.9`, and `langchain-aws==1.4.1` in their own
`requirements.txt`, while the LangChain set above pins `langchain==0.3.19`, so install each set in its own environment.

```{list-table} Table 3.7: The Strands editions of the Module 3 labs
:header-rows: 1
:widths: 12 46 42
:name: tbl-3-labs-strands

* - Lab
  - Notebook
  - What changes from the LangChain edition
* - 1
  - {doc}`labs/strands/Lab-1/lab1-strands_modules`
  - Prompt templates as strings, structured output with Pydantic, and chains as Python functions that call an agent.
* - 2
  - {doc}`labs/strands/Lab-2/lab2-chatbots`
  - Chat history in `agent.messages`, with conversation managers in place of LangChain memory classes.
* - 3a
  - {doc}`labs/strands/Lab-3/lab3a-retrieval_augmented_generation`
  - LangChain loaders, splitters, and vector stores for retrieval, with a Strands agent for generation.
* - 3b
  - {doc}`labs/strands/Lab-3/lab3b-multimodal_rag`
  - The same multimodal RAG workflow with the current helper code; it calls Amazon Bedrock directly, without an
    agent framework.
* - 4
  - {doc}`labs/strands/Lab-4/lab4_agents`
  - Tools made with `@tool`, plus `file_read` and `python_repl` from `strands-agents-tools`.
* - 5a
  - {doc}`labs/strands/Lab-5/lab5a-personalization`
  - The same personalization lab with the current helper code; it calls Amazon Bedrock directly.
* - 5b
  - {doc}`labs/strands/Lab-5/lab5b-troubleshooting`
  - Troubleshooting a multimodal RAG workflow that uses Amazon Nova Multimodal Embeddings, with direct Bedrock calls.
* - 5c
  - {doc}`labs/strands/Lab-5/lab5c-multimodal_agents`
  - Multimodal agents whose tools generate images and retrieve documents.
```

```{admonition} Running Lab 4's code tools safely
:class: warning
Lab 4's `python_repl` tool runs Python code that the model writes, and `file_read` reads files from the notebook's
machine. Run the lab in an isolated environment, such as a SageMaker AI notebook with a narrowly scoped role, not on a
laptop or server that holds other credentials or data.
```

```{admonition} Expected error: AccessDeniedException (a policy refused the call)
:class: warning
Some lab cells may display an error like:

    AccessDeniedException: An error occurred (AccessDeniedException) when calling
    the InvokeModel operation: Model access is denied due to IAM user or service
    role is not authorized to perform the required AWS Marketplace actions
    (aws-marketplace:ViewSubscriptions, aws-marketplace:Subscribe) to enable
    access to this model.

This is **not a bug in the lab code**. Since October 15, 2025, Amazon Bedrock
enables serverless foundation models by default in commercial AWS Regions and has
retired the console's **Model access** page, so there is no access request to
submit there. The error means a prerequisite for the call is missing. Your role
needs `bedrock:InvokeModel` for the model or inference profile. For a
third-party model sold through AWS Marketplace, the first call in an account
starts a subscription, which needs the `aws-marketplace:Subscribe`,
`aws-marketplace:ViewSubscriptions`, and `aws-marketplace:Unsubscribe`
permissions and a valid payment method; the subscription can take up to 15
minutes. Anthropic models earlier than Claude Opus 4.7 also need a one-time use
case form, which you reach by opening the model from the **Model catalog** in
the Bedrock console. A service control policy in your organization can also deny
the call, and the error message says which kind of policy refused it. Fix the
cause and re-run the cell. The exact requirements vary by model, Region, and
account, so see [Request access to models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html).
```

```{admonition} Running the labs
:class: warning
These notebooks call live Amazon Bedrock endpoints and are rendered here for
reading rather than executed during the book build. Run them in an environment
with AWS credentials and Bedrock model access (for example Amazon SageMaker with
the `conda_python3` kernel), installing each lab's `requirements.txt`.
```

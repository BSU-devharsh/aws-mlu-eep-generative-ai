---
title: "Module 3 Labs"
---

# Module 3 Labs: Building applications

These notebooks build complete generative-AI applications on Amazon Bedrock with
LangChain. Read each chapter first, then work the corresponding lab.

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

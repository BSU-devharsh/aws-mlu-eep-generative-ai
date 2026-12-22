---
title: "Module 1 Labs"
---

# Module 1 Labs: Hands-on with Amazon Bedrock

The chapters in this module build the concepts; the labs turn them into working
code on Amazon Bedrock. The notebooks below are the original AWS Machine Learning
University lab notebooks, included here so you can read the code alongside the
theory. Each maps to a lesson you have just studied, as {ref}`Table 1.14 <tbl-1-labs>` shows.

```{list-table} Table 1.14: Module 1 labs and the lessons they connect to
:header-rows: 1
:widths: 14 40 46
:name: tbl-1-labs

* - Lab
  - Notebook
  - Connects to
* - 2a
  - {doc}`labs/Lab-2/lab2a-introduction-to-amazon-bedrock`
  - Ch. 1-2: calling Bedrock foundation models with Boto3.
* - 2b
  - {doc}`labs/Lab-2/lab2b-chat_amazon_bedrock`
  - Ch. 2: a simple conversational application on a decoder-only model.
* - 3
  - {doc}`labs/Lab-3/lab3-prompt-engineering`
  - Ch. 3: standard prompt-engineering techniques and inference parameters.
* - 4a
  - {doc}`labs/Lab-4/lab4a-Self-consistency`
  - Ch. 4: the self-consistency technique.
* - 4b
  - {doc}`labs/Lab-4/lab4b-Tree-of-Thought`
  - Ch. 4: the tree-of-thought technique.
* - 5
  - {doc}`labs/Lab-5/Lab5-Multimodal`
  - Ch. 5: multimodal prompting with images and text.
```

```{admonition} The course's current edition of Lab 2b
:class: note
The course's current release rewrote Lab 2b with the Strands Agents SDK and Amazon Nova Micro, so the book adds that
edition, {doc}`labs/strands/Lab-2/lab2b-chat_amazon_bedrock`, beside the one above; Module 3's
{ref}`bk-strands-agents` introduces Strands. Its `requirements.txt` adds `strands-agents==1.63.0`. The course's other
Module 1 labs changed only in small ways, such as formatting prompts with Python strings instead of LangChain's
`PromptTemplate`, so the book keeps its editions of them.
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
These notebooks call **live Amazon Bedrock endpoints**, so they are rendered here
for reading but are **not executed** during the book build. To run them, open the
notebook in an environment with AWS credentials and Bedrock model access enabled,
ideally Amazon SageMaker with the `conda_python3` kernel, and install the
packages listed in the labs' `requirements.txt`. Lab 1 is a console walkthrough;
follow it directly in the Amazon Bedrock console.
```

```{admonition} A note on the utilities
:class: note
Several notebooks import helpers from a local `mlu_utils` package (quiz widgets,
prompt helpers, and images). That folder ships alongside the notebooks in this
book so the imports and figures resolve correctly when you open them.
```

Work through the labs in order, reading each lesson's chapter first. When you
finish Lab 5, you will have invoked Bedrock models programmatically, engineered
and tuned prompts, implemented two advanced reasoning techniques, and prompted a
multimodal model, the practical foundation for Modules 2 and 3.

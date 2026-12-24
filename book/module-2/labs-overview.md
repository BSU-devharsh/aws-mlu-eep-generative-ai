---
title: "Module 2 Labs"
---

# Module 2 Labs: Responsible AI in practice

These notebooks implement the responsible-AI techniques from Module 2 on Amazon
Bedrock. Read each chapter first, then work the lab; {ref}`Table 2.20 <tbl-2-labs>` shows which lesson each lab connects to.

```{list-table} Table 2.20: Module 2 labs and the lessons they connect to
:header-rows: 1
:widths: 14 44 42
:name: tbl-2-labs

* - Lab
  - Notebook
  - Connects to
* - 2
  - {doc}`labs/Lab-2/lab2-data_protection`
  - Ch. 3: privacy and security, protecting sensitive data.
* - 3
  - {doc}`labs/Lab-3/lab3-robustness`
  - Ch. 3: implementing robustness against noisy and adversarial inputs.
* - 4b
  - {doc}`labs/Lab-4/lab4b-watermarking`
  - Ch. 4: watermarking AI-generated text.
* - 4c
  - {doc}`labs/Lab-4/lab4c-debiasing`
  - Ch. 4: debiasing model outputs.
```

```{admonition} The course's current editions of Labs 3 and 4c
:class: note
The course's current release rewrote Labs 3 and 4c around the Strands Agents SDK: Lab 3 compares a Strands agent with
and without an Amazon Bedrock guardrail, and Lab 4c debiases outputs with a Strands agent and a system prompt. The book
adds those editions, {doc}`labs/strands/Lab-3/lab3-robustness` and {doc}`labs/strands/Lab-4/lab4c-debiasing`, beside the
ones above; Module 3's {ref}`bk-strands-agents` introduces Strands. The course's Lab 2 now loads its review data with
the generic JSON loader of `datasets` 5.1.0, because version 4.0.0 removed support for dataset loading scripts
([datasets 4.0.0 release notes](https://github.com/huggingface/datasets/releases/tag/4.0.0)); the book's edition pins
`datasets==3.6.0`, from the 3.x line that still supported them.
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
The notebooks call live Amazon Bedrock endpoints and are rendered here for reading
rather than executed during the book build. Run them in an environment with AWS
credentials and Bedrock model access (for example Amazon SageMaker with the
`conda_python3` kernel), installing the packages in the lab's `requirements.txt`.
Lesson 1 (Evaluating LLMs) has no lab; explore Bedrock's model evaluation feature
in the console instead.
```

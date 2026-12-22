---
title: "AG Module 5 Labs"
---

# AG Module 5 Labs

Module 5 has two guided labs and two code labs. {ref}`Table AG5.2 <tbl-ag5-labs>` lists them. The code labs are the
course's notebooks, copied with the `skills/` folder, the `agent_app/` entrypoint and its requirements, the
`Dockerfile`, and images. The guided labs are PDF files in the course repository
([course repository](https://github.com/aws-mlu/aws-mlu-eep-agentic-ai)).

```{list-table} Table AG5.2: AG Module 5 labs
:header-rows: 1
:widths: 8 34 58
:name: tbl-ag5-labs

* - Lab
  - Notebook or guide
  - What it covers
* - 5.1
  - AWS-MLU-M5-L5.1-Lab_Guide (PDF)
  - Use Amazon Quick Apps to build an AgentOps maturity self-assessment app based on the Well-Architected Agentic AI
    Lens.
* - 5.2
  - AWS-MLU-M5-L5.2-Lab_Guide (PDF)
  - Use Kiro's spec mode to build and validate a local RAG chatbot with a FAISS vector store, SQLite conversation memory,
    and Amazon Bedrock.
* - 5.3
  - {doc}`labs/lab1-agent-skills`
  - Define tools, inspect the returns and troubleshooting skills, load them with the `AgentSkills` plugin, see which
    skill each question activates, and add a skill at run time with the `Skill` class.
* - 5.4
  - {doc}`labs/lab2-agentcore_sagemaker_lab`
  - Write a Strands agent entrypoint, test it locally, configure and launch it on AgentCore Runtime with the starter
    toolkit, invoke it with `boto3`, and clean up.
```

## Notes on running the labs

- **File names.** The notebooks are named lab1 and lab2, while the lesson calls them Labs 5.3 and 5.4; this book uses
  the lesson's numbers.
- **Models.** Lab 5.3 uses Amazon Nova Lite (`us.amazon.nova-lite-v1:0`) and Lab 5.4 uses Claude Haiku 4.5 through a
  global cross-Region inference profile. Confirm access to both in your account and Region.
- **A generated file left in the course repository.** The course repository also contains a `.bedrock_agentcore.yaml`
  file that the starter toolkit wrote during one author's own deployment, with that deployment's account, role, and
  runtime identifiers and a local file path. This book does not copy it. If you clone the course repository, delete
  that file before you run `configure`, so the toolkit writes settings for your own account, and keep the toolkit's
  generated file out of any repository you publish.
- **Region.** The `Dockerfile` sets `AWS_REGION` and `AWS_DEFAULT_REGION` to `us-west-2`; change both if you deploy
  elsewhere.
- **Clean up.** Lab 5.4 creates a runtime, an ECR repository, and IAM roles. Run its clean-up section, or they keep
  incurring charges and remain as access paths.

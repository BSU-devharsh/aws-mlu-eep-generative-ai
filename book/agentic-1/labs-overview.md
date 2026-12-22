---
title: "AG Module 1 Labs"
---

# AG Module 1 Labs

Module 1 of the course has no code. Its lab builds a chat agent in Amazon Quick, the code-free workspace introduced
in {doc}`03-orchestration-mcp-and-landscape`. The lab guide and four example outputs are PDF files in the course
repository, under *Module 1 - Agentic AI Essentials/Labs/code-free/Quick*
([course repository](https://github.com/aws-mlu/aws-mlu-eep-agentic-ai)); this page summarizes them so you can plan
the lab and connect it to the chapters. You need an Amazon Quick account from your instructor or administrator.
{ref}`Table AG1.2 <tbl-ag1-labs>` lists the lab materials.

```{list-table} Table AG1.2: AG Module 1 lab materials
:header-rows: 1
:widths: 30 70
:name: tbl-ag1-labs

* - File
  - What it covers
* - AWS-MLU-M1-Lab1.1-Quick hands-on guide
  - Lab 1.1: build a study planning chat agent in eleven steps, test it on four tasks, share it, and discuss.
* - Example output-task 1 to 4
  - The course's answers to the four test tasks from an agent whose space holds only the module's lesson slides.
* - MLU-EEP-Amazon Quick Workshop
  - A longer workshop in which Quick builds a study plan web app that extracts topics from a slide deck, searches
    for papers on each topic, and writes a week-by-week plan.
```

## Lab 1.1: a study planning agent

The guide builds the agent in four stages that match this module's ideas.

1. **Give the agent knowledge.** Create a **space**, a folder the agent can read, and upload a syllabus, lecture
   notes, and readings. The guide gives limits of 50 MB per file and 100 files per space.
2. **Create the agent.** Under *Chat Agents*, choose *Create chat agent*, describe the agent in one sentence, and let
   Quick generate a first draft.
3. **Write instructions.** The instructions are the agent's system prompt: encourage active learning such as
   self-testing and spaced repetition, consider exam dates and available time, and set the tone, output style, and
   length. This is the goal-oriented behavior of {doc}`01-from-llms-to-agents`, written down.
4. **Link the space and launch.** Under *Knowledge Sources*, link the space, then launch the agent and test it.

The four test tasks check different things: a three-day study plan for the module checks structure; a question about
when to use an agent checks that the answer comes from the uploaded slides; a question about memorizing vocabulary
checks general advice; and a request to summarize one section of the slides checks that the agent finds the right
part of a file. Compare your answers with the example outputs, and ask why they differ: different files in the space,
different instructions, and the variation between runs that {doc}`01-from-llms-to-agents` describes.

## What the troubleshooting section teaches

The guide's fixes are small lessons in agent design.

- **Generic answers that ignore your notes** mean the space is not linked or a file failed to upload: the agent has no
  knowledge source, so it falls back on what the model knows.
- **Off-topic answers** call for a boundary in the instructions, such as answering only study questions and
  redirecting the rest.
- **Answers that are too long** call for a length rule in the instructions.
- **An agent that forgets a past chat** is expected: the guide says Quick keeps conversations for 30 days, and a new
  chat keeps the instructions and knowledge but not the earlier conversation. That is the difference between an
  agent's configuration and its session memory.

## Evaluate it like an agent

Apply {doc}`02-responsible-agents-and-evaluation` to the lab. Write success criteria for each test task before you run
it. Run each task three times and note what changes. Count how often you had to rephrase a question, which is a
rough human intervention rate. Before you share the agent with classmates, check what the space contains: everyone who
can use the agent can ask about anything in the files it reads.

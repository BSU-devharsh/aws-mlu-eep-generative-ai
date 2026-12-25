---
title: "Chapter 1: Reasoning and Planning"
---

(bk-ag2-reasoning)=
# Chapter 1: Reasoning and Planning

An agent is only as good as its plan. This chapter follows the first lesson of the course's Agentic AI Applications
module: where language models fail at reasoning, the prompting techniques that help, the two main ways an agent
plans, how agents critique their own work, and the reasoning models trained to think before they answer.

## Why it matters

Every agent framework picks an execution technique for you or asks you to choose one. The choice sets how many model
calls a task takes, how the agent recovers when a step fails, and what it costs. {doc}`../module-1/04-advanced-prompting-techniques`
covers chain-of-thought, self-consistency, and tree of thoughts for single prompts, and {doc}`../module-3/04-agents`
covers ReAct with tools. This chapter compares the techniques as ways to run an agent.

## Where language models slip

Language models are trained to predict the next token. They are strong at pattern recognition and at drawing on
associations from training, and weaker where a task needs a rule applied exactly. The course gives two examples.

- **Probability shapes accuracy.** McCoy and colleagues tested GPT-3.5 and GPT-4 on eleven tasks and found accuracy
  tracks how probable the task and the output are. GPT-4 decoded a simple cipher correctly 51 percent of the time when
  the answer was a likely word sequence and 13 percent when it was not
  ([Embers of Autoregression, arXiv:2309.13638](https://arxiv.org/abs/2309.13638)). The shift cipher on the course's
  slide is one of those tasks: a shift of 13, common on the web as rot13, is decoded far more often than a shift of 12.
- **Arithmetic without the rule.** Yan and colleagues tested 12 models on adding two integers. The models scored 73.8
  to 99.8 percent on ordinary numbers, but at most 7.5 percent when the digits were replaced by symbols, and they gave
  different answers for A plus B and B plus A in up to 20 percent of cases
  ([EMNLP 2025](https://aclanthology.org/2025.emnlp-main.681/)).

The course frames the gap with Kahneman's two systems from *Thinking, Fast and Slow*: System 1 is fast, automatic,
and error-prone; System 2 is slow, deliberate, and more reliable. Use fast answers for common knowledge, simple
transformations, and conversation, and slow, step-by-step work for logic, arithmetic, code, and multi-step plans.
The speaker notes for that slide call System 1 slow; the slide's own cartoon, and Kahneman, call it fast.

## Prompting for reasoning

**Chain-of-thought (CoT) prompting** asks the model to write intermediate steps before the answer. Wei and colleagues
showed it with worked examples in the prompt, few-shot CoT, at NeurIPS 2022
([arXiv:2201.11903](https://arxiv.org/abs/2201.11903)). Their cafeteria example has 23 apples, uses 20, and buys 6:
the direct answer is wrong, and the step-by-step answer reaches 9. **Zero-shot CoT**, adding *Let's think step by
step* with no examples, comes from Kojima and colleagues, also NeurIPS 2022, not from Wei and colleagues as the
course's slide says. With InstructGPT, it raised accuracy on MultiArith from 17.7 to 78.7 percent and on GSM8K from
10.4 to 40.7 percent ([arXiv:2205.11916](https://arxiv.org/abs/2205.11916)).

## Two ways to plan: plan-and-execute and ReAct

**Plan-and-execute** writes the whole plan first, then runs it, and replans only after the plan fails. The course
cites Wang and colleagues' Plan-and-Solve prompting (ACL 2023) for the idea. **ReAct** (Yao and colleagues, ICLR
2023) interleaves the two: think, act, observe the result, and decide the next step
({doc}`../module-3/04-agents`). The course says ReAct is faster and uses fewer tokens and that plan-and-execute uses
more. That depends on the task. ReWOO, which plans all tool calls before seeing any results, reports five times better
token efficiency than interleaved reasoning on HotpotQA, because it does not resend the growing history at every step
([arXiv:2305.18323](https://arxiv.org/abs/2305.18323)). What ReAct buys is adaptation: it reacts to each result as it
arrives.

The snippet below runs both on a toy booking task, once with every seat open and once with the cheapest flight sold
out, counting model calls and tool calls.

```python
# Plan-and-execute versus ReAct on one toy booking task, counting model calls (each planning or next-step decision)
# and tool calls. Plan-and-execute plans once and runs the plan; it replans only after the plan fails. ReAct decides
# one step at a time from the latest observation. Run once with every seat available and once with the cheapest
# flight sold out. No model and no AWS calls: the "model" is a fixed policy, so the counts are exact.
FLIGHTS = [("UA 101", 289), ("DL 202", 312), ("AA 303", 420)]

def run(sold_out):
    def search():
        return sorted(FLIGHTS, key=lambda f: f[1])
    def book(code):
        return "sold out" if code in sold_out else f"booked {code}"

    # Plan-and-execute: one model call writes the whole plan; a failed plan costs a new plan and a full rerun.
    pe_model, pe_tools, skip = 0, 0, set()
    while True:
        pe_model += 1                                     # planner call
        options = search(); pe_tools += 1
        pick = next(c for c, _ in options if c not in skip)
        result = book(pick); pe_tools += 1
        if result.startswith("booked"):
            break
        skip.add(pick)

    # ReAct: one model call per step, each reading the latest observation.
    ra_model, ra_tools = 1, 1                             # think, then search
    options = search()
    for code, _ in options:
        ra_model += 1; ra_tools += 1                      # think, then book the next cheapest
        if book(code).startswith("booked"):
            break
    ra_model += 1                                         # final answer
    pe_model += 1
    return (pe_model, pe_tools), (ra_model, ra_tools)

for label, sold in [("all seats open", set()), ("UA 101 sold out", {"UA 101"})]:
    (pm, pt), (rm, rt) = run(sold)
    print(f"{label:16s} plan-and-execute: {pm} model, {pt} tool calls | ReAct: {rm} model, {rt} tool calls")
```

```text
all seats open   plan-and-execute: 2 model, 2 tool calls | ReAct: 3 model, 2 tool calls
UA 101 sold out  plan-and-execute: 3 model, 4 tool calls | ReAct: 4 model, 3 tool calls
```

Plan-and-execute needs fewer model calls in both runs, because it plans once. When the plan fails it pays in tool
calls, since it searches again before it books. ReAct spends one model call per step, but it sees the sold-out result
and moves straight to the next flight. Choose plan-and-execute when the steps are predictable and model calls are the
cost to save, and ReAct when results often change what to do next.

## Reflection

**Reflection** asks a model to critique a result and try again. In the course's diagram, a generator model produces
an answer and a reflector model, or the same model with a different prompt, critiques it, and the critique goes back
to the generator. Two research techniques build on this. **Reflexion** (Shinn and colleagues, NeurIPS 2023) turns
feedback from the task, such as a failed test, into a written reflection that the agent keeps in memory for its next
attempt ([arXiv:2303.11366](https://arxiv.org/abs/2303.11366)). **Language Agent Tree Search (LATS)** (Zhou and
colleagues, ICML 2024) combines reflection with Monte Carlo tree search, so the agent explores several paths and backs
out of dead ends instead of repeating one ([arXiv:2310.04406](https://arxiv.org/abs/2310.04406)). The course's
description of Reflexion, grounding the critique in citations and listing missing or superfluous content, describes
one framework's implementation of it, not the paper.

## Reasoning models

**Reasoning models** are trained to generate reasoning tokens before the answer, instead of answering at once and
relying on a prompt to ask for steps. The course lists DeepSeek-R1, OpenAI's o-series, Qwen's QwQ, Claude, and
Phi-4-reasoning. Compared with chat models, they produce better chains of thought by default and score higher on
math, coding, and logic benchmarks, but they are slower and cost more per answer.

Many are trained with **reinforcement learning (RL)**: instead of fitting a labeled answer, the model is rewarded when
its final answer is correct, so it explores strategies and keeps the ones that work. DeepSeek-R1 showed that RL alone
can elicit long reasoning ([arXiv:2501.12948](https://arxiv.org/abs/2501.12948)). Wang and colleagues found that RL on
a single training example raised Qwen2.5-Math-1.5B from 36.0 to 73.6 percent on MATH500
([arXiv:2504.20571](https://arxiv.org/abs/2504.20571)).

The course lists four challenges: reasoning models are mostly large, above about 70 billion parameters; they respond
slowly; they cost more; and they reason less well over images and other non-text inputs. The first does not hold for
the course's own list: Phi-4-reasoning has 14 billion parameters and is competitive with much larger models on
reasoning benchmarks ([Microsoft Research](https://www.microsoft.com/en-us/research/publication/phi-4-reasoning-technical-report/)).
For an agent, the practical rule is to use a reasoning model where a step needs real deliberation, such as planning,
and a faster chat model for routine steps such as formatting a tool call.

{ref}`Figure AG2.1 <fig-bk-ag2-reasoning>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag2_reasoning.*
:name: fig-bk-ag2-reasoning
:alt: Six numbered cards. Step 1, LLMs predict the next token, so they can fail at simple rule-following, such as adding numbers written in symbols or decoding a rare cipher shift. Step 2, chain-of-thought prompting asks for intermediate steps, with worked examples or with the zero-shot cue, think step by step. Step 3, plan-and-execute writes the whole plan first and replans only if the plan fails, which uses fewer model calls when the plan holds. Step 4, ReAct thinks, acts, and observes one step at a time, so it adapts mid-task at the cost of a model call per step. Step 5, reflection has the model or a second model critique a result and try again; Reflexion keeps the critiques in memory and LATS adds tree search. Step 6, reasoning models are trained, often with reinforcement learning, to think before answering; they are slower and cost more, and size varies, Phi-4-reasoning has 14 billion parameters.
:width: 95%
:align: center
:class: anim-fig

Figure AG2.1: Reasoning and planning: from fast answers to deliberate plans
```

### Check your understanding: choosing a technique

Try this question before you open the answer. An agent processes expense reports. The steps are always the same: read
the receipt, look up the policy, compute the reimbursement, and file it. Which technique fits best?

- **A.** ReAct, because deciding the next step after each result always costs fewer tokens
- **B.** Plan-and-execute, because one plan covers steps that rarely change
- **C.** Reflection after each step, because a routine process gains the most from self-critique
- **D.** Tree of thoughts, because exploring several orders of the steps prevents mistakes

```{admonition} Answer
:class: dropdown
**B.** When the plan rarely changes, planning once saves model calls. ReAct pays for a decision at every step, which
helps only when results change the path. Reflection and tree search add calls without a reason in a routine flow.
```

### Check your understanding: who said step by step

Try this question before you open the answer. Which paper introduced zero-shot chain-of-thought, the cue *Let's think
step by step* with no examples?

- **A.** Wei and colleagues, 2022
- **B.** Kojima and colleagues, 2022
- **C.** Yao and colleagues, 2023
- **D.** Shinn and colleagues, 2023

```{admonition} Answer
:class: dropdown
**B.** Kojima and colleagues, *Large Language Models are Zero-Shot Reasoners*, NeurIPS 2022. Wei and colleagues
introduced few-shot chain-of-thought, Yao and colleagues ReAct, and Shinn and colleagues Reflexion.
```

## Key takeaways

- Language models follow patterns more reliably than rules; accuracy drops on improbable inputs such as symbols for
  digits or rare cipher shifts.
- Chain-of-thought asks for steps; few-shot CoT is from Wei and colleagues and zero-shot CoT from Kojima and
  colleagues.
- Plan-and-execute saves model calls when the plan holds; ReAct adapts after every result. Token cost depends on the
  task, not on the technique's name.
- Reflection critiques and retries; Reflexion stores the critiques and LATS searches over paths.
- Reasoning models think before answering, often thanks to RL; they cost more and are slower, but they are not all
  large.

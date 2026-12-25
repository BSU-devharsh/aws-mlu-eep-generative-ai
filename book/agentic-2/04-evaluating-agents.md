---
title: "Chapter 4: Evaluating Agents and Building with Coding Agents"
---

(bk-ag2-evaluation)=
# Chapter 4: Evaluating Agents and Building with Coding Agents

{doc}`../agentic-1/02-responsible-agents-and-evaluation` named the metrics. This chapter follows the course's lesson on
how to collect them: a worked billing assistant, labeled datasets, the kinds of evaluators, traces and OpenTelemetry,
and evaluation after launch. It ends with the course's section on coding agents and spec-driven development, which
applies the same discipline to building software with an agent.

## Why it matters

Agents are probabilistic, use tools, and keep state, so a unit test that passed once says little about the next run.
Without evaluation you cannot tell whether a new prompt, model, or tool made things better or worse, and without
traces you cannot tell why a run failed.

## A worked example: the billing assistant

The course's agent answers: *Can I get the AWS bill to date for the current month for account xyz? If the forecasted
bill at the end of this month is greater than last month's bill by at least 20 percent, please send an email to my
team.* It has three tools: one returns the bill for a month, one forecasts the month-end bill, and one sends email. On
the happy path the model plans, gets the bill, gets the forecast, computes the change, decides, emails if needed, and
answers. The course's sample trace has a bill to date of 850.75 dollars, a forecast of 1,500 dollars, and last month's
bill of 1,200 dollars: a 25 percent rise, so the email goes out.

Metrics can be collected at each stage: the **final response**, which needs a dataset of prompts and expected
answers; the **plan**, including the computed change and the decision; and the **tool calls**, checked for selection,
parameters, and success. Add the task and system metrics from {doc}`../agentic-1/02-responsible-agents-and-evaluation`,
and any metric your project needs. Decide early which ones matter most.

## Datasets and evaluators

An **evaluator** compares the agent's output with the expected result; running it over a **dataset** and aggregating
gives a metric. Public datasets exist for common tasks, but most agents need custom ones, and building them takes
real time. The course describes four kinds of evaluators:

- **Structured test cases** for outcomes that are right or wrong, such as whether the email was sent.
- **Tool-selection evaluators** that check the agent called the right tools.
- **An LLM as a judge** for qualities such as relevance, where there is no single right answer.
- **People**, the most expensive, for cases where the judge has low confidence and to label production data.

The snippet below evaluates a stand-in for the billing agent on three labeled cases, the course's example, a rise
below the threshold, and a rise of exactly 20 percent, and logs each step as a span.

```python
# Offline evaluation of the course's AWS billing assistant: email the team if the forecast for this month is at least
# 20 percent above last month's bill. Two evaluators run over a small labeled dataset: a structured test of the
# decision and a tool-selection check. Each step is also logged as a span, the unit of an OpenTelemetry trace.
# The agent is a deterministic stand-in with one planted bug; no model and no AWS calls.
import json

def agent(last, forecast, spans):
    calls = ["bill.get", "bill.forecast"]
    rise = (forecast - last) / last * 100
    send = rise > 20                                       # bug: the request says "at least 20 percent"
    if send:
        calls.append("email.send")
    for i, name in enumerate(calls + ["respond"], 1):
        spans.append({"span": i, "name": name})
    return {"rise_pct": round(rise, 1), "email": send, "tools": calls}

dataset = [  # (last month, forecast, expected email, expected tools)
    (1200.00, 1500.00, True, ["bill.get", "bill.forecast", "email.send"]),   # the course's example: +25%
    (1200.00, 1300.00, False, ["bill.get", "bill.forecast"]),                # +8.3%
    (1200.00, 1440.00, True, ["bill.get", "bill.forecast", "email.send"]),   # exactly +20%
]
decision_ok, tools_ok, spans = 0, 0, []
for last, forecast, want_email, want_tools in dataset:
    out = agent(last, forecast, spans)
    decision_ok += out["email"] == want_email
    tools_ok += out["tools"] == want_tools
    flag = "" if out["email"] == want_email else "  <- FAIL"
    print(f"last {last:7.2f} forecast {forecast:7.2f} rise {out['rise_pct']:5.1f}% email {out['email']!s:5}{flag}")
print(f"decision accuracy {decision_ok}/{len(dataset)} | tool selection {tools_ok}/{len(dataset)}")
print("first trace:", json.dumps(spans[:4]))
```

```text
last 1200.00 forecast 1500.00 rise  25.0% email True 
last 1200.00 forecast 1300.00 rise   8.3% email False
last 1200.00 forecast 1440.00 rise  20.0% email False  <- FAIL
decision accuracy 2/3 | tool selection 2/3
first trace: [{"span": 1, "name": "bill.get"}, {"span": 2, "name": "bill.forecast"}, {"span": 3, "name": "email.send"}, {"span": 4, "name": "respond"}]
```

The happy path passes. The boundary case fails: the request says *at least* 20 percent, and the agent used *greater
than*. The tool-selection evaluator fails the same case for the same reason, because the email tool was never
called. A dataset with only the course's example would have passed this bug. Write cases at every threshold and
branch in the request, and run several experiments with different datasets, evaluators, and metrics, not one.

## Observability and traces

**Observability** is the ability to understand a system's internal state from its outputs and telemetry: traces,
metrics, and logs. A system is observable only if its code is **instrumented** to emit telemetry, which is then sent
to a backend. **OpenTelemetry (OTel)** is the open standard for generating, collecting, and exporting that
telemetry in any language; storage and visualization are left to other tools ([OpenTelemetry](https://opentelemetry.io/)).
An agent's trace is a tree of spans, one for each model call, tool call, and decision, with inputs, outputs, and
timing. AgentCore Observability sends agent traces to Amazon CloudWatch, which accepts OpenTelemetry data
([Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-OpenTelemetry-Sections.html)).
Keep personal data out of spans, or redact it, as {doc}`03-responsible-agents` advises.

## Online evaluation

After launch, production data has no labels, so evaluation needs **reference-free** evaluators: people and LLM judges.
Labeled production cases can be kept for **regression tests**, for example when a new tool is added, subject to the
same security and privacy rules as any production data. The course recommends **evaluation-driven development**:
define metrics at design time, prepare datasets and evaluators early, and instrument the system before launch. The
agent framework and the evaluation and observability framework are separate choices that must work together.
AgentCore Evaluations, generally available since March 31, 2026, adds built-in and custom evaluators on AWS
({ref}`Table 3.5 <tbl-3-agentcore>`).

## Coding agents and spec-driven development

The course's last lesson turns to agents that write software. A coding model without tools can only suggest code; a
coding assistant with tools reads the repository, runs commands, and edits files, so the same rules about permissions
and approval apply. The course's prompting advice is to be clear, state what to do rather than what to avoid, and
break large requests into steps, following a pattern such as *In Python, debug my AWS Lambda function process_pay()
that times out after 30 seconds.*

Its case for **spec-driven development** starts from how projects fail. Teams agree on requirements and design, then
change the code under pressure and promise to update the specifications later. After a few cycles the specifications
no longer describe the system, business and engineering stop sharing a language, and incidents take longer to
diagnose because no reliable design documentation exists. Kiro's spec mode keeps the three documents in the loop: it
drafts requirements for approval, then a design for approval, then a task list, and updates the requirements and
design as tasks change the code ({doc}`../agentic-1/03-orchestration-mcp-and-landscape`). In the course's operations
example, the developer asks the assistant to read a CloudWatch alarm and its logs, check that the code still matches
the specifications, fix the issue, and rerun the integration tests, approving the commands it wants to run.

The developer stays responsible throughout. The course's advice to monitor the assistant and approve its commands is
the human checkpoint of {doc}`../agentic-1/02-responsible-agents-and-evaluation`, applied to your own repository.

{ref}`Figure AG2.4 <fig-bk-ag2-evaluation>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag2_evaluation.*
:name: fig-bk-ag2-evaluation
:alt: Six numbered cards. Step 1, agents are probabilistic and use tools and memory, so tests written for deterministic software are not enough. Step 2, define metrics at design time for the final response, the plan, and the tool calls, plus system metrics such as latency and cost. Step 3, build labeled datasets of prompts and expected results, including edge cases such as a rise of exactly 20 percent. Step 4, evaluators, structured tests for right or wrong outcomes, tool-selection checks, an LLM as a judge for relevance, and people for the hardest cases. Step 5, instrument the agent so every step emits a span; OpenTelemetry traces, metrics, and logs go to a backend such as CloudWatch, which AgentCore Observability uses. Step 6, after launch, evaluate unlabeled production data with LLM judges and people, keep the labeled cases for regression tests, and keep specifications in step with the code.
:width: 95%
:align: center
:class: anim-fig

Figure AG2.4: Evaluating agents: datasets, evaluators, traces, and online checks
```

### Check your understanding: the boundary case

Try this question before you open the answer. A billing agent must send any invoice that rises by at least 20 percent
to a person. It passes every case in its test dataset, whose cases have rises of 5, 25, and 40 percent. What is the
main gap?

- **A.** No case sits at the 20 percent threshold, where a wrong comparison would show
- **B.** No case has a rise above 40 percent, where the arithmetic becomes harder
- **C.** The dataset has too few cases to compute a confidence interval for accuracy
- **D.** The cases were written by people instead of generated from production logs

```{admonition} Answer
:class: dropdown
**A.** Bugs hide at boundaries. A case at exactly 20 percent distinguishes *at least* from *greater than*. Larger
rises exercise the same branch as 25 and 40 percent, and more cases or cases from logs help only if one of them lands
on the threshold.
```

### Check your understanding: online evaluation

Try this question before you open the answer. Why does evaluation after launch need different evaluators from
evaluation before launch?

- **A.** Live traffic has no expected answers, so people or judges must score it
- **B.** Live traffic is too large to sample, so only automated string matching can keep up
- **C.** Live agents use different tools, so results from before launch no longer apply
- **D.** Live answers cannot be stored, so each one must be scored while the user waits

```{admonition} Answer
:class: dropdown
**A.** Offline datasets carry labels; live traffic does not. Labels added later by people or judges can then feed
regression tests. Live traffic can be sampled and logged under a retention policy, and a release normally runs the
same tools that were tested.
```

## Key takeaways

- Collect metrics at the final response, the plan, and the tool calls, plus task and system metrics, chosen early.
- Evaluators run over labeled datasets: structured tests, tool-selection checks, LLM judges, and people; test every
  threshold and branch.
- Instrument agents so every step emits a span; OpenTelemetry carries traces, metrics, and logs to a backend such as
  CloudWatch.
- After launch, evaluate with reference-free evaluators and keep labeled cases for regression tests.
- Spec-driven development keeps requirements and design in step with code; a coding agent's commands still need your
  approval.

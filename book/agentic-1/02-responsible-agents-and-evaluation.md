---
title: "Chapter 2: Responsible Agents and Evaluation"
---

(bk-ag1-responsible)=
# Chapter 2: Responsible Agents and Evaluation

An agent that can act can also act wrongly, and at machine speed. This chapter follows the course's second lesson:
the lifecycle that takes an agent from idea to production, the risks that come with actions, how to score them, how
much autonomy to give, where a person must step in, the security basics, and how to measure whether the agent works.

## Why it matters

Responsible AI for a chatbot is mostly about what it says. For an agent it is also about what it does: which systems
it touches, with whose authority, and what happens when it is wrong. Evaluation is the part teams most often skip, and
without it you cannot tell a better prompt from a worse one, or a safe change from a risky one.

## The agentic AI lifecycle

The course presents nine phases in order: use case discovery, prioritization, and selection; the business case and
success criteria; models, framework, and data foundation; security, compliance, and legal review; responsible AI
review; a proof of value; development, optimization, and evaluation; deployment, scale, and maintenance; and business
value. Three of them are decision points where stakeholders must approve before the work goes on: the proof of value,
the end of development, and deployment. Organizational adoption, the training and change management that help people
use the agent, runs alongside all nine, and the loop repeats as teams learn. Two phases deserve emphasis. Success
criteria come second, before any model is chosen, because you cannot evaluate an agent against a goal no one wrote
down. Security and responsible AI review come before the proof of value, not after launch.

## Risks that come with actions

Every AI system carries the usual risks across the responsible AI dimensions. Agents add three of their own, because
they call tools, take actions, and may run code.

- **The multiplier effect.** One bad decision can spread across many automated actions before anyone notices.
- **False information acted on.** A hallucination in a chat is a wrong answer; in an agent it can become a wrong
  refund, a deleted record, or an email to a customer.
- **Security attacks.** An agent with broad tool access is a valuable target for prompt injection, because an
  attacker who steers it inherits its permissions.

The course cites Mitchell, Ghosh, Luccioni, and Pistilli, who define levels of agent autonomy, find that risks to
people grow as autonomy grows, single out safety risks as the most concerning, and argue that fully autonomous AI
agents should not be developed ([arXiv:2502.02649](https://arxiv.org/abs/2502.02649)).

## Scoring risk and setting autonomy

Risk is the likelihood of a harmful event times its severity. Score each action the agent can take, not the agent as a
whole, because one agent may read a calendar, which is low risk, and issue refunds, which is not. Autonomy then becomes
a spectrum set per action: a person approves every step, a person approves some steps, a person monitors, or the agent
acts alone. Higher stakes call for less autonomy. The snippet below scores five actions on a 1 to 3 scale and maps each
score to a level of autonomy.

```python
# Risk is likelihood x severity, scored here from 1 (low) to 3 (high) for each action an agent could take. The score
# sets how much autonomy that action gets: act alone, ask for confirmation, or leave the decision to a person.
LEVELS = {1: "low", 2: "medium", 3: "high"}
def autonomy(likelihood, severity):
    risk = likelihood * severity
    return risk, "act on its own" if risk <= 2 else "ask for confirmation" if risk <= 4 else "a person decides"

actions = [("read a calendar", 2, 1), ("draft an email", 2, 2), ("move a meeting", 2, 2),
           ("send an email to a customer", 2, 3), ("issue a refund", 3, 3)]
for name, likelihood, severity in actions:
    risk, mode = autonomy(likelihood, severity)
    print(f"{name:28s} likelihood {LEVELS[likelihood]:6s} severity {LEVELS[severity]:6s} risk {risk} -> {mode}")
```

```text
read a calendar              likelihood medium severity low    risk 2 -> act on its own
draft an email               likelihood medium severity medium risk 4 -> ask for confirmation
move a meeting               likelihood medium severity medium risk 4 -> ask for confirmation
send an email to a customer  likelihood medium severity high   risk 6 -> a person decides
issue a refund               likelihood high   severity high   risk 9 -> a person decides
```

The thresholds are a design choice to write down and review, not a standard. What matters is that the decision is
made per action, in code, before the agent runs. {doc}`../module-3/04-agents` shows how to enforce such levels on a
Bedrock agent with shadow mode, confirmation, and approvals that a different person must give.

## Responsible design and implementation

The course lists eight responsible AI dimensions to design for: fairness, explainability, privacy and security,
safety, controllability, veracity and robustness, governance, and transparency
({doc}`../module-2/03-dimensions-of-responsible-ai`). For agents, *controllability* carries extra weight: a person must
be able to direct, override, or halt the agent at any time. The course names four implementation controls:

- **Filtering and guardrails** that constrain inputs, outputs, and actions. Amazon Bedrock Guardrails offers content
  filters, denied topics, word filters, sensitive information filters, contextual grounding checks, and Automated
  Reasoning checks ([Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)).
- **Least privilege**, so each tool and role has only the permissions its task needs.
- **Monitoring for behavior drift**, so a change in how the agent acts is noticed.
- **Tool scanning**, so the tools the agent can call are reviewed before and after they are added.

## Where a person must step in

Human in the loop is a design decision placed at specific points. Bring a person in when an action is irreversible or
high-stakes, such as deleting data, sending a message, or moving money; when the agent's confidence is low; when
retries at the tool or task level pass a set threshold; and when a law or policy requires human review. Build these
checkpoints into the workflow, so they cannot be skipped by a prompt.

## Security basics for any framework

The course gives five practices that apply on any platform:

1. **Authenticate every client.** Never accept an unauthenticated tool call.
2. **Sandbox tool execution.** Run tools in isolated environments and validate their inputs and outputs.
3. **Use least-privilege roles.** Scope each role to what that tool needs.
4. **Authorize the order of tool calls.** Allow known sequences, not any chain the model invents.
5. **Monitor tool definitions for drift.** A tool can look safe in its description while its code changes underneath.

The fifth point is the attack known as tool poisoning, covered with the other agent threats in the companion
textbook ([Section 17.9](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#mcp-tool-poisoning-when-tool-metadata-is-the-attack)).

{ref}`Figure AG1.2 <fig-bk-ag1-responsible>` gathers the chapter's controls in six steps.

```{figure} ../_static/figures/bk_ag1_responsible.*
:name: fig-bk-ag1-responsible
:alt: Six numbered cards. Step 1, agent-specific risks, the multiplier effect, where one bad decision spreads across many automated actions, false information acted on, and attacks such as prompt injection against agents with broad tool access. Step 2, risk is likelihood times severity, scored for each action the agent can take. Step 3, autonomy is a spectrum from a person approving every action to an agent acting alone, and higher stakes call for less autonomy. Step 4, bring a person in for irreversible or high-stakes actions, low confidence, retries past a threshold, or rules that require review. Step 5, security basics, authenticate every client, sandbox tool execution, least-privilege roles, a fixed allowed order of tool calls, and monitoring for tool definition drift. Step 6, evaluate at three levels, system metrics such as latency and cost, task metrics such as success, completion, and human intervention rates, and tool metrics such as selection, parameter, and call success rates.
:width: 95%
:align: center
:class: anim-fig

Figure AG1.2: Responsible agents: risks, autonomy, human checkpoints, and evaluation
```

### Check your understanding: autonomy per action

Try this question before you open the answer. An agent can read order history and issue refunds of any amount. What is
the best autonomy design?

- **A.** The agent acts alone on both actions, and a person reviews the logs weekly
- **B.** A person approves each history lookup and each refund before it runs
- **C.** The agent reads order history on its own, and a person approves each refund
- **D.** The agent reads order history, and customers call support for every refund

```{admonition} Answer
:class: dropdown
**C.** Score each action on its own. Reading is low risk, while a refund is likely to be misused and costly when
wrong. A weekly log review finds bad refunds after the money has left, approval of every lookup adds review where it
buys nothing, and sending refunds to support gives up the task instead of controlling it.
```

## Measuring an agent

The course measures agents at three levels, and you need all three, because each hides failures the others catch.

- **System metrics:** latency per tool call, task completion time, API call frequency, token use and cost per task, and
  the LLM call error rate.
- **Task metrics:** the success rate, the share of tasks that meet their success criteria; the completion rate, the
  share that reach a final state, successful or not; and the human intervention rate, the share where a person had to
  step in.
- **Tool metrics:** selection accuracy, whether the agent picked the right tool; parameter accuracy, whether the
  arguments were valid; and call success rate, whether the call worked.

The snippet below computes all three levels from a logged trace of six tasks.

```python
# Agent evaluation at three levels, computed from a logged trace of six tasks: system metrics (latency, tokens,
# cost), task metrics (success, completion, and human intervention rates), and tool metrics (did the agent pick
# the right tool, with valid parameters, and did the call succeed). The traces are toy data; no AWS calls.
from statistics import mean

PRICE_IN, PRICE_OUT = 3.00 / 1e6, 15.00 / 1e6          # illustrative dollars per token, not a real price list
OK, BAD = (True, True), (False, False)
# task, completed, success, human stepped in, latency s, tokens in, tokens out, calls (expected, chosen, ok, ok)
traces = [
    ("reschedule", True, True, False, 6.1, 5200, 640,
     [("calendar.list", "calendar.list", *OK), ("calendar.move", "calendar.move", *OK)]),
    ("refund", True, False, True, 9.8, 7400, 910,
     [("orders.get", "orders.get", *OK), ("refund.issue", "email.send", *OK)]),
    ("lookup", True, True, False, 2.3, 1900, 220, [("kb.search", "kb.search", *OK)]),
    ("report", True, True, False, 14.6, 11800, 1650,
     [("sql.query", "sql.query", *BAD), ("sql.query", "sql.query", *OK), ("chart.make", "chart.make", *OK)]),
    ("reschedule", True, True, False, 5.4, 4900, 600,
     [("calendar.list", "calendar.list", *OK), ("calendar.move", "calendar.move", *OK)]),
    ("invoice", False, False, True, 60.0, 9100, 300, [("erp.get", "erp.get", True, False)]),   # timed out
]
calls = [c for t in traces for c in t[7]]
lat = sorted(t[4] for t in traces)
cost = [t[5] * PRICE_IN + t[6] * PRICE_OUT for t in traces]
print(f"system  mean latency {mean(lat):.1f} s | max {lat[-1]:.1f} s | mean cost ${mean(cost):.4f} per task")
print(f"task    success {mean(t[2] for t in traces):.0%} | completion {mean(t[1] for t in traces):.0%} | "
      f"human intervention {mean(t[3] for t in traces):.0%}")
print(f"tool    selection {mean(e == c for e, c, _, _ in calls):.0%} | parameters "
      f"{mean(p for _, _, p, _ in calls):.0%} | call success {mean(s for _, _, _, s in calls):.0%}")
print("wrong tool:", [(e, c) for e, c, _, _ in calls if e != c])
```

```text
system  mean latency 16.4 s | max 60.0 s | mean cost $0.0310 per task
task    success 67% | completion 83% | human intervention 33%
tool    selection 91% | parameters 91% | call success 82%
wrong tool: [('refund.issue', 'email.send')]
```

Read the numbers together. Tool selection at 91 percent looks fine until you see which call was wrong: the agent sent
an email when it should have issued a refund, the task failed, and a person stepped in. The *invoice* task never
finished, which the completion rate shows and the success rate alone would not explain. The course's rules of thumb
apply: high success with low intervention means an efficient autonomous system; high completion with high intervention
means a working but dependent one; low completion points to reliability problems such as timeouts. These metrics come
from traces, so log every model call and tool call with its inputs, outputs, and timing from the first day.

### Check your understanding: reading metrics

Try this question before you open the answer. An agent's tool selection accuracy is 98 percent, but its tool call
success rate is 70 percent. What is the most likely problem?

- **A.** The tools fail or get bad arguments, so check both on the failed calls
- **B.** The agent often picks the wrong tool, so rewrite the tool descriptions and add examples
- **C.** The model runs out of context during the call, so move to one with a longer window
- **D.** The success criteria are too strict, so relax them until the two rates agree

```{admonition} Answer
:class: dropdown
**A.** The agent chooses well, so the failures happen after the choice: bad arguments or unreliable tools. Parameter
accuracy tells you which. Wrong choices would contradict the 98 percent, nothing here points to context length, and
relaxed criteria would hide the failed calls rather than fix them.
```

## Key takeaways

- The lifecycle puts success criteria, security, and responsible AI review before the proof of value, with three
  approval gates on the way to production.
- Agents add the multiplier effect, false information acted on, and a larger attack surface; score risk as likelihood
  times severity for each action and set autonomy per action.
- Put people at irreversible, high-stakes, low-confidence, and repeated-failure points, and enforce the checkpoints in
  code.
- Authenticate, sandbox, scope roles, allow only known tool sequences, and watch tool definitions for drift.
- Measure system, task, and tool metrics together from logged traces; each level hides failures the others reveal.

---
title: "Chapter 1: From LLMs to Agents"
---

(bk-ag1-agents)=
# Chapter 1: From LLMs to Agents

A large language model answers from what it learned in training. An **AI agent** uses the model to decide what to do,
then calls tools to do it. This chapter follows the first lesson of the course's Agentic AI Essentials module: what an
agent adds, how it is defined, the five steps it repeats, a worked rescheduling task, and the three cases where an
agent is the wrong design.

## Why it matters

Agents are expensive to build well. They add latency, cost, failure modes, and an attack surface that a plain prompt
does not have. The first design decision is therefore whether you need one at all. The second is how much the agent
may do on its own, which {doc}`02-responsible-agents-and-evaluation` covers.

## What an agent adds

Ask a chat model *Why is my AWS bill so high this month?* and it can only give generic advice: it has no access to the
account, cannot run a query, and cannot act. An agent given the same question signs in with the user's permissions,
queries the billing data, compares this month with the last, finds the top cost drivers, and answers with numbers
from the account.

The course's plan for that question names the API calls the agent might make. Three are real: `GetCostAndUsage` in
the Cost Explorer API, `DescribeInstances` in the Amazon EC2 API, and `GetMetricData` in the CloudWatch API. The fourth,
`GetResourceUtilization (Trusted Advisor API)`, does not exist. The AWS Trusted Advisor API offers operations such as
`ListChecks`, `ListRecommendations`, `GetRecommendation`, and `ListRecommendationResources`, and it requires a Business
Support+, Enterprise Support, or Unified Operations plan
([Get started with the Trusted Advisor API](https://docs.aws.amazon.com/awssupport/latest/user/get-started-with-aws-trusted-advisor-api.html)).
A made-up operation name in a plan is the same failure as a made-up fact in an answer, which is one reason an agent's
tools are defined in code rather than left to the model to imagine.

## Two definitions

The course quotes a classic definition of an intelligent agent: a system that does what is appropriate for its
circumstances and its goals, is flexible to changing environments and goals, learns from experience, and makes
appropriate choices given its perceptual and computational limits. The course attributes it to Russell and Norvig
(1995); it comes from Poole, Mackworth, and Goebel, *Computational Intelligence: A Logical Approach* (Oxford University
Press, 1998), and is repeated in Poole and Mackworth's later *Artificial Intelligence* textbook
([Chapter 1 slides](https://www.cs.ubc.ca/~poole/ci/slides/ch1/html.html)).

AWS defines an AI agent as a software program that can interact with its environment, collect data, and use that data
to perform self-directed tasks that meet goals set by people. It describes agents by eight principles: autonomy,
goal-oriented behavior, perception, rationality, proactivity, continuous learning, adaptability, and collaboration
([What are AI agents?](https://aws.amazon.com/what-is/ai-agents/)). In a modern agent, the LLM supplies the reasoning,
tools supply perception and action, and the system prompt states the goal.

Two of those principles need care in practice. *Continuous learning* rarely means the model's weights change while it
runs; an agent improves through memory, updated instructions, and better tools, while the model stays fixed.
*Autonomy* is a dial, not a property an agent has or lacks, and the next chapter treats it as a design choice.

## The five steps

The course describes an agent in five steps, shown in {ref}`Figure AG1.1 <fig-bk-ag1-steps>`:

1. **Understand.** Read the request and work out the goal.
2. **Generate a plan.** Break the goal into steps, usually with chain-of-thought and ReAct prompting
   ({doc}`../module-3/04-agents`).
3. **Identify resources.** Choose the tools, APIs, and data the plan needs.
4. **Execute.** Call the tools one at a time, reading each result before the next step.
5. **Overcome obstacles.** Retry after throttling, ask for missing permissions or data, and stop after too many
   retries.

```{figure} ../_static/figures/bk_ag1_steps.*
:name: fig-bk-ag1-steps
:alt: Six numbered cards. Step 1, understand, the model reads the request, for example reschedule my meetings for today because I have a critical ticket. Step 2, generate a plan, break the goal into steps, often with chain-of-thought and ReAct prompting. Step 3, identify resources, pick the tools, APIs, and data the plan needs, such as a directory lookup, a date tool, the calendar, and the rescheduling policy. Step 4, execute, call the tools one at a time and read each result before the next step. Step 5, overcome obstacles, retry after throttling, ask for missing permissions, or ask the user when data is missing. Step 6, the result, two meetings moved, and an email drafted for the meeting the user does not own, for the user to review.
:width: 95%
:align: center
:class: anim-fig

Figure AG1.1: How an AI agent works: five steps from request to result
```

## A worked task: rescheduling today's meetings

The course walks through one request: *I have a critical ticket I need to resolve. Can you reschedule my meetings for
today?* The agent looks up who the user is, gets today's date, which the model cannot know on its own, lists the
user's meetings, checks the rescheduling policy for each, moves the meetings the user owns, and drafts an email for
the one it may not move. Then it summarizes what it did. The snippet below runs that plan against toy data with plain
Python functions in place of real tools, and prints the trace.

```python
# The course's meeting-rescheduling walkthrough as a deterministic trace: the agent understands the request, plans,
# looks up the user, today's date, the calendar, and the rescheduling policy, then acts only where policy allows and
# drafts an email for the rest. Toy data, no AWS calls.
TODAY = "2026-12-22"
CALENDAR = [{"title": "Sprint review", "owner": "alex", "time": "10:00"},
            {"title": "Budget sync", "owner": "maria", "time": "13:00"},
            {"title": "1:1 with Sam", "owner": "alex", "time": "15:30"}]
trace = []

def tool(name, result):
    trace.append(f"{len(trace) + 1}. {name} -> {result}")
    return result

def alias_lookup(user): return tool("alias_lookup", user.lower())
def today(): return tool("date_tool", TODAY)
def meetings(alias, day): return tool("calendar.list", [m["title"] for m in CALENDAR])
def meeting_owner(title):
    return tool(f"policy.meeting_owner({title})", next(m["owner"] for m in CALENDAR if m["title"] == title))
def reschedule(title): return tool(f"calendar.move({title})", "moved to tomorrow")
def draft_email(to, title): return tool(f"email.draft(to={to})", f"Request to move '{title}'")

request = "I have a critical ticket I need to resolve. Can you reschedule my meetings for today?"
plan = ["identify user", "get today's date", "list today's meetings", "check who may reschedule each", "act or ask"]
print("plan:", " -> ".join(plan))
me, day = alias_lookup("Alex"), today()
moved, emails = [], []
for title in meetings(me, day):
    owner = meeting_owner(title)
    if owner == me:                                   # policy: only the owner may move a meeting
        reschedule(title); moved.append(title)
    else:
        emails.append(draft_email(owner, title))
print("\n".join(trace))
print(f"answer: moved {moved}; you do not own {len(emails)} meeting(s), so I drafted {emails} for you to review")
print("tool calls:", len(trace))
```

```text
plan: identify user -> get today's date -> list today's meetings -> check who may reschedule each -> act or ask
1. alias_lookup -> alex
2. date_tool -> 2026-12-22
3. calendar.list -> ['Sprint review', 'Budget sync', '1:1 with Sam']
4. policy.meeting_owner(Sprint review) -> alex
5. calendar.move(Sprint review) -> moved to tomorrow
6. policy.meeting_owner(Budget sync) -> maria
7. email.draft(to=maria) -> Request to move 'Budget sync'
8. policy.meeting_owner(1:1 with Sam) -> alex
9. calendar.move(1:1 with Sam) -> moved to tomorrow
answer: moved ['Sprint review', '1:1 with Sam']; you do not own 1 meeting(s), so I drafted ["Request to move 'Budget sync'"] for you to review
tool calls: 9
```

Three details in the trace matter more than the moves themselves. The date came from a tool, not from the model. The
policy check ran before each action, not after. And the agent drafted the email instead of sending it, because a
message in the user's name is an action the user should approve; the next chapter turns that into a rule.

### Check your understanding: tools and facts

Try this question before you open the answer. Why does an agent that reschedules appointments call a date tool instead
of letting the model state today's date?

- **A.** The model's knowledge ends at its training cutoff, and it can only guess
- **B.** The model knows the date but charges more tokens to state it than a tool does
- **C.** The calendar API accepts dates only when a registered tool signs them
- **D.** The agent loop blocks the model from writing any date into its reasoning

```{admonition} Answer
:class: dropdown
**A.** The model knows only what it saw in training. Current facts, such as the date, the user's identity, and the
state of the calendar, must come from tools at run time. Token price, API signatures, and loop rules are not the
reason: a model can write a date, but the date would be a guess.
```

## When an agent is the right design

Agents fit tasks with branching decisions that fixed rules cannot capture, such as handling a claim that may need a
clarification, a refund, or a reformat; conversations that span several topics or actions, such as returning an order
and updating a profile in one chat; processes that chain several tools, such as retrieving data, querying it with SQL,
charting it, and summarizing the chart in an email; and unstructured inputs such as emails, tickets, and transcripts.

## When an agent is the wrong design

The course gives three tests that point away from an agent.

- **The task is simple and rule-based.** Routing a form by one field or applying a fixed discount needs a function or
  a workflow engine. An agent adds cost, latency, and new ways to fail.
- **RAG or prompting is enough.** If the task is to find and present information, retrieval-augmented generation with
  a good prompt is usually enough ({doc}`../module-3/03-retrieval-augmented-generation`). A frequently asked questions
  bot needs retrieval, not planning.
- **The downstream task cannot tolerate variation.** The same request can produce different tool calls and different
  text on different runs ({doc}`../module-1/02-foundation-models-and-llms`). If a later step needs byte-for-byte
  repeatable output, an agent is a poor fit, or its output must be normalized and validated first.

The course illustrates the third test with two SQL queries for the same question. The snippet below runs both.

```python
# Can the downstream task tolerate output that varies? Two SQL queries an agent might write for the same question,
# "list the Sales staff by name", both correct, return the same rows in a different order. A check that compares
# results exactly fails; a check that compares the sets passes. sqlite3 from the standard library, no AWS calls.
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE employees (first_name, last_name, department)")
db.executemany("INSERT INTO employees VALUES (?, ?, ?)", [("Ana", "Zhou", "Sales"), ("Ben", "Adams", "Sales"),
                                                          ("Cy", "Moore", "IT"), ("Ana", "Brown", "Sales")])
q1 = "SELECT first_name, last_name FROM employees WHERE department = 'Sales' ORDER BY first_name, last_name"
q2 = "SELECT first_name, last_name FROM employees WHERE department = 'Sales' ORDER BY last_name, first_name"
a, b = db.execute(q1).fetchall(), db.execute(q2).fetchall()
db.close()
print("run 1:", a)
print("run 2:", b)
print("exact match:", a == b, "| same rows:", sorted(a) == sorted(b))
```

```text
run 1: [('Ana', 'Brown'), ('Ana', 'Zhou'), ('Ben', 'Adams')]
run 2: [('Ben', 'Adams'), ('Ana', 'Brown'), ('Ana', 'Zhou')]
exact match: False | same rows: True
```

Both queries are correct, and they return the same rows, but in a different order. A pipeline that diffs results
would report a change that is not one. When you test an agent, compare what must match, such as the set of rows or the
fields of a structured output, not the exact text.

### Check your understanding: agent or not

Try this question before you open the answer. Which task is the best fit for an agent?

- **A.** Read the *country* field of every form, copy it to a log, and send *US* forms to one queue
- **B.** Answer staff questions from one 40-page handbook that changes about once a year
- **C.** Read a customer's email, look up the order, and choose a refund or a replacement
- **D.** Produce a nightly report whose file must be identical whenever the data has not changed

```{admonition} Answer
:class: dropdown
**C.** Handling the email needs branching decisions, several tools, and unstructured input. Routing on a field is one
rule, the handbook needs retrieval with a good prompt, and the nightly report needs repeatable output, which plain
code gives.
```

## Key takeaways

- An agent uses an LLM to plan and tools to perceive and act; the facts it needs at run time, such as the date, come
  from tools.
- The classic definition the course quotes is from Poole, Mackworth, and Goebel (1998), not Russell and Norvig, and
  the course's `GetResourceUtilization` Trusted Advisor call does not exist.
- The five steps are understand, plan, identify resources, execute, and overcome obstacles, with a limit on retries.
- Do not build an agent for rule-based tasks, for tasks that retrieval and prompting solve, or where output must be
  exactly repeatable; when you test one, compare what must match, not the exact text.

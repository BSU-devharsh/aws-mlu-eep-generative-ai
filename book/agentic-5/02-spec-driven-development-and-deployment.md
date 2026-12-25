---
title: "Chapter 2: Spec-Driven Development, Agent Skills, and Deployment"
---

(bk-ag5-build-deploy)=
# Chapter 2: Spec-Driven Development, Agent Skills, and Deployment

This chapter follows the course's hands-on material: building software with a coding agent through specifications,
keeping an agent's instructions modular with skills, and deploying an agent from a notebook to a managed endpoint on
Amazon Bedrock AgentCore Runtime.

## Why it matters

Enterprise software is long-lived, built by teams, and changed constantly. Generating code quickly from a prompt, often
called vibe coding, works for prototypes but leaves no record of what the system must do or why it was built that
way. Specifications give the agent and the team that record.

## Specifications

A **specification** has three parts, which Kiro's spec mode keeps in step: **requirements**, what the system must do;
a **design**, how it will do it; and **tasks**, the ordered steps to build it.

**Requirements** should be testable, traceable, and unambiguous. The course teaches the **Easy Approach to
Requirements Syntax (EARS)** of Mavin and colleagues, which uses five templates:

- **Ubiquitous:** THE *system* SHALL *action*.
- **Event-driven:** WHEN *trigger*, THE *system* SHALL *action*.
- **State-driven:** WHILE *state*, THE *system* SHALL *action*.
- **Optional feature:** WHERE *feature is included*, THE *system* SHALL *action*.
- **Unwanted behavior:** IF *condition*, THEN THE *system* SHALL *action*.

SHALL marks a binding requirement; SHOULD and MAY mark preferences and options. The requirement behind the previous
chapter's snippet reads: WHEN an order total is at least 100 dollars, THE system SHALL apply a 10 percent discount. In
that form the boundary case is visible, and the test that caught the bug follows directly.

A **technical design document** traces each requirement to components, data models, interfaces, and decisions, with the
reasons for each choice. A **task list** breaks the design into small, ordered steps, each with a test; Kiro runs one
task at a time, and the developer reviews and approves each before the next. Tests are layered, from unit and
integration tests to end-to-end and acceptance tests, and the developer is the final quality gate. After launch, every
change updates the specification first, so it stays a reliable description of the system
({doc}`../agentic-2/04-evaluating-agents`).

## Agent skills

**Skills** and **tools** do different jobs. A tool is a function the agent calls, such as `get_return_policy`. A skill
is a packaged set of instructions for how to handle a kind of request, such as returns questions. The **Agent Skills**
format, which Anthropic developed and published as an open standard, is a folder with a `SKILL.md` file: front matter
with a name and a description, then the instructions, plus optional `references/`, `scripts/`, and `assets/` folders
([agentskills.io](https://agentskills.io/)). Strands Agents supports it through the `AgentSkills` plugin
([Strands documentation](https://strandsagents.com/docs/user-guide/concepts/plugins/skills/)).

Skills keep context lean through **progressive disclosure**. At startup the agent sees only each skill's name and
description. When a request matches, the agent activates the skill and only then loads its full instructions; reference
files load only when the instructions ask for them. The description is all the agent sees before activation, so it
must say when to use the skill. The snippet below shows the effect with two toy skills.

```python
# Progressive disclosure, the idea behind Agent Skills: at startup the agent sees only each skill's name and
# description; the full SKILL.md body enters the context only when a request matches that skill. The skills and the
# keyword matcher are toy stand-ins (a real agent asks the model to choose); word counts approximate tokens.
SKILLS = {
    "returns-policy": ("How to answer return, refund, and warranty questions.",
                       "1. Identify the product category. 2. Call get_return_policy. 3. Call get_product_info for "
                       "the warranty. 4. Read references/returns-checklist.md. " * 12),
    "technical-troubleshooting": ("How to diagnose devices that will not power on or connect.",
                                  "1. Ask for the model. 2. Call get_technical_support. 3. Walk through power, "
                                  "cable, and reset checks. 4. Escalate per references/escalation-guide.md. " * 12),
}
KEYWORDS = {"returns-policy": {"return", "refund", "warranty"},
            "technical-troubleshooting": {"power", "connect", "wifi"}}

summary = "\n".join(f"<skill name='{n}'>{d}</skill>" for n, (d, _) in SKILLS.items())
words = lambda s: len(s.split())
print(f"always in context: {words(summary)} words of summaries "
      f"(all bodies would be {sum(words(b) for _, b in SKILLS.values())})")
for request in ["What is the return window on a laptop?", "My speaker will not power on", "What are your hours?"]:
    tokens = set(request.lower().replace("?", "").split())
    active = [n for n, keys in KEYWORDS.items() if tokens & keys]
    loaded = sum(words(SKILLS[n][1]) for n in active)
    print(f"{request:40s} -> {active or 'no skill'}; +{loaded} words loaded")
```

```text
always in context: 21 words of summaries (all bodies would be 444)
What is the return window on a laptop?   -> ['returns-policy']; +204 words loaded
My speaker will not power on             -> ['technical-troubleshooting']; +240 words loaded
What are your hours?                     -> no skill; +0 words loaded
```

The always-present summaries cost 21 words; each request loaded only the skill it needed, and the question about
opening hours loaded nothing. A course skill can also list `allowed-tools`; treat that list as advice to the model,
and enforce tool permissions in code.

```{admonition} Security view
:class: warning
A skill is instructions the agent will follow, and a skill can ship scripts. Install skills only from sources you
trust, review them as you would code, and pin the version you reviewed; a skill loaded from a URL can change after your
review.
```

## Deploying to AgentCore Runtime

Running an agent in a notebook is easy; running it as a reliable, secure service is the hard part. The course's stack
has four pieces: Strands Agents for the agent, Amazon Bedrock for the model, **AgentCore Runtime** as the managed,
serverless host, and the **starter toolkit** to package and deploy. The agent is a decorated function:

```python
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from strands import Agent

app = BedrockAgentCoreApp()
agent = Agent(system_prompt="You are a concise teaching assistant.")

@app.entrypoint
def invoke(payload):
    return {"result": agent(payload.get("prompt", "Hello")).message}
```

The toolkit's `configure` step names the entrypoint and requirements file and can create the execution role and the
Amazon ECR repository; `launch` builds the container and creates the runtime endpoint. Applications then call it with
the `bedrock-agentcore` client's `invoke_agent_runtime`, passing the runtime's ARN, a session ID, and the payload. Test
the agent locally first, and delete the runtime, repository, and roles when the lab is over.

{ref}`Figure AG5.2 <fig-bk-ag5-build-deploy>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag5_build_deploy.*
:name: fig-bk-ag5-build-deploy
:alt: Six numbered cards. Step 1, write requirements in EARS form, such as WHEN an order total is at least 100 dollars, THE system SHALL apply a 10 percent discount, so each one is testable. Step 2, a technical design document traces every requirement to components, data, interfaces, and decisions. Step 3, a task list breaks the design into ordered, reviewable steps, each with a test, and the developer approves each one. Step 4, agent skills are folders with a SKILL.md file; the agent sees only names and descriptions until a request needs a skill, and in the chapter's example the always-on summary is 21 words against 444 for all bodies. Step 5, to deploy, wrap the agent in an entrypoint with BedrockAgentCoreApp, then configure and launch it with the starter toolkit to get an AgentCore Runtime endpoint. Step 6, applications call invoke_agent_runtime with a session ID, and the specification is kept in step with every change.
:width: 95%
:align: center
:class: anim-fig

Figure AG5.2: From spec to service: requirements, design, tasks, skills, and AgentCore Runtime
```

### Check your understanding: EARS

Try this question before you open the answer. Which EARS template fits *If the payment service does not respond within
5 seconds, the checkout page shall show a retry message*?

- **A.** Ubiquitous
- **B.** Event-driven
- **C.** State-driven
- **D.** Unwanted behavior

```{admonition} Answer
:class: dropdown
**D.** The sentence handles a failure condition, written IF *condition*, THEN THE *system* SHALL *action*.
Event-driven requirements cover normal triggers, state-driven ones cover behavior while in a state, and ubiquitous
ones cover behavior that always applies.
```

### Check your understanding: skill descriptions

Try this question before you open the answer. An agent has a well-written returns skill that it never activates. What
is the most likely cause?

- **A.** The description does not say when to use the skill, so requests never match it
- **B.** The instructions are too long, so the agent stops reading them before the end
- **C.** The references folder is empty, so the agent treats the skill as incomplete
- **D.** The skill was not pasted into the system prompt, so the agent cannot see it

```{admonition} Answer
:class: dropdown
**A.** Before activation the agent sees only names and descriptions. It reads the body and the references only after
activation, so their length or absence cannot prevent it, and progressive disclosure exists so that skills do not have
to sit in the system prompt.
```

## Key takeaways

- Specifications keep requirements, design, and tasks in step; write requirements in EARS form so each one is testable.
- Trace design to requirements, build in small reviewed tasks, and update the specification with every change.
- Skills package instructions and tools perform actions; progressive disclosure keeps unused skills out of context.
- Review and pin skills like code, and enforce tool permissions in code, not in a skill's front matter.
- Deploy with an entrypoint, configure and launch, invoke by ARN and session, and clean up afterward.

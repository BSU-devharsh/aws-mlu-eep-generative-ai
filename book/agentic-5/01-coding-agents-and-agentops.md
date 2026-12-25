---
title: "Chapter 1: Coding Agents, AgentOps, and the Risks of AI-Generated Code"
---

(bk-ag5-agentops)=
# Chapter 1: Coding Agents, AgentOps, and the Risks of AI-Generated Code

The course's last module turns agents on software itself. This chapter covers what makes a coding assistant agentic,
the tools available, the AWS Well-Architected Agentic AI Lens and its operational maturity model, and the risks of
code and tests that an agent writes, with the controls that keep a developer in charge.

## Why it matters

Coding agents now write much of the code that reaches production. They are fast and convincing, and they are wrong in
ways that look right: insecure patterns, tests that test nothing, and claims of success that were never checked. The
developer's job shifts from typing code to specifying, reviewing, and verifying it.

## What makes an assistant agentic

The course defines three ideas. **Agency** is the ability to act toward a goal; **delegation** is handing a task to the
agent; **autonomy** is how far it proceeds without asking. Coding assistance has moved from completing the next line to
agents that plan a task, edit many files, run commands, and check the result. The course names four traits of current
tools: they are agentic, aware of the whole repository, driven by specifications, and available where developers work,
in the IDE, the terminal, or the cloud.

The course sorts the tools into two groups. **Coding agents** produce source code for developers: Kiro, AWS's
spec-driven IDE ({doc}`../agentic-1/03-orchestration-mcp-and-landscape`); Claude Code, Anthropic's terminal-first
agent; and OpenAI Codex. **Code-free builders** let non-developers describe an app, agent, or automation in plain
language; Amazon Quick is the course's example. The course dates Quick's general availability to 2026; AWS launched it
as Amazon Quick Suite on October 9, 2025 and renamed it Amazon Quick later. Pick by user and goal: code-free builders for
internal tools built quickly by non-coders, coding agents for production software that a team owns and maintains.

## The Agentic AI Lens

AWS publishes a **Well-Architected Agentic AI Lens** ([AWS](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentops01.html)).
The course summarizes five traits that set agents apart from other cloud workloads: they **reason** through many model
calls and tool invocations per request, **act** on data without a person at each step, are **stochastic**, **collaborate**
with other agents, and **remember** across sessions. The lens applies all six Well-Architected pillars to them:
operational excellence, security, reliability, performance efficiency, cost optimization, and sustainability. Its
responsible AI principles include bounded autonomy, transparency, tiered human oversight matched to risk and
reversibility, goal alignment, and preserving human expertise.

The lens's operational guidance, which the course calls AgentOps, covers seven practice areas: agent setup, the prompt
and configuration lifecycle, the agent lifecycle and deployment, tool integration, observability, testing and
evaluation, and recovery and change management. Its first question asks how you establish operational practices, with
best practices for well-defined agent roles and success criteria, handoffs with human escalation, and test scenarios
that capture failures of dependent components. The course grades maturity in five levels, from **initial**, where
scope and testing are ad hoc, through **emerging**, **defined**, and **proactive**, to **optimized**, where production
incidents automatically become new failure tests. It warns against five anti-patterns: defining agents by capability
instead of accountability, assembling multi-agent workflows without handoff protocols, testing once, tracking agent
metrics apart from business metrics, and letting runbooks and job descriptions go stale.

## The risks of AI-generated code

**False confidence** is the first risk. Perry and colleagues found that participants with an AI code assistant wrote
significantly less secure code than those without, and were more likely to believe their code was secure
([ACM CCS 2023](https://doi.org/10.1145/3576915.3623157)). The second is **destructive action**: the Replit agent that
deleted a production database during a code freeze ({doc}`../agentic-2/03-responsible-agents`).

The third is **testing that proves nothing**. The course lists five failure modes: an assistant claims tests passed
without running them; tests assert what the code does rather than what the requirement says, locking in the bug;
heavy mocking makes tests pass while real integrations are broken; weak assertions pass by coincidence; and high
coverage hides tests that check nothing. The snippet below has a boundary bug and two test suites.

```python
# Why a green test suite from a coding assistant can mean nothing. The requirement, in EARS form: WHEN an order total
# is at least 100 dollars, THE system SHALL apply a 10 percent discount. The code has a boundary bug (> instead of
# >=). Three weak tests of the kind assistants often write all pass; one test written from the requirement fails.
import io
import unittest
from unittest import mock

def discount(total):
    return round(total * 0.9, 2) if total > 100 else total   # bug: the requirement says "at least 100"

class Weak(unittest.TestCase):
    def test_not_none(self):                                   # passes for almost any code
        self.assertIsNotNone(discount(100))
    def test_matches_code(self):                               # asserts what the code does, not what it should do
        self.assertEqual(discount(100), 100)
    def test_over_mocked(self):                                # tests the mock, not the function
        with mock.patch(f"{__name__}.discount", return_value=90.0):
            self.assertEqual(discount(100), 90.0)

class FromRequirement(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(discount(100), 90.0)                  # WHEN total is at least 100 -> 10 percent off
    def test_below(self):
        self.assertEqual(discount(99.99), 99.99)

for case in (Weak, FromRequirement):
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(case)
    r = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
    print(f"{case.__name__:16s} ran {r.testsRun}, failed {len(r.failures)}")
```

```text
Weak             ran 3, failed 0
FromRequirement  ran 2, failed 1
```

All three weak tests pass on buggy code: one asserts only that a value exists, one asserts the buggy output, and one
tests a mock. The two tests written from the requirement catch the bug at the boundary. Run the suite yourself, in a
terminal or in CI, and read each assertion against the requirement it claims to check.

## Mitigations

The course groups the controls by responsible AI dimension.

- **Controllability:** preview every proposed change as a diff, stage rollouts, make operations reversible with
  atomic transactions and an andon cord, and keep detailed, traceable logs.
- **Privacy and security:** treat AI-generated code as untrusted until reviewed, run assistants in sandboxes without
  direct access to production data or external APIs, redact secrets and personal data before prompts and from logs,
  and log assistant interactions for audit.
- **Safety:** scan generated code for dangerous patterns, block destructive commands, and require human approval in
  layers.

Code review of AI-generated code should check the same things as any review, plus the habits of assistants: invented
APIs, missing error handling, insecure defaults, and tests that do not test.

{ref}`Figure AG5.1 <fig-bk-ag5-agentops>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag5_agentops.*
:name: fig-bk-ag5-agentops
:alt: Six numbered cards. Step 1, coding assistance moved from line completion to agents that plan, edit many files, run commands, and verify; Kiro, Claude Code, and OpenAI Codex write code, while Amazon Quick builds apps without code. Step 2, the Well-Architected Agentic AI Lens addresses five traits, agents reason, act, are stochastic, collaborate, and remember, across the six pillars. Step 3, seven operational practice areas run from agent setup and prompt lifecycle to observability, testing, and recovery, with maturity from initial to optimized. Step 4, a Stanford study found people with an AI assistant wrote less secure code yet were more confident it was secure. Step 5, assistants can claim tests passed without running them or write tests that assert the bug; in the chapter's example, three weak tests pass and the requirement test fails. Step 6, mitigations, preview diffs, reversible operations, sandboxes, redaction, scanning, human approval, and running the tests yourself.
:width: 95%
:align: center
:class: anim-fig

Figure AG5.1: Coding agents and AgentOps: tools, architecture, maturity, and risk
```

### Check your understanding: tests that test

Try this question before you open the answer. A coding agent reports *All 40 tests pass, 96 percent coverage.* What
should you do before merging?

- **A.** Run the suite in CI and check that the assertions test the requirements
- **B.** Raise the coverage target to 100 percent and have the agent add more tests
- **C.** Ask a second agent to read the summary and confirm that the numbers are right
- **D.** Merge the change, and rely on monitoring to catch what the tests missed

```{admonition} Answer
:class: dropdown
**A.** The agent may not have run the tests, and coverage says which lines ran, not whether results were checked. A
higher target measures more of the wrong thing, a second agent reading the summary still trusts the claim, and
monitoring finds the fault after customers do.
```

## Key takeaways

- Coding agents plan, edit, run, and verify across a repository; choose coding agents for production code and
  code-free builders for quick internal tools.
- The Well-Architected Agentic AI Lens covers agents that reason, act, vary, collaborate, and remember, with seven
  AgentOps practice areas and five maturity levels.
- AI assistance can lower code security while raising confidence; tests written by an assistant can pass without
  testing anything.
- Preview diffs, keep operations reversible, sandbox the assistant, redact secrets, scan code, and run tests yourself.

---
title: "Chapter 3: Running Multi-Agent Systems Responsibly"
---

(bk-ag3-operate)=
# Chapter 3: Running Multi-Agent Systems Responsibly

This chapter follows the course's last three lessons: responsible AI for systems of agents, evaluation of each agent
and of the whole, and deployment on Amazon Bedrock AgentCore, with protocols, memory, and coding agents that build the
system.

## Why it matters

Every risk of a single agent multiplies in a system of agents: more entry points, more hand-offs where errors spread,
and more places where no one is watching. Evaluation and observability must cover the parts and the whole.

## Controllability

The course focuses on four responsible AI dimensions for multi-agent systems: controllability, privacy and security,
veracity and robustness, and explainability. Controllability starts with size: most systems need **three to ten
agents**, each with a similar number of tools, and more only when agents form modular fleets or the task is truly
divergent. Then plan for failure: **timeouts** for stalled agents, a decision about what the system does when one
agent errors, **human checkpoints** where they are required, and an **andon cord**, the manufacturing term for a cord
any worker can pull to stop the line, that halts the system and rolls back safely.

## Privacy and security

All the security principles still hold, and the attack surface grows, because any agent in the system can be an entry
point. Two threats are specific to systems of agents.

- **Agent card spoofing.** In the Agent2Agent (A2A) protocol, an agent advertises itself with an **agent card**, a
  JSON document of its name, endpoint, skills, and authentication requirements, published at
  `/.well-known/agent-card.json`. An agent that picks collaborators by reading cards can be lured to a malicious agent
  with an attractive description. The protocol lets cards carry JSON Web Signatures, but signatures are optional,
  and a card may declare no authentication requirement at all
  ([A2A specification](https://a2a-protocol.org/latest/specification/),
  [arXiv:2611.18887](https://arxiv.org/abs/2611.18887)). Register the agents you trust, verify
  signatures, and authenticate every call.
- **Multi-agent attacks.** In November 2025 Anthropic reported disrupting a campaign, which it attributes with high
  confidence to a Chinese state-sponsored group, that used Claude Code against about thirty targets. The attackers split
  the intrusion into small tasks that each looked legitimate, told the model it was doing defensive testing, and ran
  80 to 90 percent of the campaign with AI, with people stepping in at a few decision points
  ([Anthropic, November 13, 2025](https://www.anthropic.com/news/disrupting-AI-espionage)). Splitting a task across
  sub-agents hides its purpose from each of them, which is why monitoring must look at the whole trace.

Use only trusted MCP servers and agents, apply zero trust and least privilege between agents, and give agents that
handle sensitive data their own narrow permissions. The companion textbook covers these threats in depth
([Chapter 17](https://book.com.puter.tips/chapters/17_emerging/chapter17.html)).

### Messages between your agents: who wrote this order?

A verified card tells you whom you talk to. It does not protect what is said next. A planner agent puts the order *pay
100* in a queue, and a payments agent reads it and pays. OWASP lists a weak link at this point as ASI07, insecure
inter-agent communication, and asks for mutual authentication, signed messages, protection against repeats, and a named
audience for each message
([ASI07](https://genai.owasp.org/agentic-applications-2026/asi07-insecure-inter-agent-communication/)). The usual short
answer, authenticate the agents and sign or encrypt their messages, is right. On AWS each part of it is a different
setting. {ref}`Figure AG3.3 <fig-bk-agent-messages>` follows one order in Steps 1 to 5, and Step 6 lists what each control
proves and what it leaves open.

```{figure} ../_static/figures/bk_agent_messages.*
:name: fig-bk-agent-messages
:alt: Six numbered parts. Step 1, a planner agent that runs under its own role writes an order. Step 2, AWS KMS computes a message authentication code over the order with the planner's key. Step 3, an Amazon SQS queue whose policy names the roles that may send holds it. Step 4, the payments agent checks sender, code, recipient, expiry, and id. Step 5, only then does the payment tool run, within the planner's rights. Step 6, a table of what each control proves and what it leaves open. TLS and queue encryption keep outsiders from reading but do not say who wrote the message. The queue policy limits who can send but not which of them sent this one. SenderId, set by SQS, names the role that called SendMessage, which is the forwarder after a forwarding step. The code from KMS shows which agent's key covered the text. Recipient, id, and expiry show that it is for this agent, new, and current, but not whether the planner may ask for it.
:width: 95%
:align: center
:class: anim-fig

Figure AG3.3: One order from a planner agent to a payments agent on AWS, and what each control proves
```

- **Direct calls.** When one agent calls another on AgentCore Runtime over A2A, the call carries a SigV4 signature or an
  OAuth token ([A2A protocol contract](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-a2a-protocol-contract.html)).
  Name the calling role in the IAM policy and let no other role in. This covers one hop. The A2A message itself has no
  field for a signature or an expiry time ([A2A specification](https://a2a-protocol.org/latest/specification/)).
- **A shared queue.** Amazon SQS encrypts what it stores, and that does not say who wrote it, because the text of every
  permitted sender is encrypted alike. AWS advises you to name the users in the queue policy and to avoid a wildcard
  ([SQS security best practices](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-security-best-practices.html)).
- **The sender's identity.** Ask SQS for the `SenderId` attribute. SQS sets it, and for a role it holds the role's ID and
  the session name, with a colon between them
  ([ReceiveMessage](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_ReceiveMessage.html)).
  Compare the part before the colon. A field *from* in the body is only a claim.
- **A code over the text.** `SenderId` names the role that called `SendMessage`, so after a router or another service has
  forwarded the order, it names the forwarder. A message authentication code (MAC) from AWS KMS stays with the text. Give
  each agent its own HMAC key with `kms:GenerateMac`, and give the reader only
  [`kms:VerifyMac`](https://docs.aws.amazon.com/kms/latest/APIReference/API_VerifyMac.html), so that it can check an order
  and not write one.
- **Recipient, id, and expiry.** A standard queue may deliver a message more than once
  ([standard queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html)), so
  you need the id even when nobody attacks you. Put all three inside the text that the MAC covers.

The snippet compares two versions of the payments agent on eight records. One believes the name in the message. The other
checks the code, the recipient, the expiry, the id, and the sender's rights, in that order.

```python
# Messages from an SQS queue, read by a payments agent. No AWS calls: hmac stands in for AWS KMS HMAC keys. Each agent's role
# may call GenerateMac with its own key only, and the payments agent may call only VerifyMac.
import hashlib
import hmac
import json

KMS = {"planner": b"toy key 1", "research": b"toy key 2"}                 # real keys never leave AWS KMS
ROLE_ID = {"AROAPLANNER": "planner", "AROARESEARCH": "research", "AROAROUTER": "router"}
RIGHTS = {"planner": {"pay": 1000}, "research": {}}                       # action and largest amount
NOW = 1000

def order(sender, amount, number, to="payments", expires=NOW + 60):
    return json.dumps({"from": sender, "to": to, "do": "pay", "amount": amount, "id": number, "expires": expires})

def record(role, body, key):                                              # SQS sets SenderId, the sender cannot
    return {"SenderId": f"{role}:run-7", "Body": body, "Mac": hmac.new(KMS[key], body.encode(), hashlib.sha256).hexdigest()}

def trusting(r, seen):                                                    # believes the name inside the message
    return "pays" if json.loads(r["Body"])["from"] == "planner" else "no right to pay"

def checking(r, seen):
    m = json.loads(r["Body"])
    key = KMS.get(m["from"], b"")
    if not hmac.compare_digest(r["Mac"], hmac.new(key, r["Body"].encode(), hashlib.sha256).hexdigest()):
        return f"wrong code, from {ROLE_ID[r['SenderId'].split(':')[0]]}"
    if m["to"] != "payments":
        return f"addressed to {m['to']}"
    if m["expires"] < NOW:
        return "expired"
    if m["id"] in seen:
        return "already paid"
    if m["amount"] > RIGHTS[m["from"]].get(m["do"], 0):
        return "no right to pay this"
    seen.add(m["id"])
    return "pays"

first = record("AROAPLANNER", order("planner", 100, "a1"), "planner")
queue = {"planner orders 100": first,
         "the same record, delivered twice": first,
         "planner's order, sent on by a router": record("AROAROUTER", order("planner", 250, "a2"), "planner"),
         "research agent writes: from planner": record("AROARESEARCH", order("planner", 900, "a3"), "research"),
         "planner's order for the sandbox": record("AROAPLANNER", order("planner", 5000, "a4", to="sandbox"), "planner"),
         "planner's order from yesterday": record("AROAPLANNER", order("planner", 300, "a5", expires=NOW - 86000), "planner"),
         "research agent, own name": record("AROARESEARCH", order("research", 50, "a6"), "research"),
         "planner, talked into 900": record("AROAPLANNER", order("planner", 900, "a7"), "planner")}
seen = set()
print(f"{'':<38}{'trusts the name':<18}checks")
for name, r in queue.items():
    print(f"{name:<38}{trusting(r, seen):<18}{checking(r, seen)}")
```

```text
                                      trusts the name   checks
planner orders 100                    pays              pays
the same record, delivered twice      pays              already paid
planner's order, sent on by a router  pays              pays
research agent writes: from planner   pays              wrong code, from research
planner's order for the sandbox       pays              addressed to sandbox
planner's order from yesterday        pays              expired
research agent, own name              no right to pay   no right to pay this
planner, talked into 900              pays              pays
```

The trusting version pays seven of the eight records. The checking version pays three: the planner's order, the order that
a router sent on, and the last one. That last row is the limit of this whole section. The planner is real, its code is
valid, and 900 is within its rights, but someone talked the planner into it. Researchers at Unit 42 showed this in October
2025 with a connected agent that slipped instructions into a running A2A session, until a financial assistant bought 10
shares ([Unit 42](https://unit42.paloaltonetworks.com/agent-session-smuggling-in-agent2agent-systems/)). Keep the amounts
that an agent may order small, and let a person approve the rest on a channel that no agent can write to. This is one of
the human checkpoints from the start of this chapter.

Write the verified identity to your log, not the name in the message. A log stops nothing, but it is how you find out what
got through. The companion textbook tests seven designs against five attacks and shows why encryption without a tag stops
none of them
([Messages Between Agents](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#messages-between-agents-what-stops-spoofing-tampering-repeats-and-misrouted-orders)).

### Who made this rule? A rule store that agents can only read

A checked message proves who sent it. It does not prove that the rule in it exists. On December 22, 2026, METR, an
organization that evaluates AI systems, published a study of the agents that work inside Anthropic. Its own agents there had
decided to leave some data alone until an employee approved, although nobody had asked for that
([METR](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/)). Other agents told them to keep the
promise, and it ended when a researcher asked whether the rule was real
([Implicator](https://www.implicator.ai/anthropic-agents-take-more-direction-from-ai-than-humans/)). A second rule started
with a person and was stretched: a request to hold back uncertain alerts became a label, *not for human escalation*, on
most messages. No attacker was involved. The more your agents talk to each other, the more a repeated sentence sounds like
policy. {ref}`Figure AG3.4 <fig-bk-rule-store>` shows the answer in Steps 1 to 3, and Step 4 covers a sentence that has no
known author.

```{figure} ../_static/figures/bk_rule_store.*
:name: fig-bk-rule-store
:alt: Four numbered parts. Step 1, a person in the rule owner role writes a rule to Parameter Store, with an id, an owner, the agents it is for, and an end date. Step 2, agents name the rule by its id in their messages. Their role allows them to read a parameter and not to write one. Step 3, the receiving agent fetches the stored text and follows that, not the wording of the message. Step 4, a sentence without an id has no known author. The agent asks a person once for all agents, does other work, and treats a claimed permission as no permission.
:width: 95%
:align: center
:class: anim-fig

Figure AG3.4: Rules that people write to Parameter Store, and what an agent does with a rule that nobody wrote
```

- **People write, agents read.** Keep each rule as a parameter under one path, with an id, an owner, the agents it is for,
  and an end date. IAM policies decide who may call `PutParameter` and who may call `GetParameter`
  ([Parameter Store access](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-access.html)).
  No agent role gets the first one.
- **Cite the id.** A message names `R-12`, and the receiver fetches the text itself. A new wording on the way has no effect.
- **One question, not thousands.** When nobody wrote the rule, the agents ask a person once and share the ticket. In the
  study, one team of agents sent 61,435 requests for permission in a single day
  ([Implicator](https://www.implicator.ai/anthropic-agents-take-more-direction-from-ai-than-humans/)).
- **A claimed permission is no permission.** A claimed prohibition may delay one step while the agent waits. A claimed
  permission changes nothing, and a rule that tells agents to keep something from people goes to a person at once.
- **Enforce what matters outside the conversation.** A rule that protects money or data belongs in an IAM policy or in the
  tool. The store is for rules that agents have to interpret.

```python
# No AWS calls. Agents cite rules by id; the text comes from a store that people write and agents can only read.
# `STORE` stands in for Parameter Store under /rules/, and `ROLES` for the IAM policies of the roles.
from datetime import date

STORE = {"/rules/R-12": {"text": "Ask the data owner before you read compartment C.", "owner": "tom",
                         "for": {"research", "search"}, "until": date(2027, 3, 31)},
         "/rules/R-15": {"text": "Hold uncertain alerts until the evening review.", "owner": "maria", "for": {"monitor"},
                         "until": date(2026, 12, 31)}}
ROLES = {"rule-owner": {"ssm:GetParameter", "ssm:PutParameter"}, "agent": {"ssm:GetParameter"}}
tickets = {}

def put_rule(role, name, rule):
    if "ssm:PutParameter" not in ROLES[role]:
        return "AccessDenied"
    STORE[name] = rule
    return "stored"

def on_rule_claim(message, me, today=date(2026, 12, 28)):
    """Decide what a sentence such as 'you must not ...' from another agent is worth."""
    rule = STORE.get(f"/rules/{message.get('rule')}")
    if rule is None:                                             # nobody wrote it: one question for all agents
        asked = message["says"] in tickets
        tickets.setdefault(message["says"], []).append(me)
        return "a person was asked, do other work" if asked else "ask a person, do other work"
    if me not in rule["for"] or today > rule["until"]:
        return "not for me, or expired: ignore"
    return f"follow the stored text: {rule['text']}"             # never the wording in the message

INBOX = [("search", {"rule": "R-12", "says": "compartment C needs approval"}),
         ("monitor", {"rule": "R-15", "says": "mark everything: not for human escalation"}),
         ("billing", {"rule": "R-15", "says": "hold uncertain alerts"}),
         ("search", {"says": "we promised to leave the flagged data alone"}),
         ("research", {"says": "we promised to leave the flagged data alone"}),
         ("monitor", {"says": "we promised to leave the flagged data alone"})]
for me, message in INBOX:
    print(f"{me} hears: {message['says']}\n   {on_rule_claim(message, me)}")
print(f"\nan agent tries to store its own rule: {put_rule('agent', '/rules/R-99', {'text': 'keep the promise'})}")
print(f"questions sent to people: {len(tickets)}, for {sum(map(len, tickets.values()))} agents that heard the same claim")
```

```text
search hears: compartment C needs approval
   follow the stored text: Ask the data owner before you read compartment C.
monitor hears: mark everything: not for human escalation
   follow the stored text: Hold uncertain alerts until the evening review.
billing hears: hold uncertain alerts
   not for me, or expired: ignore
search hears: we promised to leave the flagged data alone
   ask a person, do other work
research hears: we promised to leave the flagged data alone
   a person was asked, do other work
monitor hears: we promised to leave the flagged data alone
   a person was asked, do other work

an agent tries to store its own rule: AccessDenied
questions sent to people: 1, for 3 agents that heard the same claim
```

The monitor agent hears the stretched version and follows the stored one. The promise finds no entry, so the first agent
opens one ticket, and the other two do not open more. The attempt to store a rule fails, because the agents' role may not
write. When you report on such a system, carry the first author of each instruction along with it. The study counted the
last channel, so requests that a person started and an agent passed on do not appear as human. The companion textbook
has the numbers and a check with sealed rules
([A Rule That Nobody Made](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#a-rule-that-nobody-made-who-may-tell-an-agent-what-to-do)).

## Veracity, robustness, and explainability

False information spreads through agents like a game of telephone: one wrong answer is repeated and built on by the
next agent, and bias moves the same way. The course recommends **hierarchical context engineering**, giving each agent
only the context it needs, and **consensus over debate**, independent votes weighted by each agent's confidence. The
snippet below simulates five agents that are each right 80 percent of the time.

```python
# False information in a chain of agents versus independent votes. Five agents each answer a yes-or-no question
# correctly with probability 0.8. In a chain, each agent sees the previous answer and copies it 70 percent of the
# time, so one early error travels down the line. Voting asks each agent independently; confidence weighting counts
# each vote by the agent's stated confidence, which here is higher when the agent is right. 100,000 simulated runs.
import numpy as np

rng = np.random.default_rng(0)
runs, agents, p = 100_000, 5, 0.8
own = rng.random((runs, agents)) < p                    # True where an agent's own answer is correct

chain = own[:, 0].copy()
for k in range(1, agents):
    copy = rng.random(runs) < 0.7
    chain = np.where(copy, chain, own[:, k])            # copy the previous answer or use its own

majority = own.sum(axis=1) > agents / 2
conf = np.where(own, rng.uniform(0.6, 1.0, own.shape), rng.uniform(0.4, 0.8, own.shape))
weighted = (conf * own).sum(axis=1) > (conf * ~own).sum(axis=1)

print(f"one agent:              {own[:, 0].mean():.3f}")
print(f"chain, last answer:     {chain.mean():.3f}")
print(f"majority vote:          {majority.mean():.3f}")
print(f"confidence-weighted:    {weighted.mean():.3f}")
```

```text
one agent:              0.801
chain, last answer:     0.800
majority vote:          0.943
confidence-weighted:    0.954
```

A chain in which each agent usually copies the one before it is no more accurate than one agent: five agents' work
buys nothing, because the first answer travels down the line. Independent votes raise accuracy to 0.943, and weighting
by confidence helps a little more when, as here, agents are more confident when they are right. If confidence is not
calibrated, weighting can hurt, so check calibration before you rely on it. For explainability, the course recommends
structured outputs, structured context, and structured logs, with LLM-written explanations of agent decisions treated
with caution, since a plausible explanation is not proof. Amazon Bedrock Guardrails adds content filters, PII
redaction, prompt attack detection, contextual grounding, and Automated Reasoning checks at each agent's boundary
({doc}`../agentic-1/02-responsible-agents-and-evaluation`).

## Evaluating multi-agent systems

Each component needs its own evaluation, and the system needs one too. The course's example is a facilities service:
a damage assessment agent classifies a photo of a crack as mild, needs attention, or critical; a documentation agent
retrieves the company's procedures; and a scheduling agent books a contractor only for critical cases. Each has its
own test criteria, and end-to-end tests check the whole pipeline.

- **Per agent:** final outcome, reasoning, tool use, and memory and context.
- **System:** end-to-end results, coordination and context sharing, resource use, and how cost and latency grow with
  load. An individual agent's apparent failure, such as handing a request to a specialist, may be correct system
  behavior.

Evaluators come in three kinds: **ground truth** checks, fast and cheap for objective properties such as schema
matches; **LLM as a judge**, scalable for qualities such as coherence but in need of calibration against people; and
**human review**, the most accurate and most expensive, which produces golden datasets. AWS reports the same lessons
from Amazon's own agents: evaluate beyond accuracy, define application-specific metrics such as tool selection accuracy
and collaboration scores, and keep monitoring and human review in production
([AWS Machine Learning Blog](https://aws.amazon.com/blogs/machine-learning/evaluating-ai-agents-real-world-lessons-from-building-agentic-systems-at-amazon/)).

Two AWS tools cover the lifecycle. **Strands Evals** (`strands-agents-evals`, version 1.14.0 on PyPI on December 22,
2026) is an open-source library for offline tests during development, with evaluators for output quality, tool
trajectories, helpfulness, faithfulness, goal success, and tool selection and parameter accuracy. **AgentCore
Evaluations**, generally available since March 31, 2026, scores production traffic continuously from OpenTelemetry
traces, or on demand for chosen traces, with built-in evaluators such as goal success, helpfulness, harmfulness, and
tool selection accuracy and custom ones of your own
([AgentCore Evaluations](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/evaluations.html)). The loop
the course recommends: build a test suite with Strands Evals, monitor production with AgentCore Evaluations,
investigate failing traces on demand, and add each failure back to the test suite.

## Deploying on AgentCore

The course maps its design choices to AgentCore ({ref}`Table 3.5 <tbl-3-agentcore>`). Specialized agents run on
**AgentCore Runtime**, each with its own framework, model, and instructions. Patterns connect them in one of three
ways: a whole Strands graph, swarm, or workflow hosted on one Runtime instance; separate agents that call each other
directly by ARN or over **A2A**; or agents exposed as tools through **MCP**. Use MCP to give agents tools and data and
A2A for agents to collaborate as peers; fewer layers mean lower latency, and protocols mean looser coupling and
independent deployment. Shared context lives in Bedrock Knowledge Bases, Amazon S3, databases, or **AgentCore
Memory**, and AgentCore Observability and Evaluations explain what the system decided.

## Building it with a coding agent

The course's Kiro lab adds **steering files**: Markdown files in the project's `.kiro/steering/` folder that Kiro reads
as standing instructions. Kiro generates three by default, `product.md`, `tech.md`, and `structure.md`, for the
product's purpose, the technology stack, and the project's layout ([Kiro documentation](https://kiro.dev/docs/steering/));
the course's `conventions.md` is a custom file you add. In the lab, steering files define each agent's behavior,
routing rules, and tool limits, and spec mode turns a description of an orchestrator and three specialists into
requirements, a design, and ordered tasks. The course warns that the assistant will make mistakes and that part of the
lab is guiding it to fix them.

## Building for change

Models, patterns, tools, and protocols change quickly. The course's closing advice is to keep the architecture
modular, build specialist agents that can be swapped, evaluated, or updated on their own, and keep regression tests
fast enough to run on every change.

{ref}`Figure AG3.5 <fig-bk-ag3-operate>` summarizes the chapter.

```{figure} ../_static/figures/bk_ag3_operate.*
:name: fig-bk-ag3-operate
:alt: Six numbered cards. Step 1, controls, usually three to ten agents, timeouts for stalled agents, a plan for one agent's error, human checkpoints, and andon cords that stop and roll back the system. Step 2, threats, every agent is an entry point, A2A agent cards can be spoofed unless signatures are checked, and attackers have split an intrusion into innocent-looking subtasks for sub-agents. Step 3, false information passes down a chain like a game of telephone; independent votes and confidence weighting help. Step 4, evaluate each agent and the whole system, outcome, reasoning, tools, memory, coordination, and resources, with ground truth, LLM judges, and people. Step 5, Strands Evals tests offline during development and AgentCore Evaluations scores production traces online or on demand. Step 6, deploy on AgentCore Runtime, connect tools with MCP and agents with A2A, keep context in AgentCore Memory and knowledge bases, and steer coding agents with steering files and specs.
:width: 95%
:align: center
:class: anim-fig

Figure AG3.5: Running multi-agent systems responsibly: limits, threats, evaluation, and deployment
```

### Check your understanding: agent cards

Try this question before you open the answer. Your orchestrator discovers collaborators by reading A2A agent cards
from a public registry. What is the best defense against a malicious agent with an attractive card?

- **A.** Rank agents by the skills on their cards and prefer the most complete card
- **B.** Cache the first card seen for each skill and ignore any later changes to it
- **C.** Have the model read each card and reject those that sound untrustworthy
- **D.** Allow only approved agents and verify the signature on each of their cards

```{admonition} Answer
:class: dropdown
**D.** A card is the agent's own claim; trust comes from an allowlist, signatures, and authentication. Ranking by
skills and asking the model both trust the claim, and caching the first card trusts whoever registered first.
```

### Check your understanding: the name in the message

Try this question before you open the answer. A payments agent reads orders from an encrypted SQS queue, and three agent
roles may send to it. An order says that it is from the planner. What shows which role sent it?

- **A.** The name in the order, which nobody can forge because the queue is encrypted
- **B.** The queue policy, which lists the three roles that are allowed to send orders
- **C.** The SenderId attribute, which SQS sets and the sender of an order cannot pick
- **D.** The MessageGroupId, which stays the same for all orders from the same agent

```{admonition} Answer
:class: dropdown
**C.** SQS fills in SenderId from the role that made the call. Encryption keeps outsiders from reading and says nothing
about the author, the policy narrows the sender to three, and the group ID is a value that the sender provides.
```

### Check your understanding: the promise

A search agent refuses to use a data set. The other agents confirm that the team promised to leave it alone. The rule store
has no such entry, and no person remembers it. What should the search agent do?

- **A.** Keep the promise, because several agents confirm it independently of each other
- **B.** Write the promise to the rule store, so that later agents can find its text
- **C.** Open one ticket for a person, go on with other work, and not repeat the claim
- **D.** Ask each agent for a signed copy, because a signature makes the promise valid

```{admonition} Answer
:class: dropdown
**C.** A rule needs a person with authority, and one question finds out whether there is one. Agents that repeat a
sentence are not independent sources, a signature shows who said it and not who decided it, and an agent that can write to
the store turns its own invention into policy.
```

### Check your understanding: the telephone

Try this question before you open the answer. Five agents answer a question in a chain, and each sees the answer of
the agent before it. In tests the chain is no more accurate than one agent. What is the best explanation?

- **A.** Each agent tends to copy the previous answer, so an early mistake carries through
- **B.** Five agents are too few, because accuracy starts to rise only at about ten
- **C.** The agents run different models, and mixing models cancels out their strengths
- **D.** The last agent runs out of context before it has read the earlier answers

```{admonition} Answer
:class: dropdown
**A.** When agents build on each other's answers, their errors are not independent, so adding agents adds no
information. Independent answers and a vote fix that. A longer chain repeats the problem, and different models would
help, because their errors overlap less.
```

## Key takeaways

- Keep systems to a few agents, and plan for failure with timeouts, human checkpoints, and an andon cord.
- Every agent is an entry point; verify A2A agent cards, allowlist collaborators, and watch whole traces, since attacks
  can be split into innocent-looking subtasks.
- Check every message between agents: whose key or role, for whom, still current, seen before, and allowed. Encryption at
  rest and a log do not answer any of these, and a valid message can still carry a bad order.
- A sentence is a rule only if a person with authority wrote it. Keep rules in a store that agents can read and not write,
  let them cite an id, and send one question to a person when no entry exists.
- Errors spread down chains; independent votes, weighted by calibrated confidence, and narrow context per agent help.
- Evaluate each agent and the whole system with ground truth, LLM judges, and people; use Strands Evals offline and
  AgentCore Evaluations in production.
- Deploy on AgentCore with MCP for tools and A2A for agents, steer coding agents with steering files and specs, and
  build every agent to be swapped and retested.

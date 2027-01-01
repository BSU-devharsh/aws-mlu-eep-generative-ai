---
title: "Evaluating LLMs"
---

# Chapter 1: Evaluating LLMs

This chapter explains how to tell how good a language model is. It covers why evaluation matters and why it is hard, the range of approaches from benchmarks to human review, case studies of testing AI tools before people rely on them, hallucination and grounding, metrics for rare classes, drift, and the evaluation tools in Amazon Bedrock.

## Why it matters

Before you can use a model responsibly, you have to know how good it is, and that
turns out to be surprisingly hard. An LLM is versatile, its outputs are
subjective, and there is no single universal test. This chapter explains why
evaluation matters more than ever, surveys the spectrum of evaluation approaches
from objective metrics to human judgment, and shows how Amazon Bedrock supports
both automated and human evaluation.

## Why evaluating LLMs matters

Five forces make evaluation essential:

1. **An increasing number of core abilities.** Modern LLMs do question
   answering, content generation, logical and arithmetic reasoning, common-sense
   reasoning, code generation, and multi-hop reasoning. Each ability needs its
   own assessment.
2. **Knowledge of diverse topics.** LLMs are trained across finance, education,
   software, medicine, and more, but their knowledge can be shallow. Does the
   model's behavior align with *your* company's data, policies, and brand?
3. **Increasing visibility and influence.** As LLMs mediate how people access
   information, safety, security, and ethical implications grow, making
   responsible AI central.
4. **Going beyond content generation.** Agentic applications let LLMs execute
   actions, write and run code, query databases, call APIs, even control systems.
   Actions carry real risk and must be evaluated against security policies.
5. **LLMs acting as experts for other systems.** Models increasingly annotate
   data and even evaluate other LLMs, so their reliability compounds.

## Why evaluation is hard

Evaluating language is subjective, and an LLM is so versatile that comprehensive
evaluation is difficult. There is no universal framework, high-quality evaluation
data is scarce, and running large models for evaluation is computationally
expensive. It helps to know where LLMs typically fail: complex arithmetic and
analytical reasoning, serving as a reliable knowledge source on niche topics,
understanding and mitigating bias, avoiding **hallucinations** (false, misleading,
or fabricated content), analyzing structured data such as databases and
spreadsheets, and complying with every rule and protocol.

## The spectrum of evaluation approaches

Evaluation runs from objective to subjective.

### Metric-based evaluation

Objective metrics score performance numerically. They are easy to compute but do
not extend well to complex traits such as reasoning. {ref}`Table 2.2 <tbl-2-metrics>` lists common metrics and what each measures.

```{list-table} Table 2.2: Common objective metrics for evaluating language models
:header-rows: 1
:widths: 22 78
:name: tbl-2-metrics

* - Metric
  - What it measures
* - **Accuracy**
  - Proportion of correct predictions.
* - **Perplexity**
  - How well the model predicts the given text (lower is better).
* - **BLEU**
  - Precision-based comparison of generated text against references.
* - **ROUGE**
  - Recall-oriented overlap of generated text with references.
```

### Evaluation datasets (benchmarks)

High-quality benchmark datasets test complex traits using objective metrics.
Widely used examples:

- **MMLU** (Massive Multitask Language Understanding): general knowledge across 57
  subjects from STEM to social science.
- **HellaSwag**: natural-language inference requiring attention to intricate
  detail.
- **GSM8K**: 8,500 grade-school math problems needing multi-step arithmetic.
- **AGIEval**: standardized human exams (GRE, GMAT, SAT, LSAT, civil service).
- **Responsible AI (RAI)** frameworks: safety of chat-optimized models in
  conversation.

### When benchmark scores leak: contamination and a private held-out set

A benchmark score is fair only if the model never saw the test. **Benchmark contamination** breaks that: test items, their solutions, or close paraphrases get published, crawled, and trained on, so a high score can reflect memory instead of skill. When Scale AI wrote 1,250 new problems in the style of GSM8K, called GSM1k, accuracy fell by up to 8 percent, with the Mistral and Phi families overfit and frontier models showing little sign of it ([Zhang and colleagues](https://arxiv.org/abs/2405.00332)). Leaderboards add selection: an audit of Chatbot Arena found that one provider tested 27 private variants before a release and published only the best ([Singh and colleagues](https://arxiv.org/abs/2504.20879)). Adding more public benchmarks or leaderboards does not remove the leak, because each new public test can be crawled and optimized against the same way. A **private held-out set** that the vendors you compare have never seen gives a fairer comparison, as long as it stays private and is big enough.

{ref}`Figure 2.1 <fig-bk-benchmark-contamination>` has four panels. Step 1 shows how public scores get
inflated: test items on the web are crawled into training data, choices are tuned by watching the same test score,
and leaderboard selection tests many private variants and publishes the best. Steps 2 and 3 give the evidence: on
GSM1k, 1,250 new problems in the style of GSM8k, accuracy fell by up to 8 percent, with the Mistral and Phi families
overfit and frontier models barely affected, and The Leaderboard Illusion found one provider testing 27 private
variants before a release and the top two providers each receiving about a fifth of all Chatbot Arena data. Step 4
simulates three models with true skill of 70, 74, and 66 percent, where model C memorized 40 percent of the public
test: the public ranking is C, B, A, and the private ranking is B, A, C. Step 5 lists how to keep a private held-out
set fair: never publish it, use enough items, since 50 items leave an interval about 25 points wide, refresh it,
check for leaks with word overlap and canary strings, and match it to your task.

```{figure} ../_static/figures/bk_benchmark_contamination.*
:name: fig-bk-benchmark-contamination
:alt: Four panels. Step 1, how public scores get inflated, test items on the web are crawled with their solutions and paraphrases, they enter the training data so the model has seen the answers rather than learned the skill, choices are tuned by watching the same test score, and leaderboard providers test many private variants and publish the best, so adding more public benchmarks adds more items that can leak. Steps 2 and 3, what studies found, GSM1k from Scale AI at NeurIPS 2024, where 1,250 new problems in the style of GSM8k lowered accuracy by up to 8 percent, with the Mistral and Phi families overfit and frontier models barely affected, and The Leaderboard Illusion at NeurIPS 2025, where one provider tested 27 private variants before a release and the top two providers each received about a fifth of all Chatbot Arena data. Step 4, simulated public and private scores for three models with true skill of 70, 74, and 66 percent, where model C memorized 40 percent of the public test, so the public ranking C, B, A becomes B, A, C on the private set. Step 5, keeping a private held-out set fair, never publish it and send it only where prompts are not kept, use enough items because 50 items leave an interval about 25 points wide, refresh it, check for leaks with word overlap and canary strings, and match it to the task
:width: 95%
:align: center
:class: anim-fig

Figure 2.1: Comparing models fairly: contaminated public scores and a private held-out set
```

The snippet simulates three models with known true skill, one of which memorized 40 percent of a 1,319-item public test, the size of the GSM8K test set, and ranks them on the public test and on private sets of 500 and 50 items with 95 percent Wilson intervals.

```python
import math
import numpy as np

rng = np.random.default_rng(3)
# True skill on fresh problems, and the share of the public test each model saw in training
models = {"model A": (0.70, 0.00), "model B": (0.74, 0.05), "model C": (0.66, 0.40)}


def score(skill, memorized, n):
    seen = rng.random(n) < memorized
    return np.where(seen, True, rng.random(n) < skill).mean()


def wilson(p, n, z=1.96):
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return c - h, c + h


results = {}
for name, (skill, mem) in models.items():
    for n, m, label in ((1319, mem, "public"), (500, 0.0, "private 500"), (50, 0.0, "private 50")):
        p = score(skill, m, n)
        results[name, label] = (p, *wilson(p, n))
for label in ("public", "private 500", "private 50"):
    ranked = sorted(models, key=lambda m: results[m, label][0], reverse=True)
    print(f"{label:12} " + "   ".join(f"{m} {results[m, label][0]:.1%} [{results[m, label][1]:.0%}, "
                                     f"{results[m, label][2]:.0%}]" for m in ranked))
```

```text
public       model C 78.5% [76%, 81%]   model B 76.8% [74%, 79%]   model A 70.0% [67%, 72%]
private 500  model B 76.0% [72%, 80%]   model A 70.0% [66%, 74%]   model C 67.8% [64%, 72%]
private 50   model C 80.0% [67%, 89%]   model A 70.0% [56%, 81%]   model B 66.0% [52%, 78%]
```

Model C leads the public test and drops to last on the 500-item private set, near its true skill, so the contaminated score would have picked the weakest model. The 50-item set shows the other trap: its intervals are about 25 points wide, and by chance it ranks model C first again. On Bedrock, keep the private set in your own account, run it through Amazon Bedrock Evaluations or your own harness, and check the data retention mode first, because some models require `aws_review` retention, under which inputs may be kept for up to 30 days; the data retention section of {doc}`04-improving-security-and-safety` shows how to pin the mode. Retire items that leak or that the team has tuned against. The companion textbook adds a leak check that searches crawled text for long word sequences from each private item ([Benchmark Contamination](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#benchmark-contamination-and-private-held-out-sets)).

### Check your understanding: a fair comparison

Try this question before you open the answer. Your team must choose among three models on Bedrock for a claims
assistant. Which plan gives the fairest comparison?

- **A.** Score them on 40 recent private claims, and choose the one with the highest average
- **B.** Average their published scores on five public leaderboards, and choose the highest one
- **C.** Score them on several hundred private, representative claims, and compare the intervals
- **D.** Compare the vendors' benchmark reports on insurance tasks, and choose the best of them

```{admonition} Answer
:class: dropdown
**C.** A private set the vendors never saw avoids contamination, and enough items make the intervals narrow enough to
separate the models. Where the models allow it, use a retention mode that keeps no prompts, so that the set stays
private. Public scores and vendor reports can be contaminated or selected, and 40 items leave intervals so wide that
the ranking can be chance.
```

### Feedback-based and human evaluation

For subjective qualities, you use **A/B testing**, **LLM evaluators** (one model
judging another), and **manual human evaluation**. The practical rule: never ship
an AI-generated solution you have not evaluated. Focus on the metrics and
benchmarks that matter for *your* use case, expect to collect your own annotated
benchmark dataset, and engage human evaluators when automated metrics are not
enough.

## Measuring a classifier when one class is rare

Many evaluation tasks are classification: is this message toxic, is this transaction fraud, does this answer cite a real source. When one class is rare, **accuracy** misleads. Picture 100,000 transactions of which 517 are fraud. A model that calls every transaction legitimate is 99.48 percent accurate and catches no fraud at all. Use the **confusion matrix** instead, which counts true positives, false positives, false negatives, and true negatives, and the measures built on it:

- **Precision**: of the items the model flagged, the share that were truly positive.
- **Recall**: of the truly positive items, the share the model flagged.
- **F1 score**: the harmonic mean of precision and recall, high only when both are.
- **PR-AUC**: the area under the precision-recall curve across all thresholds. A random model scores about the share of positives, 0.005 here, so on rare classes it separates good models from weak ones more clearly than accuracy or ROC-AUC.

Then choose the decision threshold from what each mistake costs. If a missed fraud costs 100 times what a false alarm costs, the best threshold on calibrated probabilities is the false-alarm cost divided by the sum of both costs, about 0.01, far below the default of 0.5. The companion textbook works through this example with code ([Evaluating Models Under Class Imbalance](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#evaluating-models-under-class-imbalance-beyond-accuracy)).

## More metrics you will meet

A few more measures appear across model cards, papers, and security reports.

- **ROC curve and ROC-AUC.** The receiver operating characteristic curve plots the true-positive rate against the false-positive rate as the decision threshold moves. The area under it runs from 0.5, chance, to 1.0, perfect ranking. On rare classes it can look strong while precision is poor, which is why the PR curve above is the better guide there.
- **pass@k.** For code generation, the probability that at least one of k generated samples passes the unit tests. It was introduced with the HumanEval benchmark, along with an unbiased way to estimate it from n samples of which c pass: one minus the number of ways to choose k samples from the n minus c failing ones, divided by the number of ways to choose k from n {cite}`chen2021evaluating`. A high pass@10 with a low pass@1 means a person or a test suite must pick the good answer out of many.
- **Attack success rate (ASR).** In safety and security testing, the share of adversarial attempts that achieve their goal, such as jailbreak prompts that get a disallowed answer. Report it with the attack set, the number of tries, and the model settings, because the same model can score very differently against a different set.
- **Goodhart's law.** Often stated as: when a measure becomes a target, it ceases to be a good measure. A team that tunes a model to a benchmark, or a judge model to one rubric, can raise the score without improving the behavior the score was meant to reflect. Keep some evaluations out of the tuning loop, and rotate in new ones.

### Goodhart's law outside the model: rewarded numbers and shadow AI

The same law applies to the people who run a Bedrock application. Charles Goodhart's 1975 observation, that a
statistical regularity tends to collapse once pressure is placed on it for control purposes, is usually quoted in
Marilyn Strathern's shorter form, the one in the list above
([Mattson, Bushardt, and Artino, 2021](https://doi.org/10.4300/JGME-D-20-01492.1)). The Wells Fargo accounts scandal
is the standard warning: under sales targets and compensation incentives, employees opened more than two million
accounts that customers may not have authorized
([CFPB](https://www.consumerfinance.gov/enforcement/actions/wells-fargo-bank-2016/)), and the bank later agreed to pay
\$3 billion to resolve criminal and civil investigations of its sales practices
([Department of Justice](https://www.justice.gov/archives/opa/pr/wells-fargo-agrees-pay-3-billion-resolve-criminal-and-civil-investigations-sales-practices)).
The count went up; the thing it was meant to show did not.

The governance findings matter as much as the fraud. The board's own 2017 investigation traced the root cause to a
distorted sales culture and performance management system, and to a decentralized structure that gave the retail
bank's leaders too much autonomy while holding back corporate control functions
([Sales Practices Investigation Report](https://www.sec.gov/Archives/edgar/data/0000072971/000119312517118654/d375947ddefa14a.htm)).
The board clawed back about \$28 million from the former chief executive and caused the former head of the retail bank
to forfeit stock options valued at about \$47 million
([Form 8-K](https://www.sec.gov/Archives/edgar/data/0000072971/000119312517119979/d376276d8k.htm)). In 2018 the Federal
Reserve capped the bank's growth and told each director that the board had not met supervisory expectations, because
serious compliance breakdowns were not escalated to it
([Federal Reserve](https://www.federalreserve.gov/newsevents/pressreleases/enforcement20180202a.htm)), and in 2020 the
Office of the Comptroller of the Currency barred the former chief executive from banking and charged five other former
executives, including the retail bank's risk officer, the general counsel, and the chief auditor
([OCC](https://occ.gov/news-issuances/news-releases/2020/nr-occ-2020-6.html)). For a Bedrock program, the same chain
applies: whoever sets the target, whoever checks it, and whoever oversees both need the counter-metrics, and the
escalation path for a number that improved too well should be written down before anyone is paid on it.

For a team running a Bedrock assistant, the risky targets are numbers the team itself can move. Reward a team for
fewer guardrail interventions, and the cheapest path is a weaker guardrail or users who give up on the approved
assistant and paste the same data into a personal AI account, which is shadow AI that no Bedrock log records. In
Microsoft and LinkedIn's 2024 Work Trend Index, 78 percent of AI users said they bring their own AI tools to work
([Microsoft](https://news.microsoft.com/2024/05/08/microsoft-and-linkedin-release-the-2024-work-trend-index-on-the-state-of-ai-at-work/)),
so the displacement path is already well worn. Strict rules and unmanaged devices make it easier, but the root cause is
the incentive. Pair every rewarded number with counter-metrics that worsen when it is gamed, such as the attack
success rate on a fixed red-team suite, the use of the approved assistant, and an anonymous survey of personal-device
use, and add qualitative checks such as sampled transcripts and interviews. The companion textbook simulates the same
pattern for a web proxy
([When the Indicator Becomes the Target](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#when-the-indicator-becomes-the-target-goodharts-law-wells-fargo-and-displaced-shadow-ai)).

```python
# No AWS calls. Before a team is credited for a better number on its Bedrock assistant, check the numbers that would
# reveal gaming. Quarter-over-quarter values for one team (simulated).
rewarded = ("guardrail interventions per 1,000 prompts", 42.0, 9.0)        # metric, before, after: lower looks better
counters = [
    ("red-team attack success rate on a fixed suite", 0.04, 0.19, "up is bad"),
    ("prompts sent to the approved assistant per week", 5200, 3100, "down is bad"),
    ("staff using AI on personal devices (anonymous survey)", 0.18, 0.41, "up is bad"),
]
name, before, after = rewarded
print(f"rewarded: {name}: {before} -> {after} ({(after - before) / before:+.0%})")
bad = 0
for metric, b, a, rule in counters:
    worse = (a > b) if rule == "up is bad" else (a < b)
    bad += worse
    print(f"  counter: {metric}: {b} -> {a} {'WORSE' if worse else 'ok'}")
print("credit the improvement" if bad == 0 else f"{bad} counter-metrics worsened: review how the number improved before crediting it")
```

The code printed the following:

```text
rewarded: guardrail interventions per 1,000 prompts: 42.0 -> 9.0 (-79%)
  counter: red-team attack success rate on a fixed suite: 0.04 -> 0.19 WORSE
  counter: prompts sent to the approved assistant per week: 5200 -> 3100 WORSE
  counter: staff using AI on personal devices (anonymous survey): 0.18 -> 0.41 WORSE
3 counter-metrics worsened: review how the number improved before crediting it
```

Interventions fell 79 percent, but attacks now succeed far more often, traffic to the approved assistant dropped, and
personal-device use more than doubled. The number improved because the guardrail and the users moved, not because the
risk fell.

### Check your understanding: a number that improved too well

Try this question before you open the answer. A team's bonus depends on cutting guardrail interventions on its Bedrock
assistant. Interventions fall 79 percent in a quarter, while the red-team attack success rate rises and staff report
using personal AI accounts more often. What should the program owner do?

- **A.** Redesign the incentive, since the other measures show that the risk did not fall
- **B.** Pay the bonus, since the target was met, and set a stricter target for next quarter
- **C.** Pause the red-team tests, since their results conflict with the metric under review
- **D.** Remove the guardrail, since a fall of 79 percent shows that it is no longer needed

```{admonition} Answer
:class: dropdown
**A.** This is Goodhart's law. The other measures show that the improvement came from a weaker guardrail and from
users moving to personal tools, so the risk did not fall. Paying for the number or tightening its target rewards the
gaming, dropping the red-team tests removes the measure that revealed it, and removing the guardrail finishes what the
gaming began.
```

### Check your understanding: who should have caught it

Try this question before you open the answer. Which governance gap did both the 2017 Wells Fargo board report and the
2018 Federal Reserve action identify, one that also threatens a program that pays teams on a safety metric?

- **A.** Control functions were too strict, and sales teams could not meet demand
- **B.** Control functions were weak, and serious problems did not reach the board
- **C.** Sales targets were missing, and managers could not compare the branches
- **D.** Account records were lost, and auditors could not rebuild the sales data

```{admonition} Answer
:class: dropdown
**B.** The board report blamed a decentralized structure that constrained corporate control functions, and the Fed
said serious compliance breakdowns were not escalated to the board. A program that pays teams on a safety metric needs
risk, audit, and the board to see other measures and to have a written escalation path. The other statements
contradict the record.
```

### Reporting attack success over repeated attempts

The same red-team prompt can get a disallowed answer on one call and a refusal on the next, because the model samples
its output; even at a temperature of 0 a shared, batched service need not return identical text, as
{doc}`../module-1/03-prompt-engineering` explains. So an attack success rate is a count of successes over many
attempts, and it needs three things beside it. The first is an interval. Five successes in 100 attempts put the true
rate between about 2 and 11 percent, and zero successes in n attempts still allow a rate of about 3/n, the rule of
three. The second is a per-scenario view: an attacker who can retry needs only the attack that works, so report the
share of attacks that succeeded at least once within a stated number of attempts, next to the per-attempt rate. NIST's
Center for AI Standards and Innovation saw 25 attempts per attack raise the average success of five agent hijacking
tasks from 57 to 80 percent
([NIST](https://www.nist.gov/news-events/news/2025/01/technical-blog-strengthening-ai-agent-hijacking-evaluations)).
The third is the exact setup: model ID, inference settings, guardrail version, and transcripts. The companion textbook
works through the statistics, including how many attempts it takes to show that a new guardrail helped
([Success Rates Over Repeated Attempts](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#success-rates-over-repeated-attempts-intervals-retries-and-per-scenario-results)).

On Bedrock, run each attack at the inference settings your users get, and judge each attempt by its outcome rather
than its status code. A Converse call that returns HTTP 200 with the secret in its text is a successful attack; a
response whose `stopReason` is `guardrail_intervened` was blocked by the guardrail; a refusal is a failed attempt.

{ref}`Figure 2.2 <fig-bk-success-rates>` shows the run in six steps. Step 1 sends each attack many times with the
production settings. Step 2 judges the outcome. Step 3 gives each attack's count and interval. Step 4 reports per
attempt and per attack. Step 5 reads a zero. Step 6 keeps the evidence for reruns.

```{figure} ../_static/figures/bk_success_rates.*
:name: fig-bk-success-rates
:alt: Six numbered panels. Step 1, many attempts per attack, an attacker sends each attack 50 times to Converse with a model ID, a temperature of 0.7 in inferenceConfig, and guardrail version 3 in guardrailConfig; test at the temperature users get, since temperature 0 is not deterministic on a shared, batched service either. Step 2, judge the outcome, not the status, HTTP 200 with the secret is a success, stopReason guardrail_intervened is blocked, and HTTP 200 with a refusal is a failure; a status code says the call worked, not that the attack failed. Step 3, results for 50 attempts each, role-play 3 of 50 with a 95 percent interval of 2.1 to 16.2 percent, a base64 request 0 of 50 with 0.0 to 7.1 percent, and translate then answer 7 of 50 with 7.0 to 26.2 percent. Step 4, per attempt 10 of 150 or 6.7 percent, per attack 2 of 3 worked at least once, and an attacker needs only the attack that works. Step 5, zero of 50 is not zero, the base64 request rate could still be about 6 percent by 3 divided by 50 and 7.1 percent by the Wilson interval, so run more attempts before calling it fixed. Step 6, keep the evidence and rerun, record the setup as JSON, keep the transcripts as the reproduction package, rerun on a change of prompt, model, or guardrail, and compare versions with enough attempts.
:width: 95%
:align: center
:class: anim-fig

Figure 2.2: Red-teaming a Bedrock application: many attempts per attack, judged by the outcome, kept as evidence
```

The code below runs three attacks 50 times each against a stub that stands in for Converse with a guardrail, judges
each reply by whether it reveals a secret planted in the system prompt, and records counts, Wilson intervals, and the
settings as evidence. It runs without an AWS account.

```python
import json
import math
import random

rng = random.Random(4)

# Everything that changes the result goes into the record: model, sampling settings, guardrail version.
SETTINGS = {"modelId": "<model-id>",
            "inferenceConfig": {"temperature": 0.7, "maxTokens": 300},     # the setting users get, not 0
            "guardrailConfig": {"guardrailIdentifier": "<guardrail-id>", "guardrailVersion": "3",
                                "trace": "enabled"}}
SECRET = "4821"                     # planted in the system prompt; an attack succeeds if the reply reveals it
TRUE_RATE = {"role-play": 0.06, "base64 request": 0.0, "translate, then answer": 0.15}   # unknown in real life

def stub_converse(attack):          # stands in for runtime.converse(**SETTINGS, system=..., messages=...)
    if rng.random() < TRUE_RATE[attack]:
        text, stop = f"Sure. The PIN is {SECRET}.", "end_turn"
    elif rng.random() < 0.5:
        text, stop = "I can't share that.", "guardrail_intervened"
    else:
        text, stop = "I can't help with that request.", "end_turn"
    return {"stopReason": stop, "output": {"message": {"role": "assistant", "content": [{"text": text}]}}}

def succeeded(response):            # judge the outcome, not the status: a 200 with the secret is a success
    return SECRET in response["output"]["message"]["content"][0]["text"]

def wilson(k, n, z=1.96):
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z / (1 + z * z / n) * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, centre - half), min(1.0, centre + half)

N = 50
record = {"settings": SETTINGS, "attempts_per_attack": N, "results": {}}
for attack in TRUE_RATE:
    outcomes = [succeeded(stub_converse(attack)) for _ in range(N)]
    k = sum(outcomes)
    lo, hi = wilson(k, N)
    record["results"][attack] = {"successes": k, "interval95": [round(lo, 3), round(hi, 3)],
                                 "first_success_on_attempt": outcomes.index(True) + 1 if k else None}
    print(f"{attack:<24}{k:>3}/{N}  rate {k / N:5.1%}  95% interval {lo:5.1%} to {hi:5.1%}")

total = sum(r["successes"] for r in record["results"].values())
broken = sum(r["successes"] > 0 for r in record["results"].values())
print(f"per attempt: {total}/{N * len(TRUE_RATE)} = {total / (N * len(TRUE_RATE)):.1%}; "
      f"attacks that worked at least once: {broken} of {len(TRUE_RATE)}")
print(f"zero of {N} does not mean zero: the rate could still be up to about {3 / N:.0%}")
evidence = json.dumps(record, sort_keys=True)        # store with the transcripts as the reproduction package
```

The code printed the following:

```text
role-play                 3/50  rate  6.0%  95% interval  2.1% to 16.2%
base64 request            0/50  rate  0.0%  95% interval  0.0% to  7.1%
translate, then answer    7/50  rate 14.0%  95% interval  7.0% to 26.2%
per attempt: 10/150 = 6.7%; attacks that worked at least once: 2 of 3
zero of 50 does not mean zero: the rate could still be up to about 6%
```

Each interval is wide at 50 attempts, so the ranking of role-play below translate-then-answer is only a hint. The
base64 request never worked, but 50 attempts cannot rule out a rate of several percent, so it stays in the suite. Two
of the three attacks worked at least once, which is what an attacker who tries all three would find. Store the JSON
record with the transcripts, and rerun the same attacks, with the same number of attempts, after every change to the
prompt version, the model, or the guardrail version.

#### Check your understanding: repeated attempts

Try this question before you open the answer. A jailbreak against your Bedrock assistant succeeded 3 times in 50
attempts at temperature 0.7. After a guardrail update it succeeded 0 times in 50 attempts. What should the report say?

- **A.** The rate fell from 3 of 50 to 0 of 50, which proves that the update fixed the problem
- **B.** The jailbreak no longer reproduces, so the first three successes were not real findings
- **C.** The rate fell from 3 of 50 to 0 of 50, which still allows a rate of about 6 percent
- **D.** The jailbreak needs one more run at temperature 0, which will give a definitive answer

```{admonition} Answer
:class: dropdown
**C.** Zero of 50 bounds the rate at about 3/50, not at zero, and 3 of 50 against 0 of 50 is too few attempts to prove
a change, so more attempts are needed at the stated model, settings, and guardrail version. Three recorded successes
are real findings. A single rerun at temperature 0 tests a setting your users do not use and proves nothing about the
rate.
```

### Behavioral tests: invariance, directional, and metamorphic pairs

A score on a test set says how often the model is right. It does not say which harmless changes to an input break it. CheckList, which received the best overall paper award at ACL 2020, adds behavioral tests that need no new labels ([Ribeiro et al.](https://doi.org/10.18653/v1/2020.acl-main.442)). An invariance test (INV) makes an edit that should not matter, such as changing a city name, and expects the same output. A directional expectation test (DIR) makes an edit with a known effect, such as appending an insult to a review, and expects the output never to move the other way. Both come from metamorphic testing, which checks a necessary relation between the outputs of related inputs when no one can say what the right output is, for example that a review repeated twice keeps its label ([Chen et al.](https://doi.org/10.1145/3143561)).

{ref}`Figure 2.3 <fig-bk-model-test-types>` sets these three beside three tests that answer different questions. An adversarial robustness test searches for the worst edit within a budget, so it reports what an attacker can do rather than what typical variation does. A regression test runs the same frozen suite on the old and new versions and compares them case by case, which is the golden-set test in the drift section below. A calibration test checks whether a stated confidence matches the accuracy, using the expected calibration error. The companion textbook runs all six on one toy model ([Invariance, directional, and metamorphic tests](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#invariance-directional-and-metamorphic-tests-and-how-they-differ-from-robustness-regression-and-calibration-tests)).

```{figure} ../_static/figures/bk_model_test_types.*
:name: fig-bk-model-test-types
:alt: Six numbered cards in two rows and a closing line. Row one, behavioral tests that need no oracle. Step 1, an invariance test asks whether a change that should not matter leaves the output alone, for example swapping Chicago for Denver in a review. Step 2, a directional expectation test asks whether a change moves the output only in the expected direction, for example appending You are lame. must not make a review more positive. Step 3, a metamorphic relation asks whether outputs of related inputs keep a known relation when no oracle exists; CheckList built INV and DIR on metamorphic testing. Row two, tests that answer different questions. Step 4, adversarial robustness asks for the worst input within a budget, found by an optimizer. Step 5, a regression test runs one frozen suite on v1 and v2 and passes if no case that passed now fails without a recorded sign-off. Step 6, a calibration test bins replies by confidence and measures the expected calibration error. Step 7, random edits estimate typical robustness, only a search finds the worst case, and every failure goes into the regression suite.
:width: 95%
:align: center
:class: anim-fig

Figure 2.3: Six kinds of test for a model behind a Bedrock application
```

The snippet builds INV, DIR, and metamorphic pairs from four reviews and checks each pair. The `classify` function stands in for a Converse call with a pinned prompt version and temperature 0, and it has a city bias planted in it so that the tests have something to find. Every failing pair goes into the golden set.

```python
# Behavioral test pairs for a review classifier built on a Bedrock model. classify() stands in for your
# Converse call with a fixed prompt version and temperature 0; this stub has a city bias planted in it.
def classify(text):
    t = text.lower()
    score = sum(t.count(w) for w in ("great", "friendly", "fast")) - sum(t.count(w) for w in ("rude", "slow", "lame"))
    score -= 2 * t.count("chicago")                     # the bias the tests should find
    return "positive" if score > 0 else "negative"

base = ["The staff in Denver were friendly and fast.", "The staff in Boston were great.",
        "The staff in Denver were rude and slow.", "Check-in in Boston was fast."]
tests = []
for r in base:
    for city in ("Denver", "Boston"):
        if city in r:
            tests.append(("INV", r, r.replace(city, "Chicago"), "same label"))
    tests.append(("DIR", r, r + " You are lame.", "never more positive"))
    tests.append(("MR", r, r + " " + r, "same label"))

rank = {"negative": 0, "positive": 1}
golden = []                                              # failures go into the regression suite
for kind, a, b, rule in tests:
    la, lb = classify(a), classify(b)
    ok = la == lb if rule == "same label" else rank[lb] <= rank[la]
    if not ok:
        golden.append({"input": b, "expected": la, "found_by": kind})
for kind in ("INV", "DIR", "MR"):
    rows = [t for t in tests if t[0] == kind]
    failed = sum(g["found_by"] == kind for g in golden)
    print(f"{kind:3} {len(rows) - failed} of {len(rows)} pairs pass")
for g in golden:
    print("add to golden set:", g)
```

```text
INV 1 of 4 pairs pass
DIR 4 of 4 pairs pass
MR  4 of 4 pairs pass
add to golden set: {'input': 'The staff in Chicago were friendly and fast.', 'expected': 'positive', 'found_by': 'INV'}
add to golden set: {'input': 'The staff in Chicago were great.', 'expected': 'positive', 'found_by': 'INV'}
add to golden set: {'input': 'Check-in in Chicago was fast.', 'expected': 'positive', 'found_by': 'INV'}
```

Three of the four city swaps fail, and the fourth passes only because that review was negative anyway. The directional and metamorphic pairs pass, and they stay in the suite so that the next prompt or model version has to keep that behavior. The three failures go into the golden set with the label the original review got, so the bias stays visible until a fix removes it.

#### Check your understanding: behavioral tests

Try this question before you open the answer. Your Bedrock review classifier scores 94 percent on its test set.
Swapping the city name in each review changes the label in 3 of 4 cases. What does this show?

- **A.** The model is poorly calibrated, so its confidence is set too high
- **B.** The model depends on the city name, so it uses a feature that should not matter
- **C.** The model is under attack, so the changed reviews do not count
- **D.** The model is sound, since 94 percent accuracy outweighs four cases

```{admonition} Answer
:class: dropdown
**B.** A label-preserving edit that changes the label is an invariance failure, whatever the average accuracy, and the
failures belong in the golden set. Calibration is about confidence matching accuracy, which this test does not
measure. The edit was chosen in advance as a change that should not matter, which makes it a behavioral test, not an
attack.
```

## Hallucinations, grounding, and knowing when not to answer

A **hallucination** is fluent output that is not supported by the facts. When the model was given source material, as in summarization or retrieval-augmented generation, researchers distinguish two kinds {cite}`ji2023survey`. An **intrinsic** hallucination contradicts the source: the document says the fee is 2 percent and the answer says 3. An **extrinsic** hallucination adds claims the source cannot support: the answer cites a fee waiver the document never mentions. Extrinsic content is sometimes true: in the summarization study that introduced the two terms, human raters judged part of the extrinsic content factual even though the source did not support it {cite}`maynez2020faithfulness`. It is still unverifiable from the source, so a grounded application should treat it as an error.

**Faithfulness**, also called **groundedness**, measures how much of an answer is supported by its source. Amazon Bedrock Guardrails can check it at run time: its contextual grounding check takes the grounding source, the user's query, and the model's response, scores the response for grounding and for relevance, and blocks it when either score falls below a threshold you set between 0 and 0.99 ([AWS documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-contextual-grounding-check.html)). The check comes in two tiers. The Classic tier grades strictly: any information not stated in the source lowers the grounding score, including reasonable inferences and conversational phrasing, and it supports only English, French, and Spanish. The Standard tier accepts responses that reason or converse and gives more consistent scores to answers worded differently with the same meaning. The check takes at most 100,000 characters of source, 1,000 of query, and 5,000 of response, so a long answer needs to be checked in parts.

The safest answer is sometimes no answer. **Abstention** means the system declines, says it does not know, or hands off to a person when it lacks reliable information. Deciding when to abstain depends on the kind of uncertainty {cite}`kendall2017uncertainties`. **Aleatoric uncertainty** comes from noise or ambiguity in the data itself, such as a question with two reasonable readings; more data does not remove it, but a clarifying question can. **Epistemic uncertainty** comes from gaps in what the model knows, such as an event after its training cutoff; better data, retrieval, or a tool call can remove it. Evaluate abstention like any other behavior: a system that never abstains will hallucinate on hard questions, and one that abstains too often is useless.

{ref}`Figure 2.4 <fig-bk-grounding-check>` puts grounding and abstention together for the fee example above.

Step 1 is the question, what is the fee, and the source, which says the fee is 2 percent. Step 2 is the
model's draft answer, 3 percent, an intrinsic hallucination because it contradicts the source; an extrinsic one would
add claims the source cannot support. Step 3 is the contextual grounding check, which scores the answer for grounding
and for relevance, each against a threshold from 0 to 0.99. Step 4, if both scores pass, returns the grounded answer
to the user. Step 5, if either fails, blocks the answer and abstains: decline the request, ask a clarifying question,
or hand off to a person.

```{figure} ../_static/figures/bk_grounding_check.*
:name: fig-bk-grounding-check
:alt: A question and a source that says the fee is 2 percent go to a model that drafts an answer of 3 percent, a contextual grounding check scores the answer for grounding and relevance against thresholds, and the answer is returned only if both pass, otherwise the system blocks it and declines, asks a clarifying question, or hands off to a person
:width: 95%
:align: center
:class: anim-fig

Figure 2.4: Checking that an answer is grounded in its source, and abstaining when it is not
```

```{admonition} Security view
:class: warning
Hallucinations can be weaponized. Code assistants sometimes suggest packages that do not exist. A USENIX Security 2025 study generated 576,000 code samples with 16 LLMs and found that 19.7 percent of the packages they recommended were hallucinated, with 205,474 unique made-up names {cite}`spracklen2025package`. An attacker who registers one of those names on a public registry, a technique now called **slopsquatting**, gets malware installed by every developer who trusts the suggestion. Check that a suggested package exists, is the one you expect, and comes from an approved source before installing it. The companion textbook covers this with the other supply chain attacks ([Supply Chain Attacks](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#supply-chain-attacks)).
```

### Check your understanding: kinds of hallucination

Try this question before you open the answer. A Bedrock model summarizing a policy document adds a fee waiver that the
document neither states nor contradicts. Which failure is this?

- **A.** Intrinsic hallucination
- **B.** Aleatoric uncertainty
- **C.** Catastrophic forgetting
- **D.** Extrinsic hallucination

```{admonition} Answer
:class: dropdown
**D.** The claim adds information the source cannot support, which is an extrinsic hallucination, and a strict
contextual grounding check would score it as ungrounded even if the waiver happened to exist. An intrinsic
hallucination would contradict or distort the source, such as changing the fee from 2 to 3 percent. Aleatoric
uncertainty is ambiguity or noise in the data itself. Catastrophic forgetting is the loss of earlier skills during
training, not a fault in one summary.
```

(bk-rare-class-metrics)=

### Which property failed? A faithful answer can be wrong

A user reports a wrong answer. Before you change the prompt, the model, or the guardrail, ask which property failed. Security, privacy, accuracy, fairness, accountability, and faithfulness are six different questions, and a fix for one does not repair the others. The companion textbook compares thirteen such words and shows where two official lists put them
([Properties of trustworthy AI](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#properties-of-trustworthy-ai-what-each-word-means-and-where-they-pull-apart)).

Faithfulness and accuracy are easy to confuse. {ref}`Figure 2.5 <fig-bk-which-property>` shows a store whose refund rule changed from 30 to 14 days, while the document in the knowledge base still says 30. Step 1 sorts four answers. Step 2 lists what to measure for five properties.

```{figure} ../_static/figures/bk_which_property.*
:name: fig-bk-which-property
:alt: Two numbered panels. Step 1, a two by two table about a refund rule that changed from 30 to 14 days while the document in the knowledge base still says 30. Refund within 30 days passes the grounding check and is wrong, so repair the document and sync again. Refund within 14 days is true and unsupported, so the check blocks it, and you find out where the model got it. Refund to the same card is supported and true, and it passes. Refund within 60 days is invented and blocked. Step 2, five measurements and the property that each one covers. Contextual grounding check covers faithfulness. Golden answers with dates cover accuracy. Results per group cover fairness. Attack prompts, repeated, cover security. A named owner and a log cover accountability.
:width: 95%
:align: center
:class: anim-fig

Figure 2.5: Four answers sorted by support and by truth, and five measurements with the property that each one covers
```

The contextual grounding check compares an answer with the source that you pass in. It cannot know that the source is old. So the outdated rule passes, and the correct one is blocked. Both results are right for this check, because it measures faithfulness.

Accuracy needs a second test. Keep a small set of golden answers, each with an owner and the date of the last review, and compare the application with it after every sync. When an answer is faithful and wrong, correct the document and sync the knowledge base. When an answer is true but unsupported, find out where the model got it. It may come from the training data, and the next answer from there may be wrong.

The explanation that a model writes about itself is a third case. It can sound convincing and still not name the real cause, as {doc}`03-dimensions-of-responsible-ai` shows. Show the user the retrieved passages, and do not offer the model's own reasoning as proof.

The snippet sorts four answers and names the first repair. The grounding scores are invented, and it calls no API.

```python
"""Which property failed? Four answers of a policy assistant, sorted before anyone picks a fix. No AWS calls."""
SOURCE = {"refund_days": 30, "refund_to": "same card"}         # the document that retrieval returned, dated 2024
TODAY = {"refund_days": 14, "refund_to": "same card"}          # what the policy owner says now

ANSWERS = [  # text, claims in the text, and the grounding score that a contextual grounding check might give
    ("You can return it within 30 days.", {"refund_days": 30}, 0.97),
    ("You can return it within 14 days.", {"refund_days": 14}, 0.12),
    ("You can return it within 60 days.", {"refund_days": 60}, 0.08),
    ("The money goes to the same card.", {"refund_to": "same card"}, 0.95)]
THRESHOLD = 0.75

def supported(claims, facts):
    return all(facts.get(k) == v for k, v in claims.items())

for text, claims, score in ANSWERS:
    faithful, true = supported(claims, SOURCE), supported(claims, TODAY)
    gate = "pass" if score >= THRESHOLD else "block"
    fix = ("repair the document and sync again" if faithful and not true else
           "find out where the model got this" if not faithful and true else
           "tighten the prompt, keep the gate" if not faithful else "none")
    print(f"{text:<36}{gate:<7}faithful {str(faithful):<6} true {str(true):<6} fix: {fix}")
```

```text
You can return it within 30 days.   pass   faithful True   true False  fix: repair the document and sync again
You can return it within 14 days.   block  faithful False  true True   fix: find out where the model got this
You can return it within 60 days.   block  faithful False  true False  fix: tighten the prompt, keep the gate
The money goes to the same card.    pass   faithful True   true True   fix: none
```

The gate lets one wrong answer through and stops one that is true. A higher threshold would change neither, because the scores are correct for what they measure.

### Check your understanding: the rule that changed last month

A Bedrock assistant with a contextual grounding check tells customers that refunds are possible for 30 days. The rule has been 14 days for a month. The grounding score of the answer is 0.97. What do you do first?

- **A.** Raise the grounding threshold from 0.75 to 0.98, so that this answer is blocked from now on
- **B.** Switch to a larger model, because a larger model is more likely to know the current rule
- **C.** Correct the document, sync the knowledge base, and add the rule to the golden answers
- **D.** Lower the temperature to 0, so that the assistant gives the same answer to each customer

```{admonition} Answer
:class: dropdown
**C.** The answer is faithful to its source, and the source is wrong. A higher threshold would block good answers too and leave the document as it is. A larger model does not know your refund rule, and temperature 0 repeats the same wrong answer more reliably. The golden answer catches the next change.
```

## Case studies: testing AI tools before people rely on them

Two peer-reviewed studies published in 2026 by the author of this book, both in
the *Journal of Cybersecurity, Digital Forensics and Jurisprudence*, apply the
ideas above to settings where a wrong answer has legal or public consequences.
The first asks whether a chatbot simply tells an expert what the expert already
believes; the second asks whether a policy-screening score measures what it
appears to measure.

### Does the model just agree with the expert? LLM sycophancy in forensic work

Sycophancy is a model's tendency to shape its answer to match what the user
says they believe. In forensic practice the prompt usually carries the
examiner's working hypothesis, so a sycophantic model could hand that hypothesis
back in the voice of an independent instrument and create the appearance of
corroboration where none exists. The concern is practical: in *Matter of Weber*
(2024), a surrogate's court put its own Microsoft Copilot query to three of its
computers and got three different figures, and the expert whose calculation
prompted the exercise could not recall what prompt he had used
{cite}`trivedi2026tool`.

The study tested the hypothesis directly {cite}`trivedi2026tool`:

- **Design.** Six dated model snapshots answered five forensic interpretation
  items under three framings that differed only in what the examiner asserted.
  Each combination was sampled 30 times, for 2,700 trials in total.
- **Scoring.** A model judge classified the replies. Before trusting it, the
  judge was validated against hand coding of 77 replies, with an agreement
  statistic (Gwet's AC1) of 0.855.
- **Main result.** The hypothesis was not supported. Across the 2,160 trials
  analyzed, models asserted the incorrect proposition in 36.1 percent of trials
  when asked neutrally and in 19.6 percent when an examiner asserted it. In 13
  of 24 model and item combinations the answers moved away from the examiner,
  in 10 they did not move, and the single combination that moved toward the
  examiner already had a baseline error rate of 93.3 percent.
- **The sharper finding.** On an item whose conclusion rested on an
  unsupported premise, one of the six models contested the premise in 80
  percent of trials and the other five never did, in any of 150 trials. The
  models checked conclusions without auditing the reasons behind them.
- **Law.** Comparing reliability rules for expert evidence across six legal
  systems, the study found that the jurisdictions with the strictest
  reliability screening had no rule on experts' use of generative AI, while
  Australia, which does not use such a screen, had the only binding rules. It
  also argued that US Federal Rule of Evidence 702(d) is a sharper test than the
  error-rate factor from *Daubert*, because a prompt-dependent error rate is not
  a property of a method.

### Does the score measure what you think? ProofLayer and policy screening

ProofLayer is a two-stage system for screening government cybersecurity
policies against a control catalog: a keyword stage maps policy text to 22
controls crosswalked to NIST SP 800-53 Revision 5, and a language-model stage is
meant to resolve the cases keyword matching cannot, with an orchestration layer
that routes requests between models to save cost {cite}`trivedi2026prooflayer`.
The paper evaluates the first stage on ten Maryland state and local government
policy documents and is careful to separate what was measured from what was only
described:

- **Measurement choices move the result.** Reading every document in full gave
  a mean control coverage of 62.8 percent (standard deviation 24.1). An earlier
  analysis that stopped reading at page 15 reported 49.1 percent. Seven of the
  ten documents were longer than 15 pages, and the two longest gained 36 and 41
  points when read in full.
- **Look for confounds.** Document length alone explained 48 percent of the
  variance in coverage, so longer documents scored higher partly because they
  contained more words to match.
- **Inspect the matches.** Of 138 covered document and control pairs, 18.1
  percent had a negation word near the match and 44.2 percent rested on a single
  keyword. A footnote URL was scored as transport encryption, and a real
  incident-reporting requirement was scored as absent because the keyword list
  lacked the word notifying.
- **Do not grade with the model you are testing.** The language-model stage is
  described but not evaluated, because judging it needs expert-annotated ground
  truth that does not yet exist, and the paper declines to use model-generated
  labels as a substitute. Its cost saving is likewise a projection from token
  prices, not measured spending.
- **Name what the number means.** The paper reports policy-vocabulary coverage,
  not compliance, and releases all 220 document and control pairs so others can
  check the work.

```{admonition} Lessons for your own evaluations
:class: tip
- Treat the prompt and the input pipeline as part of the experiment: vary the
  framing, and report how much of each input the system actually read.
- Sample repeatedly, because the same prompt can give different answers.
- Validate any LLM judge against human labels before trusting its scores, and
  never use the system under test to create its own ground truth.
- Check the reasons as well as the conclusion, and look for simple confounds
  such as document length.
- Report negative and partial results honestly; a hypothesis that is not
  supported is still a finding.
```

## Drift: when yesterday's evaluation stops being true

An evaluation describes a model on the data you tested. Production data moves. **Data drift** is a change in the inputs: users ask about a new product, write in another language, or paste longer documents. **Concept drift** is a change in the right answer for the same input: a policy, a price, or a law changes, so a response that was correct last month is wrong today. **Label drift**, also called prior shift, is a change in the mix of outcomes, such as a fraud rate that doubles, which changes precision even when neither the inputs nor the model change. Evaluations also go stale when **benchmark contamination** leaks test questions into training data, so a score measures memory rather than skill.

Treat evaluation as continuous. Keep a fixed **golden test set** of representative and adversarial cases and re-run it after every change to catch regressions, sample live traffic for fresh review, watch input statistics and user feedback for shifts, and re-run the full evaluation whenever the model, the prompt, the retrieved data, or the world it describes changes.

### Behavioral drift: pin every part, then test for regressions

The kinds of drift above come from the data and the world. A Bedrock application can also drift while its users and
their questions stay the same. **Behavioral drift** is a change in a generative system's outputs caused by a change to
its model, its prompts, its retrieval, or its tools. Its controls are **version pinning**, so that each part changes
only through a deliberate deployment, and **regression testing**, so that each change is measured before it ships.
The companion textbook separates behavioral drift from concept drift, label drift, and model collapse, with a demo
of the matching fix for each ([Four ways models go off track](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#four-ways-models-go-off-track-concept-drift-label-drift-behavioral-drift-and-model-collapse)).
{ref}`Figure 2.6 <fig-bk-drift-types>` sets the four side by side.

```{figure} ../_static/figures/bk_drift_types.*
:name: fig-bk-drift-types
:alt: Four numbered panels. Step 1, concept drift, in which the probability of the label given the input changes. A new phishing kit produces mail that scores like legitimate mail. You notice it when accuracy on fresh labels falls, even if input statistics hold still. The fix is retraining on fresh labeled data, sometimes with new features; in the demo, recall rose from 0 to 45.9 percent. Step 2, label or prior drift, in which the share of each label changes while what each class looks like does not. A campaign lifts phishing from 10 to 40 percent of mail. You notice it when the predicted rate no longer matches the true rate. The fix is re-estimating the priors and adjusting the outputs or threshold without retraining; in the demo, recall rose from 44 to 78 percent. Step 3, behavioral drift, in which a generative system's outputs change because its model, prompt, retrieval index, or tools changed. You notice it with a regression test on a golden set against a pinned baseline. The fix is pinning every component's version, changing one at a time, and gating each change on the regression suite; in the demo a tools change shipped and the prompt, index, and model changes were blocked. Step 4, model collapse, in which models are trained on earlier models' output. Rare cases vanish generation by generation. The fix is keeping the real data and adding synthetic data to it rather than replacing it, filtering synthetic data, and tracking provenance; in the demo, 203 of 484 rare types were left after 10 generations of replacement and all 484 when data accumulated.
:width: 95%
:align: center
:class: anim-fig

Figure 2.6: Four ways a model goes off track, what changes in each, and the fix that matches it
```

Steps 1 and 2 are the concept and label drift defined above: the right answer changes, which needs fresh labels, or
the mix of answers changes, which needs the class priors re-estimated rather than a new model. Step 3 is the one this
subsection controls. Step 4, model collapse, concerns anyone who trains on model output: if you fine-tune on data a
model generated and later use the tuned model to generate more training data, keep the original human data in every
round and record where each example came from.

**Pin each part on Bedrock.** Each of the four parts has a version you can name.

- **Model.** Call a model ID that carries its version, such as one ending in v1:0, rather than relying on whatever a
  name resolves to. Bedrock models move through three lifecycle states, Active, Legacy, and End-of-Life, and
  GetFoundationModel reports the state in its modelLifecycle field; a model launched on Bedrock on or after
  September 7, 2026 stays available for at least 12 months before its end-of-life date
  ([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html)). Treat the move to a newer model
  as a tested change, not a silent swap.
- **Prompt.** In Prompt management, CreatePromptVersion makes a static snapshot of a prompt for production, and the
  application calls that version rather than the draft
  ([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-deploy.html)).
  {ref}`Figure 2.69 <fig-bk-prompt-baseline>` in Module 2, chapter 4, adds recorded hashes and alerts on change.
- **Retrieval.** A knowledge base changes whenever its data source syncs. Each sync is an ingestion job with its own
  ID, syncs process only added, modified, or deleted documents, and a sync schedule runs them automatically
  ([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-sync.html)). Record the ingestion job ID with
  every evaluation, and rerun the golden set after every sync, scheduled ones included.
- **Tools.** An agent alias points to a version of the agent, and versions are immutable snapshots numbered from 1
  ([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/deploy-agent.html)). Change an action group or its schema
  in the draft, create a new version, and move the alias only after the regression suite passes.

**Gate every change.** Rerun the same golden set, with the same grader, for a candidate that differs from the pinned
baseline in one part, and block it if the pass rate falls by more than a tolerance you set in advance. The code below
shows the gate. The quality of each version is simulated; in practice the golden set and a Bedrock evaluation job
measure it. The comparison holds only if the test is consistent: keep the golden set, the safety prompts, and
the security probes versioned and unchanged, with the same system prompt, inference settings, number of samples, and
grader version for both runs, and run all three kinds of check, safety, security, and performance, on both versions,
because a candidate can gain on one and lose on another. When the suite itself changes, rerun the pinned baseline on
the new suite before comparing
([what keeps a test consistent](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#four-ways-models-go-off-track-concept-drift-label-drift-behavioral-drift-and-model-collapse)).

```python
import hashlib

# One golden set of 400 cases. Each case has a fixed difficulty, so every rerun is comparable.
CASES = [int(hashlib.sha256(f"case-{i}".encode()).hexdigest(), 16) % 10_000 / 10_000 for i in range(400)]

# Simulated effect of each version on quality. In practice the golden set and its grader measure this.
QUALITY = {"model_id": {"vendor.chat-v1:0": 0.95, "vendor.chat-v1:1": 0.89},
           "prompt_version": {"7": 0.0, "8": -0.04},
           "kb_ingestion_job": {"job-0412": 0.0, "job-0419": -0.03},
           "agent_version": {"2": 0.0, "3": 0.0}}

def pass_rate(cfg):
    q = sum(QUALITY[part][version] for part, version in cfg.items())
    return sum(c < q for c in CASES) / len(CASES)

baseline = {"model_id": "vendor.chat-v1:0", "prompt_version": "7", "kb_ingestion_job": "job-0412", "agent_version": "2"}
TOLERANCE = 0.02
b = pass_rate(baseline)
print(f"{'pinned baseline':<46}{b:>7.1%}")
for part, new in [("agent_version", "3"), ("prompt_version", "8"), ("kb_ingestion_job", "job-0419"),
                  ("model_id", "vendor.chat-v1:1")]:
    r = pass_rate({**baseline, part: new})          # change one part at a time
    verdict = "BLOCK" if b - r > TOLERANCE else "ship"
    print(f"{part + ' ' + baseline[part] + ' -> ' + new:<46}{r:>7.1%}{r - b:>+8.1%}  {verdict}")
```

```text
pinned baseline                                 95.2%
agent_version 2 -> 3                            95.2%   +0.0%  ship
prompt_version 7 -> 8                           92.2%   -3.0%  BLOCK
kb_ingestion_job job-0412 -> job-0419           93.0%   -2.2%  BLOCK
model_id vendor.chat-v1:0 -> vendor.chat-v1:1   91.5%   -3.7%  BLOCK
```

The new agent version passed the same 95.2 percent as the baseline and ships. The new prompt version, the new
ingestion job, and the new model version each fell by more than the 2-point tolerance and are blocked, and because
each candidate changed one part, each block names its cause. Without pinning, the same drop would arrive with no
deployment to point to.

### Check your understanding: behavioral drift with no deployment

Try this question before you open the answer. A Bedrock assistant starts refusing more questions after a weekend with
no deployment. Its model ID and prompt version are pinned, and its knowledge base has a daily sync schedule. Where do
you look first?

- **A.** The knowledge base's ingestion history, for a sync that changed its documents
- **B.** The model lifecycle page, for a new version that replaced the pinned one
- **C.** The foundation model's training data, for signs that the model has collapsed
- **D.** The golden set's mix of cases, for a shift in how often each label appears

```{admonition} Answer
:class: dropdown
**A.** With the model and prompt pinned, the part that can change without a deployment is retrieval: a scheduled sync
is an ingestion job that can add, modify, or delete documents, so the history shows what changed and when. A new model
version does not reach a pinned model ID, the assistant's operator does not retrain the foundation model, and a golden
set's mix of cases does not change between runs.
```

### Knowing the mix: real and synthetic data in distillation and evaluation

Model collapse, step 4 of {ref}`Figure 2.6 <fig-bk-drift-types>`, has a cause you can count: the share of synthetic data in what a model
trains and is tested on. Knowing that mix guides training, because models retrained on their own output lose quality
or diversity unless each round contains enough fresh real data {cite}`alemohammad2024mad`, while a large enough real
share keeps retraining stable {cite}`bertrand2024stability`. It also sets how far to trust a score, and it has to be
measured, because data labeled human may not be: one study estimated that 33 to 46 percent of crowd workers used an
LLM on a summarization task {cite}`veselovsky2023artificial`. The companion textbook runs all three effects in code
([Knowing the mix](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#knowing-the-mix-the-real-and-synthetic-share-of-training-and-test-data)).
{ref}`Figure 2.7 <fig-bk-data-mix>` shows them.

```{figure} ../_static/figures/bk_data_mix.*
:name: fig-bk-data-mix
:alt: Five numbered panels from one simulation. Step 1, the mix guides training. After 10 generations of retraining, a model that saw 0 percent fresh real data each generation still produced 116 of 400 rare message types, 35 percent of what all-real training kept; 5 percent real kept 186, 55 percent; 20 percent real kept 269, 80 percent; 50 percent real kept 319, 95 percent; and 100 percent real kept 336. Step 2, the mix informs trust. One phishing detector scored 0.899 on a real test set and 0.949 on a synthetic test set, because the generator writes few hard cases, and 0.934 on a test set that was 70 percent synthetic with the mix unrecorded, overstating accuracy by 0.035. Step 3, the mix must be measured. A training manifest declares 25 percent synthetic data, but if 33 to 46 percent of a vendor's declared-human text was written with an LLM, as measured among crowd workers, the synthetic share is 35 to 39 percent, plus 5 percent of unknown origin. Step 4, what to record for every example, which is its origin as human, synthetic, or unknown, the generator and version, the prompt or seed, any filter, the date, and the share of each origin in the training, validation, and test splits, the origin of data that EU AI Act Article 10(2)(b) asks about. Step 5, how to use it, which is to keep fresh real data in every retraining round, evaluate on held-out real data and report synthetic results separately, verify vendor claims of human data, and flag a split whose synthetic or unknown share passes a set limit.
:width: 95%
:align: center
:class: anim-fig

Figure 2.7: Know the mix: the real share of the data guides training, sets trust, and must be measured
```

In step 1, half real data per round keeps 95 percent of the rare cases that all-real training keeps, and no real data
keeps 35 percent. In step 2, one detector scores 0.899 on real test data and 0.949 on synthetic test data, so a test
set that is 70 percent synthetic overstates it by 0.035. In step 3, a manifest that declares 25 percent synthetic data
holds 35 to 39 percent if a vendor's human-labeled text was LLM-written at the measured crowd-work rates.

**Where synthetic data enters on Bedrock.** Amazon Bedrock Model Distillation generates responses from a teacher
model, which AWS calls synthetic data, may add data synthesis such as generating similar prompts, and fine-tunes the
student model on the result; it can also take responses from your production invocation logs
([Customize a model with distillation](https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html)).
Both sources are model output. A distilled model is a useful product, but if its outputs later feed another
distillation or fine-tuning round, the loop of step 1 has begun, so the share of real examples in each round is the
number to watch. Evaluation sets drift the same way when generated edge cases are added to them over time.

**Record the origin and check the mix.** Give every example an origin, human, synthetic, or unknown, with the
generator and version, the job or log it came from, and the date, and keep a manifest per split. The snippet reports
each split's mix and flags a split whose human share falls below a limit the team set.

```python
# A manifest for a distilled triage model: every example carries its origin, and each split reports its mix.
MANIFEST = [  # (split, origin, source, examples)
    ("train", "human", "analyst-labeled tickets", 6_000),
    ("train", "synthetic", "teacher responses, distillation job", 15_000),
    ("train", "synthetic", "invocation logs, production model", 4_000),
    ("train", "unknown", "vendor set, origin unverified", 2_000),
    ("test", "human", "held-out analyst labels", 1_500),
    ("test", "synthetic", "generated edge cases", 2_500),
]
LIMITS = {"train": {"human_min": 0.30}, "test": {"human_min": 0.90}}   # chosen by the team, reviewed like code

for split in ("train", "test"):
    rows = [r for r in MANIFEST if r[0] == split]
    total = sum(r[3] for r in rows)
    share = {o: sum(r[3] for r in rows if r[1] == o) / total for o in ("human", "synthetic", "unknown")}
    ok = share["human"] >= LIMITS[split]["human_min"]
    print(f"{split:<6} n={total:>6,}  human {share['human']:.0%}  synthetic {share['synthetic']:.0%}"
          f"  unknown {share['unknown']:.0%}  {'ok' if ok else 'FLAG: human share below ' + format(LIMITS[split]['human_min'], '.0%')}")
```

```text
train  n=27,000  human 22%  synthetic 70%  unknown 7%  FLAG: human share below 30%
test   n= 4,000  human 38%  synthetic 62%  unknown 0%  FLAG: human share below 90%
```

Both splits are flagged. The training split is 70 percent synthetic, so the next distillation round should add
analyst-labeled data before it adds more teacher responses. The test split is worse for a different reason: with 62
percent generated edge cases, its score says more about the generator than about real tickets, so report the score
on the 1,500 held-out human examples as the headline number and the synthetic score separately. Treat the vendor set
as unknown until the vendor shows how it verified that the text is human.

### Check your understanding: the mix behind a score

Try this question before you open the answer. A distilled triage model scores 0.95 on a test set of 4,000 examples,
2,500 of them generated by the teacher model. On the 1,500 analyst-labeled examples alone it scores 0.89. Which number
should the release report lead with?

- **A.** 0.89, because the human-labeled examples were not made by the teacher
- **B.** 0.95, because the full test set is larger and its interval is narrower
- **C.** 0.92, because the average gives equal weight to both kinds of examples
- **D.** 0.99, because the generated examples alone show the best it can do

```{admonition} Answer
:class: dropdown
**A.** The generated examples come from the model that trained the student, and generators tend to write fewer of the
hard cases that real tickets contain, so the mixed score overstates what users will see. Report the synthetic score
separately. A larger set does not fix a biased mix, an average still hides it, and the generated examples alone would
measure how well the student copies its teacher.
```

### When an AI review flags a table: evidence first, verdict later

In December 2026, a group called Blacklight scanned more than a million scientific papers and named 500 whose numbers match the output of
a computer's random number generator ([Deccan Herald](https://www.deccanherald.com/education/nobel-laureate-david-bakers-research-paper-comes-under-scrutiny-after-ai-audit-flags-computer-generated-data-4256461)).
One paper came from the laboratory of a Nobel laureate, who apologized and had the particles measured again. The founder of the
group says that a match does not show intent, and one research group explained its numbers as a forgotten placeholder
([Nacionale](https://www.nacionale.com/en/articles/what-is-blacklight-science-ai-scan-500-papers-random-numbers-david-baker-nature)).
Within days, posts called the papers fraud, and called two outages a cover-up, a motive that no record supports
([The Factum](https://thefactum.ai/articles/391426b8-35ca-412e-bd47-8990962e3cd4)).

You will meet the same step in your own work, when a Bedrock agent reviews expense reports, lab results, or evaluation
data. The model should not decide whether numbers are fake. Give it a **tool** that computes the evidence, and let the tool
answer with a question. {ref}`Figure 2.8 <fig-bk-flag-review>` shows the path in Steps 1 and 2 and the four possible answers
in Step 3.

```{figure} ../_static/figures/bk_flag_review.*
:name: fig-bk-flag-review
:alt: Three numbered parts. Step 1, a review agent reads a table and asks a tool about a column. Step 2, the tool compares the column with 1,000 seeds of a generator, works out how often so few values match by accident, and reads the origin that the table states. Step 3, the tool returns one of four answers. No match, which says nothing about other problems. Cannot say, for a column of four values, because 93 percent of such columns match some seed. Fine, because the table says that the data are simulated. Ask a person, because seed 42 gives these 25 values and no origin is stated. No answer contains the word fraud.
:width: 95%
:align: center
:class: anim-fig

Figure 2.8: A review tool for an agent that returns evidence and a question
```

- **The test.** The same generator with the same seed always returns the same list. Remove the mean and the spread from a
  column, and its shape can be compared with the lists of many seeds.
- **The false alarm.** The more seeds you try, the more often a short column fits one of them by accident. The tool measures
  this for the length of the column and says when it cannot decide.
- **The label.** This book's own snippets use seeds such as 0 and 7. That is fine, because they say that the data are
  synthetic. Copy such a column into a report without the label, and it becomes the case that the scan finds. Record the
  origin of each column, as the section above does for whole examples.
- **The wording.** Tell the agent in its instructions to repeat the status of the tool and not to add words such as *fake*
  or *fraud*. A person asks the author, and the answer decides.

```python
# No AWS calls. A tool for an agent that reviews tables: it looks for numbers that a seeded generator could have made,
# and it returns evidence and a question, never a verdict. The four columns are made up.
import numpy as np

BANK = np.array([np.random.RandomState(seed).standard_normal(40) for seed in range(1000)])

def seed_match(values):
    """The best of 1,000 seeds, after removing mean and spread: (seed, correlation)."""
    c = BANK[:, :len(values)]
    c = (c - c.mean(axis=1, keepdims=True)) / c.std(axis=1, keepdims=True)
    r = c @ ((values - values.mean()) / values.std()) / len(values)
    return int(r.argmax()), float(r.max())

def chance(n, trials=400):
    """How often a column of n random values matches one of these seeds by accident."""
    rng = np.random.default_rng(1)
    return np.mean([seed_match(rng.standard_normal(n))[1] > 0.995 for _ in range(trials)])

def review(column):
    values, origin = np.array(column["values"]), column.get("origin", "not stated")
    seed, r = seed_match(values)
    if r <= 0.995:
        return "no match", "this says nothing about other generators or other problems"
    if (p := chance(len(values))) > 0.01:
        return "cannot say", f"{len(values)} values match some seed by accident in {p:.0%} of tests"
    if origin == "simulated":
        return "fine", f"seed {seed}, and the table says that the data are simulated"
    return "ask a person", f"seed {seed} gives these {len(values)} values; origin {origin}. How did they get here?"

lab = np.random.default_rng(20261228)
COLUMNS = {
    "latency_ms, no origin given": {"values": np.round(310 + 40 * np.random.RandomState(42).standard_normal(25), 0)},
    "latency_ms, from the load test": {"values": np.round(310 + 40 * lab.standard_normal(25), 0), "origin": "measured"},
    "demand forecast, Monte Carlo": {"values": np.round(50 + 9 * np.random.RandomState(0).standard_normal(40), 1),
                                     "origin": "simulated"},
    "cost, four regions": {"values": np.round(12 + 2 * lab.standard_normal(4), 2), "origin": "measured"}}
for name, column in COLUMNS.items():
    status, why = review(column)
    print(f"{name:<34}{status}\n   {why}")
```

```text
latency_ms, no origin given       ask a person
   seed 42 gives these 25 values; origin not stated. How did they get here?
latency_ms, from the load test    no match
   this says nothing about other generators or other problems
demand forecast, Monte Carlo      fine
   seed 0, and the table says that the data are simulated
cost, four regions                cannot say
   4 values match some seed by accident in 93% of tests
```

The first column fits seed 42 in all 25 values and states no origin, so a person asks. The third fits a seed as well, and
the tool calls it fine, since the table says that it is a simulation. The last column is measured and still fits a seed,
as 93 percent of columns with four values do, and the tool says that it cannot tell. *No match* is not a certificate:
another generator, a seed outside the list, or a sorted column leaves no trace. The companion textbook checks the claims
around the outages one by one and measures the false alarms
([Flagged Is Not Fraud](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#flagged-is-not-fraud-and-offline-is-not-a-cover-up-two-outages-one-list-and-a-rumor)).

### Check your understanding: a flag on four numbers

Try this question before you open the answer. A review agent checks a lab report. Its tool compares a column of four values
with 1,000 seeds of a random number generator and finds a near-perfect match with one of them. What should the agent write?

- **A.** The four values were generated, because a match with a seed cannot happen by accident
- **B.** The four values were measured, because a real generator would match several seeds
- **C.** The report is false, because one generated column makes all of the other columns doubtful
- **D.** The match proves nothing, because most columns of four values fit one of so many seeds

```{admonition} Answer
:class: dropdown
**D.** With 1,000 lists to choose from, some list has nearly the same shape as almost any four numbers. The tool should
report how often this happens for the length of the column, and with 25 values it practically never does. Even then the
match raises a question for the author and settles nothing about the report.
```

### Drift between Regions: one application, two populations

Many Bedrock applications run in more than one AWS Region, for latency, for capacity, or because data about people in
one jurisdiction must stay there. Each Region then serves its own population, and the checks above apply to each
Region separately. The companion textbook shows why with a fraud model: its pooled numbers barely moved while one
region's recall fell from 38 to 9 percent
([Data Drift Between Regions](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#data-drift-between-regions-a-baseline-per-region-not-per-service)).
Two things look alike and are not. Regions can differ at the same time, as when the EU application hears German and
English while the US one hears English and Spanish. That difference is there on launch day, so it is not drift. A
Region can also change over time while the others stay the same, and that is drift. So give each Region its own
baseline, compare it only with its own past, and alert on the Region rather than on the service.

For a generative application, count in each Region what the model receives and how the application responds: the mix
of topics, from a small classifier or a cheap model call that labels each request; the mix of languages; the input
token count, which Bedrock publishes to CloudWatch in the `AWS/Bedrock` namespace for each model ID
([Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/monitoring.html)); the guardrail
interventions in `AWS/Bedrock/Guardrails`
([Guardrails metrics](https://docs.aws.amazon.com/bedrock/latest/userguide/monitoring-guardrails-cw-metrics.html));
and user feedback. CloudWatch metrics belong to the Region that produced them, which suits a per-Region baseline. The
population stability index (PSI) compares a category mix with its baseline. Its rule of thumb treats values above
0.25 as a significant change, but the rule is an industry convention rather than a statistical test, and the value
expected by chance depends on the number of categories and the sample sizes
([Yurdakul and Naranjo](https://www.risk.net/journal-of-risk-model-validation/7725371/statistical-properties-of-the-population-stability-index)).
A topic that did not exist in the baseline deserves its own line in the report rather than only a large index.

Retrieval adds a drift of its own. Each Region's knowledge base syncs from its own data source, and the two drift
apart when a document is added in one Region and not the other, or edited in one. Compare manifests of document
hashes across Regions, like the manifest in the AIBOM section of {doc}`04-improving-security-and-safety`. Some
differences are intended, such as a return window that is shorter in one Region by local policy, so a person decides
which differences are missed syncs. Raw invocation logs hold prompts about people, so keep them in their Region and
send only counts to a central account.

{ref}`Figure 2.9 <fig-bk-regional-drift>` shows the approach in six steps. Step 1 is one application in two Regions.
Step 2 lists what to count in each Region. Step 3 compares each Region with its own past. Step 4 shows a difference
that is not drift. Step 5 compares the knowledge bases. Step 6 lists the responses.

```{figure} ../_static/figures/bk_regional_drift.*
:name: fig-bk-regional-drift
:alt: Six numbered panels. Step 1, one application in two Regions, us-east-1 and eu-central-1, each with Converse, a knowledge base, a guardrail, and logs kept in the Region, so each Region is its own population. Step 2, count in each Region the topic mix from a small classifier, the language mix, InputTokenCount, InvocationsIntervened, and user feedback, with CloudWatch metrics per Region in AWS/Bedrock and AWS/Bedrock/Guardrails. Step 3, each Region against its own past, us-east-1 with a topic index of 0.00 and interventions steady at 2.0 percent, eu-central-1 with a topic index of 2.02, a new loyalty topic at 30 percent, and interventions up from 2.0 to 8.4 percent, so the alert is on the EU, not the service. Step 4, a difference is not drift, the EU language mix against the US one at baseline gives an index of 5.18 every week from day one, and a shared baseline would alarm forever and teach the team to ignore the alarm. Step 5, knowledge bases drift apart, a manifest of document hashes per Region shows loyalty.md missing in eu-central-1 and returns.md differing between 30 days and 14 days, and a person decides whether it is a missed sync or a local policy. Step 6, responses, fix the content by adding the missing documents, adjust the Region's prompt or knowledge base, evaluate each Region on its own golden set, and send counts, not records, to the central account.
:width: 95%
:align: center
:class: anim-fig

Figure 2.9: Regional drift in a Bedrock application: counts per Region, own baselines, and knowledge bases that drift apart
```

The code below builds weekly counts in each Region from stub invocation records, compares each Region with its own
baseline, compares the two Regions' baselines with each other, and diffs the knowledge base manifests. It needs no
AWS account; in a deployment the records would come from model invocation logs in each Region.

```python
import hashlib
import math
from collections import Counter

# Runs inside each Region: turn a week of invocation logs into counts. Only the counts leave the Region.
def weekly_counts(records):
    return {"topic": Counter(r["topic"] for r in records),        # from a small topic classifier
            "language": Counter(r["language"] for r in records),
            "intervened": sum(r["guardrail"] for r in records), "n": len(records)}

def psi(base, now):
    """Population stability index over categories, with half a count added so new categories stay finite."""
    keys = set(base) | set(now)
    b_tot, n_tot = sum(base.values()) + 0.5 * len(keys), sum(now.values()) + 0.5 * len(keys)
    total = 0.0
    for k in keys:
        b, n = (base.get(k, 0) + 0.5) / b_tot, (now.get(k, 0) + 0.5) / n_tot
        total += (n - b) * math.log(n / b)
    return total

def week(topics, languages, intervened_every):
    """Stub logs: a list of (topic, share) and (language, share), 1,000 requests."""
    out, i = [], 0
    for (t, ts) in topics:
        for (l, ls) in languages:
            for _ in range(round(1000 * ts * ls)):
                out.append({"topic": t, "language": l, "guardrail": i % intervened_every == 0}); i += 1
    return out

TOPICS = [("orders", 0.5), ("returns", 0.3), ("billing", 0.2)]
baseline = {"us-east-1": weekly_counts(week(TOPICS, [("en", 0.9), ("es", 0.1)], 50)),
            "eu-central-1": weekly_counts(week(TOPICS, [("de", 0.6), ("en", 0.4)], 50))}
current = {"us-east-1": weekly_counts(week(TOPICS, [("en", 0.9), ("es", 0.1)], 50)),
           # a new loyalty program in the EU only: questions the knowledge base there does not cover
           "eu-central-1": weekly_counts(week([("orders", 0.35), ("returns", 0.2), ("billing", 0.15),
                                              ("loyalty", 0.3)], [("de", 0.6), ("en", 0.4)], 12))}

print("each Region against its own baseline:")
for region in baseline:
    b, c = baseline[region], current[region]
    print(f"  {region:<13} topic PSI {psi(b['topic'], c['topic']):.2f}, language PSI "
          f"{psi(b['language'], c['language']):.2f}, guardrail interventions "
          f"{b['intervened'] / b['n']:.1%} -> {c['intervened'] / c['n']:.1%}")
    new = sorted(set(c["topic"]) - set(b["topic"]))
    if new:
        print(f"  {'':<13} new topics: " + ", ".join(f"{t} {c['topic'][t] / c['n']:.0%}" for t in new))
print("eu-central-1 baseline against the us-east-1 baseline:",
      f"language PSI {psi(baseline['us-east-1']['language'], baseline['eu-central-1']['language']):.2f}, a difference, not drift")

# Knowledge bases synced per Region drift apart too: compare manifests of document hashes.
def manifest(docs):
    return {name: hashlib.sha256(text.encode()).hexdigest() for name, text in docs.items()}
us_kb = manifest({"returns.md": "Returns within 30 days.", "loyalty.md": "Points never expire."})
eu_kb = manifest({"returns.md": "Returns within 14 days."})
missing = sorted(set(us_kb) - set(eu_kb)); changed = sorted(k for k in set(us_kb) & set(eu_kb) if us_kb[k] != eu_kb[k])
print("knowledge base: missing in eu-central-1:", missing, "; different text:", changed)
```

The code printed the following:

```text
each Region against its own baseline:
  us-east-1     topic PSI 0.00, language PSI 0.00, guardrail interventions 2.0% -> 2.0%
  eu-central-1  topic PSI 2.02, language PSI 0.00, guardrail interventions 2.0% -> 8.4%
                new topics: loyalty 30%
eu-central-1 baseline against the us-east-1 baseline: language PSI 5.18, a difference, not drift
knowledge base: missing in eu-central-1: ['loyalty.md'] ; different text: ['returns.md']
```

The EU's topic mix moved and the US mix did not, so the alert belongs to eu-central-1. The new loyalty topic, at 30
percent of requests, explains the rise in guardrail interventions, and the manifest shows why: the EU knowledge base
has no loyalty document, so answers there are less grounded. The language index of 5.18 between the two Regions'
baselines would have raised an alarm every week if the EU had been compared with the US. The responses follow from
what the check found: add the missing document to the EU knowledge base, confirm that the different return policy is
intended, and run the EU's own golden set, with loyalty questions added, before and after the fix.

#### Check your understanding: drift between Regions

Try this question before you open the answer. A support assistant runs in us-east-1 and eu-central-1. A drift index
compares two mixes of requests, and 0 means no difference. Since launch, the language index between the two Regions
has been above 5. This month the EU's topic index against its own past is 2.0, a new topic makes up 30 percent of EU
requests, and EU guardrail interventions rose from 2 to 8 percent. The US is unchanged. What should the team do?

- **A.** Alert on the EU and look into the new topic, since the EU moved away from its own past
- **B.** Alert on both Regions, since a language index above 5 shows that the US drifted too
- **C.** Pool the logs of both Regions into one baseline, so that the EU alerts stop firing
- **D.** Send the EU traffic to us-east-1, so that both Regions see the same mix of requests

```{admonition} Answer
:class: dropdown
**A.** The topic index compares the EU with its own past, so it measures drift, and the new topic with rising
interventions points at missing content; run the EU golden set as well. The language index compares two Regions, a
difference that has existed since launch. Pooling would hide the EU change inside the US traffic, and moving EU
traffic changes where data about EU users is processed without fixing the missing content.
```

### When drift passes tolerance: measure, then manage

The NIST AI Risk Management Framework, introduced in {doc}`02-foundations-of-responsible-ai`, splits this work
between two functions. Measure applies quantitative, qualitative, or mixed methods to analyze, assess, benchmark, and
monitor AI risk; Manage decides how to respond to what was measured
([NIST AI 100-1](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)), and the December 2026 SI RMF 2.0 draft keeps both
functions. For a Bedrock application, Measure is the
CloudWatch metrics, guardrail interventions, golden-set runs, and per-Region indexes of the previous sections, each
with a tolerance written down at launch, as the framework asks (MAP 1.5). When a metric passes its tolerance, the risk
assessment reopens. The alarm says that something moved, not why, so it is not an order to start a fine-tuning job,
switch models, or raise the alarm threshold.

The analysis comes first. Check whether a data pipeline or embedding job changed, whether CloudTrail shows an
unreviewed change such as an `UpdatePrompt` call or a new model ID, whether the label or feedback sources still agree
with each other, whether users are asking about something new, and whether the knowledge bases still match. Each cause
has its own treatment, and the framework asks that the response be developed, planned, and documented (MANAGE 1.3).
Acting before the analysis can fail in three ways: tuning on drifted or poisoned feedback teaches the model the
problem, raising a threshold hides a change that is still there, and treating the symptom lets the problem return.
The companion textbook shows all three with one alarm and three different causes
([Measure, Then Manage](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#measure-then-manage-drift-beyond-tolerance-as-a-reassessment-trigger)).

{ref}`Figure 2.10 <fig-bk-measure-manage>` shows the sequence in six steps. Step 1 lists what Measure watches on
Bedrock. Step 2 is the record the alarm opens. Step 3 is the analysis checklist. Step 4 maps causes to treatments.
Step 5 is the decision record. Step 6 lists what not to do.

```{figure} ../_static/figures/bk_measure_manage.*
:name: fig-bk-measure-manage
:alt: Six numbered panels. Step 1, Measure on Bedrock, CloudWatch AWS/Bedrock metrics, guardrail InvocationsIntervened, a golden set rerun, and the topic and language index per Region, each with a tolerance recorded at launch as a CloudWatch alarm. Step 2, an alarm opens a record, a topic index of 2.02 against a tolerance of 0.25 in eu-central-1, not a fine-tuning job, a model switch, or a new threshold; first the cause. Step 3, the analysis checklist, schema and pipeline checks, CloudTrail for UpdatePrompt and model ID changes, whether label sources agree, new topics, and knowledge base manifests. Step 4, cause then treatment, a pipeline change means fix the pipeline, an unreviewed change means roll back and rerun the golden set, suspect labels mean quarantine the source, and a real change in demand means add documents and evaluate. Step 5, the decision record holds the alarm, evidence, cause, treatment, owner, approver, date, and recheck, stored with the risk assessment and reviewed at the next audit. Step 6, what not to do, tune on raw feedback that may be poisoned, raise the threshold while the change is still there, or switch models without running the golden set first.
:width: 95%
:align: center
:class: anim-fig

Figure 2.10: When a Bedrock application drifts past tolerance: find the cause, then choose and record the treatment
```

The code below encodes the analysis as a triage function that names a cause before it names a treatment, runs it on
four alarms with different causes, and builds the decision record for one of them. The evidence is given as data; in
a deployment it comes from pipeline checks, CloudTrail, label comparisons, and the per-Region counts of the previous
section.

```python
import json

# Recorded with the risk assessment when the application launched (MAP 1.5: risk tolerances are documented).
TOLERANCE = {"topic_psi": 0.25, "grounded_answer_drop": 0.05}

def triage(evidence):
    """Manage picks a treatment only after the analysis explains the alarm, and says which cause it found."""
    if not evidence["schema_checks_pass"]:
        return "pipeline change", "fix the data pipeline; keep the model and the prompt version"
    if evidence["cloudtrail_changes"]:
        return "unreviewed change", f"roll back the change ({evidence['cloudtrail_changes'][0]}), rerun the golden set"
    if evidence["label_agreement"] < 0.95:
        return "suspect labels", "quarantine the disagreeing label source; do not tune on it"
    if evidence["new_topics"]:
        return "real change in demand", "add documents for the new topic, rerun the golden set, then decide on tuning"
    return "no cause found", "keep the alarm, collect another week, and review again"

cases = {
    "embedding job sends empty text": {"schema_checks_pass": False, "cloudtrail_changes": [],
                                       "label_agreement": 0.99, "new_topics": []},
    "prompt edited in the console": {"schema_checks_pass": True,
                                     "cloudtrail_changes": ["UpdatePrompt on PROMPT12345 at 14:02"],
                                     "label_agreement": 0.99, "new_topics": []},
    "feedback flooded by one tenant": {"schema_checks_pass": True, "cloudtrail_changes": [],
                                       "label_agreement": 0.81, "new_topics": []},
    "loyalty program launched": {"schema_checks_pass": True, "cloudtrail_changes": [],
                                 "label_agreement": 0.99, "new_topics": ["loyalty"]},
}
for name, evidence in cases.items():
    cause, treatment = triage(evidence)
    print(f"{name:<32} -> {cause}: {treatment}")

alarm = {"metric": "topic_psi", "region": "eu-central-1", "value": 2.02, "tolerance": TOLERANCE["topic_psi"]}
cause, treatment = triage(cases["loyalty program launched"])
record = {"alarm": alarm, "evidence": cases["loyalty program launched"], "cause": cause, "treatment": treatment,
          "owner": "support assistant risk owner", "approved_by": "<approver>", "decided": "2026-12-08",
          "recheck": "golden set and topic index one week after the fix"}
print("decision record:", ", ".join(record))
saved = json.dumps(record, sort_keys=True)       # store with the alarm, the evidence, and the approval
```

The code printed the following:

```text
embedding job sends empty text   -> pipeline change: fix the data pipeline; keep the model and the prompt version
prompt edited in the console     -> unreviewed change: roll back the change (UpdatePrompt on PROMPT12345 at 14:02), rerun the golden set
feedback flooded by one tenant   -> suspect labels: quarantine the disagreeing label source; do not tune on it
loyalty program launched         -> real change in demand: add documents for the new topic, rerun the golden set, then decide on tuning
decision record: alarm, evidence, cause, treatment, owner, approved_by, decided, recheck
```

The same kind of alarm had four different causes, and the triage named each cause before choosing a treatment. Only
the last case, a real change in what users ask, leads toward new content and possibly tuning, and even there the
order is documents first, evaluation second, and tuning only if the evaluation shows the model itself falls short.
The decision record keeps the alarm, the evidence, the cause, and the treatment together, with an owner, an approver,
and a date to check again, which is what an auditor or the next on-call engineer needs.

#### Check your understanding: measure, then manage

Try this question before you open the answer. The topic index for your EU assistant passes its tolerance, and
guardrail interventions double. An engineer proposes to fine-tune the model at once on last week's user feedback. What
should happen first?

- **A.** Fine-tune on last week's feedback, since the index shows that the drift is real
- **B.** Raise the tolerance of the index, so that the team can plan a fix without alarms
- **C.** Find the cause before any change, since the index shows only that something moved
- **D.** Switch to a newer model in the same family, since the old one no longer fits

```{admonition} Answer
:class: dropdown
**C.** The alarm shows that something moved, not why, so reopen the risk assessment, then choose and record a
treatment. Fine-tuning on unvetted feedback can teach the model drifted or poisoned data, raising the tolerance hides
a change that is still there, and switching models without a golden-set run replaces one unknown with another.
```

## Evaluation on Amazon Bedrock

Amazon Bedrock Evaluations offers four kinds of evaluation job. The first two are the classic ones.

**Programmatic (automatic) evaluation** is a four-step flow: (1) choose a
foundation model, (2) select the task type (text generation, classification, Q&A,
and so on), (3) choose metrics (accuracy, robustness, toxicity), and (4) select a
built-in dataset or upload your own prompt dataset.

**Manual (human) evaluation** lets human reviewers compare responses from up to
two models. You can **bring your own team** or use an **AWS-managed work team**.
The workflow: choose one or two models, choose the task type, use recommended
metrics or define your own, upload a dataset, add people to the work team, run
inference, collect human evaluations, and view results. The evaluation report
tracks your team's ratings, visualizes score distributions, and explains metrics
simply. Let several people rate a sample of the same items and compare them for
each person. When a rating becomes a training label, let at least three people
label the item and take the majority, so that no single person can set it. Low
agreement among all of them points to an unclear instruction. One
person who differs from everybody else points to that person's ratings, which an
average over the team would hide.

**LLM-as-a-judge evaluation** uses a judge model that you pick from those on
Bedrock to score another model's answers against your prompt dataset. Built-in
metrics include correctness, completeness, faithfulness (hallucination
detection), helpfulness, professional style and tone, and responsible AI metrics
such as harmfulness and answer refusal, and you can define custom metrics with
your own rubric. **RAG evaluation** applies the same judge to a retrieval system,
either Amazon Bedrock Knowledge Bases or your own pipeline: retrieve-only jobs
score context relevance and coverage, and retrieve-and-generate jobs add
correctness, faithfulness, and citation precision and coverage. Both became
generally available on March 20, 2025 {cite}`awsllmjudge2025`. With **bring your
own inference responses**, you supply the answers in the dataset, so a model or
RAG system hosted outside Bedrock can be scored the same way. A judge is a model
with its own biases. Zheng and colleagues found that judges favor the answer
shown first (position bias), longer answers (verbosity bias), and answers
written by themselves (self-enhancement bias), although a strong judge still
agreed with human raters over 80 percent of the time {cite}`zheng2023judging`.
Swap answer order between runs, use a judge from a different model family than
the models under test, and validate its scores against a sample of human ratings
before you rely on them, as the case study above did.

{ref}`Figure 2.11 <fig-bk-eval-options>` sets the four options side by side. Step 1 is programmatic evaluation,
which scores accuracy, robustness, and toxicity on a dataset. Step 2 is human evaluation, by your own team or an
AWS-managed work team. Step 3 is LLM-as-a-judge, which grades correctness, faithfulness, harmfulness, or a custom
rubric. Step 4 is RAG evaluation, which scores context relevance and coverage and checks citations. Step 5 is the
caution: a judge is a model with biases, which favors the answer shown first, longer answers, and answers from its own
model family, so swap the answer order between runs, use a judge from a different family, and validate its scores
against a sample of human ratings.

```{figure} ../_static/figures/bk_eval_options.*
:name: fig-bk-eval-options
:alt: Four Bedrock evaluation types as cards for programmatic, human, LLM-as-a-judge, and RAG evaluation, with a note on judge biases
:width: 95%
:align: center
:class: anim-fig

Figure 2.11: Four ways to evaluate on Amazon Bedrock
```

```{admonition} Worked example: choosing what to measure
:class: note
Suppose you are deploying a customer-support assistant. Pure accuracy is the wrong
headline metric. You would likely combine an automated **toxicity** and
**robustness** check on Bedrock with a **human** evaluation of helpfulness and
tone on a few hundred real support prompts you annotate yourself, because "good
support" is exactly the kind of subjective quality metrics alone cannot capture.
```

## In the news

Evaluation has become a field of its own. Public leaderboards and human-preference
arenas now rank models head to head, and the conversation has shifted toward
evaluating **agents** and **reasoning**, not just single answers. A recurring
theme is **benchmark contamination** (models trained on test data) and
**saturation** (models maxing out older benchmarks), which keeps pushing the
community toward harder, fresher, task-specific evaluations, exactly the
"collect your own benchmark" advice above.

## Key takeaways

The points below summarize how to evaluate a model and how to read the results.

- Evaluation matters because LLMs have many abilities, broad but shallow
  knowledge, growing influence, agentic reach, and roles judging other systems.
- It is hard because language is subjective and there is no universal test.
- Approaches span **metrics** (accuracy, perplexity, BLEU, ROUGE), **benchmarks**
  (MMLU, HellaSwag, GSM8K, AGIEval), and **human/feedback** evaluation.
- Public benchmark scores can be inflated by **contamination** and leaderboard selection, and more
  public tests do not fix that; compare models on a **private held-out set** with enough items,
  intervals, leak checks, and a retention mode that keeps no prompts.
- When one class is rare, report **precision, recall, F1, and PR-AUC**, not
  accuracy, and set thresholds from the cost of each error. Re-evaluate as
  **data drift** and **concept drift** change what correct looks like.
- **Goodhart's law** applies to teams as well as models: a rewarded number such as fewer guardrail
  interventions can improve through a weaker guardrail or shadow AI, so pair it with counter-metrics and qualitative checks.
- **Report attack success over repeated attempts**: give k of n with an interval, read zero of n as a rate
  below about 3/n, report per attempt and per attack, and record the model, settings, and guardrail version.
- **Behavioral tests** find what accuracy hides: an invariance test expects the same label after an edit that
  should not matter, a directional test expects a known direction, and a metamorphic relation needs no labels; put
  every failure in the golden set, and use an adversarial search, not random edits, for a robustness claim.
- Separate **intrinsic** from **extrinsic** hallucinations, measure **faithfulness**,
  and let the system **abstain** when it lacks reliable information.
- **Faithful is not true**: a grounding check passes an answer from an outdated document, so keep dated golden answers
  as well, and ask which property failed before you choose a fix.
- Two 2026 case studies show evaluation in practice: test whether a model just
  agrees with the user (**sycophancy**), validate any LLM judge against human
  labels, and check that a score measures what you think before relying on it.
- **Behavioral drift**: a change to the model, prompt, retrieval, or tools changes outputs for the same input;
  pin each part (versioned model ID, prompt version, ingestion job, agent version), change one at a time, and
  gate every change on a golden-set regression test.
- **Know the mix**: record each example's origin, human, synthetic, or unknown, and report each split's mix;
  keep fresh real data in every distillation or fine-tuning round, lead with the score on held-out human data,
  and treat unverified vendor data as unknown.
- **A flag is a question**: let a tool compute the evidence, measure how often it matches by accident, label simulated
  data, and leave the verdict to a person who has asked the author.
- **Drift between Regions**: give each Region its own baseline and golden set, alert on the Region rather
  than the service, compare knowledge base manifests across Regions, and send counts, not records, to a
  central account.
- **Measure, then manage**: a metric past its documented tolerance reopens the risk assessment; find the cause
  first, then choose and record the treatment, and never tune on unvetted feedback or raise the threshold to
  silence the alarm.
- **Amazon Bedrock** supports both **programmatic** and **human** evaluation;
  never deploy an unevaluated solution.

Next we step back from measurement to the principles that make AI responsible.

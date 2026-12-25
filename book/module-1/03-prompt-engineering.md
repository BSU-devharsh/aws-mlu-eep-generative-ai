---
title: "Prompt Engineering"
---

# Chapter 3: Prompt Engineering

This chapter covers the craft of writing input that gets good output from a model. It names the parts of a prompt, explains the inference parameters that shape generation, lists best practices, and shows how examples in a prompt let a model learn a task on the spot.

## Why it matters

You now know what LLMs are and how transformers make them work. But a foundation
model on its own is inert; it does whatever your input tells it to. **Prompt
engineering** is the craft of writing that input well. Because the same model can
summarize, classify, translate, or chat depending only on the prompt, prompting
is the highest-leverage skill in applied generative AI: it is fast, requires no
training, and often makes the difference between an unusable answer and a great
one. This chapter covers the anatomy of a prompt, the **inference parameters**
that shape a model's output, best practices, and **in-context learning** with
zero-, one-, and few-shot examples.

## What is a prompt?

A **prompt** is the input you give a model to get a response, usually a
natural-language query. A good prompt does more than ask a question: it can
explain the task, set constraints, show examples, and specify the output format.
In short, the prompt carries your *intent* so the model can generate the response
you actually want.

### The components of a prompt

It helps to think of a prompt as having up to four parts. Consider this example:

> The following is a customer email received last week. Summarize the main points
> of the email in a bulleted list.
>
> To whom it may concern: Following up on our last meeting, we want to propose a
> few suggestions for faster production and delivery of our ordered products...
> Looking forward to hearing from you.

{ref}`Table 1.7 <tbl-1-prompt-components>` names the parts and the role each plays in the prompt above.

```{list-table} Table 1.7: The components of the example prompt
:header-rows: 1
:widths: 22 78
:name: tbl-1-prompt-components

* - Component
  - Role in the prompt above
* - **Instruction**
  - The task: "Summarize the main points... in a bulleted list."
* - **Context**
  - Background that guides the response: "The following is a customer email
    received last week."
* - **Input**
  - The data to act on: the body of the customer email.
* - **Output indicator / format**
  - The requested shape of the answer: a bulleted list.
```

Not every prompt needs all four, but naming them gives you a checklist. When an
answer disappoints, it is usually because one component is missing or ambiguous.

{ref}`Figure 1.15 <fig-bk-prompt-anatomy>` labels the four parts of the example prompt and adds the inference parameters that the next section describes.

Steps 1 to 4 are the parts: the context, the instruction, the input, and the output format. Step 5 is the
LLM, with the inference parameters that shape its reply: temperature, top-p, and maximum tokens. Step 6 is the
response, a bulleted summary of the email.

```{figure} ../_static/figures/bk_prompt_anatomy.*
:name: fig-bk-prompt-anatomy
:alt: A prompt built from four labeled parts, context, instruction, input, and output format, flows into an LLM whose temperature, top-p, and maximum-token settings shape a bulleted response
:width: 95%
:align: center
:class: anim-fig

Figure 1.15: The parts of a prompt and the knobs that shape the response
```

```{admonition} Definition
:class: tip
**Prompt engineering** is the systematic design and optimization of prompts to
guide an LLM's response so that outputs are accurate, relevant, and coherent.
```

Four things are worth internalizing about prompt engineering as a discipline:

- It is **iterative**. Finding the optimal prompt often takes several attempts.
- Prompt **quality and structure** significantly influence performance.
- Well-constructed prompts can **counteract hallucinations**.
- It is a **fast-moving field**, spanning everything from settled best practices
  to emerging research techniques (several of which appear in Chapter 4).

## Inference parameters

Beyond the words of the prompt, you control a set of **inference parameters**.
These shape how the model turns its internal probabilities into text. Crucially,
they do **not** change the model's architecture or weights; they only affect
generation at inference time. They control properties such as creativity and
diversity, the confidence of generation, response length, and when generation
stops. {ref}`Table 1.8 <tbl-1-inference-params>` says what each one does.

```{list-table} Table 1.8: Inference parameters
:header-rows: 1
:widths: 24 76
:name: tbl-1-inference-params

* - Parameter
  - What it does
* - **Temperature**
  - Controls randomness. Near `T = 0` the model almost always picks the most
    likely token; higher temperatures produce more varied text. Even `T = 0` is
    not perfectly repeatable on a shared service (see below).
* - **Top-p (nucleus sampling)**
  - Selects the next word from the smallest set of tokens whose probabilities sum
    to *p*.
* - **Top-k**
  - Picks the next token from the top *k* tokens sorted by probability.
* - **Maximum tokens**
  - Caps the length of the generated response. Set too low, it can cut answers
    off mid-sentence.
* - **Stop sequences**
  - Strings that, when generated, halt further output.
```

```{admonition} Worked example: temperature in practice
:class: note
Ask a model to *Write a tagline for a coffee shop.* At `T = 0` you will get
nearly the same safe tagline every time, useful when you need consistency, such
as classification. At `T = 0.9` you will get varied, surprising taglines on each
run, useful for brainstorming. Choosing temperature is therefore a task decision,
and the sections below show how to make it with evidence.
```

### How temperature works

At every step the model gives each token in its vocabulary a score, a **logit**
$z_i$. Temperature $T$ divides every logit before the softmax turns the scores
into probabilities:

$$p_i = \frac{e^{z_i/T}}{\sum_j e^{z_j/T}}$$

- $T = 1$ leaves the model's own distribution unchanged.
- $T < 1$ sharpens the distribution toward the top token. As $T$ approaches 0,
  sampling becomes **greedy decoding**: always take the top token.
- $T > 1$ flattens the distribution and gives unlikely tokens more chances.

Temperature never changes the order of the tokens, only the gaps between them.
The name comes from statistical physics, where the same formula, the Boltzmann
distribution, describes how heat spreads particles across energy states.

The code below applies five temperatures to one made-up next-token distribution
for the prompt *The capital of France is*, measures how spread out each
distribution is (its entropy, in bits), and draws 10,000 samples at each
setting. It then applies three truncation filters, explained in the next
section, at temperature 1.5.

```python
# Temperature, top-k, top-p, and min-p on one next-token distribution (no API calls)
import numpy as np

tokens = ["Paris", "Lyon", "France", "the", "a", "Marseille", "Berlin", "banana"]
logits = np.array([6.0, 3.5, 3.0, 2.0, 1.5, 1.0, 0.0, -2.0])   # model scores for the next token

def softmax(z, temperature=1.0):
    z = np.asarray(z, dtype=float) / temperature
    e = np.exp(z - z.max())                    # subtract the max for numerical stability
    return e / e.sum()

def entropy_bits(p):
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())

rng = np.random.default_rng(42)
print("temperature  P(Paris)  entropy(bits)  in 10,000 samples: distinct tokens, times banana")
for t in [0.2, 0.7, 1.0, 1.5, 2.0]:
    p = softmax(logits, t)
    draws = rng.choice(len(tokens), size=10_000, p=p)
    print(f"{t:>11}  {p[0]:8.3f}  {entropy_bits(p):13.2f}  {len(set(draws)):>20}  {int((draws == 7).sum()):>11}")
print("top token at every temperature:", {t: tokens[int(np.argmax(softmax(logits, t)))] for t in [0.2, 1.0, 2.0]})

# Truncation filters, applied after temperature 1.5
p = softmax(logits, 1.5)
order = np.argsort(p)[::-1]
top_k = set(order[:3])                                           # keep the 3 most likely
cum = np.cumsum(p[order])
top_p = set(order[: int(np.searchsorted(cum, 0.90)) + 1])       # smallest set reaching 90 percent
min_p = {i for i in range(len(p)) if p[i] >= 0.10 * p.max()}     # keep tokens at least 10 percent as likely as the top one
for name, kept in [("top-k (k=3)", top_k), ("top-p (p=0.9)", top_p), ("min-p (0.1)", min_p)]:
    print(f"{name:14} keeps {[tokens[i] for i in sorted(kept, key=lambda i: -p[i])]}")
```

```text
temperature  P(Paris)  entropy(bits)  in 10,000 samples: distinct tokens, times banana
        0.2     1.000           0.00                     1            0
        0.7     0.954           0.34                     7            0
        1.0     0.854           0.88                     8            4
        1.5     0.666           1.68                     8           29
        2.0     0.526           2.16                     8           89
top token at every temperature: {0.2: 'Paris', 1.0: 'Paris', 2.0: 'Paris'}
top-k (k=3)    keeps ['Paris', 'Lyon', 'France']
top-p (p=0.9)  keeps ['Paris', 'Lyon', 'France', 'the']
min-p (0.1)    keeps ['Paris', 'Lyon', 'France']
```

At 0.2 the model is effectively greedy: Paris every time and zero entropy. At
1.0, the model's own distribution, seven alternatives appear and the absurd
*banana* is drawn 4 times in 10,000; at 2.0 it is drawn 89 times. Higher
temperature buys variety at the cost of more poor picks, and in a long answer one
poor token can derail everything after it. Paris stays the top token at every
temperature, which explains the most common misconception below: lowering the
temperature cannot fix a model whose most likely answer is wrong.

#### Why dividing changes the shape

Dividing every logit by $T$ multiplies the gap between any two logits by $1/T$, and the softmax depends only on those
gaps: adding the same number to every logit changes nothing. A temperature below 1 therefore widens every gap to the
top token and gives it a larger share, and a temperature above 1 narrows the gaps and flattens the distribution
{cite}`hinton2015distilling`. {ref}`Figure 1.16 <fig-bk-temperature-gaps>` follows a six-token version of the
example above.

```{figure} ../_static/figures/bk_temperature_gaps.*
:name: fig-bk-temperature-gaps
:alt: Four numbered panels for one next-token distribution with logits 6 for Paris, 3.5 for Lyon, 3 for France, 2 for the, 0 for Berlin, and minus 2 for banana. Step 1, dividing by the temperature scales every gap, so the gap from Paris to Lyon is 5 at temperature 0.5, 2.5 at 1, and 1.25 at 2, and the gap to banana is 16, 8, and 4. Step 2, the softmax depends only on those gaps, so the share of Paris is 0.991 at temperature 0.5, 0.867 at 1, and 0.584 at 2. Step 3, shares across temperatures on a log scale from 0.1 to 1,000, where Paris only falls, banana only rises, Lyon rises to a peak of 0.196 near temperature 4.4 and then falls, and all approach the uniform share of one sixth. Step 4, rules that follow, where adding a constant to every logit changes nothing, the order of the tokens never changes, two tied top tokens split the probability and neither reaches 1, the same result comes from raising probabilities to the power 1 over T and renormalizing, and a confidence of 0.9999 at temperature 0.25 reflects the setting rather than the evidence.
:width: 95%
:align: center
:class: anim-fig

Figure 1.16: Temperature works on the gaps: dividing the logits by T stretches or shrinks every gap before the softmax
```

As the temperature rises, the top token's share only falls and the bottom token's share only rises, but a token in
the middle can rise and then fall. Two tokens tied at the top stay tied, so near zero each gets about half, and
neither reaches 1. A probability read at a low temperature also says more about the setting than about the evidence:
the same logits give Paris 0.867 at 1 and 0.9999 at 0.25. The code below checks each of these claims.

```python
import math

def softmax(z, T=1.0):
    m = max(v / T for v in z)
    e = [math.exp(v / T - m) for v in z]
    s = sum(e)
    return [x / s for x in e]

z = [6.0, 3.5, 3.0, 2.0, 0.0, -2.0]                     # Paris, Lyon, France, the, Berlin, banana
for T in (0.5, 1.0, 2.0):
    print(f"T = {T}: gap Paris-Lyon {(z[0] - z[1]) / T:.2f}, P(Paris) {softmax(z, T)[0]:.3f}")
print("adding 100 to every logit changes P(Paris) by", abs(softmax([v + 100 for v in z])[0] - softmax(z)[0]))
peak, T_peak = max((softmax(z, T)[1], T) for T in [0.05 * 1.1 ** k for k in range(120)])
print(f"P(Lyon) peaks at {peak:.3f} near T = {T_peak:.1f}, then falls toward 1/6 = {1 / 6:.3f}")
print("two tied top logits at T = 0.01:", [round(p, 3) for p in softmax([5.0, 5.0, 1.0], 0.01)])
```

The gap to Lyon doubles at 0.5 and halves at 2, and the top share follows. The shift by 100 changes nothing. Lyon's
share climbs to 0.196, above the uniform one sixth, before it falls back, and the tie stays at one half each. The
cybersecurity textbook's subsection on
[why dividing by the temperature sharpens or flattens](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#why-dividing-by-the-temperature-sharpens-or-flattens)
adds the entropy check and what this means for confidence scores in security tools.

#### Check your understanding: temperature and gaps

Try this question before you open the answer. Two candidate tokens have logits 4 and 1. You set the temperature to
0.5. What happens to the gap between them, and to the top token's share?

- **A.** The gap doubles to 6, and the top token's share falls
- **B.** The gap halves to 1.5, and the top token's share falls
- **C.** The gap stays at 3, and the top token's share stays the same
- **D.** The gap doubles to 6, and the top token's share rises

```{admonition} Answer
:class: dropdown
**D.** Dividing both logits by 0.5 doubles every gap, from 3 to 6, so the softmax gives the top token a larger share.
Halving the gap is what a temperature of 2 does. A gap that stays at 3 belongs to a temperature of 1.
```

### Top-k, top-p, and min-p

Truncation filters remove the unlikely tail before sampling, so that a higher
temperature can add variety without adding nonsense.

- **Top-k** keeps the *k* most likely tokens {cite}`fan2018hierarchical`. A fixed
  *k* is too generous when the model is confident and too strict when many tokens
  are plausible.
- **Top-p**, or **nucleus sampling**, keeps the smallest set of tokens whose
  probabilities add up to *p* {cite}`holtzman2020curious`. Holtzman and colleagues
  introduced it after showing that sampling from the full distribution produces
  incoherent text, while always taking the most likely tokens produces bland,
  repetitive text.
- **Min-p** keeps every token that is at least a set fraction as likely as the
  top token, so the cutoff tightens when the model is confident and loosens when
  it is not {cite}`nguyen2025minp`. It was an oral paper at ICLR 2025 and is
  built into open-source libraries such as Hugging Face Transformers and vLLM.
  Managed APIs, including Bedrock, generally expose temperature, top-p, and
  sometimes top-k, but not min-p.

In the lab, top-k with *k* = 3 and min-p of 0.1 keep Paris, Lyon, and France,
while top-p of 0.9 also keeps *the*. Because temperature and top-p both reshape
the same distribution, most providers recommend adjusting one of them, not both.

### Ranges and defaults

Ranges and defaults differ by provider and model, and the newest reasoning models
increasingly fix them. The values in {ref}`Table 1.9 <tbl-1-param-ranges>` come from each provider's documentation
as of November 2026. Check the model card before you rely on them.

```{list-table} Table 1.9: Temperature ranges and defaults by model or API
:header-rows: 1
:widths: 26 24 50
:name: tbl-1-param-ranges

* - Model or API
  - Temperature
  - Notes
* - Amazon Bedrock Converse API (`inferenceConfig`)
  - 0 to 1; the default is each model's own
  - `topP` is 0 to 1. Model-specific settings such as top-k go in
    `additionalModelRequestFields`
    ([AWS](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InferenceConfiguration.html)).
* - Anthropic Claude on Bedrock
  - 0 to 1, default 1
  - `top_p` defaults to 0.999 and `top_k` is off by default, up to 500. Claude
    Sonnet 4.5 and Haiku 4.5 accept `temperature` or `top_p`, not both
    ([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-anthropic-claude-messages-request-response.html)).
* - Claude 4.7 and later models
  - Fixed
  - Non-default `temperature`, `top_p`, or `top_k` values return an error;
    Anthropic recommends steering the model through the prompt instead
    ([Anthropic](https://platform.claude.com/docs/about-claude/model-deprecations)).
* - Amazon Nova
  - 0.00001 to 1, default 0.7
  - `topP` defaults to 0.9 and `topK` (0 to 128) is off by default. Change
    `temperature` or `topP`, not both
    ([AWS](https://docs.aws.amazon.com/nova/latest/userguide/complete-request-schema.html)).
* - OpenAI Chat Completions
  - 0 to 2, default 1
  - OpenAI recommends changing `temperature` or `top_p`, not both, and notes that
    parameter support differs for reasoning models
    ([OpenAI](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)).
* - Google Gemini
  - 0 to 2, default 1.0
  - Google strongly recommends keeping Gemini 3 models at the default of 1.0
    ([Google Cloud](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/start/gemini-3-prompting-guide)).
```

The same number does not mean the same thing across these rows. A temperature
of 0.7 is the Nova default but a mild setting on a scale that runs to 2, and
each model's logits are scaled differently, so tune per model rather than
copying a value from one to another.

### Choosing a temperature

The usual advice is a low temperature, 0 to 0.3, for extraction,
classification, code, and translation, and a higher one, 0.7 and up, for
brainstorming and creative writing. The evidence is more mixed than that advice
suggests.

- Renze tested nine models with five prompting techniques on multiple-choice
  problem solving and found that changing temperature from 0.0 to 1.0 had no
  statistically significant effect on accuracy {cite}`renze2024effect`.
- Peeperkorn and colleagues found that in story writing, temperature was only
  weakly correlated with novelty and moderately correlated with incoherence,
  far from the creativity dial it is often described as
  {cite}`peeperkorn2024temperature`.
- Li and colleagues tested temperatures from 0.1 to 1.9 on 12 open models.
  Instruction following held steady up to about 1.0 and then dropped sharply,
  translation did best near 0, and medium and large models did best near 1.3 on
  causal reasoning and creative tasks. Larger models were less sensitive to
  temperature overall {cite}`li2025hotcold`.

A practical rule follows. Start from the provider's default, or from a low value
for tasks with one right answer. Then measure a few settings on your own
evaluation set, as Module 2 describes, and keep the one that wins. Techniques
that depend on variety need a temperature above zero: **self-consistency**,
covered in the next chapter, samples several reasoning paths and takes the
majority answer, which only works if the paths differ.

### Common misconceptions

A few beliefs about inference parameters are widespread and wrong, and each one can lead to a bad design choice.

- **Temperature zero is deterministic.** It is greedy in principle, but hosted
  services batch your request with others and floating-point arithmetic depends
  on the order of operations, so the output can still vary, as the
  non-determinism discussion in the previous chapter shows and the section on
  why temperature 0 still varies, below, traces step by step. If you need
  repeatable results, store the outputs instead of regenerating them.
- **A lower temperature prevents hallucination.** It removes random detours, but
  if the model's most likely answer is wrong, temperature zero returns that wrong
  answer every time, fluently. Grounding with retrieval, guardrails, and
  evaluation address hallucination; temperature does not.
- **Temperature is the creativity setting.** It adds randomness, and randomness
  is not the same as originality, as the studies above show.
- **Change temperature and top-p together for fine control.** Providers advise
  changing one, and some newer models reject requests that set both.

### Setting temperature on Amazon Bedrock

With the Converse API, `temperature`, `topP`, `maxTokens`, and `stopSequences`
go in `inferenceConfig`, and model-specific settings go in
`additionalModelRequestFields`. The example below asks Amazon Nova 2 Lite to
classify a support ticket, a task with one right answer, so it sets a low
temperature and a small token limit.

```python
import boto3

client = boto3.client("bedrock-runtime", region_name="us-east-1")
response = client.converse(
    modelId="us.amazon.nova-2-lite-v1:0",
    messages=[{"role": "user", "content": [{"text":
        "Classify this ticket as billing, technical, or account. "
        "Reply with one word. Ticket: I was charged twice this month."}]}],
    inferenceConfig={"temperature": 0.2, "maxTokens": 10},
)
print(response["output"]["message"]["content"][0]["text"])
```

For a model from Claude 4.7 onward, leave `temperature` out entirely and put
any instruction about style in the prompt.

### Why temperature 0 still varies on Bedrock

The misconceptions above note that temperature 0 is not deterministic on a hosted service. This section shows why,
one step at a time, and what you can do about it on Bedrock. Two things make a reply vary. Sampling is deliberate,
and temperature 0 turns it off. The second is numerical, and temperature 0 does not reach it.
{ref}`Figure 1.17 <fig-bk-llm-nondeterminism>` follows one Converse request through six steps.

```{figure} ../_static/figures/bk_llm_nondeterminism.*
:name: fig-bk-llm-nondeterminism
:alt: Six numbered panels. Step 1, a Converse request at temperature 0 and requests from other customers go to a Bedrock endpoint, where the batch depends on other customers' traffic and a cross-Region inference profile also picks the Region. Step 2, a kernel splits each sum into 16 partial sums for a batch of 1, 4 for a batch of 4, and 1 for a batch of 16, and on a shared service these kernels belong to the provider. Step 3, rounding depends on the order, since (0.1 + 1e20) - 1e20 is 0 while 0.1 + (1e20 - 1e20) is 0.1. Step 4, after born on May 11, 1918, in, the tokens Queens and New York City are nearly tied, and in the Thinking Machines test 992 of 1,000 runs said Queens, New York and 8 said New York City at token 103. Step 5, every later token builds on the flip, giving 80 distinct replies from 1,000 requests. Step 6, what to do on Bedrock, which is turn on model invocation logging and keep each reply with its model ID and settings, test the label, schema, or refusal rather than the exact bytes, serve repeats from a cache keyed on the model ID, settings, and prompt, and when serving a model yourself with vLLM set VLLM_BATCH_INVARIANT=1.
:width: 95%
:align: center
:class: anim-fig

Figure 1.17: Why the same Converse request at temperature 0 can return different text, and what to do on Amazon Bedrock
```

- **Steps 1 and 2, the batch.** A model server groups requests into batches so that one pass through the model
  serves several. On a hosted service, how many requests share your batch depends on traffic you cannot see, and a
  cross-Region inference profile also routes each request to one of the destination Regions it defines
  ([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles-support.html)). Thinking Machines
  Lab found that the kernels in a model server give the same bits every time for the same batch, but split their
  sums into more parts when the batch is small, so the order of the additions for your request depends on its batch
  ([Thinking Machines](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)).
- **Step 3, rounding.** Floating-point arithmetic rounds after every operation, so the order matters: in Python,
  (0.1 + 1e20) - 1e20 is 0, while 0.1 + (1e20 - 1e20) is 0.1. The logits for your request can differ in their last
  bits from one batch to the next.
- **Steps 4 and 5, a near tie and the ripple.** Those bits matter only when two tokens are nearly tied. In the
  Thinking Machines test, 1,000 requests at temperature 0 matched for 102 tokens. At token 103, 992 continued with
  Queens, New York and 8 with New York City, and because each token depends on every token before it, the 1,000
  replies came out as 80 distinct completions. Lower precision makes ties easier to flip. With bfloat16 arithmetic
  and greedy decoding, Yuan and colleagues measured swings of up to 9 percent in accuracy on a reasoning model as
  the number of GPUs, the GPU type, and the batch size changed {cite}`yuan2025nondeterminism`.
- **Step 6, what you control.** On Bedrock you choose the model ID or inference profile, `inferenceConfig`, and
  the prompt. You do not choose the batch, the kernels, or the hardware, and settings will not remove the
  variation. Claude models from 4.7 onward reject non-default sampling values, as {ref}`Table 1.9 <tbl-1-param-ranges>`
  notes. `inferenceConfig` has no seed field
  ([AWS](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InferenceConfiguration.html)). Where a
  model accepts one, as Cohere Command R and R+ do through InvokeModel, AWS calls it best effort and says that
  determinism cannot be totally guaranteed
  ([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-cohere-command-r-plus.html)). A seed
  fixes the random draws of sampling, not the order of additions.

Four habits follow.

1. **Keep the reply instead of regenerating it.** Turn on model invocation logging and store each reply with its
   model ID and settings. That record, not a rerun, shows what the model said.
2. **Test the property, not the bytes.** Assert the label, the schema, or the refusal, and run each evaluation
   several times, as Module 2 does for attack success rates.
3. **Cache repeats.** If the same question must get the same answer, serve repeats from a cache keyed on the model
   ID, the settings, and the prompt, as {doc}`../module-3/02-conversational-applications` describes.
4. **Use batch-invariant kernels where you serve a model yourself.** With vLLM on your own instances,
   `VLLM_BATCH_INVARIANT=1` makes output independent of the batch size and the order of requests in a batch
   ([vLLM](https://docs.vllm.ai/en/v0.32.0/features/batch_invariance/)). In the Thinking Machines test, batch-invariant
   kernels gave 1,000 identical completions out of 1,000, and a timing workload took 42 seconds instead of 26.

The snippet below needs no AWS account. It rebuilds the near tie with two token rows that hold the same 1,024 numbers
in a different order, lets a toy server's load pick the batch size for 1,000 requests, and compares a byte-for-byte
test with a property test.

```python
import random, struct
from collections import Counter
from functools import lru_cache

def f32(x):                                     # round to single precision, as a GPU kernel does
    return struct.unpack("f", struct.pack("f", x))[0]

def dot(w, h, splits):                          # one sum of products, split into `splits` partial sums
    size, total = -(-len(w) // splits), 0.0
    for k in range(0, len(w), size):
        part = 0.0
        for i in range(k, min(k + size, len(w))):
            part = f32(part + f32(w[i] * h[i]))
        total = f32(total + part)
    return total

print("order matters:", (0.1 + 1e20) - 1e20, "vs", 0.1 + (1e20 - 1e20))
rng = random.Random(7)
queens = [f32(rng.uniform(-1, 1)) for _ in range(1024)]
nyc = queens[:]; random.Random(2).shuffle(nyc)  # the same numbers in another order: an exact tie on paper
h = [0.5] * 1024

@lru_cache(maxsize=None)
def reply(batch, invariant=False):              # greedy decoding at one near tie
    splits = 4 if invariant else max(1, 16 // batch)   # small batches split each sum to keep 16 cores busy
    word = "Queens, New York" if dot(queens, h, splits) >= dot(nyc, h, splits) else "New York City"
    return f"Feynman was born on May 11, 1918, in {word}."

load = random.Random(3).choices([1, 2, 4, 8, 16], weights=[5, 10, 20, 35, 30], k=1000)  # traffic you cannot see
for invariant in (False, True):
    print("batch-invariant:" if invariant else "default kernel: ", dict(Counter(reply(b, invariant) for b in load)))
golden = reply(16)
print("byte-for-byte test fails", sum(reply(b) != golden for b in load), "of 1,000 runs")
print("property test fails     ", sum("New York" not in reply(b) for b in load), "of 1,000 runs")
```

With the default kernel, 903 of the 1,000 replies say Queens, New York and 97 say New York City, so the byte-for-byte
test fails 97 times while the property test never fails. With a fixed split, all 1,000 replies match. The
cybersecurity textbook's subsection on
[why temperature zero still varies](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#why-temperature-zero-still-varies-rounding-batches-and-side-channels)
covers what this means for security: batch neighbors as a side channel, and how to check that a provider ran the
model it claims.

#### Check your understanding: temperature 0 on Bedrock

Try this question before you open the answer. A nightly test sends the same prompt to the same model ID on Bedrock at
temperature 0 and compares the reply byte for byte with a stored copy. About 1 run in 20 fails, although the model ID,
the prompt, and the settings never change. What should the team do?

- **A.** Add a fixed `seed` to `inferenceConfig`, and keep the byte-for-byte comparison as it is
- **B.** Retry each failed call until the reply matches the stored copy, and count that as a pass
- **C.** Check the property the test exists for, such as the label, and track the failure rate
- **D.** Treat every mismatch as tampering, and open a security incident for each one of them

```{admonition} Answer
:class: dropdown
**C.** The batch a request joins changes the order of floating-point additions, so temperature 0 can still return
different text, and nothing here points to tampering. `inferenceConfig` has no seed field, and a seed would not fix
the order of additions anyway. Retrying until the bytes match hides real regressions instead of testing for them. Keep
the logged replies as the record of what the model said.
```

### Temperature elsewhere in machine learning

The same division of logits by a temperature appears in two other places you
will meet.

- **Knowledge distillation** trains a small student model on a large teacher's
  outputs. Raising the teacher's softmax temperature produces softer targets
  that show which wrong answers the teacher found nearly right, and those soft
  targets carry more information for the student {cite}`hinton2015distilling`.
- **Temperature scaling** fits a single temperature on validation data so that a
  classifier's confidence scores match how often it is actually right. Guo and
  colleagues found it the most effective simple fix for overconfident modern
  networks, and it never changes which class the model predicts
  {cite}`guo2017calibration`.

Decoding settings are also a security concern: on self-hosted open models,
simply changing temperature, top-p, or top-k can undo safety training. The
cybersecurity textbook's section on
[sampling temperature and decoding](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#sampling-temperature-and-decoding-a-security-view)
covers that attack and how to control these settings in production.

## Random, stochastic, aleatoric, and intermittent

People reach for four words when an application does not behave the same way
twice: *random*, *stochastic*, *aleatoric*, and *intermittent*. In everyday
speech they blur together, but each one answers a different question and points
to a different fix. {ref}`Figure 1.18 <fig-bk-uncertainty-terms>` sets the four side by side, and {ref}`Table 1.10 <tbl-1-uncertainty-terms>`
states the question each word answers.

Step 1 is random: an outcome not known in advance, drawn from any distribution, of which the uniform roll of
one die is only one case; the sum of two dice is not uniform, and next-token sampling draws from a distribution too.
Step 2 is stochastic, from the Greek stochos, aim: a random process with a model, like arrows that land around the
aim, or a temperature above 0 that gives a new answer to the same prompt. Step 3 is aleatoric, from the Latin alea,
dice: noise that more data cannot remove, as with an ambiguous question, while the epistemic part, missing facts,
shrinks as data grows. Step 4 is intermittent: on and off over time, on a regular schedule or not, as with throttling
errors that call for retries with backoff and jitter.

```{figure} ../_static/figures/bk_uncertainty_terms.*
:name: fig-bk-uncertainty-terms
:alt: Four numbered panels. Random shows a die with a flat histogram beside the peaked histogram of two dice summed. Stochastic shows arrows scattered around a target. Aleatoric shows uncertainty falling as data grows, down to a floor that does not move. Intermittent shows a regular and an irregular on and off signal. Each panel ends with an example from a Bedrock application.
:width: 95%
:align: center
:class: anim-fig

Figure 1.18: Four words for unpredictability in a Bedrock application
```

```{list-table} Table 1.10: Four words for unpredictability, and the question each answers
:header-rows: 1
:widths: 14 26 30 30
:name: tbl-1-uncertainty-terms

* - Term
  - Question it answers
  - Meaning
  - Example in a Bedrock application
* - Random
  - Is the next outcome known in advance?
  - No. Outcomes follow a probability distribution, which may or may not be
    uniform.
  - The next token the model samples
* - Stochastic
  - Does a probability model describe the outcomes, often over time?
  - Yes. It is the technical word for random, used most for processes.
  - Generating a whole answer one sampled token at a time
* - Aleatoric
  - Could more knowledge remove the uncertainty?
  - No. The variation lives in the question or the data itself. Its
    counterpart, epistemic uncertainty, shrinks with more knowledge.
  - A question with two reasonable readings
* - Intermittent
  - Does it happen all the time?
  - No. It comes and goes, on a regular or an irregular schedule.
  - Throttling errors that appear only when traffic peaks
```

### Random

In everyday speech, *random* means lacking a definite plan, purpose, or pattern.
Statistics uses a narrower sense: an event is random when it has a definite
probability of occurrence, and a random sample is one in which every element has
the same chance of being chosen
([Merriam-Webster](https://www.merriam-webster.com/dictionary/random)). The first
statistical sense does not require equal chances. A fair die is uniform, because
each face comes up one time in six. The sum of two dice is random too, yet 7
comes up six times in 36 while 2 and 12 come up once each. A model's next token
is random in the same way. The model gives every token in its vocabulary a
probability, and the distribution is far from uniform: in the temperature example
above, *Paris* has probability 0.854 at temperature 1.0.

The shape of a distribution decides how well a guesser does. The best single
guess is the most likely outcome, and it is right with exactly that outcome's
probability. Greedy decoding makes this guess at every step. Entropy, used in the
temperature example, measures the average spread of a distribution.
**Min-entropy**, the negative base-2 logarithm of the largest probability,
measures the worst case: how easy the single best guess is
([NIST glossary](https://csrc.nist.gov/glossary/term/min_entropy)). A
distribution that is not uniform is still random; it is only easier to guess.
For the same reason, text sampled from a model should never serve as a password
or a key. Each token carries little min-entropy when the distribution is peaked,
and an attacker with access to the same model can try the likely outputs first.
Cryptographic keys come from uniform random bit generators instead, which the
cybersecurity textbook's section on
[true, pseudo, and cryptographically secure randomness](https://book.com.puter.tips/chapters/02_cryptography/chapter02.html#randomness-true-pseudo-and-cryptographically-secure)
covers.

Temperature changes the peak by the same rule that governs every distribution.
The probabilities always add up to 1, so a narrower distribution must have a
taller peak. Lowering the temperature from 1.0 to 0.7 raises *Paris* from 0.854
to 0.954, and raising it to 2.0 lowers the peak to 0.526, as the earlier table
shows. A next-token probability can never exceed 1. A continuous quantity, such
as a latency or a similarity score, has a density instead, and its peak can
rise above 1 when the values are packed into a range narrower than one unit,
because only the area under the curve must equal 1. The cybersecurity
textbook's section on
[peak density](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#peak-density-how-high-a-distribution-rises)
works through the normal, uniform, exponential, and count distributions.

### Stochastic

*Stochastic* means random, specifically involving a random variable, and more
broadly involving chance or probability
([Merriam-Webster](https://www.merriam-webster.com/dictionary/stochastic)). It
comes from the Greek *stochastikos*, skillful in aiming, from a verb meaning to
aim at or to guess. The image fits. An archer aims at a target, and the arrows
land around it in a spread that a distribution describes, yet no one can say
where the next arrow will land. In mathematics, random and stochastic mean the
same thing. The difference is register and focus: stochastic is the technical
word, and a **stochastic process** is a sequence of random outcomes that unfolds
over time.

Text generation is a stochastic process. Each token is drawn from a distribution
that depends on every token before it, so one early draw can send the rest of the
answer down a different path. That is why the next chapter calls sampling
*stochastic decoding*, and why self-consistency can sample several reasoning
paths and keep the majority answer. Setting the temperature to zero removes the
sampling step, but it does not make a hosted model fully repeatable. As the
non-determinism discussion in {doc}`02-foundation-models-and-llms` shows, one
prompt sent 1,000 times at temperature zero returned 80 different completions
([Thinking Machines](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)).
That variation does not come from sampling. It comes from the server: the batch
your request joins changes the order of floating-point additions inside the
model.

### Aleatoric and epistemic uncertainty

*Aleatoric* comes from the Latin *alea*, a die or a game of dice, by way of
*aleator*, a gambler
([Dictionary.com](https://www.dictionary.com/browse/aleatory)). Law uses the
older form: an aleatory contract, such as an insurance policy, pays out only if
an uncertain event occurs. In modeling, **aleatoric uncertainty** is variation
built into the process, which more knowledge would not remove. Its counterpart,
**epistemic uncertainty**, comes from a lack of knowledge, and more data or a
better model can reduce it {cite}`hullermeier2021aleatoric`.

The line between the two depends on the model. Der Kiureghian and Ditlevsen
propose a practical test: an uncertainty is epistemic if the modeler sees a way
to reduce it by gathering more data or refining the model, and aleatoric
otherwise {cite}`derkiureghian2009aleatory`. A coin toss shows why the test is
practical rather than absolute. A toss follows physics, and a 2025 study of
350,757 flips found that a coin lands on the side it started on about 50.8
percent of the time {cite}`bartos2025coin`. Most analyses still treat the toss as
aleatoric, because no one measures the launch precisely enough to predict it.

The two kinds call for different fixes in an LLM application
{cite}`kendall2017uncertainties`. A question with two reasonable readings, such
as *What is the fee?* when two products have fees, is aleatoric from the model's
side: retrieval and more training data cannot settle it, but a clarifying
question to the user can. A question about an event after the model's training
cutoff is epistemic: retrieval, a tool call, or fine-tuning on newer data can
remove it. Lowering the temperature removes neither; it only makes the model
give its most likely answer every time. The section on abstention in Module 2's
{doc}`../module-2/01-evaluating-llms` shows how to decide when a system should
ask, retrieve, or decline to answer.

### Intermittent

*Intermittent* means coming and going at intervals, not continuous
([Merriam-Webster](https://www.merriam-webster.com/dictionary/intermittent)). It
comes from the Latin *intermittere*, built from *inter-*, between, and *mittere*,
to send. Unlike the other three words, it describes a pattern in time, not a
probability. A job that runs every hour on the hour is intermittent and fully
predictable; a fault that appears only under heavy load is intermittent and hard
to predict.

The intermittent failures you will meet most often on Amazon Bedrock are
capacity errors. The troubleshooting guide lists a `ThrottlingException` (HTTP
429) when a request exceeds your account quotas, and a 503 error when the
service is temporarily short of capacity. For both, it recommends retries with
exponential backoff and random jitter {cite}`aws2026bedrockerrors`. These errors
come and go with traffic, so a request that fails now often succeeds a moment
later.

Retries handle intermittent failures, and randomness makes the retries work.
**Exponential backoff** doubles the wait after each failed attempt, up to a cap.
Backoff alone leaves a problem: clients that failed together retry together, so
the load still arrives in spikes. **Jitter** breaks up the spikes by drawing each
wait at random. Marc Brooker's analysis for AWS found that backoff without
jitter took more calls and more time than the jittered versions
{cite}`brooker2015backoff`. The retry behavior that the AWS SDKs document uses **full jitter**, which waits
a random time between zero and the capped backoff {cite}`aws2026sdkretry`.

The code below makes both ideas concrete with no API calls. The first part
computes how often the best guess wins, and the min-entropy, for a fair die, for
the next-token distribution from the temperature example at three temperatures,
and for a uniform 128-bit key. The second part throttles 100 clients at the same
moment, lets every retry fail, and counts the calls that land in the busiest
100-millisecond window, with and without full jitter.

```python
# Best guess, min-entropy, and retry jitter (no API calls)
import numpy as np

logits = np.array([6.0, 3.5, 3.0, 2.0, 1.5, 1.0, 0.0, -2.0])   # from the temperature example

def softmax(z, temperature):
    z = np.asarray(z, dtype=float) / temperature
    e = np.exp(z - z.max())
    return e / e.sum()

# 1. The best single guess is the most likely outcome; it wins with that outcome's probability.
print("distribution            best guess wins   min-entropy (bits)")
for name, top in [("fair die", 1 / 6),
                  ("next token, T = 0.7", softmax(logits, 0.7).max()),
                  ("next token, T = 1.0", softmax(logits, 1.0).max()),
                  ("next token, T = 2.0", softmax(logits, 2.0).max()),
                  ("uniform 128-bit key", 2.0 ** -128)]:
    print(f"{name:22} {top:16.3g}   {-np.log2(top):18.2f}")

# 2. 100 clients are throttled at the same moment and every retry fails (the worst case).
#    Each waits base * 2^attempt seconds, capped at 20, with or without full jitter.
rng = np.random.default_rng(7)
base, cap, clients, retries = 1.0, 20.0, 100, 4

def retry_times(jitter):
    times = []
    for _ in range(clients):
        t = 0.0
        for attempt in range(retries):
            delay = min(cap, base * 2 ** attempt)
            t += rng.uniform(0, delay) if jitter else delay
            times.append(t)
    return np.array(times)

print()
for label, jitter in [("no jitter", False), ("full jitter", True)]:
    t = retry_times(jitter)
    busiest = np.bincount((t * 10).astype(int)).max()        # calls in the busiest 100 ms window
    print(f"{label:12} {len(t)} retries over {t.max():5.1f} s   busiest 100 ms window: {busiest:3d} calls")
```

```text
distribution            best guess wins   min-entropy (bits)
fair die                          0.167                 2.58
next token, T = 0.7               0.954                 0.07
next token, T = 1.0               0.854                 0.23
next token, T = 2.0               0.526                 0.93
uniform 128-bit key            2.94e-39               128.00

no jitter    400 retries over  15.0 s   busiest 100 ms window: 100 calls
full jitter  400 retries over  13.0 s   busiest 100 ms window:  23 calls
```

The first block applies the guessing rule from the Random subsection. The best
guess on a fair die wins one time in six. At temperature 0.7 the next token is
almost as predictable as a constant, with 0.07 bits of min-entropy, and even at
temperature 2.0 it carries less than one bit. A uniform 128-bit key carries the
full 128 bits, so its best guess is no better than any other and almost never
right.

The second block shows why jitter matters. Without jitter, the 100 clients retry
in lockstep: all 100 calls land in the same 100-millisecond window, four times
over, and each spike can trigger the next round of throttling. With full jitter,
the same 400 retries spread out, and the busiest window holds 23 calls. The last
retry also comes sooner, because a random wait averages half the full backoff.

In practice the SDK runs this loop for you. Set the retry mode and the attempt
limit explicitly when you create the client, because the defaults depend on the
SDK and its version. The AWS SDKs and Tools Reference Guide notes, for example,
that its updated 2026 retry behavior applies only when you set
`AWS_NEW_RETRIES_2026=true`, until that behavior becomes the default
{cite}`aws2026sdkretry`. In Boto3, `total_max_attempts` counts the first request,
while `max_attempts` in a `Config` object counts only the retries
{cite}`aws2026boto3retries`.

```python
import boto3
from botocore.config import Config

# Standard mode retries throttling and transient errors with exponential backoff and jitter.
# total_max_attempts=5 means the first request plus up to four retries.
config = Config(retries={"mode": "standard", "total_max_attempts": 5})
client = boto3.client("bedrock-runtime", config=config)
```

Retry only calls that are safe to repeat. A model call that only reads is safe;
an agent's tool call that sends a payment is not, and Module 3's
{doc}`../module-3/04-agents` shows how an idempotency key lets a downstream service ignore a duplicate.

#### Reading a 429 from Bedrock: what the quota counts

Retries handle a 429 that comes and goes. When throttling comes back at every peak, the fix is in what you send. HTTP defines 429 Too Many Requests for a client that has sent too many requests in a given amount of time, with an optional `Retry-After` header that says how long to wait {cite}`rfc6585`. On Bedrock a 429 means the request was not admitted, and the error type says why. A `ThrottlingException` means an account quota or a service rate limit, and `ModelNotReadyException` also uses 429. A 503 means the Region is short of capacity, not that you exceeded a quota, and some model APIs return 529 `overloaded_error` for a transient overload {cite}`aws2026bedrockscaling`.

{ref}`Figure 1.19 <fig-bk-bedrock-429>` follows one request. Step 1 is a Converse request with 3,000 input
tokens, 1,000 tokens written to the prompt cache, and max_tokens set to 32,000. Step 2 is admission: Bedrock reserves
the input plus the cache write plus max_tokens against the model's tokens-per-minute quota in the Region, 36,000 tokens
here, against 5,250 if max_tokens were 1,250. Step 3 is the outcome: if the reservation fits, the model runs, the
final count is settled, the unused part of the reservation returns to the quota, and billing counts only the tokens
used; if it does not fit, the request is not admitted and gets HTTP 429 with a ThrottlingException. Step 4 reads the
error type, not only the status: a 429 ThrottlingException is a quota, a 429 ModelNotReadyException means the model
is not ready yet, a 503 ServiceUnavailableException is capacity in the Region rather than your quota, and a 529 is a
transient overload. Step 5 lists the fixes, roughly in order, starting with setting max_tokens close to the answer you
expect, limiting by tokens and concurrency rather than by requests alone, retrying with jitter within a budget while
honoring Retry-After, and moving offline work to batch inference or the Flex tier.

```{figure} ../_static/figures/bk_bedrock_429.*
:name: fig-bk-bedrock-429
:alt: Step 1, a Converse request carries 3,000 input tokens, 1,000 tokens written to the prompt cache, and max_tokens of 32,000. Step 2, Bedrock admits it only if the model's tokens-per-minute quota can hold a reservation of input plus cache write plus max_tokens, which is 36,000 tokens, or 5,250 with max_tokens of 1,250. Step 3, an admitted request that generates 1,000 output tokens finally counts 3,000 plus 1,000 plus 1,000 times a burndown rate of 5, or 9,000, and the rest of the reservation returns to the quota; a request that does not fit gets HTTP 429 with ThrottlingException. Step 4, read the error type, since ThrottlingException is a quota, ModelNotReadyException also uses 429, 503 is capacity, and some APIs return 529 for overload. Step 5 lists six fixes, from setting max_tokens close to the expected answer to requesting a quota increase.
:width: 95%
:align: center
:class: anim-fig

Figure 1.19: What a 429 from Amazon Bedrock counts: tokens reserved at admission, not tokens used
```

On the `bedrock-runtime` endpoint, each model has quotas per Region on tokens per minute (TPM) and tokens per day, and some models also have a requests-per-minute quota. Tokens count at two moments {cite}`aws2026tokenburndown`:

1. **At admission**, Bedrock deducts the request's input tokens plus `max_tokens`, and throttles the request if that reservation does not fit.
2. **At the end**, it recounts the request as input tokens, plus tokens written to the prompt cache, plus output tokens times the model's **burndown rate**, and returns the unused part of the reservation to the quota.

Tokens read from the prompt cache do not count against the quota, and the burndown rate affects only the quota, not the bill, which counts the tokens actually used. As of November 2026 the burndown rate is 1 for most models and ranges up to 15 for some Anthropic Claude models; rates change as models launch, so check the page for the model you call. The `bedrock-mantle` endpoint counts differently: it has separate input and output token quotas and no requests-per-minute quota, but it still adds `max_tokens` to the input check {cite}`aws2026bedrockscaling`.

The reservation explains throttling that the token metrics do not. The code below uses the worked scenario from the AWS documentation, a model with a 5x burndown rate, and an example quota of 200,000 TPM. It treats the quota as one fresh minute, which simplifies how Bedrock adjusts reservations during and after each request.

```python
# Admission versus final count for one request, in a simplified model of a tokens-per-minute quota.
# No API calls. Token figures follow the AWS documentation's scenario for a model with a 5x output burndown rate.
QUOTA_TPM = 200_000           # an example; read your account's value in the Service Quotas console
BURNDOWN = 5                  # output burndown rate of the model in this example
input_tokens, cache_write, output_tokens = 3_000, 1_000, 1_000

final = input_tokens + cache_write + output_tokens * BURNDOWN
for max_tokens in (32_000, 1_250):
    reserved = input_tokens + cache_write + max_tokens
    print(f"max_tokens {max_tokens:>6,}: reserves {reserved:>6,}  admitted at once: {QUOTA_TPM // reserved:>2}  "
          f"final count each: {final:,}  completed per minute: about {QUOTA_TPM // final}")
```

```text
max_tokens 32,000: reserves 36,000  admitted at once:  5  final count each: 9,000  completed per minute: about 22
max_tokens  1,250: reserves  5,250  admitted at once: 38  final count each: 9,000  completed per minute: about 22
```

With `max_tokens` at 32,000, the minute admits only 5 such requests at once, even though each finally counts 9,000 tokens; at 1,250 it admits 38. Either way the minute covers about 22 completed requests, so a smaller `max_tokens` buys concurrency at peak, not more total work. Two CloudWatch metrics in the `AWS/Bedrock` namespace help here. `InvocationThrottles` counts throttled invocations, which are left out of `Invocations` and the error metrics, and the number you see depends on your SDK's retry settings. `EstimatedTPMQuotaUsage` estimates the quota each request finally consumes, but AWS warns that it does not reflect the upfront reservation that drives throttling, so it cannot explain throttles on its own {cite}`aws2026bedrockmetrics`.

When the SDK's retries give up, log the error type, the status, and any `Retry-After` header, because they tell you which fix applies. The snippet uses the `client` configured above.

```python
from botocore.exceptions import ClientError

try:
    response = client.converse(
        modelId="<model or inference profile ID>",
        messages=[{"role": "user", "content": [{"text": "Summarize this support ticket in two sentences."}]}],
        inferenceConfig={"maxTokens": 300},   # reserve what the answer needs, not the model's maximum
    )
except ClientError as err:
    error_type = err.response["Error"]["Code"]                     # ThrottlingException, ServiceUnavailableException, ...
    status = err.response["ResponseMetadata"]["HTTPStatusCode"]    # 429, 503, ...
    retry_after = err.response["ResponseMetadata"].get("HTTPHeaders", {}).get("retry-after")
    print(status, error_type, "Retry-After:", retry_after)
    raise
```

The fixes, roughly in the order to try them {cite}`aws2026bedrockscaling`:

1. **Set `maxTokens` close to the longest answer you expect**, using the `InputTokenCount` and `OutputTokenCount` metrics to choose it.
2. **Limit by tokens and concurrency, not requests alone.** Bound how many calls run at once and queue the rest; a limiter that counts only requests misses a change in request size.
3. **Retry within a budget**, honoring `Retry-After` when a response carries one. More retries add load; they do not add quota.
4. **Move work that can wait** to batch inference, or to the Flex service tier for supported requests that tolerate variable latency.
5. **Spread across Regions** with cross-Region inference when your data residency rules allow it, as Module 2's {doc}`../module-2/04-improving-security-and-safety` discusses under concentration risk.
6. **For steady, predictable load**, request a quota increase or evaluate Provisioned Throughput.

The same logic protects your own service. When your application fronts Bedrock, give each user or API key its own budget, counted in tokens, and answer with your own 429 and `Retry-After` before one user drains the account's quota for everyone. The cybersecurity textbook explains how servers count requests and why the key a limiter counts decides which attacks it stops ([Rate Limiting and HTTP 429](https://book.com.puter.tips/chapters/10_web_security/chapter10.html#rate-limiting-and-http-429-too-many-requests)).

#### Check your understanding: Bedrock throttling

Try this question before you open the answer. A team's Converse calls send about 2,000 input tokens and get about 400
output tokens back, but the team set `maxTokens` to 32,000 to be safe. At peak they see frequent `ThrottlingException`
errors, although the tokens they use stay well below the model's tokens-per-minute quota. What is the most likely
cause, and the first fix?

- **A.** Each call reserves input plus `maxTokens` from the quota; lower `maxTokens` to fit the answer
- **B.** Each call is billed for all 32,000 output tokens, which ends the budget; raise the budget
- **C.** The Region has no free capacity at peak hours for that model; move the traffic to a new Region
- **D.** The SDK gives up on each throttled call too early; raise `total_max_attempts` to about 50

```{admonition} Answer
:class: dropdown
**A.** Admission counts the reservation, about 34,000 tokens per call, not the tokens finally used, so a large
`maxTokens` throttles calls that would fit easily. Billing counts actual tokens. A lack of capacity shows up as a 503
error rather than as throttling against a quota. More retries add load without adding quota, and each extra attempt
can be throttled again.
```

#### A 200 is not always an answer, and a 403 is about policy

Two other status codes deserve the same care as a 429. Bedrock reports errors with the usual HTTP meanings: `AccessDeniedException` is 403, `ValidationException` is 400, `ResourceNotFoundException` is 404, and `ThrottlingException` is 429 {cite}`aws2026bedrockerrors`. The surprises sit at both ends of that list.

{ref}`Figure 1.20 <fig-bk-bedrock-200-403>` covers both ends. Step 1 is the call, Converse with a guardrail and
maxTokens set. Step 2 is an HTTP 200, whose stopReason must be read before the output is used: end_turn is a finished
answer, tool_use asks the application to run a tool and call again, max_tokens means the answer was cut off, and
guardrail_intervened means the guardrail blocked or masked the content. Step 3 is an HTTP 403 AccessDeniedException,
which means a policy said no, such as an identity policy without `bedrock:InvokeModel` for the model or its inference
profile, or a service control policy whose Region limit blocks one of a cross-Region profile's destination Regions.
Step 4 notes that the model access page was retired on October 15, 2025: serverless models are on by default, so
access is governed with IAM and service control policies.

```{figure} ../_static/figures/bk_bedrock_200_403.*
:name: fig-bk-bedrock-200-403
:alt: Step 1, an application calls Converse with a guardrail and maxTokens. Step 2, an HTTP 200 response carries a stopReason, where end_turn is a finished answer, tool_use asks the application to run a tool, max_tokens means the answer was cut off, guardrail_intervened means a guardrail blocked content or masked it with ANONYMIZE, and content_filtered or model_context_window_exceeded mean no usable answer. Step 3, an HTTP 403 AccessDeniedException means a policy refused the call, from an identity policy without bedrock:InvokeModel, a service control policy that limits Regions, missing AWS Marketplace permissions or payment method on the first call to a third-party model, or a form or condition not met. Step 4 notes that the Model access page was retired on October 15, 2025.
:width: 95%
:align: center
:class: anim-fig

Figure 1.20: A 200 from Bedrock is not always an answer, and a 403 is always about policy
```

**An HTTP 200 only means Bedrock produced a response.** What the response is, you learn from its `stopReason`. Besides `end_turn` for a finished answer and `tool_use` for a tool request, the values include `max_tokens` for an answer that was cut off, `content_filtered`, `model_context_window_exceeded`, and `guardrail_intervened` {cite}`aws2026conversestop`. When a guardrail blocks a request, the call still succeeds: `stopReason` is `guardrail_intervened`, the output holds the blocked message you configured, and the usage shows zero tokens. A sensitive-information filter set to `ANONYMIZE` reports the same `guardrail_intervened` while returning a usable answer with each detected value replaced by a placeholder such as `{EMAIL}`, so `stopReason` alone cannot tell masking from blocking; only the guardrail trace can, and that trace carries the unmasked values, so treat it as sensitive and keep it out of ordinary logs {cite}`aws2026guardrailsconverse`. The same page warns that a guardrail passed in `guardrailConfig` does not evaluate tool results, tool definitions, or the arguments of tool calls, which matters for the agents in Module 3. An application that shows `output` without checking `stopReason` will present truncated answers as complete and refusals as answers, and its success rate will look perfect while users see refusals.

```python
from collections import Counter

metrics = Counter()

def answer_text(response):
    """Return the text to show, or raise if the 200 response is not a usable answer."""
    reason = response["stopReason"]
    text = "".join(block.get("text", "") for block in response["output"]["message"]["content"])
    if reason == "end_turn":
        return text
    if reason == "guardrail_intervened":
        # Blocked (configured message) or masked (placeholders); count it, and read the trace if you must tell them apart
        metrics["guardrail_intervened"] += 1
        return text
    if reason == "max_tokens":
        raise RuntimeError("answer was cut off; raise maxTokens or ask for a shorter answer")
    raise RuntimeError(f"no usable answer: stopReason={reason}")   # tool_use is handled by the agent loop instead
```

**An HTTP 403 means a policy said no**, and the fix depends on which one. Since October 15, 2025, Bedrock enables serverless foundation models by default in commercial Regions and has retired the console's Model access page, so access is governed with IAM policies and service control policies (SCPs) instead {cite}`aws2025modelaccess`. Four sources of a 403 cover most cases {cite}`aws2026modelaccessdoc`:

1. **The identity policy.** The caller needs `bedrock:InvokeModel` on the model or inference profile; Converse is authorized by the same action, so denying `InvokeModel` blocks Converse too. A cross-Region inference profile needs permission on the profile and on the model in each destination Region.
2. **A service control policy.** An SCP that limits Bedrock to one Region breaks a cross-Region inference profile whose requests can land in other Regions; allow every destination Region of the profiles you use.
3. **The first call to a third-party model.** For models sold through AWS Marketplace, the first invocation in an account starts a subscription, which needs `aws-marketplace:Subscribe`, `aws-marketplace:ViewSubscriptions`, and `aws-marketplace:Unsubscribe`, plus a valid payment method; while the subscription is processing, which can take up to 15 minutes, calls can return 403.
4. **A form or a condition.** Anthropic models earlier than Claude Opus 4.7 need a one-time use case form, and a policy that restricts `bedrock:InvokeModel` with condition keys such as `aws:SourceIp` must be satisfied by the call that starts the subscription.

Read the error message before changing permissions. It names the action and the resource, has named the type of policy that refused since 2021, and since January 2026 names the ARN of the policy behind an explicit deny in the same account or organization {cite}`aws2026accessdeniedarn`. Widening a role to `bedrock:*` to make a 403 go away fixes the symptom and breaks least privilege.

#### Check your understanding: 200 and 403 from Bedrock

Try this question before you open the answer. A support assistant shows users the `output` text of every Converse
response that returns HTTP 200. Its dashboards report a 100 percent success rate, yet users keep seeing the sentence
Sorry, I can't help with that request. What is the most likely explanation?

- **A.** The model hit its `maxTokens` limit, and the code showed the text it had so far
- **B.** Bedrock returned a 403 error, and the SDK turned it into a normal response
- **C.** The account lacks access to the model, and Bedrock sent a default message
- **D.** A guardrail blocked those requests, and the code never checked `stopReason`

```{admonition} Answer
:class: dropdown
**D.** A guardrail intervention is a successful call that returns the blocked message you configured, with
`stopReason` set to `guardrail_intervened`, so an application that ignores that field counts it as an answer. Hitting
the token limit sets `stopReason` to `max_tokens` and cuts the answer short instead of giving a fixed sentence. A 403
or a missing permission raises an exception and never becomes a 200.
```

## Best practices in prompt engineering

A handful of practices reliably improve results across models and tasks:

- Write **clear and specific** instructions, unambiguous and precise.
- **Highlight or specify** the part of the prompt the model should focus on.
- Add **relevant details or restrictions**.
- **Separate** the instruction, content, question, and output directions (often
  with delimiters or line breaks).
- Prefer **positive instructions** ("respond in two sentences") over negative
  ones ("don't be verbose").
- Expect to **iterate**; the best prompt usually emerges over a few attempts.

### Instruction-tuned and model-specific prompts

LLMs are pre-trained on raw text, but most chat-capable models are additionally
**instruction-tuned**, fine-tuned to follow textual instructions, so they align
their output with user intent. Even so, **different models expect different prompt
formats**, and you should consult each model's card or documentation:

- Anthropic's Claude models were trained on alternating **Human / Assistant**
  dialogue, and prompts should replicate that turn structure.
- Some open models use special tokens (for example
  `<|prompter|>` and `<|assistant|>`) to mark parts of the prompt.

```{admonition} AWS in practice
:class: note
On Amazon Bedrock you call several model families through one API, but each still
has its own preferred prompt format. The Bedrock documentation and per-model
**model cards** specify these formats and the valid ranges for temperature,
top-p, top-k, and max tokens. When a Bedrock response looks off, check the model
card before rewriting your prompt: you may simply be using the wrong format or an
out-of-range parameter.
```

### Cost-effective prompting

API usage is billed by tokens, the length of the prompt plus the length of the
response, so prompt design is also cost design. Practical levers:

- **Control response length** with `max_new_tokens` and with instructions like
  "be concise" or "answer in less than 50 words."
- **Shorten or combine** prompts where possible.
- **Test cheaper models**; a smaller LLM is often good enough for simple tasks.
- Remember the rule of thumb: ~1 token per 4 characters of English text, ~100 tokens per 75 words.

Two further inference strategies reduce cost and latency:

- **Quantization** loads model weights in a lower-precision data type, cutting
  memory and compute and speeding inference, usually with minimal performance
  loss.
- **Batch predictions** process many inputs together rather than one at a time,
  which is faster, especially on GPUs.

## In-context learning

The most important idea in this chapter is **in-context learning**: you adapt the
model's behavior *without updating its weights*, purely by what you put in the
prompt. You can supply instructions and, optionally, correct examples of the
task. There are three canonical settings, distinguished by how many examples you
provide.

### Zero-shot learning

Give only an instruction, no examples, and rely on the model's generalized
understanding from pre-training. This works for tasks the model was never
explicitly trained to do, such as translation or arithmetic reasoning, an
**emergent ability** of large models.

```text
Prompt:   Translate from English to Spanish
          cat =>
Output:   "gato"
```

### One-shot learning

Provide a single example alongside the instruction to show the model the desired
pattern.

```text
Prompt:   Complete the last sentence based on the example below
          sentence: cat is an animal
          sentence: table is
Output:   "a piece of furniture"
```

### Few-shot learning

Provide several examples so the model can identify the pattern and apply it.

```text
Prompt:   Complete the last sentence based on the examples below:
          sentence: cat is not a piece of furniture
          sentence: table is not an animal
          sentence: car is
Output:   "not a living thing"
```

```{admonition} Worked example: sentiment analysis, zero-shot with format control
:class: note
A common production pattern combines a clear instruction, an input, and an
explicit output format:

    Classify the following customer review as Positive or Negative.
    text: Best purchase ever! This kitchen robot is great!
    Format your response as a JSON object with text and class keys.

Output:

    {
      "text": "Best purchase ever! This kitchen robot is great!",
      "class": "Positive"
    }

Requesting JSON makes the output machine-parseable, the single most useful trick
for wiring an LLM into an application.
```

The same zero-shot recipe extends to summarization ("Summarize the following text
in one sentence"), personalized explanation ("Explain in-context learning to a
high-school student in 2-3 sentences"), code generation ("Write Python to read a
CSV file"), information extraction, and simple question answering.

## From asking for JSON to enforcing it: labeling a door incident

Asking for JSON in the prompt, as in the sentiment example, usually works, but nothing guarantees it, and a program
that reads the reply breaks on the first malformed one. Amazon Bedrock structured outputs, announced in February
2026, constrain a model's response to a JSON schema that you supply, through the `outputConfig.textFormat` field of
the Converse API or through a tool definition marked `strict`
([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/structured-output.html),
[AWS blog](https://aws.amazon.com/blogs/machine-learning/structured-outputs-on-amazon-bedrock-schema-compliant-ai-responses)).
This section applies them to a security task where the hard part is language, not arithmetic: telling tailgating
from piggybacking.

Both acts put an unauthorized person through a badge door behind someone who is authorized, and they differ only in
consent. In tailgating the badge holder does not know; in piggybacking the badge holder lets the person in. NIST SP
800-53 treats the two as one activity in control enhancement PE-3(8), Access Control Vestibules, so an organization
that wants different responses has to define them in its own policy
([NIST](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)). A people counter that sees one badge and two people
cannot tell them apart. The evidence of consent sits in a guard's note or a reviewer's report, in free text, and
reading that text is work a language model does well. Counting is not: code compares badges with people exactly and
at no cost, so the model sees only the door cycles that code has already flagged. The companion textbook covers the
physical controls and a demo that reconciles badges with bodies
([Tailgating versus Piggybacking](https://book.com.puter.tips/chapters/04_social_engineering/chapter04.html#tailgating-versus-piggybacking)).

The schema gives the label an enum with four values, including unclear, so the model is not forced to guess when a
note does not say whether the badge holder knew. The field holder_aware may be true, false, or null, and evidence
must hold words copied from the note. Bedrock supports a subset of JSON Schema Draft 2020-12: every object must set
`additionalProperties` to false, and numeric and length constraints such as `minimum` and `maxLength` are not
supported, so a schema that uses them fails with a 400 `ValidationException`. The first request with a new schema
compiles a grammar, which can take about 90 seconds, so AWS advises a client read timeout of at least 120 seconds;
compiled grammars are cached for 24 hours. Set `maxTokens` high enough for the whole object, because a response cut
off at the token limit returns incomplete JSON even with structured outputs on
([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/structured-output.html)).

{ref}`Figure 1.21 <fig-bk-tail-piggy>` follows one morning through the pipeline in six steps. Step 1 is the door
data: a badge log, a people counter, and a free-text note for each cycle. Step 2 is code counting: only the cycles
with more people than badges, 08:03 and 08:10, go on, and 08:20 stops. Step 3 is the Converse request with
`outputConfig.textFormat` and the schema, whose label is tailgating, piggybacking, authorized, or unclear. Step 4 is
the model's answer, which has the right shape, because structured outputs fix the shape, not the facts. Step 5 is a
code check that the evidence words appear in the note; when they do not, a person reviews the answer first. Step 6
is a person deciding and acting: coaching and policy for piggybacking, door hardware and alarms for tailgating, a
video review when the label is unclear, and the raw note kept with the answer.

```{figure} ../_static/figures/bk_tail_piggy.*
:name: fig-bk-tail-piggy
:alt: Six numbered panels. Step 1, door data, a badge log and a people counter for three door cycles at 08:03, 08:10, and 08:20, with one badge and two people, one badge and two people, and two badges and two people. Step 2, code counts, and only cycles with more people than badges go on, so 08:03 and 08:10 continue and 08:20 stops. Step 3, a Converse request with outputConfig.textFormat and a JSON schema whose label is tailgating, piggybacking, authorized, or unclear, with holder_aware true, false, or null and an evidence string. Step 4, the model answer has the right shape, and structured outputs fix the shape, not the facts. Step 5, code checks that the evidence words are in the note, and if not a person reviews first. Step 6, a person decides, with coaching and policy for piggybacking, door hardware and alarms for tailgating, video review when unclear, and the raw note kept with the answer.
:width: 95%
:align: center
:class: anim-fig

Figure 1.21: Code counts, the model reads the note, a person decides: labeling a door incident with Bedrock
```

The snippet runs the code steps without AWS credentials. It flags the cycles with more people than badges, checks
the schema locally against the rules above, builds the Converse request, and applies the evidence check to two
hand-written test answers. The Bedrock call itself is left as a comment, with the read timeout set for the first
grammar compilation.

```python
import json

# The answer's shape. Bedrock structured outputs need additionalProperties false on every object.
SCHEMA = {
    "type": "object",
    "properties": {
        "label": {"type": "string", "enum": ["tailgating", "piggybacking", "authorized", "unclear"]},
        "holder_aware": {"type": ["boolean", "null"]},
        "evidence": {"type": "string", "description": "Words copied from the note that support the label"},
    },
    "required": ["label", "holder_aware", "evidence"],
    "additionalProperties": False,
}
UNSUPPORTED = {"minimum", "maximum", "multipleOf", "minLength", "maxLength"}

def preflight(schema, path="$"):
    """A partial local check for schema features that Bedrock rejects with a 400 ValidationException."""
    problems = [f"{path}: {k} is not supported" for k in sorted(UNSUPPORTED & schema.keys())]
    if schema.get("type") == "object" and schema.get("additionalProperties") is not False:
        problems.append(f"{path}: additionalProperties must be false")
    for name, sub in schema.get("properties", {}).items():
        problems += preflight(sub, f"{path}.{name}")
    return problems

SYSTEM = ("Label one door incident note. tailgating: someone followed a badge holder who did not know. "
          "piggybacking: the badge holder knowingly let the person in. authorized: everyone who entered was "
          "allowed to. unclear: the note does not say whether the badge holder knew. Copy evidence from the note.")

def build_request(note, model_id="<a model that supports structured outputs>"):
    return {"modelId": model_id, "system": [{"text": SYSTEM}],
            "messages": [{"role": "user", "content": [{"text": note}]}],
            "inferenceConfig": {"maxTokens": 300},
            "outputConfig": {"textFormat": {"type": "json_schema", "structure": {"jsonSchema": {
                "schema": json.dumps(SCHEMA), "name": "door_incident", "description": "Label one door incident"}}}}}

def grounded(answer, note):
    """Structured outputs fix the shape, not the facts: the evidence must be words from the note."""
    return bool(answer["evidence"]) and answer["evidence"].lower() in note.lower()

# Step 1: code does the counting, so only cycles with more people than badges reach the model
events = [("08:03", 1, 2, "She said she did not see anyone behind her at the lobby door."),
          ("08:10", 1, 2, "E103 held the lab door open for a courier carrying boxes."),
          ("08:20", 2, 2, "Two employees badged in one after the other.")]
flagged = {t: note for t, badges, people, note in events if people > badges}
print("sent to the model:", list(flagged))
print("schema problems:", preflight(SCHEMA) or "none")
loose = {"type": "object", "properties": {"evidence": {"type": "string", "maxLength": 80}}}
print("a looser schema:", preflight(loose))

# Step 2: build the Converse request; the first call with a new schema can take about 90 s to compile
request = build_request(flagged["08:10"])
# rt = boto3.client("bedrock-runtime", config=botocore.config.Config(read_timeout=120))
# answer = json.loads(rt.converse(**request)["output"]["message"]["content"][0]["text"])
print("request fields:", sorted(request))

# Step 3: two hand-written test answers, not model output, show why the grounding check stays
for answer in ({"label": "piggybacking", "holder_aware": True, "evidence": "held the lab door open for a courier"},
               {"label": "piggybacking", "holder_aware": True, "evidence": "the courier showed a visitor pass"}):
    ok = grounded(answer, flagged["08:10"])
    action = "log it for a person to confirm" if ok else "send to a person"
    print(f"{answer['label']}, evidence found in note: {ok} -> {action}")
```

```text
sent to the model: ['08:03', '08:10']
schema problems: none
a looser schema: ['$: additionalProperties must be false', '$.evidence: maxLength is not supported']
request fields: ['inferenceConfig', 'messages', 'modelId', 'outputConfig', 'system']
piggybacking, evidence found in note: True -> log it for a person to confirm
piggybacking, evidence found in note: False -> send to a person
```

Only 08:03 and 08:10 reach the model; 08:20 has a badge for each person and stops in code. The local check passes
the schema and catches both mistakes in the looser one, a missing `additionalProperties` and a `maxLength`, before
they cost a round trip. The two test answers have the same valid shape, which is all that structured outputs
promise. The first quotes the note and goes to a person to confirm; the second cites a visitor pass that the note
never mentions and goes to a person first. Structured outputs remove parsing errors, not judgment errors, so keep
the evidence check, keep unclear in the enum, and let a person make the final call, because a wrong label sends the
response to the wrong fix: coaching for piggybacking, door hardware for tailgating.

### Check your understanding: structured labels

Try this question before you open the answer. A team labels door incidents with a Bedrock model and structured
outputs. Every response parses and matches the schema. Which risk remains?

- **A.** A reply that is not valid JSON at all
- **B.** A reply that leaves out a required field
- **C.** A label that the note does not support
- **D.** A property that the schema does not allow

```{admonition} Answer
:class: dropdown
**C.** Structured outputs constrain the shape of the response, so broken JSON, missing fields, and extra properties
are what they prevent. The content can still be wrong: a model can choose the wrong label or cite evidence that is not
in the note, which is why the pipeline should check the evidence in code and leave the decision to a person.
```

## A chatbot's word is the company's word

A support assistant built on Bedrock speaks for the company that runs it, so the
limits it must respect have to hold every time. Inference parameters cannot
promise that on their own. {ref}`Figure 1.22 <fig-bk-chatbot-reliability>` shows the four
ideas this section covers.

```{figure} ../_static/figures/bk_chatbot_reliability.*
:name: fig-bk-chatbot-reliability
:alt: Four numbered panels. Step 1, Moffatt v. Air Canada, decided by the British Columbia Civil Resolution Tribunal on February 14, 2024, in which the airline's chatbot said a bereavement fare could be claimed after travel while the linked policy page said it could not, the tribunal rejected the argument that the chatbot was a separate legal entity, found negligent misrepresentation because the airline did not take reasonable care that its chatbot was accurate, and awarded 650.88 Canadian dollars in damages plus interest and fees. Step 2, a prompt is guidance, so in the demo a system prompt telling the model to follow the refund policy still let 65 of 2,000 conversations at temperature 1.0 and 27 at temperature 0.2 promise refunds the policy does not allow, and OWASP says a system prompt should not be used as a security control. Step 3, a hybrid design lets an explicit rule decide eligibility, the model phrase the answer, and a validator check it, which gave 0 wrong promises, with grounding in the current policy, scope limits, and human review for commitments. Step 4, variation is expected from sampling, version changes, and context, so diagnose from logs of the version, temperature, prompt, and retrieved context, then pin the version, lower the temperature, and standardize the prompt, which cut six phrasings to one in the demo, while batching can still vary output at temperature 0, and none of this calls for an incident response or retraining.
:width: 95%
:align: center
:class: anim-fig

Figure 1.22: A chatbot's word is the company's word: enforce the limits outside the model, and expect variation
```

- **The company answers for the chatbot.** In *Moffatt v. Air Canada* (2024),
  the airline's chatbot told a grieving customer he could claim a bereavement
  fare after travel, while the linked policy page said he could not. The British
  Columbia Civil Resolution Tribunal rejected the argument that the chatbot was a
  separate legal entity and found negligent misrepresentation, because the
  airline had not taken reasonable care that its chatbot was accurate
  ([decision](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do)).
- **A system prompt is guidance.** It raises the chance that the model follows
  policy, but it does not guarantee it. OWASP says a system prompt should not be
  used as a security control
  ([LLM07:2025](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/)).
- **A hybrid design enforces the limit.** Code decides what must hold, such as
  whether a refund is allowed. The model only phrases that decision, and a
  validator checks the reply before the customer sees it. Amazon Bedrock
  Guardrails can add denied topics and grounding checks outside the model, but a
  business rule such as refund eligibility belongs in your own code, and
  commitments such as refunds can go to a person.
- **Variation is expected.** Answers change with sampling, a change of model
  version, and a different prompt or retrieved context, and batching on the
  server can vary them even at temperature 0, as Thinking Machines Lab showed
  ([summary](https://simonwillison.net/2025/Sep/11/defeating-nondeterminism)).
  Diagnose from logs before treating it as an incident: record the model ID,
  temperature, and prompt template of every call, then pin the model ID, lower
  the temperature where the model allows it, and use one template.

The code below shows the hybrid pattern with no API calls. The model reply is a
bad one written by hand, so you can see the validator catch it.

```python
import json, datetime

# 1. The rule decides. Policy: bereavement fares must be requested before travel.
def refund_allowed(request_before_travel: bool) -> bool:
    return request_before_travel

# 2. The model only phrases the decision. This is the Converse request it would get.
MODEL_ID = "us.amazon.nova-2-lite-v1:0"     # one pinned ID, changed only by a reviewed config change
TEMPLATE_VERSION = "refund-reply-v3"
def build_request(question: str, allowed: bool) -> dict:
    decision = "ELIGIBLE" if allowed else "NOT ELIGIBLE"
    return {
        "modelId": MODEL_ID,
        "system": [{"text": "Write one short, polite reply. State the decision you are given. "
                            "Do not change it and do not promise anything else."}],
        "messages": [{"role": "user", "content": [{"text":
            f"Decision: {decision}. Customer question: {question}"}]}],
        "inferenceConfig": {"temperature": 0.2, "maxTokens": 120},
    }
# reply = boto3.client("bedrock-runtime").converse(**request)["output"]["message"]["content"][0]["text"]

# 3. The validator checks the reply against the rule before the customer sees it.
PROMISES = ("you will receive a refund", "we will refund", "you can claim the bereavement fare")
def validate(reply: str, allowed: bool) -> str:
    promised = any(p in reply.lower() for p in PROMISES)
    if promised and not allowed:
        return ("Bereavement fares must be requested before travel, so this ticket does not qualify. "
                "An agent can review your case if you would like.")
    return reply

# 4. Log what you need to explain variation later.
def log_entry(request: dict, reply: str) -> str:
    return json.dumps({"time_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                       "model_id": request["modelId"], "template": TEMPLATE_VERSION,
                       "temperature": request["inferenceConfig"]["temperature"],
                       "reply_chars": len(reply)})

q = "I already flew to the funeral. Can I still claim the bereavement fare?"
allowed = refund_allowed(request_before_travel=False)
req = build_request(q, allowed)
model_reply = "I'm sorry for your loss. Yes, you can claim the bereavement fare within 90 days."  # a bad reply, written by hand
final = validate(model_reply, allowed)
print("rule says allowed:", allowed)
print("sent to customer:", final)
print("logged fields:", ", ".join(json.loads(log_entry(req, final))))
```

The rule said no, the hand-written reply said yes, and the validator sent the
rule's answer instead. The log keeps the model ID, template version, and
temperature, which are the first things to compare when the same question starts
getting different answers. The cybersecurity textbook's section on
[a chatbot's word](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#a-chatbots-word-is-the-companys-word-liability-enforced-limits-and-expected-variation)
runs 2,000 refund conversations through both designs and traces a week of
varying answers to their causes.

### Check your understanding: chatbot limits

Try this question before you open the answer. A support assistant on Bedrock sometimes promises refunds that the
policy forbids. Its system prompt already says to follow the refund policy, and its temperature is 0.2. What change
guarantees it stops?

- **A.** Set the temperature to 0, and keep the same model version and system prompt
- **B.** Repeat the refund policy three times in the system prompt, with two examples
- **C.** Let code decide who gets a refund, and check each reply against that decision
- **D.** Tell users that the chatbot can be wrong, and link each reply to the policy page

```{admonition} Answer
:class: dropdown
**C.** Only a check outside the model holds every time. A repeated policy and a temperature of 0 make a wrong promise
less likely but do not rule it out, since a prompt is guidance and temperature 0 does not make output correct. A
notice did not protect Air Canada: the tribunal held the airline responsible for everything on its website, chatbot
included.
```

## In the news

Prompt engineering has become a recognized professional skill, with model
providers, including AWS, publishing prompt-engineering guides and structured
prompt templates. At the same time, **structured output** has matured from a
prompting trick into a first-class feature: many models and APIs now support
returning validated JSON or tool-call arguments directly, building on the
JSON-formatting idea above. The throughline is that getting reliable, parseable
answers, which once depended entirely on clever wording, is increasingly
supported by the platform.

## Hands-on labs

Put these ideas to work in {doc}`labs/Lab-3/lab3-prompt-engineering`, which walks
through standard prompt-engineering techniques on Amazon Bedrock, varying
instructions, formats, and inference parameters, and observing how the output
changes.

## Key takeaways

The points below are the core habits of good prompting.

- A prompt can contain an **instruction**, **context**, **input**, and **output
  format**; naming these helps you debug weak responses.
- **Inference parameters** (temperature, top-p, top-k, max tokens, stop
  sequences) shape generation without changing the model.
- **Temperature** divides the logits before the softmax: low values sharpen the
  distribution toward the top token, high values flatten it, and the ranking of
  tokens never changes. Top-k, top-p, and min-p trim the unlikely tail.
- Dividing by **T** multiplies every gap between logits by 1/T, and the softmax sees only the gaps, so
  T below 1 gives the top token a larger share; a probability read at low T reflects the setting.
- Ranges and defaults differ by model, and the newest reasoning models fix them.
  Tune temperature on your own evaluation set, and do not count on temperature
  zero for repeatability or for preventing hallucination.
- Temperature 0 still varies on a shared service: the batch your request joins changes the order of
  floating-point additions, and a near tie can flip a token that the rest of the reply builds on. Keep replies
  through invocation logging, test properties instead of bytes, cache repeats, and use batch-invariant kernels
  where you serve a model yourself.
- **Random** means the next outcome is unknown, under any distribution, and
  **stochastic** is its technical synonym for processes such as generation.
  **Aleatoric** uncertainty is built into the question and needs a clarifying
  question; **epistemic** uncertainty yields to retrieval or tools.
  **Intermittent** failures such as throttling come and go, and retries with
  exponential backoff and jitter handle them.
- A Bedrock 429 means a request was not admitted. Read the error type, since
  `ThrottlingException` is a quota and 503 is capacity, and remember that
  admission reserves the input tokens plus `max_tokens`, so set `max_tokens`
  close to the answer you expect.
- An HTTP 200 from Converse is not always an answer: check `stopReason`, since
  `guardrail_intervened` and `max_tokens` also arrive as 200. A 403 means a policy
  refused the call, so read which one before widening any permission.
- Follow best practices: be clear, specific, positive, and structured, and expect
  to iterate. Respect each model's required prompt format.
- **In-context learning**, zero-, one-, and few-shot, adapts the model purely
  through the prompt, with no retraining.
- **Structured outputs** (`outputConfig.textFormat` in Converse) guarantee the shape of a reply, not its
  truth: keep counting in code, include an unclear label, check that cited evidence appears in the
  source, and let a person decide.
- A company answers for what its chatbot tells customers. A system prompt is
  guidance, so enforce limits such as refund eligibility in code with a validator,
  and diagnose varying answers from logs of the model ID, temperature, and
  template before treating them as an incident.

Standard prompting takes you a long way, but hard, multi-step problems need more.
The next chapter introduces advanced prompting techniques for reasoning.

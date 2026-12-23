---
title: "Model Types and Choosing a Tool"
---

# Model Types and Choosing a Tool for Each Task

People often pick one AI assistant and use it for everything. That wastes time, because each product is built on a model type
that suits some outputs and not others. A language model writes a report well but does not know today's news. An image model
paints a scene but cannot check a fact. This chapter explains the model types behind today's tools, gives you a method for
choosing a tool, and then applies the method to the tools available in December 2026.

```{admonition} Where this chapter comes from
:class: note
This chapter expands the author's blog post
[The 2026 AI Cheat Sheet: Best Tool for Every Task](https://com.puter.tips/2026/06/the-2026-ai-cheat-sheet-best-tool-for.html),
published on June 22, 2026. Every claim in the post was checked again on December 23, 2026. Most product versions had
changed, several services had closed, and some explanations needed correcting. {ref}`Table P.23 <tbl-p-june-december>` lists
what changed, and {ref}`Table P.24 <tbl-p-shortcuts>` lists the corrections.

For a shorter version to keep at hand, read the follow-up post
[The 2026 AI Cheat Sheet, December Update](https://com.puter.tips/2026/12/the-2026-ai-cheat-sheet-december-update.html),
published on December 23, 2026. It lists where to start and what to compare for each of 21 tasks, along with monthly prices
for eight products.
```

```{admonition} Learning objectives
:class: tip
After this chapter you should be able to:
- name the model type behind a tool and say what it can and cannot produce;
- explain how autoregressive models, diffusion, flow matching, mixture of experts, and retrieval work;
- choose a tool with six questions instead of a ranking;
- check a license, an indemnity, and a shutdown date before you depend on a tool;
- say which of these tasks Amazon Bedrock and other AWS services cover.
```

## Match the output to the model type

Start with what you want to get out, because the output decides the model type. {ref}`Figure P.6 <fig-bk-output-to-model>` has one row for
each kind of output. Step 1, text or code comes from an autoregressive language model. Step 2, an answer with current sources
comes from a language model plus retrieval. Step 3, an image comes from diffusion, flow matching, or a multimodal model that
generates images itself. Step 4, a video comes from a diffusion transformer. Step 5, speech or music comes from speech and
audio generators. Step 6, a transcript comes from a speech recognition model. The right column names one thing each type
cannot do for you.

```{figure} ../_static/figures/bk_output_to_model.*
:name: fig-bk-output-to-model
:alt: Six rows, each from an output to the model type that makes it and one limit. Step 1, text or code comes from an autoregressive language model, which does not know today's news by itself. Step 2, an answer with sources comes from a language model plus retrieval, which cannot promise that every citation fits. Step 3, an image comes from diffusion, flow matching, or a multimodal model, which does not settle who owns the rights. Step 4, a video comes from a diffusion transformer, which does not make long scenes in one pass. Step 5, speech or music comes from speech and audio generators, which do not replace consent to use a voice. Step 6, text from speech comes from a speech recognition model, which cannot guarantee that every word was said.
:width: 95%
:align: center
:class: anim-fig

Figure P.6: Match the output you want to the model type that makes it
```

One product can hold several model types. ChatGPT, for example, answers with a language model, draws with an image model,
transcribes with a speech model, and searches the web, all in one window. When a result disappoints you, ask which of its
models did the work.

## Part 1: The model types behind today's tools

{ref}`Table P.19 <tbl-p-model-types>` summarizes the types. Each one is explained below it.

```{list-table} Table P.19: Model types and what they do
:header-rows: 1
:widths: 20 34 26 20
:name: tbl-p-model-types

* - Type
  - How it works
  - Public examples
  - Typical output
* - **Autoregressive language model**
  - Predicts the next token from all the tokens before it, then repeats.
  - Claude, GPT, Gemini, Grok, Llama, DeepSeek, Qwen
  - Text, code
* - **Diffusion model**
  - Starts from random noise and removes it in many small steps.
  - Stable Diffusion 1 and 2, DALL-E 2 and 3
  - Images
* - **Flow matching model**
  - Learns the direction from noise to data along nearly straight paths.
  - FLUX.2, Stable Diffusion 3.5
  - Images, speech
* - **Mixture of experts (MoE)**
  - Sends each token to a few expert blocks instead of the whole network.
  - Mixtral, DeepSeek-V4-Pro, gpt-oss, Amazon Ergo-1.0
  - A way to build a large model, not an output
* - **Natively multimodal model**
  - Trains one model on text, images, audio, and video together.
  - Gemini
  - Text, and in some models images and audio
* - **Retrieval-augmented generation (RAG)**
  - Finds documents first, then writes an answer from them.
  - Perplexity, assistants with search, Bedrock Knowledge Bases
  - Text with sources
* - **Diffusion transformer for video**
  - Denoises patches of space and time with a transformer.
  - Veo 3
  - Video, often with sound
* - **Audio models**
  - Write or read sound as tokens, or build it from noise.
  - Whisper, MusicGen, Stable Audio, ElevenLabs
  - Speech, music, transcripts
```

The types are not rivals. A single product can be an autoregressive language model, built as a mixture of experts, trained on
several kinds of data, and connected to a search engine.

### Autoregressive language models

A language model predicts one **token** at a time. A token is a word or a piece of a word, as {doc}`tokens-and-embeddings` shows. The
model reads the prompt, predicts the next token, adds it to the input, and runs again until the answer is complete. It is
called autoregressive because each new token depends on the ones the model has already produced. Almost all of these models
use the transformer architecture from 2017 {cite}`vaswani2017attention`.

Two habits follow from this design. The model does not look anything up unless a tool does it for the model, so its knowledge
stops at its training cutoff. And it cannot count letters reliably, because it sees tokens and not characters
({doc}`../module-1/02-foundation-models-and-llms`).

### Diffusion models

A **diffusion model** learns to undo noise. During training, random noise is added to real images in small steps until nothing
is left, and the model learns to reverse each step {cite}`ho2020denoising`. To make a new image it starts from pure noise and
removes a little at a time. Most systems do this in a compressed **latent space** rather than on pixels, which makes it
affordable {cite}`rombach2022latent`.

Your prompt steers the process through a **text encoder**, a separate model that turns words into numbers the image model can
follow. Stable Diffusion 3.5 uses three of them
([model card](https://huggingface.co/stabilityai/stable-diffusion-3.5-large)).

### Flow matching

**Flow matching** trains the model to predict a direction of travel from noise to data {cite}`lipman2023flow`. The common version,
**rectified flow**, connects the two with a straight line. A 2024 study trained text-to-image models at scale this way and
found that they beat the established diffusion methods it compared {cite}`esser2024scaling`. That study became Stable
Diffusion 3, so the whole Stable Diffusion 3 family uses flow matching, and so do the FLUX.2 models from Black Forest Labs
([FLUX.2 model card](https://huggingface.co/black-forest-labs/FLUX.2-dev)).

{ref}`Figure P.7 <fig-bk-three-ways-generate>` compares the three methods. In the top lane, step 1 is your prompt, step 2 is the model
predicting one token, and step 3 is the loop that adds each token and runs again. In the middle lane, step 4 is random noise
and step 5 is a series of small denoising steps. In the bottom lane, step 6 is the same kind of noise and step 7 is a nearly
straight path, so each step can cover more of the distance.

```{figure} ../_static/figures/bk_three_ways_generate.*
:name: fig-bk-three-ways-generate
:alt: Three lanes. The autoregressive lane shows a prompt, a model, and the words The, sun, and rises added one at a time, with the model running again after each token. The diffusion lane shows random noise turning into a picture of a sun over mountains through six stages, with a note that tens of steps are common. The flow matching lane shows random noise reaching the same picture through one middle stage, with a note that distilled versions need about four steps.
:width: 95%
:align: center
:class: anim-fig

Figure P.7: Three ways to generate: token by token, many small steps, or a nearly straight path
```

The code below shows why a straight path helps. It walks from one noise value to one finished value and measures how far off
it lands. The second half compares the sizes of three mixture-of-experts models, the subject of the next section.

```python
# No AWS calls. Why a straight path from noise to data needs fewer steps.
# x0 is a noise value and x1 the finished value.
# Each function returns the exact direction of travel at time t.
import math

x0, x1 = 0.8, 2.0

# Flow matching, straight path: x = (1 - t) * x0 + t * x1
def straight(t):
    return x1 - x0

# Diffusion-style curve: x = cos(a) * x0 + sin(a) * x1, a = pi * t / 2
def curved(t):
    a = math.pi * t / 2
    return math.pi / 2 * (-math.sin(a) * x0 + math.cos(a) * x1)

# Euler steps: follow the current direction for 1/steps of the way
def error(direction, steps):
    x = x0
    for i in range(steps):
        x += direction(i / steps) / steps
    return abs(x - x1)

print("steps  straight-path error  curved-path error")
for n in (1, 4, 10, 50):
    print(f"{n:5d}  {error(straight, n):19.3f}  {error(curved, n):17.3f}")

# Mixture of experts: total parameters set the memory,
# active parameters set the work per token.
MODELS = [("DeepSeek-V3", 671, 37), ("DeepSeek-V4-Pro", 1600, 49),
          ("Amazon Ergo-1.0", 1100, 55)]
print("\nmodel            total (B)  active (B)  active share")
for name, total, active in MODELS:
    share = active / total
    print(f"{name:15s}  {total:9d}  {active:10d}  {share:12.1%}")
```

```text
steps  straight-path error  curved-path error
    1                0.000              1.942
    4                0.000              0.534
   10                0.000              0.217
   50                0.000              0.044

model            total (B)  active (B)  active share
DeepSeek-V3            671          37          5.5%
DeepSeek-V4-Pro       1600          49          3.1%
Amazon Ergo-1.0       1100          55          5.0%
```

On the straight path one step is enough. On the curved path the error shrinks only as you add steps. Real models are less
tidy, because they learn an average direction over many images, so their paths bend a little. The published example settings
show it: 28 steps for Stable Diffusion 3.5 Large and up to 50 for FLUX.2 [dev]. The 4-step speed of FLUX.2 [klein] comes from
**distillation**, which trains a small fast model to copy a slower one
([FLUX.2 [klein] model card](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)).

### Mixture of experts

A **mixture of experts (MoE)** splits parts of a network into many blocks, called experts, and a small router sends each token to
a few of them {cite}`shazeer2017outrageously`. Mixtral has 8 experts in each layer and uses 2 per token
{cite}`jiang2024mixtral`. The gain is in work, not in memory: every expert has to be loaded, but only a few run. The table above
shows the size of the gap. DeepSeek-V4-Pro has 1.6 trillion parameters and runs 49 billion of them for each token
([model card](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro)).

Experts are not specialists in the human sense, such as one for law and one for code. The router learns its own split during
training. Many recent open-weight models publish this design. Closed labs usually do not say, so treat claims about the inside
of GPT or Claude models as rumor unless the maker confirms them. {doc}`../module-1/02-foundation-models-and-llms` works out what an MoE
model costs to run.

### Natively multimodal models

A **multimodal** model accepts more than text. A **natively** multimodal model learns from text, images, audio, and video together
from the start, instead of adding an image reader to a finished language model. Google built Gemini this way
{cite}`geminiteam2023gemini`, and Meta's Chameleon turned images into tokens so that one model could read and write both
{cite}`chameleon2024mixed`.

This type now makes images too. OpenAI's system card for GPT-4o image generation says that it is an autoregressive model
inside ChatGPT, unlike DALL-E, which was a diffusion model
([OpenAI](https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf)). Gemini creates
images inside the model family that also reads and reasons, under the name Nano Banana
([Google](https://ai.google.dev/gemini-api/docs/image-generation)). So the old rule that image tools cannot reason about text
no longer holds. {doc}`../module-1/05-multimodal-prompting` shows how to prompt these models.

### Retrieval-augmented generation

**Retrieval-augmented generation (RAG)** is a system design, not a model. A search step finds relevant documents, and a language
model writes the answer from them {cite}`lewis2020retrieval`. This gives current, checkable answers, and it is how Perplexity and the
search modes of the big assistants work.

RAG reduces made-up answers. It does not remove them. A study of two commercial legal research tools built on retrieval found
that each one hallucinated on 17 to 33 percent of the questions {cite}`magesh2024hallucination`. Open the source and check that
it says what the answer claims. {doc}`../module-3/03-retrieval-augmented-generation` builds a RAG system on Amazon Bedrock.

### Video diffusion transformers

Video adds time. The model must keep people, objects, and light consistent from frame to frame. Modern systems replace the older
image backbone with a transformer that works on patches {cite}`peebles2023scalable`, and the patches of a video cover both space
and time. Google's report on Veo 3 describes one diffusion process over compressed video and audio together, which is why the sound
matches the picture ([Veo 3 technical report](https://storage.googleapis.com/deepmind-media/veo/Veo-3-Tech-Report.pdf)).

### Audio models

Audio covers three different jobs, and each has more than one design.

- **Speech from text.** VALL-E treats speech as tokens and predicts them like a language model {cite}`wang2023neural`. Voicebox uses
  flow matching instead {cite}`le2023voicebox`.
- **Music from text.** MusicGen is a single language model over audio tokens {cite}`copet2023simple`, while Stable Audio uses a
  diffusion transformer {cite}`evans2024long`. Suno and Udio have not published their designs, so no one outside can confirm how they
  work.
- **Text from speech.** Whisper is an encoder-decoder transformer trained on 680,000 hours of audio {cite}`radford2023robust`. It can
  write words that no one said: a study found invented phrases or sentences in about 1 percent of the transcripts it tested
  {cite}`koenecke2024careless`.

## Part 2: How training shapes behavior

A model fresh from pretraining only continues text. Two training methods turn it into an assistant, and both affect how a tool
answers you.

### Learning from human preferences

In **reinforcement learning from human feedback (RLHF)**, people compare answers, a reward model learns their preferences, and the
language model is tuned to score well {cite}`ouyang2022training`. The original work used an algorithm called PPO, but it is not
the only way. **Direct preference optimization (DPO)** learns from the same comparisons without a separate reward model
{cite}`rafailov2023direct`, and reasoning models add rewards for answers that can be checked, such as passing tests
{cite}`guo2025deepseek`.

One side effect matters to every user. A model trained to please raters can learn to agree with you. {doc}`../module-2/01-evaluating-llms`
measures that habit, called sycophancy.

### Constitutional AI

In **Constitutional AI**, the model critiques and revises its own answers against a written list of principles, and those revisions
become training data {cite}`bai2022constitutional`. Anthropic introduced it and uses it for Claude. It is a published method, not
a private one: the DeepSeek-V3 report says that its team used the same approach for general topics
([DeepSeek-V3 technical report](https://arxiv.org/abs/2412.19437)). {doc}`../module-2/04-improving-security-and-safety` applies the idea to
debiasing.

## Part 3: Choose with six questions, not a ranking

Rankings expire quickly, but the questions behind a good choice do not. {ref}`Figure P.8 <fig-bk-pick-a-tool>` puts them in order. Steps 1
and 2 pick the model type: name the output, and ask whether the answer must be current. Steps 3 and 4 rule tools out: check where
the data may go, and read the rights you get. Steps 5 and 6 decide with evidence: test two tools on your own task, and record the
version and the date.

```{figure} ../_static/figures/bk_pick_a_tool.*
:name: fig-bk-pick-a-tool
:alt: Six cards in a row in three groups. Pick the model type holds step 1, output, whether you need text, image, video, sound, or a transcript, and step 2, freshness, whether it must be current or cite sources. Rule tools out holds step 3, data, where the data may go, and step 4, rights, covering license, indemnity, and consent. Decide with evidence holds step 5, test two tools on the same task with the same checks, and step 6, record the model version and the date.
:width: 95%
:align: center
:class: anim-fig

Figure P.8: Six questions that pick a tool
```

1. **Output.** Decide whether you need text, an image, a video, sound, or a transcript. {ref}`Figure P.6 <fig-bk-output-to-model>` gives the model type.
2. **Freshness.** If the answer depends on this week's facts or needs citations, use a tool that searches. A plain language model
   answers from its training data.
3. **Data.** Student records, health data, and company secrets do not belong in a consumer tool ({doc}`ai-literacy`). Use a plan with a
   contract, a model on Amazon Bedrock in your own account, or an open-weight model on your own machine.
4. **Rights.** Read the license of the model, the terms for the output, and the limits of any indemnity. For a voice or a face, get
   the person's consent first.
5. **Test two.** Give two tools the same real task and score them with the same checklist. Your own result is worth more than any
   leaderboard, including the ones cited here.
6. **Record.** Write down the product, the model version, and the date. When the version changes, run your test again.

### Open weights are not all open the same way

A model you can download is not always free to use. {ref}`Table P.20 <tbl-p-open-licenses>` compares the terms of five open-weight models, checked on December 23,
2026. {doc}`ai-concepts-assistants-effort` explains the difference between open weights and open source.

```{list-table} Table P.20: What five open-weight licenses allow
:header-rows: 1
:widths: 26 24 50
:name: tbl-p-open-licenses

* - Model
  - License
  - What to know
* - DeepSeek-V4-Pro
  - MIT
  - Free for commercial use, but its 1.6 trillion parameters need a server with many GPUs. Ollama offers it
    [only as a cloud model](https://ollama.com/library/deepseek-v4-pro), so your prompts leave your computer.
* - Qwen4-35B-A3B
  - [Apache 2.0](https://huggingface.co/Qwen/Qwen4-35B-A3B)
  - Free for commercial use. Larger Qwen models can carry other licenses, so check each one.
* - FLUX.2 [klein] 4B
  - [Apache 2.0](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
  - Free for commercial use and small enough for a consumer GPU.
* - FLUX.2 [dev]
  - [FLUX Non-Commercial](https://huggingface.co/black-forest-labs/FLUX.2-dev)
  - Running it for a business needs a [paid license](https://bfl.ai/open-weights).
* - Stable Diffusion 3.5
  - [Stability Community](https://stability.ai/license)
  - Free below 1 million dollars in annual revenue. Above that you need an enterprise license.
```

## Part 4: Tools by task, checked December 23, 2026

This part applies the method. It is a snapshot, so check the date before you rely on a name.

```{admonition} How these picks were made
:class: warning
Where an independent ranking exists, this chapter uses it: [Artificial Analysis](https://artificialanalysis.ai/) and
[Arena](https://arena.ai/leaderboard) publish test scores and votes from people who compare two answers without knowing which
model wrote them. Where none exists, it uses the vendor's documentation and says so. Rankings measure average preference, not
your task. This chapter was drafted with help from Claude, a product in several of these lists, so no pick rests on Claude's own
opinion of itself.
```

{ref}`Table P.21 <tbl-p-task-picks>` is the quick reference. The sections after it give the evidence and the cautions.

```{list-table} Table P.21: A starting point for each task (December 23, 2026)
:header-rows: 1
:widths: 18 18 24 22 18
:name: tbl-p-task-picks

* - Task
  - Model type
  - Start with
  - Compare with
  - On AWS
* - Everyday questions
  - Language model, often with search
  - The free tier of the assistant you already use
  - ChatGPT, Claude, Gemini, or Copilot
  - Amazon Quick
* - Essays and posts
  - Language model
  - GPT-6.3 Astra, Gemini 4 Carbon
  - Claude Opus 5.6, Claude Sonnet 5.6
  - GPT-6 and Claude models on Bedrock
* - Long documents
  - Language model with a context of 1 million tokens
  - Claude Opus 5.6, GPT-6.3 Astra
  - Gemini 4 Carbon, Gemini 4 Neon
  - GPT-6 and Claude models on Bedrock
* - Coding
  - Language model inside a coding agent
  - Claude Code, Codex
  - Grok Build (formerly Cursor), Kiro
  - Kiro
* - Text model you host yourself
  - Open weights, often MoE
  - Qwen4-35B-A3B, DeepSeek-V4-Pro
  - gpt-oss, Gemma 4, Amazon Ergo-1.0
  - gpt-oss, Gemma 4, and Ergo on Bedrock
* - Images from a prompt
  - Multimodal or flow matching
  - GPT-Image-2.6
  - Nano Banana 3, FLUX 3.1
  - See the caution below
* - Artistic images
  - Not published
  - Midjourney V9
  - GPT-Image-2.6
  - None
* - Text inside images
  - Mixed
  - Ideogram, GPT-Image-2.6
  - Nano Banana 3
  - None
* - Image editing
  - Multimodal or flow matching
  - MAI-Image-2.7, GPT-Image-2.6
  - Adobe Firefly in Photoshop, FLUX 3.1
  - See the caution below
* - Images for clients
  - Chosen by contract
  - Adobe Firefly with an indemnity clause
  - Google Cloud or OpenAI business terms
  - Read the service terms
* - Image model you host yourself
  - Flow matching
  - FLUX.2 [klein] 4B
  - FLUX 3 Image Klein, Stable Diffusion 3.5
  - Your own GPU instance
* - Video from a prompt
  - Diffusion transformer
  - Kling 4.5 Preview, Muse Video 2
  - Seedance 2.6, Gemini Omni Flash, Veo 3.1
  - Luma Ray2 on Bedrock
* - Editing existing video
  - Video-to-video model
  - Runway Aleph 2.0
  - Gemini Omni Flash
  - None
* - Research with citations
  - Language model plus RAG
  - Perplexity
  - Search in ChatGPT, Claude, or Gemini
  - Bedrock Knowledge Bases, for your documents
* - What people say on X
  - Language model plus live search
  - Grok
  - Search the site yourself
  - Grok models on Bedrock, without the live feed
* - Music
  - Not published
  - Suno v6.1
  - Lyria 4
  - None
* - Voice from text
  - Speech generator
  - Eleven v4
  - Qwen-Audio-3.1-TTS-Plus, Gemini 3.8 Flash TTS
  - Amazon Polly
* - Transcripts
  - Speech recognition
  - Scribe v3
  - GPT-Transcribe, Whisper large-v3
  - Amazon Transcribe
* - Data analysis without code
  - Language model that writes and runs Python
  - ChatGPT data analysis
  - Claude or Gemini with code execution
  - Amazon Quick
* - Questions about images, audio, or video
  - Natively multimodal model
  - Gemini 4 Carbon
  - GPT-6.3 Astra, for text and images
  - Amazon Nova 2 Lite, TwelveLabs Pegasus
```

### Writing and long documents

Three independent measures name three different leaders, which is the best argument for testing your own. On December 23, 2026,
Claude Opus 5.6 led the Artificial Analysis Intelligence Index with 65, followed by Claude Fable 5.2 at 62, GPT-6.3 Astra at 61,
and Claude Sonnet 5.6 and Gemini 4 Neon at 59
([Artificial Analysis](https://artificialanalysis.ai/leaderboards/models)). Readers voting on text answers in Arena put GPT-6.3
Astra first at 1,552 and Gemini 4 Carbon second at 1,528 ([Arena, text](https://arena.ai/leaderboard/text)). Claude Fable 5.2 led
Arena's index for agent tasks ([Arena](https://arena.ai/leaderboard)).

All of these models accept about 1 million tokens, enough for several books. Their prices differ. Claude
Opus 5.6 costs 4 dollars per million input tokens and 20 per million output tokens
([Anthropic](https://platform.claude.com/docs/en/models/overview)). GPT-6.3 Astra costs 8 and 40, and GPT-6.2 Sol
costs 2 and 10 ([OpenAI](https://developers.openai.com/api/docs/models)). For everyday drafts, start with the cheaper model and
move up only when it falls short.

### Coding

The model matters, and so does the agent around it, which reads your files, edits them, and runs the tests. Claude Fable 5.2 led
Arena's coding index at 1,485, ahead of GPT-6.3 Astra at 1,427 ([Arena](https://arena.ai/leaderboard)). Claude Code and Codex are
the agents from those two companies. Cursor changed its name to **Grok Build** on November 30, 2026, after SpaceX bought the company
in August ([TestingCatalog](https://www.testingcatalog.com/cursor-becomes-grok-build-with-a-rewritten-agents-window)); it still offers
models from several makers ([Grok Build docs](https://docs.grok.com/build/agents-window/models-and-pricing)). Kiro is the option from AWS.
{doc}`../agentic-5/01-coding-agents-and-agentops` covers the risks of AI-written code and how to control them.

For work that must stay on your machine, Qwen4-35B-A3B and Qwen3.8-27B are open weights that a strong desktop computer can run.
The 27-billion-parameter model takes about 18 GB in Ollama ([Ollama](https://ollama.com/library/qwen3.8)).

### Images

GPT-Image-2.6 Sunburst led the Artificial Analysis ranking of images from a prompt with 1,265 points, and Google's Nano Banana 3
followed at 1,213, at about one sixth of the price per image
([Artificial Analysis](https://artificialanalysis.ai/image/leaderboard/text-to-image)). For editing an existing picture,
Microsoft's MAI-Image-2.7 was first at 1,220 ([Artificial Analysis](https://artificialanalysis.ai/image/leaderboard/editing)).
Midjourney does not appear in either ranking. Its V9 model became the default on December 9, 2026, and people choose it for its
look ([Midjourney](https://docs.midjourney.com/docs/models)).

**Text inside a picture** has improved but still fails. OpenAI's own documentation warns that its image models can struggle with
exact placement and clarity ([OpenAI](https://developers.openai.com/api/docs/guides/image-generation)). Ideogram lets you turn the words into editable
layers and fix them by hand ([Ideogram](https://docs.ideogram.ai/edit/text-and-layers)). Proofread every word before you publish.

**Rights** come from a contract. Adobe offers indemnity for Firefly to customers whose agreement includes it, and it
excludes beta features and any model that Adobe did not train
([Adobe](https://helpx.adobe.com/legal/product-descriptions/adobe-firefly.html)). Adobe is not alone: Google Cloud covers generally
available Gemini, Imagen, and Veo output ([Google Cloud](https://cloud.google.com/terms/generative-ai-indemnified-services)), and
OpenAI covers its API and Enterprise customers, with conditions
([OpenAI](https://openai.com/policies/service-terms/)). Firefly's training data is mostly licensed, yet Bloomberg reported that
about 5 percent of it was made by other AI tools, including Midjourney
([Bloomberg](https://www.bloomberg.com/news/articles/2024-04-12/adobe-s-ai-firefly-used-ai-generated-images-from-rivals-for-training)).
The studios' lawsuit against Midjourney was still in the evidence stage in July 2026
([The Art Newspaper](https://www.theartnewspaper.com/2026/07/09/midjourney-demands-hollywood-AI-secrets)).

### Video

This field changes fastest. In the ranking of video with sound, Kling 4.5 Preview and Meta's Muse Video 2 shared the top on
December 23, 2026, and both had come out that month
([Artificial Analysis](https://artificialanalysis.ai/video/leaderboard/text-to-video)). Native sound is now normal. Seedance, Kling, and
Gemini Omni Flash all generate it, so it no longer sets one tool apart. Clips are short: up to 45 seconds for Kling 4.5 and 30 for
Seedance 2.6 on Runway's platform ([Runway](https://docs.dev.runwayml.com/guides/models/)), and 8 for Veo 3.1 on Google Cloud
([Google Cloud](https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate)).

To change footage you already have, Runway's Aleph 2.0 edits clips of up to 30 seconds from one example frame
([Runway](https://runway.com/product/aleph-2)).

### Research and current events

Perplexity searches the web, answers, and links its sources, and paid plans let you pick a model from OpenAI, Anthropic, Google, and
others ([Perplexity](https://www.perplexity.ai/help-center/en/articles/10354919-what-advanced-ai-models-are-included-in-my-subscription.html)).
ChatGPT, Claude, and Gemini can search too, so try the assistant you already pay for first. Grok can search posts on X directly
([xAI](https://docs.grok.com/developers/tools/x-search)), which helps you see what people are saying, not what is true. In every case,
open the source before you cite it.

### Music, voices, and transcripts

**Music.** Suno makes complete songs with vocals. Its free plan gives no commercial rights and no monthly downloads, and paid plans
include both ([Suno pricing](https://suno.com/pricing)). Udio turned off downloads of audio, video, and stems after its October 2025
agreement with Universal Music, so it no longer suits work you need to take elsewhere
([Udio](https://help.udio.com/en/articles/12683565-changes-associated-with-the-universal-music-group-umg-partnership)). Google's Lyria 4 makes songs of up to 5 minutes and edits single stems
([Google](https://ai.google.dev/gemini-api/docs/music-generation)).

**Voices.** Qwen-Audio-3.1-TTS-Plus led the speech ranking at 1,365, and two ElevenLabs v4 models followed at 1,347 and 1,345
([Artificial Analysis](https://artificialanalysis.ai/text-to-speech/leaderboard)). ElevenLabs asks for 1 to 2 minutes of clean audio
for an instant clone and makes you confirm that you have the right and the consent to clone the voice
([ElevenLabs](https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/instant-voice-cloning)).

**Transcripts.** ElevenLabs Scribe v3 had a word error rate of 1.87 percent on the Artificial Analysis test, close to the lowest score of 1.67
([Artificial Analysis](https://artificialanalysis.ai/speech-to-text)). Whisper is still free to run under the MIT license
([GitHub](https://github.com/openai/whisper)), but OpenAI will shut down its hosted `whisper-1` model on February 26, 2027
([OpenAI](https://developers.openai.com/api/docs/deprecations)). Check names, numbers, and quiet passages by ear.

### Data analysis

ChatGPT can take a spreadsheet, write Python, run it in a notebook on OpenAI's servers, and return charts and tables. That
notebook cannot reach the internet ([OpenAI](https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt)). Read the code
or ask for the formula, because a chart can look right and still be computed from the wrong column.

## On Amazon Web Services

{ref}`Table P.22 <tbl-p-aws-by-output>` lists the AWS choice for each output. AWS is strong for text, retrieval, and speech. Image generation needs a plan, because the
choices on Bedrock are closing.

```{list-table} Table P.22: AWS services by output (December 23, 2026)
:header-rows: 1
:widths: 18 40 42
:name: tbl-p-aws-by-output

* - Output
  - Service
  - Status
* - Text and code
  - Amazon Bedrock with Claude, GPT-6, Nova 2, Ergo, and open-weight models
  - Active ([model cards](https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html))
* - Answers from your documents
  - Amazon Bedrock Knowledge Bases
  - Covered in {doc}`../module-3/03-retrieval-augmented-generation`
* - Images
  - Stability AI models on Bedrock
  - Legacy since November 9, 2026, closed to new customers, and ending on May 9, 2027
* - Images and video
  - Amazon Nova Canvas and Nova Reel
  - Reached end of life on September 30, 2026 in the Regions that AWS lists
* - Video
  - Luma AI Ray2 on Bedrock
  - Active ([model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-luma-ai-ray2.html))
* - Speech from text
  - [Amazon Polly](https://docs.aws.amazon.com/polly/latest/dg/what-is.html)
  - Generative, long-form, neural, and standard voices
* - Transcripts
  - [Amazon Transcribe](https://docs.aws.amazon.com/transcribe/latest/dg/what-is.html)
  - Batch and live transcription
* - Live voice conversation
  - Amazon Nova 2.5 Sonic on Bedrock
  - Active, launched October 5, 2026
```

The image and video dates come from the Bedrock lifecycle page
([AWS](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html)). If your application makes images on
Bedrock, choose a replacement now. You can host an open-weight model such as FLUX.2 [klein] 4B on your own GPU instance, or call
another provider's API after your organization approves it.

AWS defends customers against copyright claims only for the services on its own list. In December 2026 that list held Amazon's
Nova text, speech, and embedding models and Amazon Ergo on Bedrock, among others, and it named no third-party image model
([AWS Service Terms, section 50.10](https://aws.amazon.com/service-terms/)).

## What six months changed

The June 2026 post was accurate about many products on the day it was written. {ref}`Table P.23 <tbl-p-june-december>` shows how those
picks stood on December 23, 2026.

```{list-table} Table P.23: The June 2026 picks, six months later
:header-rows: 1
:widths: 26 74
:name: tbl-p-june-december

* - June 2026 pick
  - Status on December 23, 2026
* - Claude Sonnet 4.6, Claude Opus 4.8
  - Followed by Claude Sonnet 5.6 and Opus 5.6. The older models remain on Bedrock.
* - GPT-5.5
  - Followed by the GPT-6 family: GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, and GPT-6 Luna.
* - Gemini 3.5 Pro, Gemini 3.5 Flash
  - Google's model and shutdown pages list no Gemini 3.5 Pro. Requests for 3.5 Flash now go to 3.6 Flash. The current
    models are Gemini 4 Carbon, Gemini 4 Neon, and Gemini Helium.
* - Qwen 3.7, Llama 4
  - Qwen4 arrived in December. Meta's newer open models carry the Muse name.
* - Midjourney V7
  - Replaced as the default in June. V9 is the default since December 9.
* - Flux 2
  - Still supported. FLUX 3 and FLUX 3.1 followed, and they also make video.
* - GPT Image 2
  - Replaced by GPT-Image-2.6. Its API access ends on February 10, 2027.
* - Google Imagen 4
  - Shut down in the Gemini API on August 17. Nano Banana 3 is the named replacement.
* - Ideogram 3.0
  - Followed by 4.0, 4.5, and 4.6.
* - Adobe Firefly 3
  - Already old in June. Image Model 5 came out on October 28, 2025
    ([Adobe](https://www.adobe.com/cc-shared/assets/pdf/trust-center/ungated/whitepapers/creative-cloud/adobe-firefly-image-model-5-training-set.pdf)).
* - Google Veo 3.1
  - Its preview left the Gemini API on October 22. The finished version remains on Google Cloud.
* - Sora, already closing in June
  - The app closed on April 26 and the API on September 24
    ([OpenAI](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation)).
* - Kling 3.0, Seedance 2.0
  - Followed by Kling 4.0 and 4.5, and by Seedance 2.5 and 2.6.
* - Cursor
  - Renamed Grok Build on November 30.
* - OpenAI TTS API, hosted Whisper
  - `tts-1` ends on January 6, 2027, and `whisper-1` on February 26, 2027. Whisper's weights stay available.
```

A list of product names has a short life. The model types in Part 1 and the six questions in Part 3 did not change in those
six months. Before you build on a hosted model, look for its shutdown date on the
provider's page: [OpenAI](https://developers.openai.com/api/docs/deprecations),
[Google](https://ai.google.dev/gemini-api/docs/deprecations), and
[Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html) each publish one.

## Common shortcuts and what the evidence says

Short guides, the June post included, use shortcuts that are easy to repeat and partly wrong. {ref}`Table P.24 <tbl-p-shortcuts>` sets
each one beside the evidence from this chapter.

```{list-table} Table P.24: Shortcuts about AI models, corrected
:header-rows: 1
:widths: 40 60
:name: tbl-p-shortcuts

* - Shortcut
  - What the evidence says
* - A language model writes character by character.
  - It writes token by token, and a token is often a whole word.
* - Every image generator is a diffusion model and cannot reason about text.
  - GPT-4o image generation is autoregressive, and Gemini makes images in the same family that reads and reasons.
* - Only parts of Stable Diffusion 3 use flow matching.
  - The Stable Diffusion 3 models are trained with rectified flow, a form of flow matching.
* - Flow matching is always faster.
  - Straighter paths help, but the 4-step models owe most of their speed to distillation.
* - A mixture of experts uses less memory.
  - It uses less computation per token. All of its parameters still have to be loaded.
* - RAG solves hallucination.
  - It reduces it. Two legal research tools still hallucinated on 17 to 33 percent of the questions.
* - RLHF means PPO.
  - PPO was the first common choice. DPO and rewards for checkable answers are also used.
* - Only Claude uses Constitutional AI.
  - The method is published, and DeepSeek-V3's report says its team used it.
* - One image tool is the only safe one for business.
  - Safety depends on your contract. Adobe, Google Cloud, and OpenAI each offer indemnity, with limits.
* - Only Veo makes video with sound.
  - Kling, Seedance, Gemini Omni Flash, and others do too.
* - A few seconds of audio make a good voice clone.
  - ElevenLabs recommends 1 to 2 minutes, and you need the speaker's consent.
* - ChatGPT runs Python in your browser.
  - It runs on OpenAI's servers, so your file is uploaded there.
* - Whisper is free, so its transcripts are ready to use.
  - It is free to run, but about 1 percent of the tested transcripts held invented phrases.
```

## Knowledge check

Try each question before you open the answer.

```{admonition} Q1. A tool writes excellent essays but gives a wrong answer about yesterday's election. Which part is missing?
:class: dropdown
Retrieval. A language model answers from its training data, which ends at a cutoff date. Use a tool that searches first, and open
the sources it cites.
```

```{admonition} Q2. DeepSeek-V4-Pro runs 49 billion of its 1.6 trillion parameters per token. Can you load it on a computer that fits a 49-billion-parameter model?
:class: dropdown
No. The router can send a token to any expert, so all 1.6 trillion parameters must be in memory. The 49 billion figure tells you the
work per token, not the memory.
```

```{admonition} Q3. Your company wants to put FLUX.2 [dev] images in a paid product and host the model itself. What do you check first?
:class: dropdown
The license. FLUX.2 [dev] has open weights under a non-commercial license, so running it for a business needs a paid license.
FLUX.2 [klein] 4B is Apache 2.0 and has no such limit.
```

```{admonition} Q4. A team plans to launch an image feature on Stable Diffusion 3.5 Large in Amazon Bedrock in March 2027. What is wrong with the plan?
:class: dropdown
The model has been in Legacy since November 9, 2026 and ends on May 9, 2027. New customers cannot start using it, and an existing customer would have
about two months before requests fail. The team should host an open-weight model or choose another provider.
```

```{admonition} Q5. Two rankings disagree about the best model for writing. How do you decide?
:class: dropdown
Test both on your own task with the same checklist. One ranking measures scores on hard tests, and the other measures which answer
readers prefer. Neither one measures your assignment. Record the version and date with your result.
```

## Key takeaways

The points below are the ones that outlast the product names.

- The **output decides the model type**: language models for text, diffusion and flow matching for images and video, audio models for
  sound, and speech recognition for transcripts.
- **Autoregressive** models write one token at a time. **Diffusion** removes noise in many steps, and **flow matching** follows a
  nearly straight path.
- A **mixture of experts** saves computation, not memory.
- **RAG** adds current sources and lowers the number of made-up answers, but you still have to open the source.
- Choose with **six questions**: output, freshness, data, rights, test two, record.
- **Open weights** come with different licenses. Read the license before you build.
- **Hosted models end.** Look up the shutdown date first. On Amazon Bedrock, every Stability AI image model ends on May 9, 2027.
- **Rankings disagree and expire.** Your own test on your own task is the one that counts.

```{admonition} About this chapter
:class: seealso
Written by Devharsh Trivedi, Ph.D., CISSP, Department of Mathematics,
Engineering and Computer Science, LaGuardia Community College, The City
University of New York (CUNY). ORCID: <https://orcid.org/0000-0001-6374-7249>.
Expanded from the author's blog post of June 22, 2026, with research and drafting
assistance from Claude (Anthropic). Product details were checked against vendor
documentation and independent leaderboards on December 23, 2026, and research
claims against the cited papers. The code was run, and its output is shown as
printed.
```

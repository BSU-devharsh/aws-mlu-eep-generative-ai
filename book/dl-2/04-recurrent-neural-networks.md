---
title: "Chapter 4: Recurrent Neural Networks"
---

(bk-dl2-rnn)=
# Chapter 4: Recurrent Neural Networks

The features of Chapters 2 and 3 describe a document as a bag of words or an average of word vectors, and both lose
word order. This chapter follows the course's two RNN lessons: how a recurrent neural network (RNN) carries a hidden
state from word to word, the input and output patterns it supports, why it struggles with long sequences, how gated
units help, and how the course builds a review sentiment model with frozen GloVe vectors in PyTorch. Module 1's
{doc}`../module-1/02-foundation-models-and-llms` explains why transformers later replaced RNNs and measures the
vanishing gradient; this chapter builds the RNN itself.

## Why it matters

RNNs were the standard model for text, speech, and time series before transformers, and they are still used where
memory and latency are tight. Their limits, slow sequential training and fading memory, are the problems that
attention and transformers solved, so they explain why the foundation models on Amazon Bedrock are built the way
they are.

## A recurrent unit and its hidden state

In a feed-forward network, the units of a hidden layer do not pass information to one another, so a sequence is
just a set of inputs. A recurrent unit adds a **hidden state** $H_t$ that it passes from one time step to the next. At
step $t$ it reads the current input $X_t$, such as one word's embedding, and the previous state $H_{t-1}$:

$$H_t = \phi(X_t W_{xh} + H_{t-1} W_{hh} + b_h), \qquad O_t = H_t W_{hq} + b_q,$$

where $\phi$ is an activation such as tanh. The same weights $W_{xh}$, $W_{hh}$, and $W_{hq}$ are used at every step,
the weight sharing across time of {doc}`../dl-1/03-architectures-and-weight-sharing`, so one network handles sequences
of any length. Layers can be **stacked** by feeding one RNN layer's outputs to the next as inputs.

The pieces combine in four patterns. **One to one** is an ordinary network. **One to many** produces a sequence from
one input, such as a caption for an image. **Many to one** reads a sequence and gives one answer, such as the
sentiment of a review. **Many to many** either reads the whole input before writing, the **encoder-decoder** used for
translation and question answering, or labels each token as it goes, as in part-of-speech tagging and named entity
recognition.

## Why plain RNNs struggle

Training unrolls the network over the sequence and backpropagates through every step, which is called
**backpropagation through time (BPTT)**. The gradient for an early word is a product of one factor per step, so over
long sequences it shrinks toward zero (**vanishing**) or grows without bound (**exploding**), and the network forgets
the start of the sequence; {ref}`Figure 1.11 <fig-bk-vanishing-gradients>` in Module 1 measures this. Each step also
needs the previous one, so the steps cannot run in parallel, and training and inference are slow.

**Gated units** learn what to keep and what to overwrite. The **long short-term memory (LSTM)** network of Hochreiter
and Schmidhuber ([1997](https://doi.org/10.1162/neco.1997.9.8.1735)) adds a separate **cell state** that is updated by
addition, with input and output gates; the forget gate that PyTorch's `nn.LSTM` also uses was added in 2000. The
**gated recurrent unit (GRU)** of Cho and colleagues
([2014](https://doi.org/10.3115/v1/D14-1179)) is a simpler design with a **reset gate** and an **update gate** and no
separate cell state. The course's notes call the LSTM *a more advanced GRU* with update and reset gates; the history
runs the other way, since the LSTM came 17 years before the GRU, and the gates differ: PyTorch's LSTM computes input,
forget, cell, and output gates, so it has four blocks of weights where a GRU has three
([PyTorch nn.LSTM](https://docs.pytorch.org/docs/2.16/generated/torch.nn.LSTM.html)).

## The course's sentiment model

The second RNN lesson and Lab 4 classify product reviews as positive or negative. The pipeline is:

1. **Explore and split.** Fill missing review text with *missing*, check the label balance, and hold out 10 percent
   for validation.
2. **Tokenize and build a vocabulary.** Keep words that appear at least twice (`min_freq=2`), so most misspellings
   drop out, and map unknown words to an `<unk>` index.
3. **Pad.** Turn each review into word indexes, keep the first 50, and fill shorter reviews from the left with a
   padding index, so every row has 50 columns.
4. **Embed with frozen GloVe.** Copy 300-dimensional GloVe vectors into an `nn.Embedding` layer and set
   `requires_grad = False`, so training leaves them unchanged.
5. **Recur and classify.** A two-layer `nn.RNN` with a hidden size of 128 reads the 50 vectors, and a linear layer
   turns the last time step's output into the prediction.

Four details in the course's material need care. The slides describe `GloVe(name="6B", dim=300)` as *6 billion word
vectors*; 6B is the number of tokens the vectors were trained on, and the vocabulary is 400,000 words
([GloVe project page](https://nlp.stanford.edu/projects/glove/)). The slides' code imports `torchtext`, whose
development has stopped; its 0.18 release of April 2024 is the last
([torchtext documentation](https://docs.pytorch.org/text/stable/)), which is why Lab 4 replaces it with a hand-built
tokenizer and vocabulary and loads GloVe through Gensim. In that replacement, the vocabulary's only special token is
`<unk>` at index 0, while padding fills rows with 1 and the embedding layer uses `padding_idx=1`, so the padding index
is also the first real word of the training text; adding `<pad>` as a second special token keeps index 1 for padding.
Finally, the slides' `self.embedding == nn.Embedding(...)` compares instead of assigning and `hidden-size` subtracts;
Lab 4's notebook has the correct `=` and `hidden_size`.

{ref}`Figure DL2.4 <fig-bk-dl2-rnn>` sets out the chapter in six steps. Steps 1 to 3 are the recurrent unit, word
order, and the input and output patterns, steps 4 and 5 are the training problems and gated units, and step 6 is the
course's model.

```{figure} ../_static/figures/bk_dl2_rnn.*
:name: fig-bk-dl2-rnn
:alt: Six numbered cards. Step 1, a recurrent unit takes the current input X t and the previous hidden state H t minus 1 and produces the output O t and the new hidden state H t, with the same weights at every step. Step 2, order matters, dog bites man and man bites dog have the same bag of words but different final RNN states. Step 3, inputs and outputs combine as one to many, many to one, or many to many, as in captioning, sentiment, translation, and tagging. Step 4, training runs backpropagation through time, and long sequences make gradients vanish or explode and make training slow and sequential. Step 5, gated units help, the LSTM of 1997 has input and output gates and a separate cell state, with a forget gate added in 2000, and the later GRU of 2014 has reset and update gates and no separate cell state. Step 6, the course's sentiment model pads reviews to 50 tokens, looks up frozen 300-dimensional GloVe vectors, runs a two-layer RNN with 88,064 weights, and classifies from the last time step.
:width: 95%
:align: center
:class: anim-fig

Figure DL2.4: Recurrent neural networks: one set of weights carried across time
```

The snippet below runs a tiny RNN cell on two sentences with the same words in a different order, counts the weights
of the course's two-layer RNN and of one GRU and one LSTM layer with PyTorch's layout of two bias vectors per block,
and rebuilds the lab's vocabulary on a toy text to show which token sits at the padding index. It uses NumPy only and
makes no AWS calls.

```python
# An RNN keeps word order that bag of words loses, the weight counts of the course's two-layer RNN and of GRU and
# LSTM layers, and a padding check for a hand-built vocabulary. NumPy only, no AWS calls.
from collections import Counter
import numpy as np

rng = np.random.default_rng(0)
vocab = {"dog": 0, "bites": 1, "man": 2}
E = rng.normal(size=(3, 4))                                   # a 4-number embedding per word
W_xh, W_hh, b = rng.normal(size=(4, 5)), rng.normal(size=(5, 5)) * 0.5, np.zeros(5)

def rnn(words):                                               # H_t = tanh(X_t W_xh + H_(t-1) W_hh + b)
    h = np.zeros(5)
    for w in words:
        h = np.tanh(E[vocab[w]] @ W_xh + h @ W_hh + b)        # the same weights at every time step
    return h

a, c = "dog bites man".split(), "man bites dog".split()
print("bag of words equal:", Counter(a) == Counter(c), "| final RNN states equal:", np.allclose(rnn(a), rnn(c)),
      "| distance", round(float(np.linalg.norm(rnn(a) - rnn(c))), 2))

def rnn_layer(i, h, blocks=1):                                # PyTorch keeps two bias vectors per block
    return blocks * (h * i + h * h + 2 * h)

rnn1, rnn2 = rnn_layer(300, 128), rnn_layer(128, 128)
print(f"nn.RNN(300, 128, num_layers=2): {rnn1:,} + {rnn2:,} = {rnn1 + rnn2:,} weights; Linear(128, 1): {128 + 1}")
print(f"frozen GloVe embedding for 26,300 words: {26300 * 300:,} weights")
print(f"one layer from 300 to 128: RNN {rnn_layer(300, 128):,}, GRU {rnn_layer(300, 128, 3):,}, "
      f"LSTM {rnn_layer(300, 128, 4):,}")

class Vocab:                                                  # the shape of the lab's vocabulary class
    def __init__(self, counter, min_freq=1, specials=()):
        self.itos = list(specials)
        self.itos += [t for t, f in counter.items() if f >= min_freq and t not in self.itos]
        self.stoi = {t: i for i, t in enumerate(self.itos)}

counter = Counter("happy to own it . happy with it".split())
for specials in (["<unk>"], ["<unk>", "<pad>"]):
    v = Vocab(counter, specials=specials)
    print(f"specials {specials}: index 1, the padding value, is {v.itos[1]!r}")
```

```text
bag of words equal: True | final RNN states equal: False | distance 2.39
nn.RNN(300, 128, num_layers=2): 55,040 + 33,024 = 88,064 weights; Linear(128, 1): 129
frozen GloVe embedding for 26,300 words: 7,890,000 weights
one layer from 300 to 128: RNN 55,040, GRU 165,120, LSTM 220,160
specials ['<unk>']: index 1, the padding value, is 'happy'
specials ['<unk>', '<pad>']: index 1, the padding value, is '<pad>'
```

The two sentences have identical bags of words, but the RNN ends in different states, because each word updates a
state that already holds the words before it. The course's model trains only 88,193 weights in its RNN and output
layers, while the 7,890,000 GloVe weights for its 26,300-word vocabulary stay frozen. A GRU layer of the same size has
three times the weights of a plain RNN layer and an LSTM four times, one block per gate or candidate. With only
`<unk>` reserved, index 1 belongs to *happy*, so every padded position would look like the word *happy*; reserving
`<pad>` fixes it.

### Check your understanding: what the hidden state does

Try this question before you open the answer. Why can an RNN tell *dog bites man* from *man bites dog* when a
bag-of-words model cannot?

- **A.** Its hidden state carries the earlier words, so a different order gives a different state
- **B.** Its vocabulary stores word pairs, so *dog bites* and *bites dog* are different entries
- **C.** Its input layer sorts the words by position before it counts how often each appears
- **D.** Its weights differ at every step, so each position in the sentence has its own layer

```{admonition} Answer
:class: dropdown
**A.** Each step combines the current word with a state that summarizes the words before it. Storing word pairs
describes a bigram bag of words, counting discards order however the words arrive, and an RNN shares one set of
weights across all steps.
```

### Check your understanding: LSTM and GRU

Try this question before you open the answer. Which statement about LSTMs and GRUs is correct?

- **A.** The GRU came first and has a separate cell state, which the simpler LSTM leaves out
- **B.** The LSTM and the GRU have the same gates, and the GRU stores them in lower precision
- **C.** The LSTM and the GRU both avoid gates, so their gradients vanish as fast as an RNN's
- **D.** The LSTM came first and has a separate cell state, which the simpler GRU leaves out

```{admonition} Answer
:class: dropdown
**D.** The LSTM dates from 1997 and the GRU from 2014. The GRU uses reset and update gates and no separate cell state,
so a PyTorch GRU layer has three weight blocks to an LSTM's four. Both were designed around gates to ease vanishing
gradients.
```

### Check your understanding: the padding index

Try this question before you open the answer. A hand-built vocabulary reserves only `<unk>` at index 0, and the model
pads sequences with index 1. What goes wrong?

- **A.** Index 1 is also a real word, so padded positions look like that word to the model
- **B.** Index 0 is read as the end of the text, so the model stops at each unknown word
- **C.** Index 1 is ignored by every embedding layer, so the first real word is never trained
- **D.** Index 0 can hold only one unknown word, so later unknown words raise an error

```{admonition} Answer
:class: dropdown
**A.** The padding index must not be a real token; reserve `<pad>` so that index 1 means padding only. An embedding
layer ignores an index only when you set `padding_idx`, index 0 has no special meaning to the model, and all unknown
words can share `<unk>`.
```

## Key takeaways

The points below summarize recurrent networks and the course's model.

- An **RNN** carries a **hidden state** from step to step with the same weights, so it keeps **word order** that bag
  of words loses.
- Patterns are **one to many**, **many to one**, and **many to many** (encoder-decoder or per-token tagging).
- **Backpropagation through time** suffers **vanishing and exploding gradients**, and the steps cannot run in
  parallel.
- The **LSTM** (1997) came before the **GRU** (2014); the LSTM has a separate cell state and four gate blocks in
  PyTorch, the GRU three.
- In the course's model, GloVe 6B means 6 billion training tokens, not vectors; `torchtext` is no longer developed;
  and a padding index must be reserved, not shared with a word.

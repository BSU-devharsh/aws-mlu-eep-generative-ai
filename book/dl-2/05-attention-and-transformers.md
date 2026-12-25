---
title: "Chapter 5: Attention and Transformers"
---

(bk-dl2-transformers)=
# Chapter 5: Attention and Transformers

This chapter follows the course's last text lesson from sequence-to-sequence RNNs to the transformer. It explains the
bottleneck of an encoder-decoder RNN, how attention removes it, how self-attention computes its weights, why a
transformer needs positional encodings, and how BERT and DistilBERT turn a pretrained transformer encoder into a
classifier, the model Lab 5 trains. Module 1's {doc}`../module-1/02-foundation-models-and-llms` covers the three
transformer families, why transformers replaced RNNs ({ref}`Figure 1.2 <fig-bk-transformer-vs-rnn>`), and a worked
attention calculation ({ref}`Figure 1.3 <fig-bk-ai-foundations>`); this chapter adds the steps between them and the
course's corrections.

## Why it matters

Every text model on Amazon Bedrock is a transformer. Knowing what attention computes explains their strengths, such as
linking a pronoun to a noun many words back, and their costs, such as attention scores that grow with the square of
the input length. BERT-style encoders are still the usual choice for classification and for the embedding models
behind semantic search.

## Sequence to sequence and the bottleneck

A **sequence-to-sequence (seq2seq)** model maps an input sequence to an output sequence whose length can differ, as in
translation, summarization, and speech recognition. The classic design is an **encoder-decoder** pair of RNNs: the
encoder reads the input and hands its final hidden state, the **context vector**, to the decoder, which writes the
output one token at a time. Everything the decoder knows about the input must fit in that one fixed-length vector,
which becomes a **bottleneck** for long sentences. RNNs add their own problems, covered in {doc}`04-recurrent-neural-networks`:
fading memory and steps that cannot run in parallel.

## Attention

Bahdanau, Cho, and Bengio proposed letting the decoder search the input instead
([Bahdanau and colleagues, 2014](https://arxiv.org/abs/1409.0473)). At each output step, an alignment model scores how
well each encoder state matches the decoder's current state, a softmax turns the scores into weights that sum to 1,
and the weighted sum of encoder states becomes the context for that step. The decoder can now look directly at any
input position, early words get weights as easily as late ones, and the weights show what the model attended to,
which gives some interpretability.

**Self-attention** applies the same idea within one sequence. Each token's embedding is projected into a **query**
$q$, a **key** $k$, and a **value** $v$. A token's query is compared with every key by a dot product, divided by
$\sqrt{d_k}$ so the scores do not grow with the key size, and passed through a softmax; the output is the weighted sum
of the values:

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V.$$

**Multi-head attention** runs several of these in parallel on smaller projections, so different heads can track
different relations, and concatenates their outputs.

## Transformers and positional encodings

The **transformer** of Vaswani and colleagues builds an encoder-decoder from stacked self-attention and feed-forward
layers, with no recurrence ([Vaswani and colleagues, 2017](https://arxiv.org/abs/1706.03762)). Without recurrence,
attention has no idea of order: shuffling the input tokens only shuffles the outputs. The paper therefore *adds*
**positional encodings**, sine and cosine waves of different frequencies, to the input embeddings, and gives them the
same dimension as the embeddings so the two can be summed. The course's slide says the encoding is *concatenated* to
the inputs; the paper adds it, which keeps the model width unchanged. In the decoder, a mask stops each position from
attending to later ones, so generation stays left to right.

## BERT, DistilBERT, and Lab 5

**BERT** (Bidirectional Encoder Representations from Transformers) keeps only the encoder and pretrains it on
unlabeled text with two tasks: a **masked language model**, which hides some tokens and predicts them from both
sides, and next sentence prediction ([Devlin and colleagues, 2019](https://aclanthology.org/N19-1423/)). The
pretrained encoder can then be fine-tuned for a task with one extra output layer. **DistilBERT** compresses BERT by
**knowledge distillation**, training a smaller student to match BERT's outputs; it is 40 percent smaller and 60 percent
faster and keeps 97 percent of BERT's language understanding on the paper's benchmarks
([Sanh and colleagues, 2019](https://arxiv.org/abs/1910.01108)).

Lab 5 classifies the same product reviews as the RNN lab with `distilbert-base-uncased`. It takes the first 2,000
reviews, tokenizes them with truncation and padding, and loads `DistilBertForSequenceClassification` with two labels.
It then freezes every parameter whose name does not contain *classifier* and trains for three epochs with AdamW. That
match keeps two layers trainable, `pre_classifier` and `classifier`, so the encoder serves as a fixed feature extractor
and only about 592,000 weights learn; full fine-tuning would update all of them. The lab's requirements ask for
`transformers>=4.48.0`. Version 5 of the library, the first major release in five years, now supports PyTorch only and
changed some APIs ([Hugging Face, Transformers v5](https://huggingface.co/blog/transformers-v5)), so pin a 4.x release
if the notebook fails under 5.x. The cheaper ways to adapt a large model, such as LoRA, are in
{doc}`../module-1/02-foundation-models-and-llms`.

{ref}`Figure DL2.5 <fig-bk-dl2-transformer>` follows the chapter in six steps. Steps 1 and 2 are seq2seq and its
bottleneck, steps 3 to 5 are attention, self-attention, and positions, and step 6 is BERT and Lab 5.

```{figure} ../_static/figures/bk_dl2_transformer.*
:name: fig-bk-dl2-transformer
:alt: Six numbered cards. Step 1, sequence to sequence models map an input sequence to an output sequence of another length, as in translation and summarization. Step 2, an RNN encoder squeezes the input into one fixed-length context vector, a bottleneck for long sentences. Step 3, attention, from Bahdanau, Cho, and Bengio in 2014, lets the decoder weigh every encoder state at each output step. Step 4, self-attention turns each token into a query, key, and value, scores every pair by the dot product divided by the square root of the key size, and mixes the values with softmax weights. Step 5, attention alone ignores order, shuffling the tokens only shuffles the outputs, so the 2017 transformer adds positional encodings to the embeddings, keeping the width, rather than concatenating them. Step 6, BERT is an encoder-only transformer pretrained by masking words, and Lab 5 fine-tunes DistilBERT, 40 percent smaller and 60 percent faster, training 592,130 classifier weights while the encoder stays frozen.
:width: 95%
:align: center
:class: anim-fig

Figure DL2.5: From encoder-decoder RNNs to attention and transformers
```

The snippet below computes scaled dot-product self-attention for five random token vectors, shuffles the tokens with
and without sinusoidal positional encodings, compares the width after adding and concatenating the encodings, and
counts the weights Lab 5 trains. It uses NumPy only and makes no AWS calls.

```python
# Scaled dot-product self-attention, why it needs positional encodings, added rather than concatenated,
# and the weights Lab 5 trains when it freezes DistilBERT. NumPy only, no AWS calls.
import numpy as np

rng = np.random.default_rng(1)
n, d = 5, 8                                                   # 5 tokens, model width 8
X = rng.normal(size=(n, d))
Wq, Wk, Wv = (rng.normal(size=(d, d)) / np.sqrt(d) for _ in range(3))

def self_attention(X):
    Q, K, V = X @ Wq, X @ Wk, X @ Wv
    scores = Q @ K.T / np.sqrt(d)                             # every token scores every token
    w = np.exp(scores - scores.max(axis=1, keepdims=True))
    w /= w.sum(axis=1, keepdims=True)                         # softmax: each row sums to 1
    return w @ V, w

def positions(n, d):                                          # sinusoidal encodings from the 2017 paper
    pos, i = np.arange(n)[:, None], np.arange(0, d, 2)[None, :]
    pe = np.zeros((n, d))
    pe[:, 0::2], pe[:, 1::2] = np.sin(pos / 10000 ** (i / d)), np.cos(pos / 10000 ** (i / d))
    return pe

out, w = self_attention(X)
print("attention weights", w.shape, "rows sum to 1:", np.allclose(w.sum(axis=1), 1))
perm = [4, 2, 0, 3, 1]                                        # shuffle the word order
print("without positions, shuffled input gives shuffled output:",
      np.allclose(self_attention(X[perm])[0], out[perm]))
P = positions(n, d)
out_p = self_attention(X + P)[0]
print("with positions added, the same shuffle changes the result:",
      not np.allclose(self_attention(X[perm] + P)[0], out_p[perm]))
print("width after adding:", (X + P).shape[1], "| after concatenating:", np.hstack([X, P]).shape[1])

dim, labels = 768, 2                                          # DistilBERT width; pre_classifier and classifier layers
print(f"Lab 5 trains pre_classifier {dim * dim + dim:,} + classifier {dim * labels + labels:,} = "
      f"{dim * dim + dim + dim * labels + labels:,} weights; 12 heads of {dim // 12} dimensions each")
```

```text
attention weights (5, 5) rows sum to 1: True
without positions, shuffled input gives shuffled output: True
with positions added, the same shuffle changes the result: True
width after adding: 8 | after concatenating: 16
Lab 5 trains pre_classifier 590,592 + classifier 1,538 = 592,130 weights; 12 heads of 64 dimensions each
```

Each row of the 5 by 5 weight matrix sums to 1, so every output is a mixture of all five values. Without positions,
shuffling the words only reorders the outputs, so the model cannot tell one order from another; once the encodings are
added, the same words in a new order give new outputs. Adding keeps the width at 8, where concatenating would double it
to 16 and change every layer after it. Lab 5 trains 592,130 weights in its two classifier layers, while DistilBERT's
encoder, with 12 attention heads of 64 dimensions per layer, stays frozen.

### Check your understanding: the encoder-decoder bottleneck

Try this question before you open the answer. What problem did attention solve for RNN encoder-decoders?

- **A.** The decoder had to wait for the whole vocabulary to load before each output step
- **B.** The encoder had to read the input in both directions, which doubled its weights
- **C.** The encoder had to be trained on its own before the decoder could be added to it
- **D.** The decoder had to work from one fixed-length vector for any input

```{admonition} Answer
:class: dropdown
**D.** Attention lets the decoder look back at all encoder states with learned weights, so long inputs are no longer
squeezed into one vector. It does not change the vocabulary, bidirectional encoders are a separate choice, and encoder
and decoder were already trained together.
```

### Check your understanding: positional encodings

Try this question before you open the answer. Why does the transformer need positional encodings, and how does the
2017 paper combine them with the embeddings?

- **A.** Self-attention ignores word order by itself; the encodings are concatenated to the embeddings
- **B.** Self-attention ignores word order by itself; the encodings are added to the embeddings
- **C.** Self-attention reads only nearby words; the encodings are multiplied with the embeddings
- **D.** Self-attention sees future words by default; the encodings replace those embeddings

```{admonition} Answer
:class: dropdown
**B.** Shuffling the inputs of plain self-attention only shuffles its outputs, so position must be injected, and the
paper sums encodings of the same width with the embeddings rather than concatenating them. Self-attention can reach
any position, and hiding future words is the job of a separate mask in the decoder.
```

### Check your understanding: what Lab 5 trains

Try this question before you open the answer. A script that fine-tunes DistilBERT for sentiment freezes every
parameter whose name does not contain *classifier*. What does training update?

- **A.** The `pre_classifier` and `classifier` layers on top, about 592,000 weights
- **B.** The last transformer block and the `classifier` layer, about 7 million weights
- **C.** The token embeddings and the `classifier` layer, about 23 million weights
- **D.** The `classifier` output layer alone, which holds about 1,500 weights

```{admonition} Answer
:class: dropdown
**A.** Both classifier layers contain the word in their names, so both stay trainable, and the frozen encoder acts as
a fixed feature extractor. The transformer blocks and the embeddings do not match the name. The output layer alone
would be about 1,500 weights, but `pre_classifier` matches too and holds most of the total.
```

## Key takeaways

The points below summarize attention and transformers.

- An RNN **encoder-decoder** passes one fixed-length **context vector**, a bottleneck for long inputs.
- **Attention** (Bahdanau and colleagues, 2014) lets the decoder weigh every encoder state at each step.
- **Self-attention** computes softmax of $QK^\top/\sqrt{d_k}$ times $V$; **multi-head** attention runs several in
  parallel.
- Self-attention ignores order, so the **transformer** (2017) **adds** positional encodings to the embeddings; it does
  not concatenate them.
- **BERT** pretrains a transformer encoder with masked words; **DistilBERT** is 40 percent smaller and 60 percent
  faster, and Lab 5 trains only its classifier layers on top of the frozen encoder.

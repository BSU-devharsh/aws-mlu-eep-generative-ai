---
title: "Chapter 3: Word Embeddings"
---

(bk-dl2-embeddings)=
# Chapter 3: Word Embeddings

The counts of Chapter 2 treat every word as its own dimension, so *car* and *automobile* look as unrelated as *car*
and *banana*. This chapter follows the course from hand-built word relations in WordNet to learned **word
embeddings**: dense vectors in which words with similar meanings sit close together. It covers word2vec, GloVe, and
fastText, how each is trained, and what none of them can do. The primer's
{doc}`../primer/tokens-and-embeddings` covers cosine similarity and the sentence embeddings that Amazon Bedrock
returns; this chapter explains where word embeddings came from.

## Why it matters

Embeddings are the input layer of every language model in this book, and the vectors behind semantic search and
retrieval-augmented generation. The ideas here, learning meaning from the words around a word, sampling negatives,
and splitting rare words into pieces, carry straight into the transformers of the coming chapters and into the
subword tokenizers of Bedrock's models.

## From one-hot vectors and WordNet to dense vectors

A **one-hot vector** has a single 1 at the word's position in the vocabulary and 0 elsewhere, so it is as long as the
vocabulary and every pair of words has a cosine similarity of 0. One earlier answer was to write meaning down by hand.
**WordNet**, begun in 1985 at Princeton University's Cognitive Science Laboratory, is a lexical database of English
that groups words into sets of synonyms (**synsets**) and links them by relations such as *is a kind of* (hypernyms
and hyponyms) and *is a part of* (meronyms); wordnets for many other languages have since been linked to it
([Open Multilingual Wordnet](https://blogs.ntu.edu.sg/dh/?p=488)). The course lists its limits: it misses shades of
meaning (*proficient* is not always *good*), it trails new words and new senses, it has no phrases, its verbs and
adjectives are less structured than its nouns, and its similarity scores do not always match usage.

Learned embeddings rest on one idea: **words that appear in similar contexts have similar meanings**. Count which
words appear near which, compress those counts into a few hundred dimensions, and words such as *king* and *queen*,
which share neighbors such as *rules* and *kingdom*, end up close together. The values in each dimension are not
designed; they are learned from the corpus.

## word2vec: learning by prediction

**word2vec**, from Mikolov and colleagues at Google in 2013, learns vectors by prediction with a shallow network
([Mikolov and colleagues, 2013a](https://arxiv.org/abs/1301.3781)). It has two architectures. **Skip-gram** predicts
the context words around a center word, and the **continuous bag of words (CBOW)** predicts the center word from its
context. Training starts from random vectors, for example of 300 dimensions, and slides a window over the corpus:
each center word and a word inside its window form a positive pair.

Scoring every word in the vocabulary at every step is too slow, so a follow-up paper replaced the full output layer
with **negative sampling**: for each positive pair, draw $k$ random words as negatives and train the model to tell the
true pair from the random ones ([Mikolov and colleagues, 2013b](https://arxiv.org/abs/1310.4546)). The paper found
that $k$ from 5 to 20 suits small datasets and 2 to 5 is enough for large ones. It draws negatives from the unigram
distribution raised to the 3/4 power, which gives rarer words more chances than their raw counts would, and it
discards very frequent words such as *the* during training with a probability that grows with their frequency.

## GloVe: learning from global counts

**GloVe** (Global Vectors), from Pennington, Socher, and Manning at Stanford in 2014, starts from a word-by-word
**co-occurrence matrix** $X$ counted over the whole corpus
([Pennington and colleagues, 2014](https://aclanthology.org/D14-1162/)). It fits vectors $w_i$ and $\tilde w_j$ and
biases so that $w_i^\top \tilde w_j + b_i + \tilde b_j$ approaches $\log X_{ij}$, minimizing a weighted sum of
squared errors. The weight is

$$f(x) = \begin{cases} (x / x_{\max})^{\alpha} & x < x_{\max} \\ 1 & \text{otherwise,} \end{cases}$$

with $x_{\max} = 100$ and $\alpha = 3/4$ in the paper's experiments, and the model is trained with AdaGrad. Three
points in the course's notes need correcting against the paper. The paper describes GloVe as a log-bilinear
regression model, not a neural network. The weight is $f(X_{ij})$ above, not a ratio of counts raised to 0.75, and it
gives *rare* co-occurrences *less* weight, because they are noisy, while capping frequent ones at 1 so they do not
dominate; the course's summary slide gets this right, but its notes say the opposite. And GloVe does not factorize the
matrix with singular value decomposition (SVD); it fits the weighted loss by gradient-based optimization.

Stanford distributes pretrained GloVe vectors, among them a set trained on Wikipedia 2014 and Gigaword 5 with 6 billion
tokens, a 400,000-word uncased vocabulary, and 50, 100, 200, and 300 dimensions
([GloVe project page](https://nlp.stanford.edu/projects/glove/)). Lab 3 loads the 50-dimensional version of these
vectors through Gensim, and the RNN lab of the next part loads the 300-dimensional one.

## fastText: words as bags of character n-grams

word2vec and GloVe give every word its own vector, so *dog*, *dogs*, and *dogcatcher* share nothing, and a word not
seen in training, an **out-of-vocabulary (OOV)** word, has no vector at all. **fastText**, from Bojanowski, Grave,
Joulin, and Mikolov at Facebook AI Research, extends skip-gram by representing each word as a bag of **character
n-grams** and summing their vectors ([Bojanowski and colleagues, 2017](https://aclanthology.org/Q17-1010/)). With
boundary markers and $n = 3$, *where* becomes *<wh*, *whe*, *her*, *ere*, and *re>*, plus the whole word. A new word
gets a vector from pieces it shares with known words, which helps with rare words, long compounds, and languages with
rich morphology.

## What word embeddings cannot do

These embeddings are **static**: each word has one vector whatever its context, so *bank* means the same in *river
bank* and *bank loan*. They also inherit the associations of their training text, including social biases, a
problem ML Module 3 measures in {doc}`../ml-3/02-fair-design-and-data-bias`. **Contextual embeddings** from
transformers, such as BERT, give each occurrence of a word its own vector based on the sentence around it; they
arrive with the transformer chapter of this module. The sentence embeddings that Amazon Titan Text Embeddings returns
in the primer are likewise computed from the whole input text, not looked up word by word.

{ref}`Figure DL2.3 <fig-bk-dl2-embeddings>` sets out the chapter in six steps. Steps 1 and 2 are the representations
that came before, step 3 is the distributional idea, and steps 4 to 6 are word2vec, GloVe, and fastText.

```{figure} ../_static/figures/bk_dl2_embeddings.*
:name: fig-bk-dl2-embeddings
:alt: Six numbered cards. Step 1, WordNet, a hand-built English lexical database, links words by synonym and other relations but misses new words, phrases, and shades of meaning. Step 2, one-hot vectors give every pair of words a cosine similarity of 0, so king and queen look unrelated. Step 3, the distributional idea, words that appear in similar contexts have similar meanings, and in a toy corpus count-based vectors give king and queen a cosine of 0.98 and king and mouse 0.05. Step 4, word2vec, from Mikolov and colleagues in 2013, learns vectors by predicting, skip-gram predicts context words from a center word, CBOW predicts the center word from its context, and negative sampling contrasts true pairs with random ones. Step 5, GloVe, from Pennington, Socher, and Manning in 2014, fits a weighted least-squares model to global co-occurrence counts. Step 6, fastText, from Bojanowski and colleagues, builds a word from character n-grams, so an unseen word such as walked shares pieces with walks.
:width: 95%
:align: center
:class: anim-fig

Figure DL2.3: Word embeddings: dense vectors that place similar words close together
```

The snippet below builds count-based vectors for a toy corpus of 11 sentences: it counts neighbors within two words,
converts the counts to positive pointwise mutual information, and compresses them to six dimensions with SVD. This is
the older count-and-factorize route that GloVe improves on, chosen here because it runs in a few lines. The snippet
then compares one-hot and dense cosines, finds nearest neighbors, shows the character 3-grams that an unseen word
shares with a known one, and shows how the 3/4 power changes word2vec's negative-sampling odds. It uses NumPy only
and makes no AWS calls.

```python
# Count-based word vectors from co-occurrence in a toy corpus, cosine similarity, fastText-style character
# n-grams for a word never seen in training, and word2vec's negative-sampling odds. NumPy only, no AWS calls.
import numpy as np

corpus = """the king rules the kingdom . the queen rules the kingdom . the king is a man . the queen is a woman .
the prince is a young man . the princess is a young woman . a man walks the dog . a woman walks the dog .
the dog chases the cat . the cat chases the mouse . the kingdom has a king and a queen .""".split()
vocab = sorted(set(corpus) - {"."})
idx = {w: i for i, w in enumerate(vocab)}
C = np.zeros((len(vocab), len(vocab)))
for i, w in enumerate(corpus):                              # count neighbors within 2 words, inside a sentence
    if w == ".": continue
    for j in range(max(0, i - 2), min(len(corpus), i + 3)):
        if j != i and corpus[j] != ".":
            C[idx[w], idx[corpus[j]]] += 1
P = C / C.sum()
ppmi = np.maximum(np.log(P / (P.sum(1, keepdims=True) @ P.sum(0, keepdims=True)) + 1e-12), 0)
U, S, _ = np.linalg.svd(ppmi)
vec = U[:, :6] * S[:6]                                      # 6-dimensional dense vectors
unit = vec / np.linalg.norm(vec, axis=1, keepdims=True)
cos = lambda a, b: float(unit[idx[a]] @ unit[idx[b]])

onehot = np.eye(len(vocab))
print("one-hot cosine(king, queen):", onehot[idx["king"]] @ onehot[idx["queen"]])
print(f"dense cosine: king-queen {cos('king', 'queen'):.2f}, king-mouse {cos('king', 'mouse'):.2f}, "
      f"man-woman {cos('man', 'woman'):.2f}")
nearest = lambda w: [v for v in sorted(vocab, key=lambda v: -cos(w, v)) if v != w][:3]
print("nearest to cat:", nearest("cat"), "| nearest to prince:", nearest("prince"))

grams = lambda w, n=3: {f"<{w}>"[i:i + n] for i in range(len(w) + 2 - n + 1)}
seen, unseen = grams("walks"), grams("walked")
print("shared character 3-grams of walks and the unseen walked:", sorted(seen & unseen))

counts = {"the": 1000, "cat": 10, "zebra": 1}               # word2vec draws negatives from counts ** 0.75
for power in (1.0, 0.75):
    p = np.array(list(counts.values()), dtype=float) ** power
    print(f"negative-sample odds with power {power}:", {w: float(round(v, 4)) for w, v in zip(counts, p / p.sum())})
```

```text
one-hot cosine(king, queen): 0.0
dense cosine: king-queen 0.98, king-mouse 0.05, man-woman 0.99
nearest to cat: ['mouse', 'dog', 'the'] | nearest to prince: ['princess', 'young', 'walks']
shared character 3-grams of walks and the unseen walked: ['<wa', 'alk', 'wal']
negative-sample odds with power 1.0: {'the': 0.9891, 'cat': 0.0099, 'zebra': 0.001}
negative-sample odds with power 0.75: {'the': 0.9641, 'cat': 0.0305, 'zebra': 0.0054}
```

One-hot vectors call *king* and *queen* unrelated, while six learned dimensions put them at a cosine of 0.98 and
*king* and *mouse* at 0.05, because *king* and *queen* share their neighbors. The nearest neighbors of *cat* are the
other animals, and of *prince*, *princess*. The unseen *walked* shares three character 3-grams with *walks*, which is
how fastText builds it a vector. Raising counts to the 3/4 power triples the odds of drawing *cat* and more than
quintuples those of *zebra* as a negative. On a corpus this small, the neighbor lists also pick up chance words such
as *the* and *walks*; real embeddings train on billions of tokens.

### Check your understanding: what one-hot vectors miss

Try this question before you open the answer. Why can a model not learn that *car* and *automobile* are similar from
their one-hot vectors alone?

- **A.** One-hot vectors are assigned at random each time training starts
- **B.** Any two different one-hot vectors have a cosine similarity of 0
- **C.** One-hot vectors are too short to hold more than one meaning
- **D.** Any two synonyms receive the same one-hot vector in a vocabulary

```{admonition} Answer
:class: dropdown
**B.** Each one-hot vector has its single 1 in a different position, so all pairs are orthogonal and *car* is as far
from *automobile* as from *banana*. The vectors are fixed by vocabulary position, they are as long as the vocabulary,
and synonyms get separate positions.
```

### Check your understanding: skip-gram and CBOW

Try this question before you open the answer. In the window *the queen rules the kingdom*, with *rules* as the center
word, what does each word2vec architecture predict?

- **A.** Skip-gram predicts the context from *rules*; CBOW predicts *rules* from the context
- **B.** Skip-gram predicts *rules* from the context; CBOW predicts the context from *rules*
- **C.** Skip-gram predicts the word after *rules*; CBOW predicts the word before *rules*
- **D.** Skip-gram predicts a masked word at random; CBOW predicts the order of the words

```{admonition} Answer
:class: dropdown
**A.** Skip-gram goes from the center word to its context, here *the*, *queen*, *the*, and *kingdom*, and CBOW goes
from the context to the center word. Predicting only the next word is a language model's task, and masking words at
random is how BERT is trained.
```

### Check your understanding: GloVe's weighting

Try this question before you open the answer. What does GloVe's weighting function $f(X_{ij})$ do?

- **A.** It gives rare, informative co-occurrences the most weight and frequent ones none
- **B.** It gives rare, noisy co-occurrences less weight and caps frequent ones at 1
- **C.** It gives every co-occurrence the same weight after removing the stop words
- **D.** It gives each dimension of the vector its own weight and drops the smallest

```{admonition} Answer
:class: dropdown
**B.** $f$ rises with the count up to $x_{\max}$ and then stays at 1, so rare pairs count for little and very frequent
pairs cannot dominate. The function does not favor rare pairs, treat all pairs alike, or act on vector dimensions,
which are a separate choice.
```

### Check your understanding: out-of-vocabulary words

Try this question before you open the answer. A product review contains *unboxable*, a word not in the training
corpus. Which embedding method can still give it a vector?

- **A.** word2vec, which averages the vectors of the words around it
- **B.** GloVe, which falls back on the co-occurrence counts of similar words
- **C.** fastText, which builds a word's vector from its character n-grams
- **D.** One-hot encoding, which adds a new position for each unseen word

```{admonition} Answer
:class: dropdown
**C.** fastText sums the vectors of pieces such as *unb*, *box*, and *ble* that appear in other words. word2vec and
GloVe have a vector only for words in their training vocabulary, and a new one-hot position would change the input
size and carry no meaning.
```

## Key takeaways

The points below summarize where word embeddings came from and what they do.

- **One-hot** vectors make every pair of words equally unrelated; **WordNet** writes relations down by hand but trails
  new words, phrases, and nuance.
- Embeddings rest on the **distributional** idea: words in similar contexts get similar dense vectors.
- **word2vec** (2013) learns by prediction with **skip-gram** or **CBOW**, made fast by **negative sampling** from
  counts raised to the 3/4 power.
- **GloVe** (2014) fits a weighted least-squares model to global co-occurrence counts; its weight lowers rare counts
  and caps frequent ones, and it is neither a neural network nor an SVD.
- **fastText** builds words from **character n-grams**, so it handles rare and unseen words; all three give **static**
  vectors, which transformers replace with contextual ones.

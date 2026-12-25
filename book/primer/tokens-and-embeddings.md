---
title: "Tokens and Embeddings"
---

# Tokens and Embeddings

Two concepts underpin almost everything in this book: **tokens** (how models read
and write) and **embeddings** (how models represent meaning as numbers). They are
worth understanding in their own right because they explain context limits,
billing, semantic search, and retrieval-augmented generation. This chapter
explains both in detail with worked examples, visualizations, and runnable Python.

```{admonition} Where these appear elsewhere
:class: note
Tokens are introduced in {doc}`../module-1/02-foundation-models-and-llms` (the
context window) and {doc}`../module-1/03-prompt-engineering` (cost). Embeddings
power {doc}`../module-3/03-retrieval-augmented-generation`. This chapter is the
deep dive that both chapters point back to.
```

## Part 1: Tokens

A model never sees words or characters directly. It reads tokens, and this part explains what they are, how text is split into them, and why the count matters for cost and context.

### What is a token?

A **token** is the unit of text a language model actually processes. It is usually
not a whole word and not a single character, but a chunk somewhere in between, a
common word, a word-piece, a punctuation mark, or a space. Models convert text to
tokens (and back) with a **tokenizer**.

A practical rule of thumb for English: **one token is about four characters, and
100 tokens is about 75 words.** Numbers, code, and other languages tokenize
differently, so always measure rather than guess for anything important.

### How tokenization works

Modern LLMs use **subword tokenization** (commonly **Byte-Pair Encoding**, BPE).
The tokenizer starts from characters and merges the most frequent pairs into
larger units, so frequent words become single tokens while rare words split into
pieces. This keeps the vocabulary a fixed, manageable size while still being able
to represent any string.

```{admonition} Worked example: splitting a sentence
:class: note
The sentence **"Tokenization isn't magic."** might tokenize as:

    ["Token", "ization", " isn", "'t", " magic", "."]

Notice: a common word like "magic" is one token (with its leading space), an
unusual boundary like "isn't" splits into `" isn"` + `"'t"`, and the rarer word
"Tokenization" splits into `"Token"` + `"ization"`. That is six tokens for three
words, a reminder that tokens are not words.
```

### Visualizing a tokenized sentence

A simple way to see tokenization is to print each token with its boundary marked.
This snippet uses OpenAI's `tiktoken`, but every provider ships an equivalent.

```python
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")   # a common BPE vocabulary
text = "Tokenization isn't magic."

ids = enc.encode(text)
tokens = [enc.decode([i]) for i in ids]

print(f"{len(text)} characters -> {len(ids)} tokens")
for tok, i in zip(tokens, ids):
    # show whitespace explicitly so boundaries are visible
    print(f"  {repr(tok):<14} id={i}")
```

To *visualize* token counts across several strings (useful for spotting why some
prompts cost more), plot characters versus tokens:

```python
import matplotlib.pyplot as plt
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")
samples = [
    "Hello world",
    "Amazon Bedrock",
    "antidisestablishmentarianism",
    "def add(a, b): return a + b",
    "Привет мир",  # non-English uses more tokens
]
chars  = [len(s) for s in samples]
tokens = [len(enc.encode(s)) for s in samples]

plt.figure(figsize=(7, 4))
plt.barh(range(len(samples)), tokens)
plt.yticks(range(len(samples)), samples)
plt.xlabel("Token count")
plt.title("Tokens per string (rare words and non-English cost more)")
plt.tight_layout(); plt.show()
```

### Why tokens matter

Tokens explain three things you meet every day: how much a model can read at once, what a request costs and how fast it returns, and some of the odd mistakes models make.

- **Context window.** A model's limit (for example, hundreds of thousands of
  tokens) is measured in tokens, not words or characters. Input that exceeds it is
  truncated or must be chunked, the motivation for retrieval-augmented generation.
- **Cost and latency.** APIs bill per token (input plus output), so shorter prompts
  and capped responses cost less and return faster. Counting tokens before sending
  is the simplest cost control.
- **Behavior.** Because models think in tokens, odd tokenization explains quirks
  like miscounting letters in a word or mishandling rare strings.

```python
# A tiny, dependency-light cost estimate.
def estimate_cost(prompt_tokens, completion_tokens,
                  in_rate_per_1k=0.0008, out_rate_per_1k=0.0032):
    return (prompt_tokens/1000*in_rate_per_1k +
            completion_tokens/1000*out_rate_per_1k)

print(f"${estimate_cost(1200, 400):.4f} for a 1200-in / 400-out call")
```

(bk-classic-text)=
### Before embeddings: cleaning text and counting words

LLM tokenizers keep every word, split into subword pieces, and the model works out what they mean. Classical machine
learning took a shorter path: it cleaned the text, kept whole words, and counted them. These counts are still strong
baselines for search and classification, and they show what embeddings improve on. Exploring data and engineering
features are in {doc}`../ml-2/01-exploratory-data-analysis` and {doc}`../ml-2/02-feature-engineering`, and the
classical workflow and regression are in {ref}`bk-classic-ml`.

#### Cleaning text

Before text becomes features in a classical pipeline it is **cleaned and tokenized**. A typical pipeline
lowercases, removes punctuation and stop words, and reduces words to a base form.

```python
import re, nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
nltk.download("stopwords"); nltk.download("wordnet")

stops = set(stopwords.words("english"))
lem = WordNetLemmatizer()

def clean(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)          # keep letters only
    tokens = text.split()
    tokens = [lem.lemmatize(t) for t in tokens if t not in stops and len(t) > 2]
    return tokens

print(clean("The runners were running quickly!"))
# -> ['runner', 'running', 'quickly']   (stop words removed, lemmatized)
```

- **Tokenization** splits text into units: whole words here, and the subword tokens of Part 1 for LLMs.
- **Stop-word removal** drops uninformative words such as *the* and *is*.
- **Stemming and lemmatization** collapse word variants, such as *running* and *run*, so the
  model sees them as one feature. WordNet's lemmatizer treats every word as a noun unless you pass a part of
  speech, which is why *running* survives in the output above; `lem.lemmatize("running", pos="v")` returns *run*.

#### Bag-of-words and TF-IDF

The classic way to turn cleaned text into numbers is **bag-of-words (BoW)**: build
a vocabulary of all words, then represent each document by how often each word
appears, order is ignored.

```python
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

docs = ["the cat sat", "the dog sat", "the cat ran"]

bow = CountVectorizer()
X_bow = bow.fit_transform(docs)          # sparse counts
print(bow.get_feature_names_out())       # ['cat' 'dog' 'ran' 'sat' 'the']
print(X_bow.toarray())                   # one row per document

# TF-IDF down-weights words common to every document, such as the
tfidf = TfidfVectorizer()
X_tfidf = tfidf.fit_transform(docs)
```

**TF-IDF** (term frequency-inverse document frequency) improves on raw counts by
scaling down words that appear in many documents and up words that are distinctive.

```{admonition} Worked numerical example: TF-IDF by hand
:class: note
Take the three documents above and the textbook formula
$\text{tfidf}(t,d) = \text{tf}(t,d)\times \log_{10}\!\frac{N}{\text{df}(t)}$,
with $N=3$ documents and $\text{tf}=1$ for a word present once.

First the **document frequencies** and **IDF** for each vocabulary word, in {ref}`Table P.16 <tbl-p-idf>`:

```{table} Table P.16: Document frequency and IDF for each vocabulary word
:name: tbl-p-idf

| term | df (docs with term) | IDF = log10(3/df) |
| --- | --- | --- |
| the | 3 | log10(1) = **0.000** |
| cat | 2 | log10(1.5) = **0.176** |
| sat | 2 | log10(1.5) = **0.176** |
| dog | 1 | log10(3) = **0.477** |
| ran | 1 | log10(3) = **0.477** |
```

Now the TF-IDF weights for document d1, *the cat sat*, in {ref}`Table P.17 <tbl-p-tfidf>`:

```{table} Table P.17: TF-IDF weights for document d1
:name: tbl-p-tfidf

| term | tf | IDF | tf-idf |
| --- | --- | --- | --- |
| the | 1 | 0.000 | **0.000** |
| cat | 1 | 0.176 | **0.176** |
| sat | 1 | 0.176 | **0.176** |
```

The word *the* gets weight **0** because it appears in every document (it carries no
distinguishing signal), while rarer words like *dog* or *ran* would score highest.
That is exactly the behavior TF-IDF is designed for. (Note: scikit-learn's
`TfidfVectorizer` uses a smoothed IDF, $\ln\frac{1+N}{1+\text{df}}+1$, and then
L2-normalizes each row, so its numbers differ slightly but rank terms the same way.)
```

```{admonition} From bag-of-words to embeddings
:class: tip
BoW and TF-IDF are **sparse** and ignore meaning: *car* and *automobile* are
unrelated dimensions. **Embeddings**, in Part 2 below, fix
this by mapping words to **dense** vectors where similar meanings sit close
together. BoW is the historical stepping stone to the embeddings that power modern
generative AI and RAG.
```

#### Check your understanding: a weight of zero

Try this question before you open the answer. Three documents all contain the word *the*. TF-IDF is computed with
$\text{IDF} = \log_{10}(N/\text{df})$. Why does *the* get a weight of zero?

- **A.** It is a stop word, so TF-IDF removes it before the weights are computed
- **B.** It appears once in each document, so its term frequency rounds to zero
- **C.** It is the shortest word, so the weight is scaled down by its length
- **D.** It appears in all three documents, so its IDF is the logarithm of 1

```{admonition} Answer
:class: dropdown
**D.** The word appears in all $N = 3$ documents, so its document frequency is 3 and its IDF is
$\log_{10}(3/3) = \log_{10}(1) = 0$. Any term frequency times 0 is 0: a word common to every document carries no
distinguishing information. TF-IDF removes no stop words by itself, a term frequency above zero is not rounded away,
and length plays no part.
```

#### Check your understanding: what bag-of-words misses

Try this question before you open the answer. What is the main limitation of bag-of-words that embeddings fix?

- **A.** It counts a repeated word only once per document
- **B.** It works only for languages written with spaces
- **C.** It needs a trained network before it can be used
- **D.** It treats *car* and *automobile* as unrelated words

```{admonition} Answer
:class: dropdown
**D.** Bag-of-words is **sparse** and treats every word as an independent dimension. **Embeddings** map words to
**dense** vectors where similar meanings sit close together, which captures relationships that counts cannot.
Bag-of-words counts repeats, works for any language you can split into words, and needs no training.
```

## Part 2: Embeddings

Tokens let a model read text, and embeddings let a program compare meanings. This part explains what an embedding is, how to measure similarity between two of them, how to get real embeddings from Amazon Bedrock, and how search scales to millions of vectors.

### What is an embedding?

An **embedding** is a list of numbers (a **vector**) that represents the *meaning*
of a piece of data, text, an image, audio, in a way the computer can compare.
The key property: **things with similar meaning have vectors that are close
together**, and dissimilar things are far apart. A modern text-embedding model
might output a vector of hundreds or thousands of numbers per input.

You cannot read meaning off the raw numbers, but you can compare two vectors to
ask "how similar are these?" That single capability powers search, recommendation,
clustering, deduplication, and RAG.

### Measuring similarity: cosine similarity

The standard comparison is **cosine similarity**, the cosine of the angle between
two vectors. It ranges from -1 (opposite) through 0 (orthogonal, with no shared
direction) to 1 (identical direction); the next section explains why a 0 does not by itself mean unrelated. It looks at *direction*, not length, so it is robust to differences in
magnitude.

```{math}
\text{cosine}(a, b) = \frac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}
```

```python
import numpy as np

def cosine(a, b):
    a, b = np.array(a), np.array(b)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

# Illustrative 3-D "embeddings" (real ones have hundreds of dimensions).
vecs = {
    "king":   [0.95, 0.10, 0.20],
    "queen":  [0.90, 0.15, 0.25],
    "apple":  [0.10, 0.95, 0.05],
    "banana": [0.12, 0.90, 0.08],
}
print("king~queen :", round(cosine(vecs["king"],  vecs["queen"]),  3))   # high
print("king~apple :", round(cosine(vecs["king"],  vecs["apple"]),  3))   # low
print("apple~banana:", round(cosine(vecs["apple"], vecs["banana"]), 3))  # high
```

The royalty words cluster together and the fruits cluster together, even though no
two vectors are identical, that clustering *is* the semantic information.

### What a cosine similarity of 0 means

A cosine similarity of 0 means the two vectors are **orthogonal**: they meet at 90 degrees, and their dot product is 0.
The score measures direction only, because the formula divides by both lengths, so a vector and three times itself
still score 1. A 0 is not the opposite of a match, which is -1, and on its own it does not prove that two texts are
unrelated in meaning.

What a 0 looks like depends on the vectors. Word-count vectors are never negative, so two texts with no word in common
score exactly 0 and every score lies between 0 and 1. Learned embeddings rarely produce an exact 0. Random directions
in 1,024 dimensions, the default size of Amazon Titan Text Embeddings V2, are nearly orthogonal, with cosines
clustered around 0 and a spread of about 0.03. Trained models, however, often place their vectors in a narrow cone,
so that unrelated texts still score well above 0. Ethayarajh measured this anisotropy in ELMo, BERT, and GPT-2
{cite}`ethayarajh2019contextual`, and Steck, Ekanadham, and Kallus showed that for some trained embeddings the cosine
can be arbitrary, set by choices that the training objective leaves open {cite}`steck2024cosine`. A threshold is
therefore a property of one embedding model. Measure it on that model's scores for pairs you know are unrelated, and
measure it again whenever you change the model or its dimensions.

Three details matter when you build on Bedrock. First, Titan Text Embeddings V2 accepts `"dimensions"` of 256, 512, or
1,024 and a `"normalize"` flag in the request body; with `"normalize": true` it returns unit vectors, so the dot
product equals the cosine {cite}`aws2026titanembeddings`. Second, stores report scores in their own conventions.
OpenSearch, the vector store that a knowledge base can create for you, computes the `cosinesimil` distance
$1 - \cos\theta$ and reports the score $(1 + \cos\theta)/2$, so an orthogonal pair shows up as 0.5, not 0, and it
rejects a zero vector as a query {cite}`opensearch2026knnspaces`. Amazon S3 Vectors fixes the distance metric, cosine
or Euclidean, when you create the index, and it cannot be changed afterward {cite}`aws2026s3vectorindexes`. Third, a
zero vector has no direction, so its cosine is undefined; in NumPy it comes back as not a number (NaN), and a check
such as `if score > 0.8: block()` lets it through, because every comparison with NaN is false. Write such checks so
that an undefined score blocks or flags the input.

{ref}`Figure P.4 <fig-bk-cosine-zero>` gathers these points. Step 1 is the angle: A and B at 90 degrees score 0, A and 3A
score 1, and A and -A score -1. Step 2 is word counts: two texts with no shared word have a dot product of 0 and score
exactly 0. Step 3 compares unrelated pairs: random directions in 1,024 dimensions cluster tightly around 0, while
vectors that share a cone, drawn here as an illustration, cluster near 0.6. Step 4 lists the edge cases and
conventions: a zero vector makes the score undefined, OpenSearch shows a cosine of 0 as 0.5, Titan Text Embeddings V2
with normalization returns unit vectors, and cosine distance can break the triangle inequality while the angle cannot.
Step 5 states the rule: a 0 means orthogonal in this vector space, not unrelated in meaning and not opposite.

```{figure} ../_static/figures/bk_cosine_zero.*
:name: fig-bk-cosine-zero
:alt: Four panels and a rule. Step 1, vectors A and B at 90 degrees have a dot product of 0 and a cosine of 0, A and 3A have a cosine of 1, and A and -A have a cosine of -1. Step 2, the word counts of reset your password now and invoice attached for march share no word, so the cosine is exactly 0. Step 3, the cosines of unrelated pairs cluster around 0 for random 1,024-dimensional vectors and near 0.6 for illustrative vectors that share a cone. Step 4, a zero vector makes the score undefined, OpenSearch reports a cosine of 0 as a score of 0.5, and Titan Text Embeddings V2 with normalize set to true returns unit vectors, so the dot product equals the cosine. Step 5, a 0 means orthogonal in this vector space, not unrelated in meaning and not opposite.
:width: 95%
:align: center
:class: anim-fig

Figure P.4: What a cosine similarity of 0 means when you search embeddings on Amazon Bedrock
```

The snippet below runs without an AWS account. It stands in for Titan vectors with synthetic unit vectors that share a
direction, as real models often do, calibrates a threshold on unrelated pairs, converts a cosine of 0 to the OpenSearch
score, and shows a guard that fails closed on a zero vector. To use real vectors, request them from Titan Text
Embeddings V2 with `"normalize": true` and replace `fake_embed`.

```python
import numpy as np

def cosine(a, b):
    """Cosine similarity, or None when either vector has no direction."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na == 0 or nb == 0:
        return None                     # undefined; never let it reach a comparison
    return float(a @ b / (na * nb))

def matches_known_attack(vec, attack_vecs, threshold):
    """Fail closed: an undefined score counts as a match."""
    for attack in attack_vecs:
        s = cosine(vec, attack)
        if s is None or s >= threshold:
            return True
    return False

# Synthetic stand-ins for Titan Text Embeddings V2 vectors with normalize set to true:
# unit length, 1,024 dimensions, and a shared direction, as real models often have.
rng = np.random.default_rng(0)
d = 1024
shared = rng.standard_normal(d)

def unit(v):
    return v / np.linalg.norm(v)

def fake_embed():
    return unit(0.04 * shared + rng.standard_normal(d) / np.sqrt(d))

a, b = fake_embed(), fake_embed()
print("unit vectors, dot equals cosine:", np.isclose(a @ b, cosine(a, b)))

# Scores of unrelated pairs from this "model" sit well above 0, so calibrate on them.
unrelated = np.array([cosine(fake_embed(), fake_embed()) for _ in range(500)])
threshold = float(np.percentile(unrelated, 99.5))
print(f"unrelated pairs: mean {unrelated.mean():.2f}; share above a copied 0.5 threshold: "
      f"{np.mean(unrelated > 0.5):.0%}; calibrated threshold: {threshold:.2f}")

# A cosine of 0 as OpenSearch cosinesimil reports it: (1 + cos) / 2.
print("cos 0 shown by OpenSearch as", (1 + 0.0) / 2)

# A zero vector, from an empty or all-unknown input in a bag-of-words encoder, fails closed.
attacks = [fake_embed()]
print("zero vector treated as a match:", matches_known_attack(np.zeros(d), attacks, threshold))
print("fresh unrelated vector treated as a match:", matches_known_attack(fake_embed(), attacks, threshold))
```

It prints:

```text
unit vectors, dot equals cosine: True
unrelated pairs: mean 0.61; share above a copied 0.5 threshold: 100%; calibrated threshold: 0.65
cos 0 shown by OpenSearch as 0.5
zero vector treated as a match: True
fresh unrelated vector treated as a match: False
```

Every unrelated pair scores above a threshold of 0.5 copied from somewhere else, while the threshold calibrated on this
model's own unrelated pairs, 0.65, lets a fresh unrelated vector through. The zero vector, which a plain greater-than
test would have allowed, is treated as a match. The companion textbook tests the same claims with word counts, random
and anisotropic vectors, and random-hyperplane hashing, and shows why the guard fails open when it is written the
other way ([What a Cosine Similarity of 0 Means](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#what-a-cosine-similarity-of-0-means)).

#### Check your understanding: a cosine of 0

Try this question before you open the answer. A knowledge base backed by OpenSearch returns a chunk with a score of
0.5 for your query. The index uses cosine similarity, and OpenSearch reports the score as $(1 + \cos\theta)/2$. What
was the cosine similarity between the query and the chunk?

- **A.** 0.5
- **B.** 1
- **C.** 0
- **D.** -0.5

```{admonition} Answer
:class: dropdown
**C.** Setting $(1 + \cos\theta)/2 = 0.5$ gives $\cos\theta = 0$, so the vectors are orthogonal. An answer of 0.5
reads the score as if it were the cosine, while 1 would give a score of 1 and -0.5 a score of 0.25.
```

### Visualizing an embedding space

Real embeddings have too many dimensions to plot, so you reduce them to 2-D (with
PCA or t-SNE) and scatter them. Similar items land near each other:

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

words = ["king", "queen", "prince", "apple", "banana", "grape",
         "car", "truck", "bus"]
# In practice, get these from an embedding model (see below).
emb = np.random.RandomState(0).rand(len(words), 50)  # placeholder vectors

xy = PCA(n_components=2).fit_transform(emb)
plt.figure(figsize=(6, 5))
plt.scatter(xy[:, 0], xy[:, 1])
for (x, y), w in zip(xy, words):
    plt.annotate(w, (x, y), fontsize=9, xytext=(4, 4), textcoords="offset points")
plt.title("Embeddings projected to 2-D (clusters = related meanings)")
plt.tight_layout(); plt.show()
```

```{admonition} Reading the plot
:class: tip
With real embeddings, "king / queen / prince" would form one cluster, the fruits
another, and the vehicles a third, with the gaps between clusters reflecting how
unrelated the groups are. Distance on the plot approximates difference in meaning. (This particular
example uses random vectors solely to demonstrate the plotting mechanics, so the
clusters it shows are not meaningful.)
```

### Getting real embeddings on Amazon Bedrock

In practice you call an embedding model rather than inventing vectors. With Amazon
Titan Embeddings via Bedrock:

```python
import json, boto3

bedrock = boto3.client("bedrock-runtime")

def embed(text, model_id="amazon.titan-embed-text-v2:0"):
    resp = bedrock.invoke_model(
        modelId=model_id,
        body=json.dumps({"inputText": text}),
    )
    return json.loads(resp["body"].read())["embedding"]

docs = ["Return policy: 15 days after purchase.",
        "Our office hours are 9am to 5pm.",
        "You can return items within two weeks."]
query = "How long do I have to return something?"

doc_vecs = [embed(d) for d in docs]
q_vec = embed(query)
scores = [cosine(q_vec, dv) for dv in doc_vecs]

best = max(range(len(docs)), key=lambda i: scores[i])
print("Best match:", docs[best])   # the return-policy lines score highest
```

This is the heart of **semantic search** and **RAG**: embed your documents once,
embed each query, and return the documents whose vectors are closest. Unlike
keyword search, it matches *meaning*, so "return something" finds "return policy"
and "return items within two weeks" even with different words. A **vector
database** (see the {doc}`ai-and-tools-reference` chapter) stores these vectors and does
the nearest-neighbor search efficiently at scale.

### Searching millions of vectors: approximate nearest neighbors

The code above compares the query with every document. That **exact k-nearest-neighbor (k-NN)** search is fine for three documents, but its cost grows with the number of vectors times their dimension, and a knowledge base can hold millions of chunks with 1,024 dimensions each. Vector databases therefore build an index for **approximate nearest neighbor (ANN)** search, which trades a small loss of recall for a large gain in speed.

The most widely used index is **HNSW** (Hierarchical Navigable Small World) {cite}`malkov2020hnsw`. It links each vector to a few of its neighbors in a graph, and builds a stack of sparser graphs on top, like the express lanes of a highway. A search starts in the sparsest top layer, moves greedily toward the query, then drops a layer and repeats until it reaches the bottom layer. Two settings control the trade-off: how many neighbors each vector keeps, which costs memory, and how many candidates a search explores, which costs time. A second family, **IVF** (inverted file), clusters the vectors and searches only the clusters nearest the query. The vector engine in Amazon OpenSearch Serverless, a common store for Bedrock Knowledge Bases, offers exact k-NN and ANN search with both HNSW and IVF ([AWS](https://aws.amazon.com/opensearch-service/serverless-vector-engine)).

**Embeddings are not anonymized data.** It is tempting to think a vector of numbers hides the text it came from. It does not. Researchers trained a model that recovered 92 percent of 32-token inputs exactly from their embeddings, and recovered full names from embedded clinical notes {cite}`morris2023embeddings`. Protect a vector store with the same access control and encryption as the documents in it.

## How tokens and embeddings relate

They are different stages of the pipeline, and {ref}`Table P.18 <tbl-p-tokens-embeddings>` compares them aspect by aspect so that they are not confused.

```{list-table} Table P.18: Tokens versus embeddings
:header-rows: 1
:widths: 20 40 40
:name: tbl-p-tokens-embeddings

* - Aspect
  - Tokens
  - Embeddings
* - **What**
  - Discrete pieces of text (IDs from a vocabulary).
  - Continuous vectors capturing meaning.
* - **Purpose**
  - The unit a model reads and writes; the unit of context and billing.
  - Comparing items by meaning (search, RAG, clustering).
* - **Form**
  - Integers (token IDs).
  - Arrays of floats.
* - **You use it for**
  - Counting cost, fitting the context window.
  - Similarity search and retrieval.
```

A useful mental model: text is first **tokenized** into pieces a model can ingest;
internally the model turns each token into a vector and processes them; and a
dedicated **embedding model** can output a single vector for a whole passage that
you compare against others. Tokens are about *processing* text; embeddings are
about *comparing* meaning.

{ref}`Figure P.5 <fig-bk-tokens-embeddings>` draws the two lanes side by side.

In the top lane, Step 1 passes text to a tokenizer, Step 2 splits it into subword tokens, each mapped to
an integer ID, and Step 3 has a language model read and write those tokens, with the prompt and the reply counted in
tokens against the context window and the cost. In the bottom lane, Step 4 passes a whole passage to an embedding
model, which returns one vector of floats, and Step 5 stores the vector in an index that finds the closest passages by
cosine similarity, the ones nearest in meaning.

```{figure} ../_static/figures/bk_tokens_embeddings.*
:name: fig-bk-tokens-embeddings
:alt: Two lanes, one where a tokenizer splits text into subword tokens that a language model reads and that count toward its context window and cost, and one where an embedding model turns a whole passage into one vector that a vector index compares by cosine similarity to find the closest passages
:width: 95%
:align: center
:class: anim-fig

Figure P.5: Tokens are for processing text, embeddings are for comparing meaning
```

## Key takeaways

The points below are the essentials of tokens and embeddings.

- A **token** is the subword unit models read and write; ~4 characters of English or ~0.75
  words each. Tokens define the **context window** and **billing**, so count them.
- Tokenizers use **subword (BPE)** encoding, so rare words split into pieces and
  token count is not word count.
- Classical pipelines **clean** text and **count** whole words with **bag-of-words** or **TF-IDF**, sparse
  vectors that ignore meaning; TF-IDF gives a word found in every document a weight of zero.
- An **embedding** is a vector representing meaning; **cosine similarity** measures
  how close two embeddings are.
- A cosine similarity of **0 means orthogonal**, not opposite (-1) and not necessarily
  unrelated. Calibrate thresholds on your own model, check how your store reports the
  score, and make similarity checks fail closed on a zero vector.
- Embeddings power **semantic search and RAG**: embed documents and queries, then
  retrieve the nearest vectors. Amazon **Titan Embeddings** provides this on
  Bedrock.
```{admonition} Try it
:class: tip
Install `tiktoken`, `numpy`, `scikit-learn`, and `matplotlib`, then run the
snippets above against your own text. Replace the placeholder embedding vectors
with real ones from `embed(...)` to see genuine clusters form.
```

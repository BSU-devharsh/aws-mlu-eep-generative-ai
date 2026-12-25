---
title: "Chapter 2: Processing Text into Features"
---

(bk-dl2-processing)=
# Chapter 2: Processing Text into Features

A model needs numbers, and text is a string of words. This chapter follows the course's pipeline from raw text to a
feature matrix: clean and tokenize, remove stop words with care, reduce words to a base form, count them, and weight
the counts with TF-IDF. The primer's {ref}`bk-classic-text` introduces the pipeline and works TF-IDF by hand with
the textbook formula; this chapter adds the details that trip people up in practice, including how scikit-learn's
term frequency and inverse document frequency differ from the textbook versions.

## Why it matters

Bag-of-words and TF-IDF features are still strong baselines for search and classification, and they run cheaply on a
CPU. They are also what keyword search in a retrieval-augmented generation (RAG) system scores, next to the
embeddings of Chapter 3. A wrong stop list or a misread normalization changes every feature, so it is worth knowing
exactly what the library computes.

## Cleaning, tokens, and stop words

**Cleaning** normalizes text: lowercase it, remove extra white space, special characters, and markup. The course
shows why: *The countess (Rebecca) considers the boy to be quite naive.* and *countess rebecca considers boy naive*
mean nearly the same, but a classifier sees very different strings until both are cleaned. **Tokenization** then
splits the text into tokens at white space and punctuation, and the rules depend on the language.

**Stop words** are frequent words that carry little meaning, such as *a*, *the*, *is*, and *at*. Removing them shrinks
the vocabulary, but which words count as stop words depends on the task. Lists from NLTK and scikit-learn include
*not*, *no*, and *against*, words that decide the label in a sentiment task: *not good* becomes *good*. scikit-learn's
documentation warns that its built-in `'english'` list has known issues and suggests considering an alternative
([TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)).
Check the list against your task before you use it.

## Stemming and lemmatization

Both reduce word variants to a base form so the model sees one feature instead of several. **Stemming** applies
rules that strip affixes, mostly suffixes such as *-s*, *-es*, *-ing*, and *-ed*: *playing*, *played*, and *plays* all
become *play*. Its result need not be a word (*studies* becomes *studi*), and it cannot handle irregular forms:
*taught* and *brought* pass through unchanged. **Lemmatization** looks words up in a vocabulary and uses
morphological analysis, so it returns a dictionary form, the **lemma**, and can map irregular forms such as *taught*
to *teach* when it knows the part of speech. It is slower than stemming and needs a dictionary for the language.

## Counting and weighting: bag of words, TF, and IDF

**Bag of words** counts how often each vocabulary word appears in each document and ignores word order, giving one
sparse row per document. **Term frequency (TF)** normalizes the counts. The course defines it as the count of a term
divided by the number of words in the document, and then names scikit-learn's `TfidfVectorizer(use_idf=False)` as the
implementation. The two do not match: by default `TfidfVectorizer` scales each row to unit length (`norm='l2'`), so
the word *the*, 2 of 5 words in a document, gets 0.756 rather than 0.4. Passing `norm='l1'` divides each count by the
row's total count instead, which gives 0.4 when every token is in the vocabulary.

**Inverse document frequency (IDF)** down-weights words that appear in many documents and raises words specific to a
few. In the course's sports example, *player* and *ball* appear in documents about every sport, while *goalie*,
*pitcher*, and *point guard* tell the sports apart. scikit-learn's default, `smooth_idf=True`, computes

$$\text{idf}(t) = \ln\frac{1+n}{1+\text{df}(t)} + 1,$$

where $n$ is the number of documents and $\text{df}(t)$ is the number containing term $t$. The 1 added to the
numerator and denominator acts as if one extra document contained every term once, so no division by zero can occur,
and the 1 added at the end keeps a word that appears in every document from getting a weight of zero. That is why the
primer's textbook formula gives *the* an IDF of 0 while scikit-learn gives it 1. **TF-IDF** multiplies the two, so
distinctive words get large weights and common ones small weights.

## N-grams

Single-word tokens (unigrams) split phrases such as *ice cream* and *New York* apart. **N-grams** keep runs of $n$
consecutive words as features: `CountVectorizer(ngram_range=(1, 2))` adds every pair. The price is a larger
vocabulary, which grows quickly with real data, so check the shape of the feature matrix after you add them.

{ref}`Figure DL2.2 <fig-bk-dl2-processing>` follows the pipeline in six steps. Steps 1 and 2 shape the raw text,
step 3 counts words, steps 4 and 5 weight the counts, and step 6 widens the features to phrases.

```{figure} ../_static/figures/bk_dl2_processing.*
:name: fig-bk-dl2-processing
:alt: Six numbered cards. Step 1, clean and tokenize the text, lowercase, strip punctuation, and split into tokens, removing stop words with care. Step 2, reduce words to a base form, stemming cuts suffixes by rule, while lemmatization uses a dictionary and the part of speech, so it handles irregular forms such as taught and brought. Step 3, bag of words counts each vocabulary word per document and ignores order. Step 4, term frequency divides a count by the document's length, the appears 2 times in 5 words, 0.4, while scikit-learn's TfidfVectorizer with use_idf False scales counts to unit length, 0.756, and needs norm l1 to give 0.4. Step 5, inverse document frequency down-weights common words, scikit-learn computes the natural log of 1 plus n over 1 plus df, plus 1, so the scores 1.0 and goalie 1.693. Step 6, n-grams keep short phrases such as ice cream, but the vocabulary grows from 9 to 20 to 30 features on three sentences.
:width: 95%
:align: center
:class: anim-fig

Figure DL2.2: Processing text into features: cleaning, counting, and weighting
```

The snippet below checks each step on small inputs: which task words sit in scikit-learn's stop list, what the
Porter stemmer does with regular and irregular forms, the three readings of term frequency, scikit-learn's IDF
formula, and how n-grams grow the vocabulary. It uses scikit-learn 1.10 and NLTK's Porter stemmer, which needs no
download, and makes no AWS calls.

```python
# Stop words, stemming and its limit, term frequency three ways, the IDF that scikit-learn uses,
# and how n-grams grow the vocabulary. No AWS calls.
import numpy as np
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer, ENGLISH_STOP_WORDS

print("in scikit-learn's English stop list:", [w for w in ["not", "no", "against", "very", "good"] if w in ENGLISH_STOP_WORDS])
stem = PorterStemmer().stem
print("Porter stems:", {w: stem(w) for w in ["playing", "played", "plays", "taught", "brought", "studies"]})

docs = ["the pitcher threw the ball", "the goalie stopped the ball", "the point guard passed the ball"]
cv = CountVectorizer()
counts = cv.fit_transform(docs).toarray()
vocab = list(cv.get_feature_names_out())
the = vocab.index("the")
print("count of 'the' in doc 1:", counts[0, the], "of", counts[0].sum(), "words")
print("TF as count / words:", round(counts[0, the] / counts[0].sum(), 3))
print("TfidfVectorizer(use_idf=False):", round(TfidfVectorizer(use_idf=False).fit_transform(docs).toarray()[0, the], 3),
      "(counts scaled to unit length, norm='l2')")
print("TfidfVectorizer(use_idf=False, norm='l1'):",
      round(TfidfVectorizer(use_idf=False, norm="l1").fit_transform(docs).toarray()[0, the], 3))

tfidf = TfidfVectorizer().fit(docs)
n, df = len(docs), (counts > 0).sum(axis=0)
manual = np.log((1 + n) / (1 + df)) + 1                       # smooth_idf=True, the default
print("idf matches ln((1+n)/(1+df)) + 1:", np.allclose(tfidf.idf_, manual),
      "| idf of 'the' and 'goalie':", tfidf.idf_[the].round(3), tfidf.idf_[vocab.index("goalie")].round(3))

for ngrams in [(1, 1), (1, 2), (1, 3)]:
    size = len(CountVectorizer(ngram_range=ngrams).fit(docs).get_feature_names_out())
    print(f"ngram_range={ngrams}: {size} features")
```

```text
in scikit-learn's English stop list: ['not', 'no', 'against', 'very']
Porter stems: {'playing': 'play', 'played': 'play', 'plays': 'play', 'taught': 'taught', 'brought': 'brought', 'studies': 'studi'}
count of 'the' in doc 1: 2 of 5 words
TF as count / words: 0.4
TfidfVectorizer(use_idf=False): 0.756 (counts scaled to unit length, norm='l2')
TfidfVectorizer(use_idf=False, norm='l1'): 0.4
idf matches ln((1+n)/(1+df)) + 1: True | idf of 'the' and 'goalie': 1.0 1.693
ngram_range=(1, 1): 9 features
ngram_range=(1, 2): 20 features
ngram_range=(1, 3): 30 features
```

The default stop list would delete *not*, *no*, *against*, and *very*, four words a sentiment model needs. The
stemmer merges the three forms of *play* but leaves *taught* and *brought* alone and turns *studies* into a non-word.
The same count gives a term frequency of 0.4 or 0.756 depending on the normalization, and scikit-learn's IDF matches
the smoothed formula, giving *the* a weight of 1 rather than 0. Three short sentences already have 30 features once
pairs and triples are added.

### Check your understanding: stop words in sentiment analysis

Try this question before you open the answer. You remove scikit-learn's English stop words before training a review
sentiment model. Which problem should you expect?

- **A.** Product names disappear, so reviews of different products look the same
- **B.** Negations such as *not* disappear, so *not good* and *good* look the same
- **C.** The vocabulary grows, so the model needs many more reviews to train on
- **D.** Word counts all become zero or one, so TF-IDF can no longer be computed

```{admonition} Answer
:class: dropdown
**B.** The list includes *not*, *no*, *against*, and *very*, which carry sentiment. Product names are not stop words,
removing words shrinks the vocabulary, and TF-IDF works on whatever words remain.
```

### Check your understanding: term frequency in scikit-learn

Try this question before you open the answer. A document has 5 words, and *the* appears twice. What does
`TfidfVectorizer(use_idf=False)` give for *the* with its default settings?

- **A.** 0.4, because the count is divided by the word total
- **B.** 0.756, because the row is scaled to unit length
- **C.** 2, because the raw count is kept when IDF is off
- **D.** 0, because *the* is removed as an English stop word

```{admonition} Answer
:class: dropdown
**B.** The default `norm='l2'` scales each row to unit length, so the value is 2 divided by the square root of 7.
Dividing by the number of words needs `norm='l1'`, raw counts come from `CountVectorizer`, and stop words are kept
unless you pass `stop_words`.
```

### Check your understanding: smoothed IDF

Try this question before you open the answer. Why does scikit-learn give a word that appears in every document an IDF
of 1 rather than 0?

- **A.** Its smoothed formula adds 1 after the logarithm, so such words keep a small weight
- **B.** Its smoothed formula adds 1 before the logarithm, which turns every zero into a one
- **C.** It skips the IDF step for any word that appears in more than half of the documents
- **D.** It divides by the largest IDF in the corpus, so the most common words end up at 1

```{admonition} Answer
:class: dropdown
**A.** With `smooth_idf=True`, the IDF is the natural log of (1 + n) over (1 + df), plus 1, and for a word in every
document the log term is 0. The ones inside the logarithm avoid division by zero and leave that term at 0. No word
skips the step, and IDF values are not scaled by the largest one.
```

## Key takeaways

The points below summarize how text becomes features.

- **Clean** and **tokenize** first; remove **stop words** with care, because standard lists include *not*, *no*, and
  *against*.
- **Stemming** strips suffixes by rule and fails on irregular forms such as *taught*; **lemmatization** returns
  dictionary forms using a vocabulary and the part of speech.
- **Bag of words** counts words and ignores order; **term frequency** normalizes the counts, and scikit-learn's
  default is unit-length rows, not count divided by length.
- scikit-learn's smoothed **IDF** is the natural log of (1 + n) over (1 + df), plus 1; **TF-IDF** multiplies TF by
  IDF so distinctive words stand out.
- **N-grams** keep phrases but grow the vocabulary fast; check the feature matrix's shape.

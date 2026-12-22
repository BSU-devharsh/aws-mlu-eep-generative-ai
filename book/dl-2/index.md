---
title: "DL Module 2: Natural Language Processing"
---

# DL Module 2: Natural Language Processing

This part follows Module 2 of the AWS Machine Learning University course *Application of Deep Learning to Text and
Image Data* ([course repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml),
[video playlist](https://www.youtube.com/playlist?list=PL8P_Z6C4GcuU9-i94bz5WMfCZU-8s0RkY)). It applies the networks of
DL Module 1 to text: why text is hard, how to turn it into features, and how word embeddings capture meaning. The
explanations, figures, and snippets are written for this book; the labs are the course's own notebooks.
{ref}`Table DL2.1 <tbl-dl2-chapters>` lists the chapters.

```{list-table} Table DL2.1: The chapters of DL Module 2
:header-rows: 1
:widths: 8 40 52
:name: tbl-dl2-chapters

* - No.
  - Chapter
  - What you will learn
* - 1
  - {doc}`01-nlp-challenges-and-domains`
  - Why text is hard for a machine, what NLP, NLU, and NLG cover, how NLP approaches changed, and the tools and AWS
    services for each.
* - 2
  - {doc}`02-processing-text`
  - Cleaning, tokens, stop words, stemming and lemmatization, bag of words, TF-IDF as scikit-learn computes it, and
    n-grams.
* - 3
  - {doc}`03-word-embeddings`
  - WordNet, one-hot and dense vectors, word2vec with negative sampling, GloVe, and fastText.
```

The module's labs, listed in {doc}`labs-overview`, process text with spaCy, build bag-of-words and TF-IDF features,
and compare words with pretrained GloVe vectors.

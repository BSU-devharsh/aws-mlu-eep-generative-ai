---
title: "DL Module 2 Labs"
---

# DL Module 2 Labs: Processing Text, TF-IDF, and GloVe

These notebooks come from the AWS Machine Learning University course *Application of Deep Learning to Text and Image
Data* ([repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)). The book shows the notebooks without
running them; clone the repository to run them with their data and helper files. Lab 1 downloads spaCy's
`en_core_web_sm` pipeline, and Lab 3 downloads 50-dimensional GloVe vectors through Gensim's downloader, so both need
network access the first time. In Lab 1's download cell the book writes IPython's `%system` magic in place of the
`!` shell prefix, which runs the same command. {ref}`Table DL2.2 <tbl-dl2-labs>` lists each lab and the chapter it connects to.

```{list-table} Table DL2.2: The DL Module 2 labs and the chapters they connect to
:header-rows: 1
:widths: 10 46 44
:name: tbl-dl2-labs

* - Lab
  - Notebook
  - Connects to
* - 1
  - {doc}`labs/Lab-1/lab1-processing-text`
  - Ch. 1 and 2: a word cloud, part-of-speech tagging, stemming with PyStemmer, lemmatization and named entity
    recognition with spaCy.
* - 2
  - {doc}`labs/Lab-2/lab2-bag-of-words`
  - Ch. 2: binary counts, word counts, term frequency, IDF, and TF-IDF with scikit-learn.
* - 3
  - {doc}`labs/Lab-3/lab3-glove`
  - Ch. 3: pretrained GloVe vectors and the cosine similarity between words.
```

```{admonition} Reading term frequency in Lab 2
:class: note
Lab 2 builds its term-frequency features with `TfidfVectorizer(use_idf=False)`. With the default `norm='l2'`, that
scales each row to unit length rather than dividing counts by the document's length; {doc}`02-processing-text` shows
both and how `norm='l1'` gives the second.
```

```{admonition} Library versions
:class: warning
The labs' requirements files pin `numpy<2.0`, `pandas<2.3.0`, and `scikit-learn<1.5.3`. For this book, Lab 2's code
cells were also run unchanged with scikit-learn 1.10, pandas 3.1, and NumPy 2.5, without errors or deprecation
warnings. Labs 1 and 3 download a spaCy pipeline and GloVe vectors and were not run here; install the pinned versions
in a separate environment to run them as written.
```

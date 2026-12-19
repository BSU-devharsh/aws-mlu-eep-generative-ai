---
title: "ML Module 1: What Is Machine Learning?"
---

# ML Module 1: What Is Machine Learning?

This part of the book starts where generative AI starts: with classical machine learning (ML). It follows the AWS
Machine Learning University course *Machine Learning through Application*, whose lessons, labs, and videos are public
([course repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml),
[video playlist](https://www.youtube.com/playlist?list=PL8P_Z6C4GcuU0qt4mBSm-XmWcYX8YWXGO)). The explanations, figures,
and snippets here are written for this book; the labs are the course's own notebooks.

Module 1 answers three questions. What is ML, and when is it the right tool? What does an ML project look like from
problem to production? And how far can automation take you? {ref}`Table ML1.1 <tbl-ml1-chapters>` lists the
chapters.

```{list-table} Table ML1.1: The chapters of ML Module 1
:header-rows: 1
:widths: 8 40 52
:name: tbl-ml1-chapters

* - No.
  - Chapter
  - What you will learn
* - 1
  - {doc}`01-what-is-ml`
  - Why learned models beat hand-written rules, features and labels, the kinds of data and ML problems, and how to
    decide whether a problem suits ML.
* - 2
  - {doc}`02-ml-lifecycle-and-automl`
  - The ML lifecycle from problem to inference, underfitting and overfitting, Jupyter notebooks on Amazon SageMaker
    AI, and AutoML with AutoGluon.
```

The module's five labs, listed in {doc}`labs-overview`, run in Jupyter: two teach the notebook environment and three
train and refine models with AutoGluon.

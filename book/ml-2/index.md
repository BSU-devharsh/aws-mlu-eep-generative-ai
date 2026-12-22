---
title: "ML Module 2: Preparing Data and Building Models"
---

# ML Module 2: Preparing Data and Building Models

Module 2 of the AWS Machine Learning University course *Machine Learning through Application*
([course repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)) moves from what ML is to how to do it.
It starts with the data: exploring a dataset to find its problems, and engineering features that a model can learn
from. As in Module 1, the explanations, figures, and snippets are written for this book, and the labs are the course's
own notebooks. {ref}`Table ML2.1 <tbl-ml2-chapters>` lists the chapters.

```{list-table} Table ML2.1: The chapters of ML Module 2
:header-rows: 1
:widths: 8 40 52
:name: tbl-ml2-chapters

* - No.
  - Chapter
  - What you will learn
* - 1
  - {doc}`01-exploratory-data-analysis`
  - A first look at a dataset, univariate and multivariate statistics, outliers, correlation, class imbalance, and
    missing data.
* - 2
  - {doc}`02-feature-engineering`
  - Scaling, ordinal, one-hot, and target encoding, reducing categories, cleaning text, bag-of-words vectors, and
    pipelines that prevent leakage.
```

The module's first three labs, listed in {doc}`labs-overview`, explore an animal shelter dataset and engineer its
features with pandas and scikit-learn.

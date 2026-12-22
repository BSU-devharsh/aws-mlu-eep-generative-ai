---
title: "ML Module 2: Preparing Data and Building Models"
---

# ML Module 2: Preparing Data and Building Models

Module 2 of the AWS Machine Learning University course *Machine Learning through Application*
([course repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)) moves from what ML is to how to do it.
It starts with the data, exploring a dataset to find its problems and engineering features that a model can learn
from, and then trains models on them: decision trees and the regression family, tuned and combined into ensembles. As in Module 1, the explanations, figures, and snippets are written for this book, and the labs are the course's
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
* - 3
  - {doc}`03-decision-trees`
  - How trees predict, Gini impurity, entropy, and information gain, ID3 and CART, and limiting a tree's growth.
* - 4
  - {doc}`04-optimization-and-regression`
  - Gradient descent and the learning rate, linear and logistic regression, and ridge, lasso, and elastic net
    regularization.
* - 5
  - {doc}`05-hyperparameter-tuning`
  - Parameters and hyperparameters, training, validation, and test sets, k-fold cross-validation, and grid,
    randomized, and Bayesian search.
* - 6
  - {doc}`06-ensembles`
  - Bootstrap sampling, bagging and random forests, gradient boosting, and stacking.
```

The module's labs, listed in {doc}`labs-overview`, explore an animal shelter dataset, engineer its features with pandas
and scikit-learn, and train classifiers on it.

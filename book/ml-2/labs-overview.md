---
title: "ML Module 2 Labs"
---

# ML Module 2 Labs: EDA, Feature Engineering, and Models

These notebooks come from the AWS Machine Learning University course *Machine Learning through Application*
([repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)). They use a version of the Austin Animal Center
Shelter Intakes and Outcomes dataset with 95,485 rows and 13 columns, in which each row describes a pet and the label,
*Outcome Type*, is 1 if the pet was adopted and 0 if not. The book
shows the notebooks without running them; clone the repository to run them with their data and helper files.
{ref}`Table ML2.7 <tbl-ml2-labs>` lists each lab and the chapter it connects to.

```{list-table} Table ML2.7: The ML Module 2 labs and the chapters they connect to
:header-rows: 1
:widths: 10 46 44
:name: tbl-ml2-labs

* - Lab
  - Notebook
  - Connects to
* - 1
  - {doc}`labs/Lab-1/lab1-eda-categorical`
  - Ch. 1: bar plots of categorical features, finding missing values, dropping rows, and imputing with `fillna` and
    `SimpleImputer`.
* - 2
  - {doc}`labs/Lab-2/lab2-eda-numerical`
  - Ch. 1: summary statistics, histograms, outliers, and scatterplots of numerical features.
* - 3
  - {doc}`labs/Lab-3/lab3-feature-engineering`
  - Ch. 2: scaling with `MinMaxScaler`, one-hot encoding, cleaning text with stop words and a stemmer, and bag-of-words
    vectors.
* - 4
  - {doc}`labs/Lab-4/lab4-logistic-regression`
  - Ch. 2 and 4: a pipeline with a ColumnTransformer, an L1-penalized logistic regression with class weights, and
    choosing a probability threshold.
* - 5
  - {doc}`labs/Lab-5/lab5-hyperparameter-tuning`
  - Ch. 5: grid search and randomized search over a decision tree's depth and leaf size inside a pipeline.
* - 6
  - {doc}`labs/Lab-6/lab6-ensembles`
  - Ch. 6: bagging, a random forest tuned with grid search, and gradient boosting on the shelter data.
```

```{admonition} Library versions
:class: warning
The labs pin pandas below 2.3 and scikit-learn below 1.5.3 in their `requirements.txt` files, and they run as written
on those versions. Two changes matter if you run them on current releases. Lab 1 fills missing values with
`df[c].fillna(mode, inplace=True)`, chained assignment that pandas 2.2 still applies with a warning, and that pandas 3
applies to a temporary copy, leaving the gaps in place; assign the result instead, as
{doc}`01-exploratory-data-analysis` shows. Lab 3 imports the PyStemmer package and a helper module, `mluvisuals.py`,
from its own folder in the repository. Lab 4 calls
`LogisticRegression(solver="liblinear", penalty="l1", C=0.001, class_weight={0: 1, 1: 20})`, which scikit-learn 1.10
rejects with a `TypeError`; {doc}`04-optimization-and-regression` gives the current form.

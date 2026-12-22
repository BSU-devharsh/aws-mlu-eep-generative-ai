---
title: "ML Module 3 Labs"
---

# ML Module 3 Labs: Measuring and Mitigating Bias

These notebooks come from the AWS Machine Learning University course *Machine Learning through Application*
([repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)). Apart from the first, which works through
definitions and short scenarios, they load US Census American Community Survey data with the folktables package and
use pandas, scikit-learn, AI Fairness 360, and Fairlearn. The book shows the notebooks without running them; clone the
repository to run them with their data and helper files. {ref}`Table ML3.2 <tbl-ml3-labs>` lists each lab and the
chapter it connects to.

```{list-table} Table ML3.2: The ML Module 3 labs and the chapters they connect to
:header-rows: 1
:widths: 10 46 44
:name: tbl-ml3-labs

* - Lab
  - Notebook
  - Connects to
* - 1
  - {doc}`labs/Lab-1/lab1-responsible-ml`
  - Ch. 1: definitions and dimensions of responsible AI, and scenarios of where bias comes from.
* - 2a
  - {doc}`labs/Lab-2/lab2a-exploring-data-for-bias`
  - Ch. 2: bar plots, histograms, scatterplots, correlation matrices, and the CI and DPL measures.
* - 2b
  - {doc}`labs/Lab-2/lab2b-exploring-predictions-for-bias`
  - Ch. 2 and 3: training a classifier and comparing its predictions by group with DPPL and accuracy differences.
* - 3
  - {doc}`labs/Lab-3/lab3-di-remover`
  - Ch. 3 and 4: measuring disparate impact and repairing features with a disparate impact remover.
* - 4a
  - {doc}`labs/Lab-4/lab4a-preprocessing`
  - Ch. 4: reweighing and other preprocessing methods.
* - 4b
  - {doc}`labs/Lab-4/lab4b-training`
  - Ch. 4: training a logistic regression with reweighing sample weights passed to `fit`.
* - 4c
  - {doc}`labs/Lab-4/lab4c-postprocessing`
  - Ch. 4: group thresholds with Fairlearn's `ThresholdOptimizer`.
```

```{admonition} Library versions
:class: warning
The labs pin AI Fairness 360 0.5.0, Fairlearn 0.8.0 or later, pandas below 2.3, and scikit-learn below 1.5.3 in their
`requirements.txt` files. AI Fairness 360's latest release is 0.6.1, from April 2024, and Fairlearn has moved on to
the 0.15 series, so install the pinned versions in a separate environment to reproduce the labs' numbers. Lab 4b also calls
`LogisticRegression(solver="liblinear", penalty="l2", C=0.001)`, which scikit-learn 1.10 rejects; the current form is
`LogisticRegression(alpha=1000)`, as {doc}`../ml-2/04-optimization-and-regression` explains. The
disparate impact remover in AI Fairness 360 also needs the BlackBoxAuditing package, which the requirements list.
```

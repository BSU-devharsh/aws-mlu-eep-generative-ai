---
title: "Chapter 6: Ensemble Methods"
---

(bk-ml2-ensembles)=
# Chapter 6: Ensemble Methods

An ensemble combines the predictions of several models into one prediction that is usually better than any of them
alone. This chapter covers the three main ways to build one: **bagging**, which trains models on resampled copies of
the data and averages them, with the random forest as its best-known form; **boosting**, which trains models one after
another, each correcting the errors of the ones before; and **stacking**, which trains a final model on the
predictions of different base models. These are the methods behind AutoGluon, the AutoML library of ML Module 1.

## Why it matters

Ensembles of trees, random forests and gradient boosting, are still among the most accurate models for tabular data,
and stacking is how AutoGluon builds its strong baselines. The ideas also carry over to generative AI: sampling a
model several times and taking a majority vote is an ensemble, and so is routing a question to several models and
comparing their answers.

## Many models, one answer

A single model can be unstable: a fully grown decision tree changes a great deal when a few training rows change,
which shows as a large gap between its training and test scores. Averaging many such models cancels much of that
instability, and models that learn differently can raise accuracy together even when none of them is very good alone.
Ensembles have costs: they take longer to train and need more compute, though some kinds can train their members in
parallel, and they are harder to interpret than any single member.

## Bagging: bootstrap aggregating

**Bagging**, short for bootstrap aggregating, gets different models from the same data and the same algorithm by
changing the data each model sees ([Breiman, 1996](https://doi.org/10.1007/BF00058655)). It works in three steps:

1. draw several **bootstrap samples** from the training set, each the same size as the original, by sampling rows
   **with replacement**;
2. train one model of the same type, usually a deep decision tree, on each sample, independently and in parallel;
3. combine the predictions by majority vote for classification or by averaging for regression.

Sampling with replacement means a row can be drawn more than once and other rows not at all; on average, a bootstrap
sample leaves out about 37 percent of the original rows, since $(1 - 1/n)^n$ approaches $1/e \approx 0.37$. Each
model therefore sees a slightly different dataset. Bagging lowers **variance** without raising **bias**, so it helps
most when a model scores far better on training data than on validation data. scikit-learn's `BaggingClassifier` and
`BaggingRegressor` wrap any base model. The course shows its parameter as `base_estimator`; scikit-learn renamed it
`estimator`, and in version 1.10 the old name raises a `TypeError`, so pass the model by position, as the course's lab
does, or as `estimator=`.

## Random forests

A **random forest** is bagging of decision trees with one more source of variety
([Breiman, 2001](https://doi.org/10.1023/A:1010933404324)). Each time a tree splits a node, it considers only a random
subset of the features, so even trees grown on similar samples ask different questions and their errors are less
correlated. The course says the subset is drawn once per tree; in scikit-learn it is drawn at every split, and its
size, `max_features`, defaults to the square root of the number of features for classification and to all features
for regression ([scikit-learn user guide](https://scikit-learn.org/stable/modules/ensemble.html)). The slide's
`max_features='auto'` no longer exists and raises an error in current versions.

`RandomForestClassifier` mixes bagging settings, such as `n_estimators`, the number of trees, 100 by default, and
`max_samples`, the size of each bootstrap sample, with the tree settings of {doc}`03-decision-trees`: `criterion`,
`max_depth`, `min_samples_split`, `min_samples_leaf`, and `class_weight`. Since version 1.10, random forests can also
split categorical columns natively.

## Boosting

**Boosting** builds its models one after another. The first weak model, often a shallow tree, makes predictions and
leaves errors. The second model is trained to predict those errors, the **residuals** $y - \hat{y}_1$, and the ensemble
predicts $\hat{y}_1 + \hat{y}_2$. Each further model fits what the ensemble still gets wrong. Where bagging lowers
variance, boosting lowers **bias**, and because each model needs the ones before it, the training is sequential.

Fitting each new tree to the residuals is gradient descent in the space of models, which is why the method is called
**gradient boosting**, or a gradient boosting machine (GBM) ([Friedman, 2001](https://doi.org/10.1214/aos/1013203451)):
for a squared-error loss, the residuals are the negative gradient. A **learning rate** scales each tree's contribution,
and it interacts with the number of trees: a smaller learning rate needs more trees to reach the same training error.
The right number of trees is found on validation data, for example by early stopping, rather than set as low as
possible, as the course suggests.

scikit-learn offers `GradientBoostingClassifier` and `GradientBoostingRegressor`, and the histogram-based
`HistGradientBoostingClassifier` and `HistGradientBoostingRegressor`. The course calls the histogram-based versions
experimental; they are not, and they can be orders of magnitude faster when there are more than tens of thousands of
samples, while the classic versions may suit small datasets better
([scikit-learn user guide](https://scikit-learn.org/stable/modules/ensemble.html)). The histogram-based versions also
handle missing values and categorical columns natively. Outside scikit-learn, XGBoost, LightGBM from Microsoft, and
CatBoost from Yandex, short for categorical boosting, which handles categorical features natively, are
widely used gradient boosting libraries.

## Stacking

**Stacking**, or stacked generalization ([Wolpert, 1992](https://doi.org/10.1016/S0893-6080(05)80023-1)), combines
**different kinds** of models, such as a logistic regression, a random forest, and a gradient boosting model, each of
which may capture part of the problem. Their predictions become the input of a **final estimator**, a meta-model that
learns how to combine them. To keep the final estimator from learning the base models' overconfidence on their own
training data, scikit-learn's `StackingClassifier` trains it on cross-validated predictions, made by each base model on
folds it did not train on ([scikit-learn user guide](https://scikit-learn.org/stable/modules/ensemble.html)). A
stacked model usually predicts about as well as its best base model and sometimes better, at a higher training cost.

AutoGluon extends stacking to several layers: the predictions of one layer of models, together with the original
features, train the next layer, and a diverse set of base models makes the stack stronger
([Erickson and colleagues, 2020](https://arxiv.org/abs/2003.06505)). {ref}`Table ML2.6 <tbl-ml2-ensembles>` compares
the three methods.

```{list-table} Table ML2.6: Bagging, boosting, and stacking compared
:header-rows: 1
:widths: 16 28 28 28
:name: tbl-ml2-ensembles

* - Method
  - How members differ
  - What it reduces
  - Training
* - Bagging and random forests
  - Same algorithm on bootstrap samples; forests also sample features at each split
  - Variance
  - Parallel and independent
* - Boosting
  - Same algorithm, each member fitted to the errors left by the earlier ones
  - Bias
  - Sequential
* - Stacking
  - Different algorithms, combined by a final model
  - Bias and variance, by combining strengths
  - Base models in parallel, then the final model
```

## Ensembles in one run

{ref}`Figure ML2.7 <fig-bk-ml2-ensembles>` sets the chapter out in six steps. Step 1 shows why a single deep tree is
unstable. Step 2 draws bootstrap samples. Steps 3 and 4 are bagging and the random forest. Step 5 is boosting, and
step 6 is stacking.

```{figure} ../_static/figures/bk_ml2_ensembles.*
:name: fig-bk-ml2-ensembles
:alt: Six numbered cards. Step 1, an ensemble combines many predictions, and one deep tree scores 1.000 on training data and 0.838 on the test set. Step 2, bootstrap samples draw rows with replacement and leave out about 37 percent of the rows each. Step 3, bagging trains one tree per sample and votes, lowering variance, and 10 trees score 0.877. Step 4, a random forest also samples features at every split, the square root of the feature count for classification, and 100 trees score 0.890. Step 5, boosting adds shallow trees that each fit the remaining error, and the mean squared error on a curve falls from 0.281 to 0.044 to 0.006 after 1, 5, and 50 trees; gradient boosting scores 0.878 and histogram boosting 0.892. Step 6, stacking trains a final model on cross-validated predictions of a forest and boosting and scores 0.883, and AutoGluon stacks several layers.
:width: 95%
:align: center
:class: anim-fig

Figure ML2.7: Ensembles: bagging, random forests, boosting, and stacking
```

The snippet below trains one tree and five ensembles on the same 3,000 synthetic rows as the tuning chapter and
scores each on the held-out test set, then boosts shallow trees by hand on a noisy sine curve. It ran on scikit-learn
1.10.0 and makes no AWS calls.

```python
# One tree against bagging, a random forest, gradient boosting, and stacking on the same data,
# plus boosting by hand on residuals. Synthetic data, scikit-learn only, no AWS calls.
import numpy as np
from sklearn.datasets import make_classification
from sklearn.ensemble import (BaggingClassifier, GradientBoostingClassifier, HistGradientBoostingClassifier,
                              RandomForestClassifier, StackingClassifier)
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

X, y = make_classification(n_samples=3000, n_features=20, n_informative=6, flip_y=0.05, random_state=0)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)

models = {
    "one deep tree": DecisionTreeClassifier(random_state=0),
    "bagging, 10 trees": BaggingClassifier(DecisionTreeClassifier(), n_estimators=10, random_state=0),
    "random forest, 100 trees": RandomForestClassifier(random_state=0),
    "gradient boosting": GradientBoostingClassifier(random_state=0),
    "histogram boosting": HistGradientBoostingClassifier(random_state=0),
    "stacking": StackingClassifier([("rf", RandomForestClassifier(random_state=0)),
                                    ("gb", GradientBoostingClassifier(random_state=0))],
                                   final_estimator=LogisticRegression()),
}
for name, model in models.items():
    model.fit(X_train, y_train)
    print(f"{name:25s} train {model.score(X_train, y_train):.3f}  test {model.score(X_test, y_test):.3f}")

# Boosting by hand: each shallow tree fits what the ensemble still gets wrong.
rng = np.random.default_rng(0)
x = rng.uniform(0, 6, 300).reshape(-1, 1)
target = np.sin(x).ravel() + rng.normal(0, 0.1, 300)
prediction = np.zeros(300)
for step in range(1, 51):
    residual = target - prediction                              # the error becomes the next target
    prediction += 0.3 * DecisionTreeRegressor(max_depth=2).fit(x, residual).predict(x)
    if step in (1, 5, 50):
        print(f"after {step:2d} trees: mean squared error {np.mean((target - prediction) ** 2):.3f}")
```

```text
one deep tree             train 1.000  test 0.838
bagging, 10 trees         train 0.990  test 0.877
random forest, 100 trees  train 1.000  test 0.890
gradient boosting         train 0.930  test 0.878
histogram boosting        train 1.000  test 0.892
stacking                  train 0.981  test 0.883
after  1 trees: mean squared error 0.281
after  5 trees: mean squared error 0.044
after 50 trees: mean squared error 0.006
```

The single tree memorizes its training data and scores 0.838 on the test set. Bagging ten copies of it raises that to
0.877, and the random forest's feature sampling reaches 0.890. Gradient boosting, with shallow trees of depth 3, fits
the training data less tightly, 0.930, yet generalizes about as well as bagging, and the histogram-based version
scores 0.892, the best here. Stacking lands between its two base models at 0.883, a reminder that it does not always
win. By hand, each new tree fitted to the residuals cuts the error, from 0.281 after one tree to 0.006 after fifty.

### Check your understanding: bagging and boosting

Try this question before you open the answer. A deep decision tree scores 99 percent on training data and 80 percent
on validation data. Which ensemble method targets this problem most directly?

- **A.** Gradient boosting, because adding trees in sequence lowers bias
- **B.** A stack of copies of the tree, because a final model corrects them
- **C.** A single tree with entropy, because its splits separate the classes better
- **D.** A random forest, because averaging many trees lowers variance

```{admonition} Answer
:class: dropdown
**D.** The gap between training and validation scores is high variance, which averaging trees trained on bootstrap
samples reduces. Boosting mainly lowers bias, which is not the problem here. Stacking needs different models, and
changing the split criterion rarely changes a tree much.
```

### Check your understanding: random forests

Try this question before you open the answer. In scikit-learn, how does a random forest classifier choose the features
a tree may use?

- **A.** It draws a random subset of the features once for each tree
- **B.** It draws a random subset of the features at every split
- **C.** It uses every feature at every split and samples only the rows
- **D.** It drops the features with the lowest variance before training

```{admonition} Answer
:class: dropdown
**B.** The subset, of size $\sqrt{n_\text{features}}$ by default, is drawn anew at each split, which decorrelates the
trees further than one subset per tree. Using every feature at every split is the default for regression forests, not
classification ones, and the forest does no variance-based feature dropping.
```

### Check your understanding: stacking

Try this question before you open the answer. Why does `StackingClassifier` train its final estimator on
cross-validated predictions of the base models?

- **A.** Predictions on rows a base model has seen take longer to compute
- **B.** Predictions on rows a base model has seen look better than they should
- **C.** The final estimator needs one row for each fold instead of each example
- **D.** The final estimator replaces the test set, so its inputs must be unseen

```{admonition} Answer
:class: dropdown
**B.** A final model trained on overconfident predictions would learn to trust the base models too much.
Cross-validated predictions come from folds each base model did not see. Cross-validation makes training slower, not
faster, the final estimator still gets one row per example, and a test set is still needed.
```

## Key takeaways

The points below summarize how ensembles combine models.

- An **ensemble** combines many models' predictions to average out instability, at the cost of compute and
  interpretability.
- **Bagging** trains models in parallel on **bootstrap samples**, drawn with replacement, and votes or averages; it
  lowers **variance**. In scikit-learn the base model is passed as `estimator`, not `base_estimator`.
- A **random forest** bags decision trees and samples features at **every split**, $\sqrt{n_\text{features}}$ by
  default for classification.
- **Boosting** trains models sequentially, each fitted to the remaining errors, which lowers **bias**; gradient boosting
  and its fast histogram-based version, XGBoost, LightGBM, and CatBoost are the common implementations.
- **Stacking** trains a final model on the cross-validated predictions of different base models; AutoGluon stacks
  several layers.

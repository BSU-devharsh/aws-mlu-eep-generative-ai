---
title: "Chapter 5: Hyperparameter Tuning"
---

(bk-ml2-tuning)=
# Chapter 5: Hyperparameter Tuning

Every algorithm in this module has settings that you choose before training: the depth of a tree, the learning rate
of gradient descent, the strength of a penalty. These **hyperparameters** change how well the model performs, how long
it trains, and what it costs. This chapter separates them from the parameters a model learns, sets up the data splits
that make tuning honest, and compares three ways to search for good values: grid search, randomized search, and
Bayesian search.

## Why it matters

A model is only as good as its settings, and the search for them is where most accidental cheating happens: a score
measured on the data used to choose the settings looks better than the model really is. The same discipline applies
to a Bedrock application, whose temperature, top-p, retrieval depth, and prompt are its hyperparameters, chosen on a
validation set and confirmed once on held-out test cases.

## Parameters and hyperparameters

**Parameters** are learned from the data during training: the weights and bias of a linear model, or the questions
and leaf values of a tree. **Hyperparameters** are set before training and control how the learning happens. Each
family of models has its own:

- k-nearest neighbors: the number of neighbors and the distance metric;
- decision trees: `max_depth`, `min_samples_leaf`, `class_weight`, and `criterion`;
- random forests and bagging: `n_estimators` and `max_samples`, plus the tree settings;
- gradient descent and regularized regression: the learning rate and the penalty strength `alpha`;
- neural networks: the learning rate, the number of hidden layers, and the activation functions.

No formula gives the best values. They are found by experiment: train with a setting, measure a metric such as
accuracy, precision, or mean squared error, and keep the setting that scores best. That search is **hyperparameter
tuning**, or hyperparameter optimization.

## Training, validation, and test sets

Tuning needs data that the model was not trained on, and the final check needs data that the tuning never saw. So the
data is split three ways, after shuffling so that each part looks like the whole:

- the **training set** fits the parameters;
- the **validation set** compares hyperparameter settings and chooses one;
- the **test set** is used once, at the end, to estimate how the chosen model will do on new data.

The validation and test sets must stay separate because the validation score helps make the choice. The setting that
wins on the validation set wins partly by luck, so its validation score is optimistic, while the test set, never used
for any choice, gives an unbiased estimate. After choosing, you can retrain the best setting on the training and
validation data together before the final test. How much data goes into each split depends on how much you have, how
many hyperparameters you tune, and how much data the algorithm needs; scikit-learn's `train_test_split` does the
splitting.

## K-fold cross-validation

A single validation set wastes data and gives a noisy score. **K-fold cross-validation** reuses the training set
instead. It splits the training data into $k$ folds, trains on $k - 1$ of them and validates on the remaining fold,
repeats until every fold has been the validation fold once, and averages the $k$ scores. With $k = 5$, each setting is
trained five times, and every training row is used for validation exactly once. scikit-learn's search classes use
5-fold cross-validation by default, and the test set stays outside the whole process.

## Grid search

**Grid search** tries every combination of the values you list. For a tree with five depths, 5, 10, 50, 100, and
250, and five leaf sizes, 15, 20, 25, 30, and 35, that is $5 \times 5 = 25$ settings, and with 5-fold
cross-validation, 125 fits. scikit-learn's `GridSearchCV` runs them, keeps the setting with the best average score in
`best_params_`, refits it on the whole training set, and then works like any estimator with `fit`, `predict`, and
`score`. Grid search is simple, exhaustive within its grid, and easy to run in parallel. Its cost multiplies with each
hyperparameter added, it can only try the values you list, which discretizes continuous settings, and it learns
nothing from earlier results.

## Randomized search

**Randomized search** samples a fixed number of settings, `n_iter`, 10 by default in scikit-learn's
`RandomizedSearchCV`, from lists or probability distributions. Seven samples with 5-fold cross-validation cost 35 fits
instead of 125. It may miss the single best combination, but it covers the space well for a fraction of the cost, it
handles continuous hyperparameters naturally, and its cost does not grow with the number of hyperparameters. When
every hyperparameter is given as a list, scikit-learn samples without replacement; when any is a distribution, it
samples with replacement
([scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.RandomizedSearchCV.html)).

The course writes the leaf-size distribution as `uniform(15,35,5)`. That call raises a `TypeError` in SciPy, and
`scipy.stats.uniform(15, 35)` would mean the interval from 15 to 50, because its arguments are a start and a width.
For an integer hyperparameter, use `randint(15, 36)`, which draws the integers 15 to 35; its upper bound is excluded.

## Bayesian search

Grid and randomized search ignore what they have already learned. **Bayesian search** keeps a record of the settings
it has tried and their scores, fits a probabilistic model of how the score depends on the settings, and uses it to
pick the next setting, balancing **exploration** of uncertain regions against **exploitation** of promising ones. It
usually reaches a good setting with fewer trials, but each trial depends on the ones before it, so it is only partly
parallel, and it has settings of its own.

The course points to scikit-optimize's `BayesSearchCV`. The original scikit-optimize repository was archived on
February 28, 2024 and is read-only ([scikit-optimize on GitHub](https://www.Github.com/scikit-optimize/scikit-optimize/issues)),
and later releases come from a fork by another maintainer, so check the package's status before you depend on it. On
AWS, SageMaker AI automatic model tuning offers four strategies: grid search, random search, Bayesian optimization,
and Hyperband, a multi-fidelity method that stops poorly performing training jobs early
([SageMaker AI documentation](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-how-it-works.html)).
AWS advises Hyperband for large jobs, random search for the most parallel jobs, and grid search when you need to
reproduce a tuning job exactly
([SageMaker AI best practices](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-considerations.html)).

## Tuning in one run

{ref}`Figure ML2.6 <fig-bk-ml2-tuning>` collects the chapter in six steps. Step 1 separates parameters from
hyperparameters. Step 2 splits the data three ways. Step 3 is k-fold cross-validation. Steps 4 and 5 compare grid and
randomized search on the same tree, and step 6 is Bayesian search and the strategies SageMaker AI offers.

```{figure} ../_static/figures/bk_ml2_tuning.*
:name: fig-bk-ml2-tuning
:alt: Six numbered cards. Step 1, parameters are learned weights while hyperparameters such as max_depth, the learning rate, and alpha are set before training. Step 2, a training set fits, a validation set chooses settings, and a test set is used once at the end because the validation score is biased by the choice. Step 3, 5-fold cross-validation trains on 4 folds and validates on 1, five times, and averages the scores. Step 4, grid search tries 5 depths times 5 leaf sizes, 25 settings and 125 fits, and its best scores 0.868 in cross-validation and 0.857 on the test set. Step 5, randomized search tries 7 settings in 35 fits and scores 0.865 and 0.852, with randint for integers, while the slide's uniform(15, 35, 5) raises a TypeError. Step 6, Bayesian search learns from past results to balance exploration and exploitation, and SageMaker AI offers Bayesian, Hyperband, random, and grid strategies.
:width: 95%
:align: center
:class: anim-fig

Figure ML2.6: Hyperparameter tuning: choosing settings on validation data, testing once
```

The snippet below tunes a decision tree on 3,000 synthetic rows with the course's grid, then with seven random
draws, and scores each winner once on a held-out test set. It ran on scikit-learn 1.10.0 and makes no AWS calls.

```python
# Grid search versus randomized search for a decision tree, with a held-out test set.
# Synthetic data, scikit-learn only, no AWS calls.
from scipy.stats import randint
from sklearn.datasets import make_classification
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV, train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_classification(n_samples=3000, n_features=20, n_informative=6, flip_y=0.05, random_state=0)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)

base = DecisionTreeClassifier(random_state=0)
print(f"untuned tree: test accuracy {base.fit(X_train, y_train).score(X_test, y_test):.3f}, depth {base.get_depth()}")

grid = {"max_depth": [5, 10, 50, 100, 250], "min_samples_leaf": [15, 20, 25, 30, 35]}       # 5 x 5 = 25 settings
dist = {"max_depth": [5, 10, 50, 100, 250], "min_samples_leaf": randint(15, 36)}           # integers 15 to 35
for name, search in [("grid", GridSearchCV(base, grid, cv=5)),
                     ("random", RandomizedSearchCV(base, dist, n_iter=7, cv=5, random_state=0))]:
    search.fit(X_train, y_train)                                  # cross-validation on the training set only
    fits = len(search.cv_results_["params"]) * search.n_splits_
    print(f"{name:6s} search: {fits} fits, best {search.best_params_}, "
          f"CV accuracy {search.best_score_:.3f}, test accuracy {search.score(X_test, y_test):.3f}")
```

```text
untuned tree: test accuracy 0.838, depth 22
grid   search: 125 fits, best {'max_depth': 10, 'min_samples_leaf': 15}, CV accuracy 0.868, test accuracy 0.857
random search: 35 fits, best {'max_depth': 50, 'min_samples_leaf': 16}, CV accuracy 0.865, test accuracy 0.852
```

Both searches beat the untuned tree, which grew to depth 22 and scored 0.838 on the test set. The grid search found
depth 10 and leaves of at least 15 rows in 125 fits; the randomized search found a different but nearly equal setting
in 35 fits, more than three times fewer. Both winners score lower on the test set than in cross-validation, 0.857
against 0.868 and 0.852 against 0.865: the validation score was optimistic because it was used to choose, which is why
the test set is kept apart.

### Check your understanding: parameters and hyperparameters

Try this question before you open the answer. Which of these is a hyperparameter rather than a parameter?

- **A.** The feature that a decision tree tests at its root
- **B.** The weight that a linear regression gives to living area
- **C.** The maximum depth allowed for a decision tree
- **D.** The intercept that a logistic regression ends up with

```{admonition} Answer
:class: dropdown
**C.** The maximum depth is set before training and controls how the tree is learned. The root's feature, the weight,
and the intercept are all learned from the data during training.
```

### Check your understanding: why a separate test set

Try this question before you open the answer. A team tunes 200 settings with 5-fold cross-validation and reports the
best cross-validation score as the model's expected accuracy. What is wrong?

- **A.** The best of 200 scores is biased upward, so a separate test set is needed
- **B.** The folds overlap in their training rows, so 2 folds should replace the 5
- **C.** The score averages five folds, so the highest fold should be reported instead
- **D.** The score comes from held-out folds, so it needs no correction or further check

```{admonition} Answer
:class: dropdown
**A.** The folds are held out from each fit, but the score also chose the winner among 200 settings, so the winner's
score includes luck. Only data that played no part in any choice gives an unbiased estimate. Fewer folds do not remove
the selection bias, and reporting the highest fold adds more of it.
```

### Check your understanding: the cost of grid search

Try this question before you open the answer. A grid has 4 values for each of 3 hyperparameters, and the search uses
5-fold cross-validation. How many models does `GridSearchCV` fit before its final refit?

- **A.** 12
- **B.** 60
- **C.** 64
- **D.** 320

```{admonition} Answer
:class: dropdown
**D.** The grid has $4 \times 4 \times 4 = 64$ settings, and each is fitted 5 times, so $64 \times 5 = 320$ fits, plus
one refit of the winner on the whole training set. The count of 64 is settings, not fits, and 12 and 60 come from
adding the 4 values instead of multiplying them.
```

## Key takeaways

The points below summarize how to tune hyperparameters honestly.

- **Parameters** are learned in training; **hyperparameters** are set before it and change accuracy, training time,
  and cost.
- Split the data into **training**, **validation**, and **test** sets; the validation score is biased by the choice it
  makes, so the test set is used once, at the end.
- **K-fold cross-validation** trains $k$ times and validates every row once; scikit-learn's searches use 5 folds by
  default.
- **Grid search** tries every combination and its cost multiplies with each hyperparameter; **randomized search**
  samples a fixed number of settings, with `randint` for integers; **Bayesian search** learns from earlier trials.
- On AWS, **SageMaker AI automatic model tuning** offers grid, random, Bayesian, and Hyperband strategies; the original
  scikit-optimize repository is archived.

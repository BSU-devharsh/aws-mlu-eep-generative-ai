---
title: "Chapter 3: Decision Trees"
---

(bk-ml2-trees)=
# Chapter 3: Decision Trees

A decision tree predicts by asking a series of questions about the features, such as *is the weather sunny?* or *is
x2 at most 5?*, and following the answers to a final answer. Trees work for classification and regression, read like a
flowchart, and are the building block of random forests and gradient boosting, the ensembles of this module's last
chapter. This chapter shows how a tree makes predictions, how an algorithm chooses its questions by measuring
impurity, and how to keep a tree from memorizing its training data.

## Why it matters

Trees are the first model in this module that learns its own structure from the data, and they are still among the
strongest models for tabular data once they are combined into ensembles. The idea of choosing each split to reduce
impurity reappears in how gradient boosting builds its trees and in how feature importance is reported for them.

## The parts of a tree

A tree starts with the whole dataset at the top and splits it as it goes down. The **root node** is the first
question. **Split nodes**, also called decision nodes, internal nodes, or parent nodes, ask further questions; the
root is a split node too. **Leaf nodes** ask nothing: each holds the value the tree returns, a class for
classification or a number for regression. Each question sends every row down one branch, so the leaves partition
the data.

The course builds a tree by hand on a small two-feature dataset. Plotting the rows with x1 across and x2 up, a first
question, *x2 at most 5?*, separates the points almost perfectly: every point above the line is class 1, and only one
point below it is not class 0. A second question on x1, at 4.5, splits the lower region again, and a third question on
x2, at 3, separates the last two points. Each question draws a straight line parallel to one axis, so a tree carves the
feature space into rectangles. To **predict**, you start at the root, answer each question for the new row, and
return the value of the leaf you reach, whether or not the row was in the training data.

## Measuring impurity

To choose a question automatically, an algorithm needs a number for how well a split separates the classes.
**Impurity** is that number: it is low when a node holds mostly one class and high when the classes are mixed. Two
measures are common, both computed from $p_k$, the share of class $k$ in the node
([scikit-learn user guide](https://scikit-learn.org/stable/modules/tree.html)):

- **Gini impurity**, $1 - \sum_k p_k^2$, is 0 for a pure node and 0.5 for an even split of two classes.
- **Entropy**, $-\sum_k p_k \log_2 p_k$, is 0 for a pure node and 1 bit for an even split of two classes.

**Information gain** is the impurity before a split minus the weighted average impurity of the children after it,
each child weighted by its share of the rows. A good question has a large gain.

The course works an example on 14 package deliveries, 9 on time and 5 late, described by the weather (sunny,
overcast, or rainy), the demand (high or normal), and the address (correct or misspelled). Before any split, the Gini
impurity is $1 - (9/14)^2 - (5/14)^2 = 0.46$. Splitting on weather gives sunny with 2 on time and 3 late, overcast
with 4 on time, and rainy with 3 on time and 2 late; the weighted Gini impurity after the split is 0.34, so the gain is
0.12. Demand gains 0.09 and address 0.03, so weather becomes the root. The counts are those of the classic example in
J. R. Quinlan's 1986 paper on ID3, with the activity relabeled
([Quinlan, 1986](https://doi.org/10.1007/BF00116251)).

## ID3 and CART

The course presents the **Iterative Dichotomiser 3 (ID3)** algorithm, which grows a tree from the top down:

1. choose the best feature and condition to split on;
2. separate the training rows by that feature;
3. stop when a node holds one class or no features are left, making it a leaf, and otherwise repeat on each child.

Two details differ from the slides. ID3, which Quinlan published in 1986, measures gain with entropy, not Gini
impurity, and it builds a multiway tree, with one branch per value of a categorical feature
([scikit-learn user guide](https://scikit-learn.org/stable/modules/tree.html)). The slides compute their gains with
Gini impurity, which belongs to **CART** (Classification and Regression Trees). CART makes only binary splits, on a
threshold for a numerical feature, supports regression targets, and is what scikit-learn implements: the library
uses an optimized version of CART, with `criterion="gini"` by default and `"entropy"` or `"log_loss"` as options.
On the delivery data both criteria pick weather first, with entropy gains of 0.25 bits for weather, 0.15 for demand,
and 0.05 for address. {ref}`Table ML2.3 <tbl-ml2-tree-algorithms>` compares the algorithms.

```{list-table} Table ML2.3: ID3, C4.5, and CART compared
:header-rows: 1
:widths: 16 28 28 28
:name: tbl-ml2-tree-algorithms

* - Algorithm
  - Splits
  - Impurity
  - Notes
* - ID3 (Quinlan, 1986)
  - Multiway, one branch per category
  - Entropy, as information gain
  - Categorical features and targets only
* - C4.5 (Quinlan, 1993)
  - Multiway, with intervals for numerical features
  - Entropy, as gain ratio
  - Successor to ID3; converts trees to if-then rules
* - CART (Breiman and colleagues, 1984)
  - Binary, a threshold or a group of categories
  - Gini impurity, or entropy
  - Classification and regression; scikit-learn's algorithm
```

## Keeping a tree from memorizing

Grown until every leaf is pure, a tree fits its training data perfectly, noise included, and generalizes badly.
scikit-learn's `DecisionTreeClassifier` grows the tree fully by default, so you limit it
([scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html)):

- `max_depth` caps the number of questions on any path;
- `min_samples_leaf` requires every leaf to keep at least that many training rows, which smooths the predictions;
- `ccp_alpha` applies **minimal cost-complexity pruning**, which grows the full tree and then removes the branches
  that reduce impurity least per leaf they add.

These settings are hyperparameters, chosen on validation data as the tuning chapter of this module shows. Trees need
no feature scaling, because each question looks at one feature at a time.

Trees in scikit-learn read only numbers until version 1.10. Since then, `DecisionTreeClassifier`, the regressor, and
the random forest and extra-trees classes accept `categorical_features="from_dtype"` and split pandas or polars
categorical columns directly, sending any group of categories to each side. The documentation sets the limits: at
most 255 categories per feature, missing values as `np.nan`, unknown categories at prediction time treated as
missing, and, with the default splitter, support only for binary classification and single-output regression
([scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html)).
Other targets and other models still need the encoders of {doc}`02-feature-engineering`.

## A tree in one run

{ref}`Figure ML2.3 <fig-bk-ml2-decision-tree>` puts the chapter in six steps. Step 1 names the parts of a tree.
Step 2 defines Gini impurity and entropy. Step 3 computes the impurity of the 14 deliveries before any split. Step 4
compares the information gain of the three features. Step 5 contrasts ID3 and CART on the same data, and step 6 lists
the settings that stop a tree before it memorizes the data.

```{figure} ../_static/figures/bk_ml2_decision_tree.*
:name: fig-bk-ml2-decision-tree
:alt: Six numbered cards. Step 1, a decision tree's root node asks the first question, split nodes ask more, and leaf nodes return the prediction. Step 2, Gini impurity is 1 minus the sum of squared class shares, 0 when pure and 0.5 at an even two-class split, and entropy is 0 when pure and 1 bit at an even split. Step 3, the 14 deliveries, 9 on time and 5 late, have Gini impurity 0.46. Step 4, information gain is impurity before minus weighted impurity after, and weather gains 0.12 by Gini and 0.25 bits by entropy, demand 0.09 and 0.15, address 0.03 and 0.05, so weather is the root. Step 5, ID3 from 1986 uses entropy and one branch per category and builds 5 leaves, while CART, which scikit-learn implements, makes binary splits and builds 7 leaves. Step 6, max_depth, min_samples_leaf, and ccp_alpha stop overfitting, and scikit-learn 1.10 splits on up to 255 categories natively.
:width: 95%
:align: center
:class: anim-fig

Figure ML2.3: Building a decision tree: questions, impurity, and information gain
```

The snippet below rebuilds the course's delivery example as a 14-row table with the slide's counts. It computes the
Gini and entropy gains of each feature, grows an ID3 tree in about ten lines, and fits scikit-learn's CART tree on the
same table, once with native categorical splits and once on one-hot columns. It ran on scikit-learn 1.10.0 and makes
no AWS calls.

```python
# Impurity, information gain, and an ID3 tree on the course's 14-delivery example,
# then scikit-learn's CART tree on the same table. No AWS calls.
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

rows = """sunny high correct late|sunny high misspelled late|overcast high correct on_time
rainy high correct on_time|rainy normal correct on_time|rainy normal misspelled late
overcast normal misspelled on_time|sunny high correct late|sunny normal correct on_time
rainy normal correct on_time|sunny normal misspelled on_time|overcast high misspelled on_time
overcast normal correct on_time|rainy high misspelled late"""
df = pd.DataFrame([r.split() for r in rows.replace("\n", "|").split("|")],
                  columns=["weather", "demand", "address", "delivery"])

gini = lambda y: 1 - sum((y.value_counts(normalize=True)) ** 2)
entropy = lambda y: -sum(p * np.log2(p) for p in y.value_counts(normalize=True))

def gain(d, feature, impurity):
    after = sum(len(g) / len(d) * impurity(g["delivery"]) for _, g in d.groupby(feature))
    return impurity(d["delivery"]) - after

for f in ["weather", "demand", "address"]:
    print(f"{f:8s} Gini gain {gain(df, f, gini):.3f}   entropy gain {gain(df, f, entropy):.3f}")

def id3(d, features, depth=0):                       # multiway splits on categories, entropy, stop when pure
    labels = d["delivery"]
    if labels.nunique() == 1 or not features:
        print("    " * depth + "-> " + labels.mode()[0]); return
    best = max(features, key=lambda f: gain(d, f, entropy))
    for value, g in d.groupby(best):
        print("    " * depth + f"{best} = {value}")
        id3(g, [f for f in features if f != best], depth + 1)

id3(df, ["weather", "demand", "address"])

X = df[["weather", "demand", "address"]].astype("category")
X_onehot, y = pd.get_dummies(X), df["delivery"]
native = DecisionTreeClassifier(categorical_features="from_dtype", random_state=0).fit(X, y)
onehot = DecisionTreeClassifier(random_state=0).fit(X_onehot, y)
for name, tree, data in [("native categories", native, X), ("one-hot columns", onehot, X_onehot)]:
    print(f"CART on {name}: depth {tree.get_depth()}, leaves {tree.get_n_leaves()}, "
          f"training accuracy {tree.score(data, y):.2f}")
```

```text
weather  Gini gain 0.116   entropy gain 0.247
demand   Gini gain 0.092   entropy gain 0.152
address  Gini gain 0.031   entropy gain 0.048
weather = overcast
    -> on_time
weather = rainy
    address = correct
        -> on_time
    address = misspelled
        -> late
weather = sunny
    demand = high
        -> late
    demand = normal
        -> on_time
CART on native categories: depth 4, leaves 7, training accuracy 1.00
CART on one-hot columns: depth 4, leaves 7, training accuracy 1.00
```

The gains match the slides, 0.12, 0.09, and 0.03 with Gini impurity, and entropy ranks the features the same way.
ID3 needs only two levels and five leaves: overcast deliveries are always on time, rainy ones depend on the address,
and sunny ones on the demand. CART, limited to binary splits and choosing each one greedily, needs four levels and
seven leaves to fit the same 14 rows. All three trees are perfect on their training data, which on 14 rows says
nothing about new deliveries; that is the job of the validation methods in the tuning chapter.

### Check your understanding: impurity

Try this question before you open the answer. A node holds 8 examples, 4 of each of two classes. What is its Gini
impurity?

- **A.** 0.25
- **B.** 0.75
- **C.** 0.5
- **D.** 1.0

```{admonition} Answer
:class: dropdown
**C.** $1 - (4/8)^2 - (4/8)^2 = 1 - 0.25 - 0.25 = 0.5$, the maximum for two classes. The value 0.25 is one squared
share, and 0.75 subtracts only one of the two. Entropy, not Gini impurity, reaches 1 bit at an even two-class split.
```

### Check your understanding: ID3 and scikit-learn

Try this question before you open the answer. Which statement about scikit-learn's `DecisionTreeClassifier` is
correct?

- **A.** It implements an optimized ID3, with one branch per category and entropy by default
- **B.** It implements an optimized CART, with binary splits and Gini impurity by default
- **C.** It implements an optimized CART, with multiway splits and log loss by default
- **D.** It implements an optimized C4.5, with binary splits and gain ratio by default

```{admonition} Answer
:class: dropdown
**B.** scikit-learn uses an optimized version of CART, which makes binary splits and uses Gini impurity by default,
with entropy or log loss as options. ID3 builds multiway trees with entropy, and C4.5 extends ID3 with the gain ratio.
```

### Check your understanding: a perfect training score

Try this question before you open the answer. A fully grown decision tree scores 100 percent on its training data and
71 percent on validation data. Which change is most likely to help?

- **A.** Limit the depth or the smallest leaf, so the tree cannot memorize rows
- **B.** Remove the maximum depth, so the tree can keep splitting until it is pure
- **C.** Standardize all the features, so no single column dominates the splits
- **D.** Switch from Gini impurity to entropy, so the splits generalize better

```{admonition} Answer
:class: dropdown
**A.** The gap between training and validation scores is overfitting, and `max_depth`, `min_samples_leaf`, or
cost-complexity pruning with `ccp_alpha` makes the tree simpler. Growing it further makes the gap worse, scaling does
not change a tree, and the two criteria usually choose similar splits.
```

## Key takeaways

The points below summarize how decision trees learn.

- A tree routes each row from the **root** through **split nodes** to a **leaf**, whose value is the prediction; each
  question cuts the feature space along one axis.
- **Impurity** measures how mixed a node is: **Gini impurity** is 0 when pure and 0.5 at an even two-class split, and
  **entropy** is 0 when pure and 1 bit at an even split.
- **Information gain** is impurity before a split minus the weighted impurity after it; the feature with the largest
  gain becomes the next question.
- **ID3** uses entropy and multiway splits on categories; **CART**, which scikit-learn implements, uses binary splits
  and Gini impurity by default and also handles regression.
- Fully grown trees **overfit**; limit them with `max_depth`, `min_samples_leaf`, or `ccp_alpha`. Since scikit-learn
  1.10, trees and forests can split on up to 255 categories natively for binary classification and regression.

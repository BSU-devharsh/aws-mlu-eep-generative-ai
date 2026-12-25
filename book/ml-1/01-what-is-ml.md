---
title: "Chapter 1: Machine Learning, Data, and Types of Problems"
---

# Chapter 1: Machine Learning, Data, and Types of Problems

Machine learning (ML) is the practice of letting a computer learn a task's rules from examples instead of having a
person write them. This chapter builds that idea from one small business problem, then names the parts of every ML
system, the kinds of data it learns from, the kinds of problems it solves, and the questions that decide whether ML is
worth using at all.

## Why it matters

Every generative AI system in this book is an ML model. The vocabulary of this chapter, features, labels, training,
and prediction, is the vocabulary of foundation models too, and the question of when not to use ML applies to them
with even more force, because they cost more to run and are harder to explain.

## From rules to a learned model

Suppose authors keep asking what to charge for their books, and you are asked for an app that suggests a price. A
first attempt is a rule: if a book has more than 200 pages, suggest 30 dollars, and otherwise 15. It fails at once. A
1,000-page book gets the same price as a 201-page one, and the rule ignores whether the book is a hardcover or a
paperback, fiction or nonfiction. Adding rules for format and genre multiplies the cases, eight prices for just two
page bands, and the rules still miss the subject, the author's popularity, and the next factor someone thinks of. Hand
written rules do not scale to problems like this.

ML replaces the rules with three things. **Data** is past information relevant to the prediction, here the books that
sold and their prices. An **algorithm** is a pre-built mathematical procedure that tells the computer how to learn
from that data. The **model** is what training produces: a mathematical function whose parameters were set from the
data, which turns **new data** into an answer. {ref}`Figure ML1.1 <fig-bk-ml-rules-vs-learning>` follows the book
pricing problem from rules to a model in six steps. Steps 1 and 2 are the rules and why they break, step 3 is the data,
step 4 is the algorithm that fits a weighted combination of features, step 5 is a prediction for a new book, and step 6
carries the same ideas to images and text.

```{figure} ../_static/figures/bk_ml_rules_vs_learning.*
:name: fig-bk-ml-rules-vs-learning
:alt: Six numbered cards about suggesting a price for a book. Step 1, a hand-written rule of 30 dollars above 200 pages and 15 otherwise misprices long books and ignores format and genre. Step 2, more rules multiply and still miss authors and subjects. Step 3, data with one row per book, features such as pages, genre, and condition, and the sale price as the label. Step 4, an algorithm fits weights so the prediction is a weighted combination of features. Step 5, the model suggests a price for a new book. Step 6, the same ideas cover images, where pixels are features, and text, where words are features.
:width: 95%
:align: center
:class: anim-fig

Figure ML1.1: From hand-written rules to a model that learns its rules from data
```

## Features, labels, and the kinds of data

In a table of past sales, each **row** is one example and each **column** is a variable. The columns the model reads
are **features**, such as pages, genre, format, condition, and the month and year of sale. The column it predicts is
the **label**, here the sale price. Written as numbers, one row of features is a **feature vector**, and the model in
step 4 of the figure predicts a price as a weighted combination of those numbers plus a constant, with weights chosen
during training.

Three kinds of data cover most ML work.

- **Tabular data** is rows and columns, like the sales table.
- **Image data** stores each example as a file; the features are the pixels and their relationships, and a label might
  name the animal in the picture.
- **Text data** stores each example as a sentence, review, or document; the features are characters or words, and a
  label might be whether a review is positive.

**Multimodal** data combines kinds, for example a product listing with a table of attributes, a description, and a
photo. The book's later modules follow the same path: tabular data in ML Modules 2 and 3, text and images in the deep
learning modules, and all three in generative AI.

## Types of ML and types of problems

**Supervised learning** trains on examples that carry labels and learns to predict the label from the features; its
performance can be measured directly against known answers. **Unsupervised learning** trains on examples without
labels and looks for structure, such as groups of similar items or unusual cases; its evaluation is usually indirect,
because there is no right answer to compare with. {ref}`Table ML1.2 <tbl-ml1-problem-types>` lists the common problem
types with an example of each and models often used for them.

```{list-table} Table ML1.2: Common ML problem types
:header-rows: 1
:widths: 18 30 26 26
:name: tbl-ml1-problem-types

* - Problem type
  - What it predicts or finds
  - Example
  - Models often used
* - Regression (supervised)
  - A number
  - The sale price of a book or a house
  - Linear regression, decision trees, k-nearest neighbors, neural networks
* - Classification (supervised)
  - A category
  - A book's genre; whether a learner will answer a word correctly
  - Logistic regression, decision trees, support vector machines, neural networks
* - Ranking
  - An order of items by relevance
  - The most likely next order for a customer
  - Pointwise and pairwise ranking models, collaborative filtering
* - Recommendation
  - Relevant items from past behavior
  - Hotels to suggest for a large event
  - Collaborative filtering, matrix factorization, deep learning
* - Clustering (unsupervised)
  - Groups of similar examples
  - Automatic tags for a library of images
  - K-means, hierarchical clustering
* - Anomaly detection
  - Outliers
  - Fraudulent listings or transactions
  - Density-based and model-based detectors, deep learning
```

The snippet below runs the book pricing problem on synthetic data. It compares the two-price rule with a linear model
whose weights are learned from 1,500 past sales, scores both on 500 books neither has seen, and makes no AWS calls.

```python
import numpy as np

# Suggesting book prices: a hand-written rule against a model that learns its weights from past sales.
# Synthetic data, no AWS calls.
rng = np.random.default_rng(7)
n = 2000
pages = rng.integers(80, 1200, n)
hardcover = rng.integers(0, 2, n)
nonfiction = rng.integers(0, 2, n)
popular_author = rng.integers(0, 2, n)
price = 6 + 0.02 * pages + 9 * hardcover + 5 * nonfiction + 7 * popular_author + rng.normal(0, 2, n)

X = np.column_stack([pages, hardcover, nonfiction, popular_author, np.ones(n)])   # features plus a bias column
train, test = slice(0, 1500), slice(1500, n)                                      # learn on 1,500 books, check on 500

rule = np.where(pages[test] > 200, 30.0, 15.0)                                    # the hand-written rule
w, *_ = np.linalg.lstsq(X[train], price[train], rcond=None)                       # learn the weights from data
model = X[test] @ w

mae = lambda p: np.mean(np.abs(p - price[test]))
print(f"mean absolute error on 500 unseen books: rule {mae(rule):.2f} dollars, learned model {mae(model):.2f} dollars")
print("learned weights: pages {:.3f}, hardcover {:.2f}, nonfiction {:.2f}, popular author {:.2f}, base {:.2f}".format(*w))
novel = np.array([150, 0, 0, 0, 1])                                               # a 150-page paperback novel
print(f"suggested price for a 150-page paperback novel by a new author: {novel @ w:.2f} dollars")
```

```text
mean absolute error on 500 unseen books: rule 6.84 dollars, learned model 1.62 dollars
learned weights: pages 0.020, hardcover 8.92, nonfiction 4.97, popular author 6.90, base 6.18
suggested price for a 150-page paperback novel by a new author: 9.15 dollars
```

The rule is off by almost 7 dollars a book on average, and the learned model by about 1.6. Training recovered the
weights that generated the data, about 2 cents a page and 9 dollars for a hardcover, without anyone writing them down.
Real data will not follow a formula this neatly, which is why the next chapter's lifecycle exists.

## Is ML the right tool?

Not every problem needs ML. It tends to fit when the problem is **complex**, with many interacting factors, when it
needs to **scale** to many cases, when it must **adapt** as data changes, and when the goal is **specific and
measurable**. It is the wrong tool when a simple, traditional algorithm already works, when the task needs 100 percent
accuracy, or when every decision must be fully interpretable. The course organizes this judgment into **ML decision
questions**:

1. What makes this problem suitable for ML?
2. What business goal would an ML solution achieve?
3. Which kind of model, regression, classification, or clustering, fits the problem?
4. What data is needed, and is it available and relevant?
5. How accurate does the model need to be to be useful?

For example, an online catalog with missing product colors suits ML: there are too many products to label by hand,
the goal is that customers find what they search for, a classifier can predict the color from product images, the
images already exist, and a model that is right most of the time already helps if people review uncertain cases.

### Check your understanding: choosing the problem type

Try this question before you open the answer. A bookseller has no record of which listings were fraudulent but wants
to flag listings that look unlike the rest. Which type of ML problem is this?

- **A.** Classification, which predicts a category
- **B.** Regression, which predicts a number
- **C.** Anomaly detection, which needs no labels
- **D.** Ranking, which orders items by relevance

```{admonition} Answer
:class: dropdown
**C.** Without labels, classification and regression have nothing to learn from. Anomaly detection, or clustering,
looks for listings that do not fit the patterns of the rest. Ranking orders items by relevance to a query and does not
say which ones are unusual.
```

### Check your understanding: when not to use ML

Try this question before you open the answer. Which requirement is the strongest sign that ML is the wrong tool?

- **A.** The outcome depends on many factors that interact
- **B.** The system must handle millions of cases every day
- **C.** Every decision must be exactly right and fully explained
- **D.** The patterns in the data change from month to month

```{admonition} Answer
:class: dropdown
**C.** ML models make some errors and are often hard to explain fully, so a requirement of perfect accuracy and full
explanation points to rules or a traditional algorithm. Complex interactions, scale, and changing data are reasons to
consider ML.
```

## Key takeaways

The points below summarize the vocabulary this chapter introduced.

- ML learns a task's rules from **data** with an **algorithm**, producing a **model** that turns new data into answers;
  hand-written rules break as the cases multiply.
- **Features** are the inputs and the **label** is the output to predict; tabular, image, text, and multimodal data all
  fit this frame.
- **Supervised** learning uses labels and is measured directly; **unsupervised** learning finds structure without
  labels. Regression, classification, ranking, recommendation, clustering, and anomaly detection are the common
  problem types.
- Use the **ML decision questions** to check that a problem is complex, scalable, adaptive, and measurable, and do not
  use ML where a simple algorithm works or where perfect accuracy and full interpretability are required.

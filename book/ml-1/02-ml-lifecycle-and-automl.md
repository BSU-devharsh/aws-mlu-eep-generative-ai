---
title: "Chapter 2: The ML Lifecycle, Notebooks, and AutoML"
---

# Chapter 2: The ML Lifecycle, Notebooks, and AutoML

A model is the output of a process, and most of the work, and most of the mistakes, happen in that process rather than
in the algorithm. This chapter walks through the ML lifecycle, explains how to tell an underfit model from an overfit
one, introduces the notebook environment the labs run in, and shows how AutoML tools such as AutoGluon automate much
of the lifecycle.

## The ML lifecycle

{ref}`Figure ML1.2 <fig-bk-ml-lifecycle>` follows a project in six steps. Step 1 defines the problem. Step 2 processes
the data. Step 3 trains. Step 4 evaluates and tunes. Step 5 tests once and deploys the model for inference. Step 6 is
AutoML, which automates steps 2 to 4.

```{figure} ../_static/figures/bk_ml_lifecycle.*
:name: fig-bk-ml-lifecycle
:alt: Six numbered cards. Step 1, define the problem and translate the business objective into an ML task. Step 2, process the data by merging, cleaning, converting to numbers, and splitting into training, validation, and test sets. Step 3, train by comparing predictions with labels. Step 4, evaluate and tune, where an underfit model is poor on both sets and an overfit model is good on training data and poor on validation data. Step 5, test once on held-out data, deploy, and run inference on new data. Step 6, AutoML tools such as AutoGluon automate preprocessing, splitting, model selection, tuning, and ensembling.
:width: 95%
:align: center
:class: anim-fig

Figure ML1.2: The machine learning lifecycle, and the steps AutoML automates
```

**Define the problem.** Start from a business objective, such as making sure every product in a catalog has a price
so it can be shown to customers, and translate it into an ML task: predict the missing price, a numerical value, which
makes it a regression problem.

**Process the data.** Merge files from different sources, clean missing or skewed values, and convert every value to a
number, because models compute with numbers. Then split the prepared data into three sets. The **training set** is
what the model learns from, the **validation set** is used to compare models and settings without touching the final
check, and the **test set** is held back for a single, final measurement.

**Train.** A supervised model learns by comparing its predictions with the true labels and adjusting itself to reduce
the error; an unsupervised model learns by grouping examples that are similar by some measure, such as distance.

**Evaluate and tune.** For regression, measure the distance between each prediction and its label, squared or
absolute, and average it over the data, as in the mean squared error. For classification, compare predicted and true
classes and summarize them as ratios, such as **accuracy**, the share of correct predictions. Comparing the training
score with the validation score diagnoses the fit:

- An **underfit** model is too simple to capture the pattern, so it does poorly on both sets. This is high **bias**.
- An **overfit** model memorizes the training data, noise included, so it does well on training data and poorly on
  validation data. This is high **variance**: small changes in the data change the model a lot.
- A model that fits appropriately captures the underlying relationship and does about as well on both. Moving from
  too simple to too complex trades bias for variance.

Five levers improve the fit: different or more data, **hyperparameters**, which are the settings of training such as
a time budget, a dropout rate, or an activation function, **regularization**, better preprocessing, and a different
model architecture.

**Test, deploy, and infer.** Once validation results are good enough for the business goal, measure the chosen model
once on the test set, deploy it, and use it for **inference**: predictions on new data that are shown to users or sent
to other systems. A deployed model is monitored and retrained as the data changes.

The snippet below runs steps 2 to 5 on 60 noisy points from a sine curve. It splits the points 60/20/20, fits
polynomials of growing degree to the training set, and compares training and validation error, with no AWS calls.

```python
import numpy as np

# The lifecycle in miniature: split the data, train models of growing complexity, compare training and validation
# error, pick by validation, and test once. Synthetic data, no AWS calls.
rng = np.random.default_rng(3)
x = rng.uniform(-3, 3, 60)
y = np.sin(x) + 0.3 * rng.normal(size=60)                         # the true pattern plus noise
idx = rng.permutation(60)
tr, va, te = idx[:36], idx[36:48], idx[48:]                       # 60 percent train, 20 validation, 20 test

mse = lambda d, ids: np.mean((np.polyval(np.polyfit(x[tr], y[tr], d), x[ids]) - y[ids]) ** 2)
print("degree   training MSE   validation MSE")
for d in (1, 3, 5, 9, 13):
    print(f"{d:>6}   {mse(d, tr):12.3f}   {mse(d, va):14.3f}")
best = min((1, 3, 5, 9, 13), key=lambda d: mse(d, va))
print(f"chosen by validation: degree {best}; test MSE, measured once: {mse(best, te):.3f}")
```

```text
degree   training MSE   validation MSE
     1          0.213            0.342
     3          0.107            0.100
     5          0.085            0.132
     9          0.075            0.924
    13          0.065          389.935
chosen by validation: degree 3; test MSE, measured once: 0.166
```

Degree 1, a straight line, underfits: both errors are high. Degree 3 fits: training and validation errors are both low
and close. From degree 9 the training error keeps falling while the validation error climbs, to about 390 at degree
13, the signature of overfitting. Choosing by validation picks degree 3, and the test set, used once, gives an honest
estimate of about 0.17. Choosing by test error would have turned the test set into a second validation set and
removed the honest estimate.

## Notebooks and Amazon SageMaker AI

The labs in this book are Jupyter notebooks. A **notebook** mixes code, its output, narrative text, equations, and
charts in one document, which makes it the usual tool for exploring data and sharing results. Jupyter is open source;
its name refers to Julia, Python, and R, and kernels exist for dozens of other languages. A notebook runs on a server
and is edited in a web browser, and its **kernel** is the program that runs the code; restarting a kernel clears its
variables without changing the notebook. Labs 1 and 2 teach the interface, cell types, keyboard shortcuts, shell
commands, and magic commands.

Amazon SageMaker AI hosts notebooks on managed compute. AWS renamed the original SageMaker to SageMaker AI when it
introduced the next generation of SageMaker in December 2024, with SageMaker Unified Studio as a single environment for
data, analytics, and AI
([AWS News Blog](https://aws.amazon.com/blogs/aws/introducing-the-next-generation-of-amazon-sagemaker-the-center-for-all-your-data-analytics-and-ai/)).
The course labs were last tested in SageMaker Studio in a JupyterLab space on a `ml.g4dn.large` instance
([course repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)), and they also run in the free SageMaker
Studio Lab or a local Jupyter installation; Studio Lab moved from JupyterLab 3 to JupyterLab 4 in August 2025
([SageMaker AI documentation history](https://docs.aws.amazon.com/sagemaker/latest/dg/doc-history.html)).

## AutoML with AutoGluon

**AutoML** codifies good practice for data preparation, model selection, and tuning so that software does the
repetitive parts of steps 2 to 4: it preprocesses each column by type, splits the data, trains many models, and finds
good settings and combinations. **AutoGluon**, an open-source AutoML library started at AWS, trains a tabular model in
three lines:

```python
from autogluon.tabular import TabularPredictor
predictor = TabularPredictor(label="Price").fit("train.csv")
predictions = predictor.predict("test.csv")
```

Here `label` names the column to predict, `fit` learns from the training file, and `predict` fills in the label for
new rows. Behind `fit`, AutoGluon infers each column's type and converts it to numbers, decides whether the task is
binary classification, multiclass classification, or regression, splits the data for validation, trains a range of
models, and combines them in a stacked ensemble. The AutoGluon-Tabular paper reports that this multi-layer
ensembling, rather than a search for one best model, is what makes it accurate, and that in two popular Kaggle
competitions it beat 99 percent of the participating data scientists after 4 hours of training on the raw data
([Erickson and colleagues, 2020](https://arxiv.org/abs/2003.06505)). The library is still moving: version 1.4 added
an `extreme` preset, and version 1.6 adds tabular foundation models such as TabPFN-3
([AutoGluon releases](https://github.com/autogluon/autogluon/releases)). AutoGluon also handles text, image, and
multimodal tasks and time series. Labs 3 to 5 train AutoGluon on a book price dataset, inspect the leaderboard of
models it trains, and show how more data and more training time change the result.

AutoML does not remove the lifecycle. It still needs a well-defined problem, data that represents the cases the model
will see, a validation scheme that matches how the model will be used, and a person who reads the results.

### Check your understanding: reading two scores

Try this question before you open the answer. A model scores 99 percent accuracy on its training set and 71 percent on
its validation set. What is the most likely problem, and what is a reasonable first fix?

- **A.** Underfitting; use a more complex model or train for more epochs
- **B.** Data leakage; move part of the validation set into the training set
- **C.** Class imbalance; replace accuracy with the area under the ROC curve
- **D.** Overfitting; regularize, simplify the model, or add training data

```{admonition} Answer
:class: dropdown
**D.** A large gap between a high training score and a lower validation score means the model memorized the training
data. An underfit model would score poorly on both sets, leakage would push the validation score up rather than down,
and nothing here says that the classes are imbalanced.
```

### Check your understanding: the test set

Try this question before you open the answer. Why is the test set used only once, at the end?

- **A.** Choosing between models by test score would make that score too optimistic
- **B.** Scoring the test set several times would use up its rows and shrink the set
- **C.** Predicting on the test set would change the weights of the finished model
- **D.** Loading the test set early would slow down each training run that follows

```{admonition} Answer
:class: dropdown
**A.** Every decision made by looking at a dataset tunes the model to it, so a test set used to choose models becomes
a second validation set and stops giving an unbiased estimate. Scoring does not use up rows or change weights, and
speed is not the reason.
```

### Check your understanding: what AutoML automates

Try this question before you open the answer. Which step does AutoGluon's `TabularPredictor.fit` leave to you?

- **A.** Detecting each column's type and converting it to numbers
- **B.** Deciding whether the task is classification or regression
- **C.** Training several models and combining them in an ensemble
- **D.** Deciding whether the business problem is worth solving with ML

```{admonition} Answer
:class: dropdown
**D.** AutoGluon automates preprocessing, problem-type detection, and model training and ensembling. Defining the
problem and judging whether ML is the right tool remain a person's job.
```

## Key takeaways

The points below summarize the lifecycle and the tools this chapter introduced.

- The lifecycle runs from **problem definition** through **data processing**, **training**, **evaluation and
  tuning**, and **testing** to **deployment and inference**, and then repeats as data changes.
- Split data into **training**, **validation**, and **test** sets; tune on validation and use the test set once.
- **Underfitting** means poor scores on both sets; **overfitting** means a good training score and a poor validation
  score. Data, hyperparameters, regularization, preprocessing, and architecture are the levers.
- Labs run in **Jupyter** notebooks on **Amazon SageMaker AI**, SageMaker Studio Lab, or a local install.
- **AutoGluon** automates preprocessing, splitting, training, and **stacked ensembling** in three lines of code, but
  the problem, the data, and the judgment are still yours.

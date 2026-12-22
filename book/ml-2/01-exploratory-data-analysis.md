---
title: "Chapter 1: Exploratory Data Analysis"
---

(bk-ml2-eda)=
# Chapter 1: Exploratory Data Analysis

Exploratory data analysis (EDA) is the work of understanding a dataset before you model it. You collect the data,
summarize it, plot it, and look for patterns, errors, and broken assumptions. This chapter walks through that work one
step at a time: a first look at the table, one feature at a time, two features at a time, class imbalance, and missing
values.

## Why it matters

Every fix in the next chapter starts as a finding here. A model cannot tell a data-entry error from a rare animal, a
column that is mostly empty from one that is full, or a rare class from noise. EDA is also where you learn which
checks a foundation model's training data needed and rarely got: the same summaries and plots apply to the prompts,
labels, and evaluation sets of a Bedrock application.

## A first look at the table

Most classical ML starts with a pandas **DataFrame**, in which each row is one example and each column is one feature
or the label. The first job is to look at it: its size, the type of each column, a few rows, and how much of each
column is missing.

```python
import pandas as pd

df = pd.read_csv("data.csv")
print(df.shape)                                   # (rows, columns)
df.info()                                         # column types and non-null counts
df.head()                                         # the first five rows
df.describe(include="all")                        # summary statistics for every column
df.isna().mean().sort_values(ascending=False)     # share of missing values per column
```

Knowing which columns are **numerical**, such as ages and prices, and which are **categorical**, such as animal type
or country, decides every later step. The two kinds are plotted, cleaned, and encoded differently.

## One feature at a time

Univariate statistics describe one feature on its own. For a **categorical** feature, count how often each category
appears and how many distinct categories there are. Rare categories and high cardinality, meaning many distinct values,
both cause trouble later. A bar plot of the counts shows the balance at a glance.

```python
import matplotlib.pyplot as plt

col = "animal_type"
print(df[col].value_counts(normalize=True))     # share of each category
print("distinct:", df[col].nunique())           # cardinality

df[col].value_counts().head(10).plot(kind="barh")
plt.title(f"Top categories in {col}"); plt.tight_layout(); plt.show()
```

For a **numerical** feature, look at the distribution: its center, its spread, its skew, and its outliers, which distort
many models. A histogram groups the values into bins and counts each bin; a box plot marks the quartiles and draws
outliers as points past the whiskers.

```python
import seaborn as sns

num = "weight_kg"
print(df[num].describe())
sns.histplot(df[num], bins=40, kde=True); plt.show()
sns.boxplot(x=df[num]); plt.show()
```

```{admonition} Worked numerical example: the IQR outlier rule
:class: note
A common way to flag outliers without assuming a distribution uses the **interquartile range (IQR)**. Suppose a
`price` column has first quartile $Q_1 = 20$ and third quartile $Q_3 = 40$, so $\text{IQR} = Q_3 - Q_1 = 20$. The
standard fences are:

- lower fence = $Q_1 - 1.5\times\text{IQR} = 20 - 30 = -10$
- upper fence = $Q_3 + 1.5\times\text{IQR} = 40 + 30 = 70$

Any value below -10 or above 70 is flagged as a potential outlier. A price of 250 is far past the upper fence and worth
checking: it may be a data-entry error, or a real but rare luxury item. The whiskers of a box plot draw these fences.
```

A flag is a reason to check a value at its source, not to delete it. In the snippet at the end of this chapter, the
rule flags 11 of 1,000 animal weights: five are data-entry errors, and six are real animals in the long tail of the
distribution.

## Two features at a time: correlation

Multivariate statistics describe how features relate to each other and to the label. A **scatterplot** of two features
shows the relationship directly: a cloud with no shape means no relationship, and points along a rising line mean
that one feature grows as the other grows. A **correlation coefficient** puts a number on it, from -1 for a perfect
negative relationship through 0 for no linear relationship to 1 for a perfect positive one. A correlation matrix holds
the coefficient for every pair of numerical columns, and a heat map colors it so strong pairs stand out.

```python
df.plot.scatter("age_days", "weight_kg"); plt.show()
corr = df.select_dtypes("number").corr()             # Pearson by default
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1); plt.show()
```

pandas computes the **Pearson** coefficient by default, which measures a linear relationship and is sensitive to
outliers. The **Spearman** coefficient, `df.corr(method="spearman")`, computes the same measure on the ranks of the
values, so it captures any relationship that only rises or only falls and resists outliers. In the chapter's snippet,
five bad weights out of 1,000 drop the Pearson coefficient from 0.91 to 0.13, while the Spearman coefficient stays at
0.92. When the two disagree, look at the scatterplot before you trust either.

Correlation matters for the model in two ways. Features that are highly correlated with each other can make linear and
logistic regression unstable, because the model can shift weight between them freely; keeping one feature of each
such pair usually costs little, because the others add little information, and a model with fewer features is faster
and easier to explain. Decision trees are mostly immune to this problem. Features that are highly correlated with the
label are the opposite case: they tend to help the model, though a near-perfect correlation with the label is a reason
to check for leakage, a feature that would not be available at prediction time.

## Class imbalance

A dataset is **imbalanced** when its classes have very different numbers of examples. Fraud detection, anomaly
detection, and medical diagnosis are typical cases: the paper that introduced SMOTE notes that imbalances on the order
of 100 to 1 are common in fraud detection
([Chawla and colleagues, 2002](https://doi.org/10.1613/jair.953)). A model trained on such data can score well by
favoring the common class and still miss almost every rare case, which is usually the case you care about.

Accuracy hides the problem. In the chapter's snippet, 9 percent of animals are adopted, so a model that always predicts
*not adopted* scores 91 percent accuracy and finds none of the adoptions, a recall of 0. Measure precision, recall,
and the F1 score per class instead, as defined in {ref}`bk-rare-class-metrics`.
{ref}`Table ML2.2 <tbl-ml2-imbalance>` lists the common fixes.

```{list-table} Table ML2.2: Ways to handle class imbalance
:header-rows: 1
:widths: 20 44 36
:name: tbl-ml2-imbalance

* - Fix
  - What it does
  - Watch for
* - Downsampling
  - Keeps a random sample of the common class the size of the rare class.
  - Throws away data; can raise variance.
* - Upsampling
  - Draws rare-class rows with replacement until the classes match.
  - Exact duplicates invite overfitting.
* - Synthetic data (SMOTE)
  - Creates new rare-class rows between a rare example and its nearest rare-class neighbors.
  - Can blur class borders; needs numerical features or a variant for categories.
* - Class weights
  - Keeps the data and makes errors on the rare class cost more in the loss.
  - Changes predicted probabilities, so recheck any decision threshold.
* - Better metrics
  - Reports precision, recall, and F1 per class instead of accuracy.
  - A fix for the measurement, not the model.
```

Resampling follows two rules. Sample each class separately: draw the common class down, or the rare class up, from
that class's own rows. And resample only the training split, after you split the data; resampling first would put
copies of the same rare rows on both sides of the split and inflate the test score.

```python
from sklearn.model_selection import train_test_split

train, test = train_test_split(df, test_size=0.2, stratify=df["adopted"], random_state=0)
rare, common = train[train["adopted"] == 1], train[train["adopted"] == 0]

down = pd.concat([rare, common.sample(n=len(rare), random_state=0)])                 # downsample
up = pd.concat([common, rare.sample(n=len(common), replace=True, random_state=0)])   # upsample
```

The imbalanced-learn library implements SMOTE and its variants with the same `fit_resample` interface, and its
pipeline applies resampling only when fitting, never when predicting. **Class weights** need no new data. With
`class_weight="balanced"`, scikit-learn weights each class by
$n_\text{samples} / (n_\text{classes} \times n_\text{class})$; in the snippet, that gives 0.55 for the common class
and 5.56 for the rare one. The course slides write `LogisticRegression(penalty='l2', C=1.0, class_weight='balanced')`.
In scikit-learn 1.10, released in December 2026, `LogisticRegression` has no `penalty` parameter, `C` is
deprecated in favor of `alpha = 1 / C`, and the default is the same L2 penalty
([scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html)).
The current call is `LogisticRegression(class_weight="balanced")`.

## Missing data

Most ML algorithms cannot handle missing values, so every gap needs a decision. You can **drop** rows or columns with
missing values, which is simple but leaves fewer examples or fewer features and can cause underfitting or overfitting.
Or you can **impute**, filling each gap with an estimate. The common estimates are the mean or median of a numerical
column, the most frequent value of a categorical column, a constant placeholder such as *Unknown*, or a value
predicted by a model trained on the complete rows.

scikit-learn's `SimpleImputer` covers the simple strategies with `fit` and `transform`, so the statistics are learned
on the training rows and reused on new rows:

- `strategy="mean"` or `"median"` for numerical columns;
- `strategy="most_frequent"` or `"constant"` with a `fill_value` for numerical or categorical columns;
- a function, such as `numpy.median`, since scikit-learn 1.5
  ([scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.impute.SimpleImputer.html)).

```python
from sklearn.impute import SimpleImputer

imputer = SimpleImputer(strategy="median", add_indicator=True)
X_train_filled = imputer.fit_transform(X_train[["weight_kg"]])   # learn the median on training rows
X_test_filled = imputer.transform(X_test[["weight_kg"]])         # reuse it on new rows
```

Missing values can carry information of their own. A weight that was never recorded may mean an animal never saw a
vet, so `add_indicator=True` adds a 0 or 1 column that marks each filled value, and the model can learn from the gap
itself. For model-based imputation, `KNNImputer` fills a gap from the most similar rows, and `IterativeImputer`
predicts each column from the others; scikit-learn 1.10 made `IterativeImputer` a regular, non-experimental class. The
course also points to DataWig, an AWS library that used neural networks to impute tabular data; its repository was
archived on January 14, 2026 and is read-only ([awslabs/datawig](https://github.com/awslabs/datawig)), so prefer the
maintained scikit-learn imputers for new work.

Two pandas details cause silent bugs. First, `Series.mode()` returns a Series, because a column can have more than one
mode, and `fillna` with a Series fills by matching index labels. The slide code `df[column].fillna(df[column].mode())`
therefore fills only a gap in row 0, if there is one; write `df[column].fillna(df[column].mode()[0])`. Second, pandas
3.0, released on January 21, 2026, made copy-on-write the only mode, so chained assignment such as
`df["sex"].fillna("Unknown", inplace=True)` changes a temporary copy and leaves `df` unchanged
([pandas 3.0 release notes](https://pandas.pydata.org/docs/whatsnew/v3.0.0.html)). Assign the result instead:
`df["sex"] = df["sex"].fillna("Unknown")`.

## EDA in one run

{ref}`Figure ML2.1 <fig-bk-ml2-eda-checklist>` collects the chapter into six steps. Step 1 is the first look at
shape, types, and missing values. Step 2 checks one feature at a time with plots and the IQR fences. Step 3 checks two
features at a time and shows how five bad rows bend the Pearson coefficient. Step 4 is class imbalance and why
accuracy hides it. Step 5 is missing values and the mode trap. Step 6 hands the findings to feature engineering, with
every fix fitted on the training rows only.

```{figure} ../_static/figures/bk_ml2_eda_checklist.*
:name: fig-bk-ml2-eda-checklist
:alt: Six numbered cards. Step 1, a first look at rows, columns, data types, summary statistics, and the share of missing values. Step 2, one feature at a time with histograms, box plots, bar plots, and IQR fences that flag outliers to check. Step 3, two features at a time, where five bad rows out of 1,000 drop the Pearson correlation from 0.91 to 0.13 while the Spearman correlation stays at 0.92. Step 4, class imbalance, where always guessing not adopted scores 91 percent accuracy with 0 percent recall, fixed by resampling, SMOTE, or class weights on the training split only. Step 5, missing values, dropped or imputed with an indicator, filled with s.mode()[0] rather than s.mode(). Step 6, findings for feature engineering, with every fix fitted on training rows.
:width: 95%
:align: center
:class: anim-fig

Figure ML2.1: Exploratory data analysis, from a first look to findings for feature engineering
```

The snippet below runs steps 1 to 5 on a synthetic shelter table of 1,000 animals with five data-entry errors, a rare
positive class, and missing values. It needs pandas and NumPy, ran on pandas 3.1.2, and makes no AWS calls.

```python
# EDA on a small synthetic shelter table: missing values, the IQR rule, two correlations,
# class imbalance, and two pandas traps. No AWS calls.
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
n = 1000
df = pd.DataFrame({
    "age_days": rng.gamma(2.0, 300, n).round(),
    "animal_type": rng.choice(["Dog", "Cat", "Bird"], n, p=[0.55, 0.40, 0.05]),
    "sex": rng.choice(["Female", "Male", None], n, p=[0.48, 0.47, 0.05]),
})
df["weight_kg"] = (df["age_days"] ** 0.5 / 3 + rng.normal(0, 1, n)).round(1)
df.loc[:4, "weight_kg"] = [250, 300, 199, 280, 260]             # five data-entry errors
df["adopted"] = (rng.random(n) < 0.08).astype(int)               # a rare positive class

print("shape:", df.shape)
print("missing share:", df.isna().mean().round(3).to_dict())

q1, q3 = df["weight_kg"].quantile([0.25, 0.75])
upper = q3 + 1.5 * (q3 - q1)
print(f"IQR upper fence {upper:.1f} kg flags {(df['weight_kg'] > upper).sum()} rows")

pair = df[["age_days", "weight_kg"]]
r = lambda d, m: round(d.corr(m).iloc[0, 1], 2)
print("Pearson with errors", r(pair, "pearson"), "without", r(pair.iloc[5:], "pearson"),
      "| Spearman with errors", r(pair, "spearman"))

print("adopted share:", df["adopted"].mean().round(3))
print("always predict 0: accuracy", (df["adopted"] == 0).mean().round(3), "recall 0.0")
counts = np.bincount(df["adopted"])
print("balanced class weights:", (len(df) / (2 * counts)).round(2))

# Trap 1: fillna with a Series aligns on the index, so mode() without [0] fills almost nothing.
s = df["sex"].copy()
print("missing before:", s.isna().sum(),
      "| after fillna(mode()):", s.fillna(s.mode()).isna().sum(),
      "| after fillna(mode()[0]):", s.fillna(s.mode()[0]).isna().sum())

# Trap 2: in pandas 3, a chained inplace call changes a temporary copy, not df.
import warnings
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    df["sex"].fillna("Unknown", inplace=True)
print("chained inplace left", df["sex"].isna().sum(), "missing; assignment leaves",
      df.assign(sex=df["sex"].fillna("Unknown"))["sex"].isna().sum())
```

```text
shape: (1000, 5)
missing share: {'age_days': 0.0, 'animal_type': 0.0, 'sex': 0.047, 'weight_kg': 0.0, 'adopted': 0.0}
IQR upper fence 15.3 kg flags 11 rows
Pearson with errors 0.13 without 0.91 | Spearman with errors 0.92
adopted share: 0.09
always predict 0: accuracy 0.91 recall 0.0
balanced class weights: [0.55 5.56]
missing before: 47 | after fillna(mode()): 47 | after fillna(mode()[0]): 0
chained inplace left 47 missing; assignment leaves 0
```

The output matches the figure. The IQR fence catches all five entry errors and six heavy but real animals, so the
flags need a person or a source record before anything is deleted. The five errors make the Pearson coefficient
nearly useless while the Spearman coefficient barely moves. The always-no model looks 91 percent accurate and finds no
adoptions. And both pandas traps fail silently: no error, and 47 values still missing.

```{admonition} What to look for
:class: tip
Skewed distributions with long tails, heavy outliers, strongly correlated features, class imbalance, and columns that
are mostly missing. Each finding points to a specific fix in the next chapter.
```

### Check your understanding: the IQR rule

Try this question before you open the answer. A column has first quartile $Q_1 = 30$ and third quartile $Q_3 = 50$.
Does the 1.5 IQR rule flag a value of 95 as a potential outlier?

- **A.** Yes, because the upper fence is 80
- **B.** No, because the upper fence is 125
- **C.** No, because only values more than three standard deviations from the mean are outliers
- **D.** Yes, because every value above $Q_3$ is an outlier

```{admonition} Answer
:class: dropdown
**A.** $\text{IQR} = 50 - 30 = 20$, so the upper fence is $Q_3 + 1.5 \times 20 = 50 + 30 = 80$, and $95 > 80$ is
flagged. B multiplies by the wrong factor, C describes a different rule that assumes a roughly normal distribution,
and D would flag a quarter of every column.
```

### Check your understanding: accuracy on imbalanced data

Try this question before you open the answer. In a fraud dataset, 2 percent of transactions are fraud. A new model
reports 98 percent accuracy. What should you check first?

- **A.** Nothing; 98 percent accuracy is excellent
- **B.** Whether the model finds any fraud at all, by looking at recall and precision for the fraud class
- **C.** Whether the training set has more rows than the test set
- **D.** Whether the features were scaled

```{admonition} Answer
:class: dropdown
**B.** A model that labels every transaction as legitimate also scores 98 percent accuracy and catches no fraud, so
accuracy alone says nothing about the rare class. Per-class recall and precision show whether the model finds fraud
and how often its alarms are right. The split sizes (C) and scaling (D) do not explain an accuracy equal to the share
of the common class.
```

### Check your understanding: filling with the mode

Try this question before you open the answer. A column `color` has 40 missing values, none of them in row 0. After
`df["color"] = df["color"].fillna(df["color"].mode())`, how many values are missing?

- **A.** 0, because every gap gets the most frequent color
- **B.** 40, because `mode()` returns a Series and `fillna` fills by matching index labels
- **C.** 39, because only the first gap is filled
- **D.** The call raises an error

```{admonition} Answer
:class: dropdown
**B.** `mode()` returns a Series whose index starts at 0, and `fillna` with a Series fills a gap only where the index
labels match, so only a gap in row 0, or in the first few rows if there are several modes, could be filled. None of
the 40 gaps is in row 0, so all 40 remain, with no warning. `df["color"].mode()[0]` takes the single most frequent
value and fills all 40.
```

## Key takeaways

The points below summarize how to explore a dataset before modeling it.

- Start with a **first look**: shape, column types, summary statistics, and the share of missing values per column.
- Study **one feature at a time** with histograms, box plots, and bar plots; the **IQR rule** flags outliers to
  check at the source, not to delete on sight.
- Study **two features at a time** with scatterplots and correlation; **Pearson** measures linear relationships and
  bends with outliers, **Spearman** works on ranks and resists them.
- **Class imbalance** makes accuracy misleading; use per-class metrics, and resample or weight classes on the training
  split only. In scikit-learn 1.10, write `LogisticRegression(class_weight="balanced")`, with `alpha` in place of `C`.
- **Missing data** is dropped or imputed, ideally with an indicator column; fill with `mode()[0]`, and assign the
  result instead of using chained `inplace=True`, which does nothing in pandas 3.

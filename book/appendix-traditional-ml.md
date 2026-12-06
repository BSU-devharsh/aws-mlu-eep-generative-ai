---
title: "Appendix: Traditional Machine Learning Foundations"
---

# Appendix: Traditional Machine Learning Foundations

Generative AI sits on top of classical machine learning. Before a foundation model
ever sees your data, someone explores it, cleans it, engineers features, turns
text into numbers, and checks the result for bias. This appendix covers those
foundations, exploratory data analysis, feature engineering, text processing and
bag-of-words, fairness, and regression models, with short, runnable examples. It complements the
generative-AI material: the text-vectorization ideas here lead directly into
{doc}`primer/tokens-and-embeddings`, and the fairness section reinforces
{doc}`module-2/03-dimensions-of-responsible-ai`.

```{admonition} Practical companion
:class: seealso
The hands-on labs behind these topics come from the AWS Machine Learning University
traditional-ML courses (Machine Learning through Application, and Deep Learning
Through Interactivity). The explanations and code below are original and use only
standard `pandas`, `scikit-learn`, and `nltk`; run the AWS lab notebooks for the
full guided exercises.
```

## The workflow at a glance

Classical supervised ML follows a repeatable pipeline. You explore and clean the
data, engineer features, train a model, evaluate it, and check it for fairness,
looping back to improve features whenever the metrics disappoint.

{ref}`Figure A.1 <fig-bk-ml-pipeline>` draws the pipeline, with the steps run left to right. Step 1 is the raw data,
in rows and columns. Step 2 is exploratory data analysis, to explore and clean it. Step 3 is feature engineering, to
impute, scale, and encode. Step 4 trains the model on the training set. Step 5 evaluates its metrics on the test set.
Step 6 checks fairness for gaps between groups. The dashed loop returns from evaluation to feature engineering when
the metrics are poor.

```{figure} _static/figures/bk_ml_pipeline.*
:name: fig-bk-ml-pipeline
:alt: Six numbered pipeline stages with icons for raw data, EDA, features, train model, evaluate, and check fairness, with a loop from evaluate back to features
:width: 95%
:align: center
:class: anim-fig

Figure A.1: The supervised machine learning pipeline
```

```{admonition} Background: where this sits in AI history
:class: note
For decades, the accuracy of an ML system depended mostly on **hand-crafted
features** designed by experts, the steps in sections 2-5 below. **Deep learning**
(from roughly 2012, when a convolutional network won the ImageNet competition by a
wide margin) shifted much of that work to the model, which learns features from raw
pixels or text. **Foundation models** (from roughly 2018 onward) take this
further: they pre-train once on huge data and are adapted to many tasks, the
subject of this book. The classical skills here did not disappear, they are still
how you understand data, build tabular models, and evaluate any system, including
generative ones.
```

## 1. Working with data in pandas

Most classical ML starts with a **DataFrame**: rows are samples, columns are
features. The first job is simply to look at it, its shape, column types, missing
values, and a few rows.

```python
import pandas as pd

df = pd.read_csv("data.csv")
print(df.shape)          # (rows, columns)
df.info()                # column dtypes and non-null counts
df.describe(include="all")  # summary stats for numeric and categorical columns
df.isna().mean().sort_values(ascending=False)  # fraction missing per column
```

Knowing which columns are **numerical** (ages, prices) versus **categorical**
(country, product type) determines every later step, they are explored, cleaned,
and encoded differently.

## 2. Exploratory data analysis (EDA)

EDA is the practice of understanding a dataset before modeling: its
distributions, relationships, and quality problems. Do it well and later steps get
much easier.

### Categorical features

For categorical columns you count categories and look at balance. Rare categories
and high cardinality (many distinct values) both cause trouble downstream.

```python
col = "product_category"
print(df[col].value_counts(normalize=True))     # class balance
print("distinct:", df[col].nunique())           # cardinality

import matplotlib.pyplot as plt
df[col].value_counts().head(10).plot(kind="barh")
plt.title(f"Top categories in {col}"); plt.tight_layout(); plt.show()
```

### Numerical features

For numerical columns you inspect the distribution (center, spread, skew) and hunt
for outliers, which distort many models.

```python
import seaborn as sns

num = "price"
print(df[num].describe())
sns.histplot(df[num], bins=40, kde=True); plt.show()
sns.boxplot(x=df[num]); plt.show()             # outliers show as points past whiskers

# correlations between numeric features
corr = df.select_dtypes("number").corr()
sns.heatmap(corr, annot=False, cmap="coolwarm"); plt.show()
```

```{admonition} Worked numerical example: the IQR outlier rule
:class: note
A common, distribution-free way to flag outliers uses the **interquartile range
(IQR)**. Suppose a `price` column has first quartile $Q_1 = 20$ and third quartile
$Q_3 = 40$, so $\text{IQR} = Q_3 - Q_1 = 20$. The standard fences are:

- lower fence = $Q_1 - 1.5\times\text{IQR} = 20 - 30 = -10$
- upper fence = $Q_3 + 1.5\times\text{IQR} = 40 + 30 = 70$

Any value below -10 or above 70 is flagged as a potential outlier. A price of 250
would be well past the upper fence and worth investigating (data error, or a real
but rare luxury item?). This is exactly what a box plot's "whiskers" draw.
```

```{admonition} What to look for
:class: tip
Skewed distributions (long tails), heavy outliers, strongly correlated features,
class imbalance, and columns that are mostly missing. Each points to a specific
fix in the next step.
```

## 3. Feature engineering

Feature engineering turns raw columns into inputs a model can learn from. The
core moves:

- **Impute missing values** (fill with a median, mode, or a learned value).
- **Scale numerical features** so no single large-range column dominates.
- **Encode categorical features** as numbers (one-hot for low cardinality; other
  schemes for high cardinality).
- **Create new features** (ratios, dates split into parts, text length).

A `scikit-learn` **Pipeline** with a **ColumnTransformer** applies the right
transform to each column type and prevents data leakage by fitting only on
training data:

```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

numeric = ["price", "age"]
categorical = ["product_category", "country"]

num_pipe = Pipeline([("impute", SimpleImputer(strategy="median")),
                     ("scale",  StandardScaler())])
cat_pipe = Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                     ("onehot", OneHotEncoder(handle_unknown="ignore"))])

pre = ColumnTransformer([("num", num_pipe, numeric),
                         ("cat", cat_pipe, categorical)])
X = pre.fit_transform(train_df)      # fit on train only, then .transform(test_df)
```

```{admonition} Why pipelines matter
:class: note
Fitting a scaler or encoder on the whole dataset leaks information from the test
set into training and inflates your scores. Pipelines fit transforms on the
training fold only, the same discipline that matters when evaluating LLMs in
{doc}`module-2/01-evaluating-llms`.
```

## 4. Processing text

Before text becomes features it is **cleaned and tokenized**. A typical pipeline
lowercases, removes punctuation and stop words, and reduces words to a base form.

```python
import re, nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
nltk.download("stopwords"); nltk.download("wordnet"); nltk.download("punkt")

stops = set(stopwords.words("english"))
lem = WordNetLemmatizer()

def clean(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)          # keep letters only
    tokens = text.split()
    tokens = [lem.lemmatize(t) for t in tokens if t not in stops and len(t) > 2]
    return tokens

print(clean("The runners were running quickly!"))
# -> ['runner', 'running', 'quickly']   (stop words removed, lemmatized)
```

- **Tokenization** splits text into units (words here; subword tokens for LLMs, see
  {doc}`primer/tokens-and-embeddings`).
- **Stop-word removal** drops uninformative words ("the", "is").
- **Stemming / lemmatization** collapses word variants ("running" -> "run") so the
  model sees them as one feature.

## 5. Bag-of-words and TF-IDF

The classic way to turn cleaned text into numbers is **bag-of-words (BoW)**: build
a vocabulary of all words, then represent each document by how often each word
appears, order is ignored.

```python
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

docs = ["the cat sat", "the dog sat", "the cat ran"]

bow = CountVectorizer()
X_bow = bow.fit_transform(docs)          # sparse counts
print(bow.get_feature_names_out())       # ['cat' 'dog' 'ran' 'sat' 'the']
print(X_bow.toarray())                   # one row per document

# TF-IDF down-weights words common to every document (like "the")
tfidf = TfidfVectorizer()
X_tfidf = tfidf.fit_transform(docs)
```

**TF-IDF** (term frequency-inverse document frequency) improves on raw counts by
scaling down words that appear in many documents and up words that are distinctive.

```{admonition} Worked numerical example: TF-IDF by hand
:class: note
Take the three documents above and the textbook formula
$\text{tfidf}(t,d) = \text{tf}(t,d)\times \log_{10}\!\frac{N}{\text{df}(t)}$,
with $N=3$ documents and $\text{tf}=1$ for a word present once.

First the **document frequencies** and **IDF** for each vocabulary word, in {ref}`Table A.1 <tbl-a-idf>`:

```{table} Table A.1: Document frequency and IDF for each vocabulary word
:name: tbl-a-idf

| term | df (docs with term) | IDF = log10(3/df) |
| --- | --- | --- |
| the | 3 | log10(1) = **0.000** |
| cat | 2 | log10(1.5) = **0.176** |
| sat | 2 | log10(1.5) = **0.176** |
| dog | 1 | log10(3) = **0.477** |
| ran | 1 | log10(3) = **0.477** |
```

Now the TF-IDF weights for document d1, *the cat sat*, in {ref}`Table A.2 <tbl-a-tfidf>`:

```{table} Table A.2: TF-IDF weights for document d1
:name: tbl-a-tfidf

| term | tf | IDF | tf-idf |
| --- | --- | --- | --- |
| the | 1 | 0.000 | **0.000** |
| cat | 1 | 0.176 | **0.176** |
| sat | 1 | 0.176 | **0.176** |
```

The word "the" gets weight **0** because it appears in every document (it carries no
distinguishing signal), while rarer words like "dog" or "ran" would score highest.
That is exactly the behavior TF-IDF is designed for. (Note: scikit-learn's
`TfidfVectorizer` uses a smoothed IDF, $\ln\frac{1+N}{1+\text{df}}+1$, and then
L2-normalizes each row, so its numbers differ slightly but rank terms the same way.)
```

```{admonition} From bag-of-words to embeddings
:class: tip
BoW and TF-IDF are **sparse** and ignore meaning: "car" and "automobile" are
unrelated dimensions. **Embeddings** ({doc}`primer/tokens-and-embeddings`) fix
this by mapping words to **dense** vectors where similar meanings sit close
together. BoW is the historical stepping stone to the embeddings that power modern
generative AI and RAG.
```

## 6. Bias and fairness in machine learning

A model can be accurate overall yet unfair to a subgroup. **Fairness** work
measures and mitigates that. Start by checking outcomes **per group**:

```python
import pandas as pd

# y_true, y_pred are arrays; 'group' is a protected attribute column
res = pd.DataFrame({"group": group, "y": y_true, "pred": y_pred})

# selection rate (fraction predicted positive) per group
sel = res.groupby("group")["pred"].mean()
print(sel)

# demographic-parity difference: gap in selection rate between groups
print("DP difference:", sel.max() - sel.min())

# accuracy per group (a large gap is a red flag)
acc = res.assign(correct=res.y == res.pred).groupby("group")["correct"].mean()
print(acc)
```

Common fairness ideas:

- **Demographic parity:** groups receive positive predictions at similar rates.
- **Equal opportunity:** groups have similar true-positive rates.
- **Disparate impact:** the ratio of selection rates across groups (a value far
  from 1 signals a problem).

````{admonition} Worked numerical example: is this model fair?
:class: note
A hiring model is evaluated on 100 applicants from each of two groups. The
confusion counts are in {ref}`Table A.3 <tbl-a-fairness-counts>`:

```{table} Table A.3: Confusion counts for the hiring model, by group
:name: tbl-a-fairness-counts

| group | TP | FP | FN | TN | predicted positive |
| --- | --- | --- | --- | --- | --- |
| A | 40 | 10 | 10 | 40 | 50 / 100 |
| B | 15 | 5 | 25 | 55 | 20 / 100 |
```

Compute the fairness quantities:

- **Selection rate** (fraction predicted positive): A = 50/100 = **0.50**;
  B = 20/100 = **0.20**.
- **Demographic-parity difference** = 0.50 - 0.20 = **0.30** (large gap).
- **Disparate impact ratio** = 0.20 / 0.50 = **0.40**.
- **True-positive rate** (recall): A = 40/(40+10) = **0.80**;
  B = 15/(15+25) = **0.375**. **Equal-opportunity difference** = 0.425.

By the **"four-fifths rule"** used in U.S. employment guidance, a disparate-impact
ratio below **0.80** signals adverse impact. Here it is **0.40**, well under the
threshold, so despite a reasonable overall accuracy the model treats group B
markedly worse and would need mitigation.
````

Mitigations act at three stages: **pre-processing** (reweight or rebalance the
data), **in-processing** (add fairness constraints during training), and
**post-processing** (adjust decision thresholds per group). This is the concrete,
tabular-ML counterpart of the **fairness** dimension in
{doc}`module-2/03-dimensions-of-responsible-ai`, and the same care applies to
generative models.

## 7. Regression: linear, regularized, and logistic

Regression predicts a number from features, such as the cost of an incident from how long it took to detect and contain. The workhorse is the linear model, fitted by ordinary least squares, which picks the coefficients that minimize the sum of squared errors. With one feature it fits a line; with several it fits a plane or hyperplane. When features are strongly correlated, least squares lets them trade weight unpredictably, and a penalty on the coefficients steadies the fit. The [scikit-learn user guide](https://scikit-learn.org/stable/modules/linear_model.html) documents each model below.

{ref}`Table A.4 <tbl-a-regression>` lists the regression family, from least squares through the penalized fits to logistic regression, with what each fits, its penalty, and when to reach for it.

```{list-table} Table A.4: The regression family
:header-rows: 1
:widths: 18 34 24 24
:name: tbl-a-regression

* - Model
  - What it fits
  - Penalty
  - Reach for it when
* - Simple and multiple linear regression
  - A line, or a plane over several features, by least squares
  - None
  - Features are few and not strongly correlated
* - Polynomial regression
  - Powers of a feature as extra columns; still linear in its coefficients
  - None, or a ridge penalty against overfitting
  - The relationship curves smoothly
* - Ridge
  - A linear model whose coefficients shrink toward zero
  - L2, the sum of squared coefficients ([Hoerl and Kennard, 1970](https://www.jstor.org/stable/1267351))
  - Features are correlated and all may matter
* - Lasso
  - A linear model that sets some coefficients exactly to zero
  - L1, the sum of absolute coefficients ([Tibshirani, 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x))
  - You want a short list of features
* - Elastic net
  - A linear model that zeroes noise and keeps correlated features together
  - A mix of L1 and L2 ([Zou and Hastie, 2005](https://doi.org/10.1111/j.1467-9868.2005.00503.x))
  - Features come in correlated groups
* - Logistic regression
  - The log-odds of a yes-or-no outcome as a linear function; outputs a probability
  - Optional L1 or L2
  - The target is a class, so it is a classifier ([Cox, 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x))
```

{ref}`Figure A.2 <fig-bk-regression-map>` puts the family to work on synthetic incident data in four
panels. Step 1, a simple regression of incident cost on records exposed has slope 6.05 and R squared 0.57, and a
multiple regression on 8 features reaches 0.94. Step 2 plots the coefficients of the 8 features under least squares,
ridge, lasso, and elastic net: ridge splits two near-duplicate features evenly, lasso keeps one and zeroes five, and
elastic net keeps both and zeroes three. Step 3 fits 20 points: a degree-2 polynomial follows the true curve, while
degree 9 swings between the points. Step 4 shows that logistic regression keeps probabilities between 0 and 1, and
that 8 poisoned points drag a least-squares slope from 2.93 to 0.58 while TRIM recovers 2.93.

```{figure} _static/figures/bk_regression_map.*
:name: fig-bk-regression-map
:alt: Four panels on synthetic incident data. Step 1, a simple regression of incident cost on records exposed has slope 6.05 and R squared 0.57, and a multiple regression on 8 features reaches 0.94. Step 2, circles show the coefficients of 8 features under least squares, ridge, lasso, and elastic net, where ridge splits two near-duplicate features evenly, lasso keeps one and zeroes five, and elastic net keeps both and zeroes 3. Step 3, on 20 points a degree-2 polynomial follows the true curve while degree 9 swings between the points. Step 4, logistic regression keeps probabilities between 0 and 1, and 8 poisoned points drag a least-squares slope from 2.93 to 0.58 while TRIM recovers 2.93
:width: 95%
:align: center
:class: anim-fig

Figure A.2: Regression models at a glance: least squares, penalties, polynomials, and logistic regression
```

The snippet fits each model with scikit-learn on synthetic data: incident cost from two near-duplicate features, days to detect and days to contain, plus four columns of noise. Penalties depend on scale, so the features are standardized first.

```python
import numpy as np
from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, LogisticRegression, Ridge
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(11)
n = 200
detect = rng.normal(size=n)                        # days to detect an incident
contain = detect + rng.normal(0, 0.1, n)           # days to contain it: nearly a copy
X = np.column_stack([detect, contain, rng.normal(size=(n, 4))])   # plus 4 columns of noise
y = 2 * detect + 2 * contain + rng.normal(0, 1, n)                # incident cost
X = StandardScaler().fit_transform(X)

for model in (LinearRegression(), Ridge(alpha=100), Lasso(alpha=0.3), ElasticNet(alpha=0.3, l1_ratio=0.5)):
    coef = model.fit(X, y).coef_
    print(f"{type(model).__name__:<17}", " ".join(f"{c:6.2f}" for c in coef + 0.0),
          " zeros:", int((coef == 0).sum()))

clf = LogisticRegression().fit(X, (y > 0).astype(int))   # a classifier: is the cost above average?
p = clf.predict_proba(X)[:, 1]
print(f"LogisticRegression accuracy {clf.score(X, y > 0):.1%}; every probability strictly between 0 and 1: "
      f"{bool(((p > 0) & (p < 1)).all())}")
```

```text
LinearRegression    1.68   2.06  -0.06  -0.04   0.02   0.07  zeros: 0
Ridge               1.48   1.49   0.02  -0.05   0.09   0.03  zeros: 0
Lasso               1.42   2.02   0.00   0.00   0.00   0.00  zeros: 4
ElasticNet          1.66   1.68   0.00   0.00   0.00   0.00  zeros: 4
LogisticRegression accuracy 93.5%; every probability strictly between 0 and 1: True
```

Least squares gives the near-duplicates 1.68 and 2.06 although both truly carry 2, and it gives small nonzero weights to every noise column. Ridge splits the pair evenly, 1.48 and 1.49, shrinks everything, and zeroes nothing. The lasso zeroes all four noise columns but splits the pair unevenly, 1.42 and 2.02; on other data it drops one of them entirely, as the companion textbook's example shows. The elastic net zeroes the noise and keeps the pair together, 1.66 and 1.68, the grouping effect that Zou and Hastie describe. Logistic regression answers a different question, whether a cost is above average, and its outputs are probabilities that never reach 0 or 1. The same model is a cheap, strong classifier on top of Titan text embeddings, which is the head that organizations federate in {doc}`module-2/04-improving-security-and-safety`.

```{admonition} Common mistakes in regression diagrams
:class: warning
Ridge regression drawn as a wavy curve is wrong: the L2 penalty shrinks the coefficients of a linear model and leaves it linear. Multiple regression drawn as one line through two-dimensional points is misleading, because the fit is a plane or hyperplane over several features. Listing logistic and non-linear regression as kinds of linear regression mixes categories: logistic regression is a linear classifier on the log-odds scale, and non-linear regression puts its parameters inside a non-linear function, while polynomial regression stays linear in its coefficients. And the lasso does not shrink every coefficient to zero; it shrinks all of them and sets only some exactly to zero.
```

Regression models are attack targets too. The first version of the Exploit Prediction Scoring System was a logistic regression ([Jacobs and colleagues](https://doi.org/10.1145/3436242)), and [Jagielski and colleagues](https://doi.org/10.1109/SP.2018.00057) showed that a few crafted training points can steer least squares, ridge, lasso, and elastic net models, and proposed TRIM, which refits on the points with the smallest residuals. The companion textbook demonstrates the attack and the defense ([Regression Models: Least Squares, Penalties, and Logistic Regression](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#regression-models-least-squares-penalties-and-logistic-regression)).

## Recent developments and tooling

The classical workflow is increasingly automated and audited:

- **AutoML** tools (such as AWS **AutoGluon**, and others like auto-sklearn and
  H2O) automate model selection, feature preprocessing, and hyperparameter tuning,
  often training and **ensembling** many models with a few lines of code. They make
  strong tabular baselines accessible without deep expertise.
- **Fairness toolkits** such as **Fairlearn** and **AIF360** provide standard
  metrics (demographic parity, equal opportunity) and mitigation algorithms, so the
  hand computations above become one function call, and are auditable.
- **Text has largely moved from sparse to dense.** Bag-of-words and TF-IDF are
  still excellent baselines, but most modern NLP replaces them with **contextual
  embeddings** from transformers, the bridge into this book's generative-AI
  chapters ({doc}`primer/tokens-and-embeddings`,
  {doc}`module-3/03-retrieval-augmented-generation`).
- **Responsible-AI regulation** (the NIST AI RMF and others in
  {doc}`module-2/02-foundations-of-responsible-ai`) increasingly expects the bias
  checks in section 6 to be documented, not optional.

## Knowledge check

Test your understanding. Each answer is hidden, click to reveal.

```{admonition} Q1. Why fit a scaler or encoder on the training set only?
:class: dropdown
Fitting on the full dataset lets information from the test set (its means, scales,
categories) leak into training. That inflates evaluation scores and overstates how
well the model will generalize. Pipelines fit on the training fold and only
*transform* the test fold.
```

```{admonition} Q2. In the TF-IDF example, why does "the" get a weight of zero?
:class: dropdown
"the" appears in all $N=3$ documents, so its document frequency is 3 and its IDF is
$\log_{10}(3/3)=\log_{10}(1)=0$. Multiplying any term frequency by 0 gives 0: words
common to every document carry no distinguishing information.
```

```{admonition} Q3. A model has 92% overall accuracy but a disparate-impact ratio of 0.55. Is it fine to deploy?
:class: dropdown
No. A disparate-impact ratio of 0.55 is below the 0.80 "four-fifths" threshold,
indicating the model selects one group far less often than another. High overall
accuracy can hide serious per-group harm, which is why fairness is measured
**per group**, not just in aggregate.
```

```{admonition} Q4. What is the main limitation of bag-of-words that embeddings fix?
:class: dropdown
Bag-of-words is **sparse** and treats every word as an independent dimension, so
"car" and "automobile" are unrelated. **Embeddings** map words to **dense** vectors
where similar meanings are close together, capturing semantic relationships that
BoW cannot.
```

```{admonition} Q5. Using the IQR rule with Q1 = 30 and Q3 = 50, is a value of 95 an outlier?
:class: dropdown
IQR = 50 - 30 = 20. Upper fence = $Q_3 + 1.5\times 20 = 50 + 30 = 80$. Since
$95 > 80$, yes, 95 is flagged as a potential outlier.
```

```{admonition} Q6. Two features are near-duplicates and four are noise. Which model zeroes the noise and keeps both duplicates with similar weights?
:class: dropdown
The **elastic net**. In the snippet it zeroes all four noise columns and gives the duplicates 1.66 and 1.68. Ridge also splits the pair evenly but zeroes nothing, and the lasso zeroes the noise but splits the pair unevenly, 1.42 and 2.02, or drops one on other data.
```

```{admonition} Q7. Why is logistic regression called regression but used as a classifier?
:class: dropdown
It regresses the **log-odds** of a yes-or-no outcome on the features, so the model is linear, but its output is a probability for a class that you threshold to decide. scikit-learn implements it as a classifier for that reason, and its probabilities never reach exactly 0 or 1.
```

## Key takeaways

The points below summarize the classical machine learning workflow that generative AI builds on.

- Classical ML begins with **EDA**: understand distributions, cardinality,
  correlations, and data-quality issues before modeling.
- **Feature engineering** (impute, scale, encode, create) via leak-safe
  **pipelines** turns raw columns into model inputs.
- Text is **cleaned and tokenized**, then vectorized with **bag-of-words / TF-IDF**,
  the sparse ancestors of dense **embeddings**.
- **Fairness** is measured per group (parity, equal opportunity, disparate impact)
  and mitigated at the pre-, in-, or post-processing stage.
- **Regression** fits lines and planes by least squares; ridge shrinks correlated
  coefficients, the lasso zeroes some, the elastic net keeps correlated groups together,
  polynomial regression stays linear in its coefficients, and logistic regression is a
  classifier that outputs probabilities.
- These foundations underpin everything generative AI does; the vectorization and
  fairness threads connect directly to
  {doc}`primer/tokens-and-embeddings` and Module 2.

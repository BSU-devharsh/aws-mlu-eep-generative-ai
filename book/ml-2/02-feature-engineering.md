---
title: "Chapter 2: Basic Feature Engineering"
---

(bk-ml2-features)=
# Chapter 2: Basic Feature Engineering

Feature engineering uses knowledge of the domain and the data to turn raw columns into numerical features a model can
learn from. A raw table mixes numbers, categories, and free text, and most algorithms accept only numbers. This
chapter covers the three paths: scaling and constructing numerical features, encoding categorical features, and
turning text into vectors, and then joins them in one pipeline.

## Why it matters

The findings of {doc}`01-exploratory-data-analysis` become fixes here, and the fixes decide what the model can learn.
A wrong encoding can invent an order that does not exist, and a careless one can leak the label into the features and
produce a model that looks excellent and fails on new data. The text path also explains, by contrast, what the
tokenizers and embeddings of foundation models do without any of these hand-made steps.

## What feature engineering covers

Feature engineering asks what information a human expert would use to make the prediction, and then builds it. It is
often more art than science, and it has three parts:

- **Feature construction** creates new features from existing ones, for example by multiplying two columns, squaring
  one, or splitting a date into day of the week and month.
- **Feature extraction** converts data into numerical form, for example by encoding categories or vectorizing text.
- **Feature selection** keeps the features that help and drops the rest, for example one of two highly correlated
  features found during EDA.

More data is not always better; relevant, meaningful data is. Domain knowledge, experience with similar problems, and
the EDA findings decide which features to build and which to drop.

## Scaling numerical features

Numerical features often sit on very different scales, such as ages in days and weights in kilograms. Models that use
distances or gradients, such as k-nearest neighbors, linear and logistic regression, and neural networks, let a
large-range column dominate unless the columns are put on a common scale. `StandardScaler` subtracts each column's
mean and divides by its standard deviation, and `MinMaxScaler`, which the module's third lab uses, maps each column to
the range 0 to 1. Decision trees split on one feature at a time and do not need scaling. Like an imputer, a scaler
learns its statistics with `fit` on the training rows and applies them with `transform` to every other row.

## Encoding categorical features

Categorical features are not numbers, so they need an encoding. The three common techniques are number assignment,
one-hot encoding, and target encoding.

### Number assignment: ordinal encoding

The simplest encoding replaces each category with an integer. It suits **ordinal** categories, which have a natural
order, such as small, medium, and large. scikit-learn's `OrdinalEncoder` does this with `fit` and `transform`, but its
default order is not the natural one and not random either: with `categories="auto"`, it sorts the values, so strings
are numbered alphabetically. The course slides say the encoder assigns numbers randomly; in fact it gives large 0,
medium 1, and small 2, which puts medium between the other two by accident and breaks the order a model could use.
Pass the order yourself:

```python
from sklearn.preprocessing import OrdinalEncoder

size_encoder = OrdinalEncoder(categories=[["small", "medium", "large"]])   # small 0, medium 1, large 2
df[["size"]] = size_encoder.fit_transform(df[["size"]])
```

For **nominal** categories, which have no order, such as colors or animal types, integer codes invent an order: a
linear model would treat blue as halfway between green and red. Use one-hot encoding for those.

### One-hot encoding

One-hot encoding replaces a categorical feature with one binary column per category. Each row has a single 1, in the
column of its category, and 0 everywhere else. A color feature with the values green, red, and blue becomes three
columns; scikit-learn's `OneHotEncoder` names them in sorted order, `color_blue`, `color_green`, and `color_red`, so
green becomes 0, 1, 0. By default the encoder returns a sparse matrix, which stores only the 1s; pass
`sparse_output=False` for a dense array.

One-hot encoding adds one column per category, so a feature with thousands of values adds thousands of columns. Two
options keep that in check
([scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html)):
`min_frequency` groups categories seen fewer times than a threshold into one *infrequent* column, and
`handle_unknown="infrequent_if_exist"` maps a category that first appears at prediction time to that column instead of
raising an error.

### Target encoding

Target encoding replaces each category with a statistic of the label for that category, usually the mean. If two
green items sold and the label *isSold* is 1 for one of them and 0 for the other, green becomes
$(1 + 0) / 2 = 0.5$. It produces one column whatever the number of categories, which suits high-cardinality features
such as product or customer IDs.

It also carries the label into the features, and the course slides do not warn about this. If each training row's
encoding is computed from a mean that includes that row's own label, a rare category's encoding simply copies the
label. The model learns the copy, scores well on training data, and fails on new data. In this chapter's snippet, a
customer ID with no real signal reaches 0.82 training accuracy and 0.50 test accuracy, a coin flip, when encoded with
plain means. scikit-learn's `TargetEncoder`, added in version 1.3, prevents this with **cross fitting**: its
`fit_transform` splits the training data into folds and encodes each fold with means learned on the other folds, and
it shrinks the means of rare categories toward the overall mean
([scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.TargetEncoder.html)).
With cross fitting, the same ID scores 0.52 and 0.48, which correctly shows that it carries no signal. Two rules
follow: call `fit_transform` on the training data, never `fit` and then `transform` on the same rows, and keep the
encoder inside a pipeline so cross-validation refits it on each training fold.

### Fewer categories: hierarchies and bins

You can also improve a categorical feature by reducing its number of distinct values. Domain knowledge often supplies
a **hierarchy**. The US Postal Service counts 41,554 ZIP Codes ([USPS Postal Facts](https://facts.usps.com/42000-zip-codes)),
far too many to one-hot encode, but each one belongs to a city, a state, and a region, so 98109 can become Seattle,
WA, or the Pacific Northwest, at whatever level the problem needs. **Grouping or binning** merges similar values: ages
can become the groups 1 to 15, 16 to 22, 23 to 30, and so on, with group edges you choose, or with scikit-learn's
`KBinsDiscretizer` for numerical columns.

### Trees that read categories directly

scikit-learn 1.10, released in December 2026, lets decision trees, random forests, and their extra-trees variants
split on categorical columns natively when you pass `categorical_features="from_dtype"` and give them a pandas or
polars DataFrame with categorical columns. A split can then send any group of categories to each side, instead of
cutting an arbitrary ordinal code; the release notes add that limits apply on the number of categories and the type of
target ([release highlights](https://scikit-learn.org/stable/auto_examples/release_highlights/plot_release_highlights_1_10_0.html)).
The trees chapter of this module returns to this option. Models without native support, including linear models and
k-nearest neighbors, still need an encoder.

## Text features

Text appears in titles, names, reviews, and any free-form input, and ML models need well-defined numerical features.
Two steps get there: **preprocessing** cleans and formats the text, and **vectorization** turns it into numbers. This
chapter covers the bag-of-words method; {ref}`bk-classic-text` extends it to TF-IDF, and
{doc}`../primer/tokens-and-embeddings` shows the dense embeddings that replace it.

### Cleaning text

Patterns are harder to find in messy text, so classical pipelines remove noise first. The common steps are:

- convert every character to lowercase;
- remove extra white space, special characters, punctuation, and HTML markup;
- **tokenize**, splitting the text into words and punctuation, so *I don't like to eat eggs.* becomes I, do, n't,
  like, to, eat, eggs, and a period with the Penn Treebank tokenizer;
- remove **stop words**, common words such as a, the, is, and at that add little meaning on their own;
- reduce words to a root form by **stemming**, which strips suffixes by rule, or by **lemmatization**, which uses a
  dictionary.

Each step needs care. Stop-word lists differ: scikit-learn's built-in English list has 318 words and includes not, no,
nor, and never, so removing it can turn *the link is not malicious* into *link malicious*. Stemming is cruder than the
course example suggests. The slides reduce *The countess (Rebecca) considers the boy to be quite naive.* to countess
rebecca consider boy naive, but the Porter stemmer, the standard rule-based stemmer, produces consid and naiv, and it
turns quite, which scikit-learn keeps as a content word, into quit, merging it with an unrelated word. A stem only has
to be consistent, not readable, but irregular forms such as taught and brought need a lemmatizer.
{doc}`../module-1/02-foundation-models-and-llms` compares stemmers and lemmatizers, and a Bedrock model needs none of
these steps, because its tokenizer keeps every word.

### Bag of words

The **bag-of-words** method represents a text as the set of its words, ignoring grammar and order, as if you took the
words of *machine learning is fun* and dropped them into a bag. It has two steps. First, build a vocabulary from the
words in the dataset. Second, for each text, record each vocabulary word either as **binary**, 1 if the word appears
and 0 if not, or as a **count** of how often it appears. Each vocabulary word becomes a column, each text a row, and
the rows can train a classifier. A table with several text columns, such as a review's title and body, gets one
vectorizer per column, and the resulting vectors are joined side by side.

scikit-learn's `CountVectorizer` implements the method with `fit` and `transform`. The slide code names its list
`Sentences` and then passes `sentences`, which raises a `NameError`; with one name it runs:

```python
from sklearn.feature_extraction.text import CountVectorizer

sentences = ["This is the first document.", "This is the second document.", "and the third one."]
vectorizer = CountVectorizer(binary=True)
X = vectorizer.fit_transform(sentences)        # a sparse 3 x 9 matrix of 0s and 1s
```

The order is gone: *dog bites man* and *man bites dog* get the same vector. That loss is what later models fix, first
with n-grams and embeddings and then with transformers.

## Putting it together: a pipeline

A scikit-learn **Pipeline** with a **ColumnTransformer** applies the right steps to each kind of column and fits every
step on the training data only. The version below imputes and scales the numbers, one-hot encodes a nominal column,
keeps the real order of an ordinal one, and vectorizes a text column; it ran on scikit-learn 1.10.

```python
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

num_pipe = Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
cat_pipe = Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                     ("onehot", OneHotEncoder(handle_unknown="infrequent_if_exist", min_frequency=20))])

pre = ColumnTransformer([
    ("num", num_pipe, ["age_days", "weight_kg"]),
    ("cat", cat_pipe, ["animal_type"]),
    ("size", OrdinalEncoder(categories=[["small", "medium", "large"]]), ["size"]),
    ("text", CountVectorizer(binary=True), "description"),     # a single name, not a list, for text
])
model = Pipeline([("pre", pre), ("clf", LogisticRegression(class_weight="balanced"))])
model.fit(train_df, y_train)          # every step learns from the training rows only
model.predict(test_df)                # and only transforms the new rows
```

```{admonition} Why pipelines matter
:class: note
Fitting a scaler, imputer, or encoder on the whole dataset leaks information from the test set into training and
inflates your scores. Pipelines fit transforms on the training fold only, the same discipline that matters when
evaluating LLMs in {doc}`../module-2/01-evaluating-llms`.
```

## Feature engineering in one run

{ref}`Figure ML2.2 <fig-bk-ml2-feature-paths>` collects the chapter's paths into six steps. Step 1 scales and
constructs numerical features. Step 2 encodes ordered categories in their real order. Step 3 one-hot encodes unordered
categories and handles rare and unseen ones. Step 4 deals with many categories through hierarchies, bins, or target
encoding with cross fitting. Step 5 cleans text, and step 6 turns it into bag-of-words vectors, with one
ColumnTransformer applying every path.

```{figure} ../_static/figures/bk_ml2_feature_paths.*
:name: fig-bk-ml2-feature-paths
:alt: Six numbered cards. Step 1, numerical columns are imputed and scaled with StandardScaler or MinMaxScaler, and new features are constructed from ratios, squares, and date parts. Step 2, ordered categories such as small, medium, and large get their real order through the categories argument, because OrdinalEncoder sorts them to large 0, medium 1, small 2 by default. Step 3, unordered categories are one-hot encoded, with min_frequency for rare categories and handle_unknown for new ones. Step 4, many categories are grouped by hierarchy or bins, such as 41,554 ZIP Codes into regions, or target encoded; for an ID with no signal, plain means score 0.82 on training data and 0.50 on test data, and cross fitting scores 0.52 and 0.48. Step 5, text is lowercased, stripped of punctuation, tokenized, and cleared of stop words, and the Porter stemmer turns considers into consid and quite into quit. Step 6, a bag of words gives one column per vocabulary word, built with CountVectorizer, and one ColumnTransformer applies every path, fitted on training rows.
:width: 95%
:align: center
:class: anim-fig

Figure ML2.2: Feature engineering turns every column type into numbers
```

The snippet below checks five claims from the chapter: the default order of `OrdinalEncoder`, the grouping of rare
and unseen categories, the leak in plain target encoding, the Porter stemmer's output, and a binary bag of words. It
ran on scikit-learn 1.10.0 and NLTK 3.10, whose Porter stemmer needs no downloads, and makes no AWS calls.

```python
# Feature engineering checks: encoder order, rare categories, target-encoding leakage,
# stemming, and bag-of-words. No AWS calls.
import numpy as np
import pandas as pd
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, TargetEncoder

size = pd.DataFrame({"size": ["small", "large", "medium", "small"]})
print("auto order:", OrdinalEncoder().fit(size).categories_[0].tolist())
explicit = OrdinalEncoder(categories=[["small", "medium", "large"]])
print("explicit codes:", explicit.fit_transform(size).ravel().tolist())

colors = pd.DataFrame({"color": ["red"] * 6 + ["blue"] * 3 + ["teal"]})
ohe = OneHotEncoder(min_frequency=2, handle_unknown="infrequent_if_exist", sparse_output=False)
ohe.fit(colors)
print("columns:", ohe.get_feature_names_out().tolist())
print("unseen 'mauve' ->", ohe.transform(pd.DataFrame({"color": ["mauve"]})).tolist())

# A customer ID that carries no signal: 2,000 rows, 900 IDs, a random 0/1 label.
rng = np.random.default_rng(0)
X = pd.DataFrame({"customer_id": rng.integers(0, 900, 2000).astype(str)})
y = rng.integers(0, 2, 2000)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.5, random_state=0)
folds = StratifiedKFold(5, shuffle=True, random_state=0)
for name, enc in [("plain means", "naive"), ("cross fitting", TargetEncoder(cv=folds))]:
    if enc == "naive":                                          # mean label per ID, learned on all training rows
        means = pd.Series(y_tr).groupby(X_tr["customer_id"].values).mean()
        f = lambda d: d["customer_id"].map(means).fillna(y_tr.mean()).to_frame()
        Z_tr, Z_te = f(X_tr), f(X_te)
    else:
        Z_tr, Z_te = enc.fit_transform(X_tr, y_tr), enc.transform(X_te)
    m = LogisticRegression().fit(Z_tr, y_tr)
    print(f"{name}: train accuracy {m.score(Z_tr, y_tr):.2f}, test accuracy {m.score(Z_te, y_te):.2f}")

text = "The countess (Rebecca) considers\nthe boy to be quite naive."
words = [w for w in text.lower().replace("(", " ").replace(")", " ").replace(".", " ").split()
         if w not in ENGLISH_STOP_WORDS]
print("kept:", words)
print("Porter:", [PorterStemmer().stem(w) for w in words])

sentences = ["This is the first document.", "This is the second document.", "and the third one."]
bow = CountVectorizer(binary=True)
M = bow.fit_transform(sentences)
print(bow.get_feature_names_out().tolist())
print(M.toarray())
```

```text
auto order: ['large', 'medium', 'small']
explicit codes: [0.0, 2.0, 1.0, 0.0]
columns: ['color_blue', 'color_red', 'color_infrequent_sklearn']
unseen 'mauve' -> [[0.0, 0.0, 1.0]]
plain means: train accuracy 0.82, test accuracy 0.50
cross fitting: train accuracy 0.52, test accuracy 0.48
kept: ['countess', 'rebecca', 'considers', 'boy', 'quite', 'naive']
Porter: ['countess', 'rebecca', 'consid', 'boy', 'quit', 'naiv']
['and', 'document', 'first', 'is', 'one', 'second', 'the', 'third', 'this']
[[0 1 1 1 0 0 1 0 1]
 [0 1 0 1 0 1 1 0 1]
 [1 0 0 0 1 0 1 1 0]]
```

The default order is alphabetical, and the explicit list restores small 0, medium 1, and large 2. The single teal,
below the threshold of 2, joins the infrequent column, and an unseen mauve lands there too instead of raising an error.
Plain target means let the model memorize the training labels, 0.82 against a test score of 0.50, while cross fitting
shows the truth, a feature with no signal. The stemmer's output is consistent but not readable. And the bag of words
gives the first two sentences identical rows except for first and second, the only words that differ.

### Check your understanding: data leakage

Try this question before you open the answer. A team standardizes every column of its dataset, then splits the rows
80/20 into training and test sets, trains a model, and reports an excellent test score. What is wrong?

- **A.** The scaler ran before the model was trained, so its effect was lost
- **B.** The scaler learned from the test rows, so the test score is inflated
- **C.** The split left too few test rows, so a 50/50 split would be needed
- **D.** The scaler shrank every column, so the model saw less information

```{admonition} Answer
:class: dropdown
**B.** Fitting a scaler on the full dataset lets the test rows' means and spreads leak into training, which overstates
how well the model will generalize. A pipeline fits on the training rows and only *transforms* the test rows. Scaling
after training would feed the model inputs on a different scale from the ones it learned, the split ratio does not
cause the leak, and scaling keeps the information in a column.
```

### Check your understanding: the default ordinal order

Try this question before you open the answer. You encode a size column with the values small, medium, and large using
`OrdinalEncoder()` with no arguments. What codes do the sizes get?

- **A.** small 0, medium 1, large 2, because values are sorted by their meaning
- **B.** small 1, medium 2, large 3, because code 0 is kept for missing values
- **C.** large 0, medium 1, small 2, because values are sorted alphabetically
- **D.** codes in order of first appearance, because the encoder reads row by row

```{admonition} Answer
:class: dropdown
**C.** With `categories="auto"`, the encoder sorts the categories, so strings are numbered alphabetically, starting
at 0. That happens to reverse the size order here, and with other words it would scramble it, so pass
`categories=[["small", "medium", "large"]]` to get the natural order. The encoder knows nothing about meaning and does
not keep the order of first appearance.
```

### Check your understanding: target encoding

Try this question before you open the answer. A team target-encodes a product ID with the mean label of each product,
computed on all training rows, and gets 95 percent training accuracy and 61 percent test accuracy. What is the most
likely cause and fix?

- **A.** The model is too simple for product data; add more layers to it
- **B.** The test set contains too many rare products; remove those rows
- **C.** The product IDs were never one-hot encoded; do that step first
- **D.** Each row's own label leaks into its encoding; use cross fitting

```{admonition} Answer
:class: dropdown
**D.** Plain target means leak each row's label into its own feature, most strongly for rare products, so the model
memorizes them. Cross fitting, which `TargetEncoder.fit_transform` does, encodes each training fold with means learned
on the other folds, and smoothing pulls rare categories toward the overall mean. More capacity would widen the gap,
removing hard test rows hides the problem, and one-hot encoding is not a part of target encoding.
```

## Key takeaways

The points below summarize how to turn raw columns into features.

- Feature engineering is **construction**, **extraction**, and **selection**, guided by domain knowledge and the EDA
  findings.
- **Scale** numerical features for distance- and gradient-based models; trees do not need it.
- **Ordinal encoding** suits ordered categories, but `OrdinalEncoder` sorts by default, so pass the real order;
  **one-hot encoding** suits unordered ones, with `min_frequency` and `handle_unknown` for rare and new values.
- **Target encoding** handles many categories but leaks the label unless it uses **cross fitting**, as
  `TargetEncoder.fit_transform` does; hierarchies and bins reduce categories with domain knowledge. scikit-learn 1.10
  trees and forests can also split on categories natively.
- **Text** is cleaned, tokenized, and stemmed or lemmatized, with care for stop words such as not, then turned into a
  **bag of words** that ignores word order.
- One **pipeline** applies every step and fits each on the training rows only.

---
title: "AI, ML, and AWS AI Services"
---

# AI, ML, and AWS AI Services

Before going deep into generative AI, it helps to place it in the wider AI and
machine-learning landscape and to know the **managed AWS AI services** that solve
common tasks out of the box. This chapter reviews the core definitions, tours the AWS services for search, language,
speech, documents, and model building, and then walks through the classical machine learning workflow that generative
AI builds on.

```{admonition} Verify service details
:class: warning
AWS service features, editions, billing, and Region availability change over time.
The service-fact tables below are a quick reference; confirm specifics in the
current AWS documentation before you design or budget around them.
```

## Core definitions

Three terms frame the rest of this chapter. Each one is a subset of the one before it, and AWS offers managed services at every level.

**Artificial Intelligence (AI)** is the field of computer science devoted to
solving cognitive problems associated with human intelligence, such as learning,
problem-solving, and pattern recognition.

**Machine Learning (ML)** is the science of building algorithms and statistical
models that perform tasks without explicit instructions, relying instead on
patterns and inference learned from data. ML algorithms process large amounts of
historical data, find patterns in it, and use those patterns to predict outcomes
for new inputs. For example, you could train a medical application to flag cancer
in x-ray images by learning from millions of past scans and their diagnoses.

**Generative AI** is a type of AI that creates new content and ideas, including
conversations, stories, images, video, and music. Like all AI it is powered by ML
models, but generative AI specifically uses very large models pre-trained on vast
data, the **foundation models (FMs)** introduced in
{doc}`../module-1/01-introduction-to-generative-ai`. A generative model reuses what
it learned to solve new problems, for example, learning English vocabulary and
then composing a poem. Organizations apply it to digital assistants, media
creation, product design, and more.

```{admonition} The nesting, again
:class: tip
**AI** is the broad field, **ML** is the data-driven subset that learns from
examples, and **generative AI** is the slice of ML built on large foundation
models. AWS offers managed services at each level, from task-specific AI APIs to
full ML platforms.
```

## Intelligent search: Amazon Kendra

Enterprise search is a common first use of AI in an organization, because the answers people need are often spread across many systems.

**Amazon Kendra** is an ML-powered enterprise search service. Instead of matching
keywords, it understands the **context and meaning** of a query and finds relevant
information across scattered sources, document repositories, SharePoint,
Salesforce, databases, file shares, and more. It learns an organization's own
vocabulary, can answer questions, and can return summaries rather than just a list
of documents, which speeds up finding information and making decisions. It works
using natural language processing (NLP) and ML over your content.

{ref}`Table P.21 <tbl-p-kendra>` summarizes the service, one attribute per row, from billing onward.

```{list-table} Table P.21: Amazon Kendra at a glance
:header-rows: 1
:widths: 30 70
:name: tbl-p-kendra

* - Attribute
  - Detail
* - Billing
  - Billed per hour for each Kendra index.
* - Editions
  - Enterprise Edition and Developer Edition.
* - Infrastructure type
  - Regional
* - Management type
  - Self-managed (service)
* - Service category
  - Machine learning
```

## Text and language: NLP services

Many tasks need only one narrow language skill, such as turning speech into text or text into speech. For those, AWS offers task-specific services that need no model training.

**Natural Language Processing (NLP)** is the area of AI focused on analyzing,
understanding, and generating human language. AWS offers several task-specific,
fully managed text and speech services you can call from the console or an API, listed in {ref}`Table P.22 <tbl-p-nlp-services>`.

```{list-table} Table P.22: Task-specific AWS text and speech services
:header-rows: 1
:widths: 26 74
:name: tbl-p-nlp-services

* - Service
  - What it does
* - **Amazon Transcribe**
  - Speech-to-text: converts spoken audio into written text (captions, dictation,
    call transcripts).
* - **Amazon Polly**
  - Text-to-speech: turns written text into lifelike spoken audio.
* - **Amazon Textract**
  - Extracts text, forms, and tables from scanned documents and images (beyond
    simple OCR).
* - **Amazon Translate**
  - Machine translation between languages for fast, scalable localization.
```

These map onto the single-modality tasks in {doc}`ai-literacy` (speech-to-text,
text-to-speech, image-to-text) delivered as managed APIs.

## Conversational interfaces: Amazon Lex

A chatbot or voice assistant needs to understand what a person wants and keep a conversation on track. Amazon Lex provides both.

**Amazon Lex** lets you build conversational interfaces, chatbots and voice
assistants, into your applications. It uses the same deep-learning technology
behind Amazon Alexa to provide natural language understanding (NLU) and automatic
speech recognition. You define the conversation flow and language models (the
**intents**), and Lex handles the NLP and speech recognition; when a user speaks
or types, Lex identifies their intent and returns it to your app so it can respond
or act. This makes applications more accessible by letting users interact in
natural language instead of menus and forms.

{ref}`Table P.23 <tbl-p-lex>` summarizes the service, one attribute per row, from billing onward.

```{list-table} Table P.23: Amazon Lex at a glance
:header-rows: 1
:widths: 30 70
:name: tbl-p-lex

* - Attribute
  - Detail
* - Billing
  - Pay-as-you-go: charged for speech/text requests, speech intervals, and
    automated chatbot-design training minutes.
* - Infrastructure type
  - Regional
* - Management type
  - Fully managed
* - Service category
  - Machine learning
```

## Document insights: Amazon Comprehend

Organizations hold large amounts of text, such as reviews, emails, and reports, that no one has time to read. Amazon Comprehend extracts the useful facts from it.

**Amazon Comprehend** uses NLP to extract insights from text with no preprocessing
required. It analyzes UTF-8 text to recognize entities, key phrases, language,
sentiment, and other elements, so you can scan a document repository for key
phrases, monitor social feeds for product mentions, or discover the topics in a
set of documents. It relies on a continuously trained, pre-trained model, so you
do not supply training data.

Benefits include: powerful NLP through a simple API (no text-analysis expertise
needed), deep-learning-based accuracy that improves as AWS retrains across
domains, and the scale to analyze millions of documents. This is the managed-service
counterpart to the unstructured-text problem many organizations face in retail,
finance, healthcare, and beyond.

{ref}`Table P.24 <tbl-p-comprehend>` summarizes the service, one attribute per row, from billing onward.

```{list-table} Table P.24: Amazon Comprehend at a glance
:header-rows: 1
:widths: 30 70
:name: tbl-p-comprehend

* - Attribute
  - Detail
* - Billing
  - Charged by the Comprehend option chosen and the type of API call.
* - Infrastructure type
  - Regional
* - Management type
  - Fully managed
* - Service category
  - Machine learning
```

## Building models: SageMaker and Bedrock

Two services anchor ML on AWS, and they sit at different layers:

- **Amazon SageMaker** is the platform for building, training, and deploying your
  own ML models. It provides pre-built algorithms and models as starting points,
  so you can pick one and customize it without being an ML expert.
- **Amazon Bedrock** provides pre-trained **foundation models** through an API,
  which you can fine-tune to your needs without training from scratch. It is the
  backbone of this book; see {doc}`../module-1/01-introduction-to-generative-ai`.

In short: reach for **SageMaker** when you want to build and operate models
yourself, and **Bedrock** when you want to consume and adapt foundation models. The
task-specific services above (Kendra, Lex, Comprehend, Transcribe, Polly, Textract,
Translate) sit one level higher still, ready-made AI for a specific job.

{ref}`Figure P.5 <fig-bk-aws-ai-choice>` turns that advice into a short decision, from the most ready-made option to the one that gives you the most control.

Step 1 asks whether a ready-made AI service does the exact job. Step 2, if one does, uses a task-specific
service, such as Kendra, Lex, Comprehend, Transcribe, Polly, Textract, or Translate, with no training. Step 3, if not,
asks whether a pre-trained foundation model can do it with prompts or tuning, and if so uses Amazon Bedrock, which
offers foundation models from many providers through one API, with prompting, retrieval-augmented generation, or
fine-tuning. Step 4, if not, uses Amazon SageMaker AI to build, train, and deploy your own model. Effort and control
are lowest at the top of the flow and highest at the bottom.

```{figure} ../_static/figures/bk_aws_ai_choice.*
:name: fig-bk-aws-ai-choice
:alt: Decision flow for choosing an AWS AI service, first a task-specific service such as Kendra or Comprehend if one does the exact job, then Amazon Bedrock if a pre-trained foundation model can do it, and otherwise Amazon SageMaker AI to build your own model
:width: 95%
:align: center
:class: anim-fig

Figure P.5: Which AWS AI service fits the job, a ready-made service, a foundation model, or your own model
```

(bk-classic-ml)=
## Classical machine learning in practice

Step 4 of {ref}`Figure P.5 <fig-bk-aws-ai-choice>` builds your own model, and most models built that way are classical
machine learning on tables of data. Generative AI sits on top of this work. Before a foundation model ever sees your
data, someone explores it, cleans it, engineers features, and checks the result for bias. This section shows that
workflow at a glance and covers the regression family with short, runnable examples. Exploring the data and
engineering features each have a chapter in ML Module 2. Two threads continue in other chapters: turning text into numbers leads into embeddings in
{ref}`bk-classic-text`, and checking a model for bias is worked in {doc}`../module-2/03-dimensions-of-responsible-ai`.

```{admonition} Practical companion
:class: seealso
The hands-on labs behind these topics come from the AWS Machine Learning University
traditional-ML courses (Machine Learning through Application, and Deep Learning
Through Interactivity). The explanations and code below are original and use only
standard `pandas` and `scikit-learn`; run the AWS lab notebooks for the
full guided exercises.
```

### The workflow at a glance

Classical supervised ML follows a repeatable pipeline. You explore and clean the
data, engineer features, train a model, evaluate it, and check it for fairness,
looping back to improve features whenever the metrics disappoint.

{ref}`Figure P.6 <fig-bk-ml-pipeline>` draws the pipeline, with the steps run left to right. Step 1 is the raw data,
in rows and columns. Step 2 is exploratory data analysis, to explore and clean it. Step 3 is feature engineering, to
impute, scale, and encode. Step 4 trains the model on the training set. Step 5 evaluates its metrics on the test set.
Step 6 checks fairness for gaps between groups. The dashed loop returns from evaluation to feature engineering when
the metrics are poor.

```{figure} ../_static/figures/bk_ml_pipeline.*
:name: fig-bk-ml-pipeline
:alt: Six numbered pipeline stages with icons for raw data, EDA, features, train model, evaluate, and check fairness, with a loop from evaluate back to features
:width: 95%
:align: center
:class: anim-fig

Figure P.6: The supervised machine learning pipeline
```

```{admonition} Background: where this sits in AI history
:class: note
For decades, the accuracy of an ML system depended mostly on **hand-crafted
features** designed by experts, the exploration and feature steps below. **Deep learning**
(from roughly 2012, when a convolutional network won the ImageNet competition by a
wide margin) shifted much of that work to the model, which learns features from raw
pixels or text. **Foundation models** (from roughly 2018 onward) take this
further: they pre-train once on huge data and are adapted to many tasks, the
subject of this book. The classical skills here did not disappear, they are still
how you understand data, build tabular models, and evaluate any system, including
generative ones.
```

### Exploring data and engineering features

Steps 2 and 3 of the figure have their own chapters. {doc}`../ml-2/01-exploratory-data-analysis` takes a first look
at a table, studies features one and two at a time, flags outliers with the IQR rule, and handles class imbalance and
missing values. {doc}`../ml-2/02-feature-engineering` scales numbers, encodes categories without inventing an order or
leaking the label, turns text into bag-of-words vectors, and joins every step in a pipeline fitted on the training
rows only. The regression models below take those features as input.

### Regression: linear, regularized, and logistic

Regression predicts a number from features, such as the cost of an incident from how long it took to detect and contain. The workhorse is the linear model, fitted by ordinary least squares, which picks the coefficients that minimize the sum of squared errors. With one feature it fits a line; with several it fits a plane or hyperplane. When features are strongly correlated, least squares lets them trade weight unpredictably, and a penalty on the coefficients steadies the fit. The [scikit-learn user guide](https://scikit-learn.org/stable/modules/linear_model.html) documents each model below.

{ref}`Table P.25 <tbl-p-regression>` lists the regression family, from least squares through the penalized fits to logistic regression, with what each fits, its penalty, and when to reach for it.

```{list-table} Table P.25: The regression family
:header-rows: 1
:widths: 18 34 24 24
:name: tbl-p-regression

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

{ref}`Figure P.7 <fig-bk-regression-map>` puts the family to work on synthetic incident data in four
panels. Step 1, a simple regression of incident cost on records exposed has slope 6.05 and R squared 0.57, and a
multiple regression on 8 features reaches 0.94. Step 2 plots the coefficients of the 8 features under least squares,
ridge, lasso, and elastic net: ridge splits two near-duplicate features evenly, lasso keeps one and zeroes five, and
elastic net keeps both and zeroes three. Step 3 fits 20 points: a degree-2 polynomial follows the true curve, while
degree 9 swings between the points. Step 4 shows that logistic regression keeps probabilities between 0 and 1, and
that 8 poisoned points drag a least-squares slope from 2.93 to 0.58 while TRIM recovers 2.93.

```{figure} ../_static/figures/bk_regression_map.*
:name: fig-bk-regression-map
:alt: Four panels on synthetic incident data. Step 1, a simple regression of incident cost on records exposed has slope 6.05 and R squared 0.57, and a multiple regression on 8 features reaches 0.94. Step 2, circles show the coefficients of 8 features under least squares, ridge, lasso, and elastic net, where ridge splits two near-duplicate features evenly, lasso keeps one and zeroes five, and elastic net keeps both and zeroes 3. Step 3, on 20 points a degree-2 polynomial follows the true curve while degree 9 swings between the points. Step 4, logistic regression keeps probabilities between 0 and 1, and 8 poisoned points drag a least-squares slope from 2.93 to 0.58 while TRIM recovers 2.93
:width: 95%
:align: center
:class: anim-fig

Figure P.7: Regression models at a glance: least squares, penalties, polynomials, and logistic regression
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

Least squares gives the near-duplicates 1.68 and 2.06 although both truly carry 2, and it gives small nonzero weights to every noise column. Ridge splits the pair evenly, 1.48 and 1.49, shrinks everything, and zeroes nothing. The lasso zeroes all four noise columns but splits the pair unevenly, 1.42 and 2.02; on other data it drops one of them entirely, as the companion textbook's example shows. The elastic net zeroes the noise and keeps the pair together, 1.66 and 1.68, the grouping effect that Zou and Hastie describe. Logistic regression answers a different question, whether a cost is above average, and its outputs are probabilities that never reach 0 or 1. The same model is a cheap, strong classifier on top of Titan text embeddings, which is the head that organizations federate in {doc}`../module-2/04-improving-security-and-safety`.

```{admonition} Common mistakes in regression diagrams
:class: warning
Ridge regression drawn as a wavy curve is wrong: the L2 penalty shrinks the coefficients of a linear model and leaves it linear. Multiple regression drawn as one line through two-dimensional points is misleading, because the fit is a plane or hyperplane over several features. Listing logistic and non-linear regression as kinds of linear regression mixes categories: logistic regression is a linear classifier on the log-odds scale, and non-linear regression puts its parameters inside a non-linear function, while polynomial regression stays linear in its coefficients. And the lasso does not shrink every coefficient to zero; it shrinks all of them and sets only some exactly to zero.
```

Regression models are attack targets too. The first version of the Exploit Prediction Scoring System was a logistic regression ([Jacobs and colleagues](https://doi.org/10.1145/3436242)), and [Jagielski and colleagues](https://doi.org/10.1109/SP.2018.00057) showed that a few crafted training points can steer least squares, ridge, lasso, and elastic net models, and proposed TRIM, which refits on the points with the smallest residuals. The companion textbook demonstrates the attack and the defense ([Regression Models: Least Squares, Penalties, and Logistic Regression](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#regression-models-least-squares-penalties-and-logistic-regression)).

### Recent developments and tooling

The classical workflow is increasingly automated and audited:

- **AutoML** tools (such as **AutoGluon**, an open-source library from AWS, and others like auto-sklearn and
  H2O) automate model selection, feature preprocessing, and hyperparameter tuning,
  often training and **ensembling** many models with a few lines of code. They make
  strong tabular baselines accessible without deep expertise.
- **Fairness toolkits** such as **Fairlearn** and **AIF360** provide standard
  metrics (demographic parity, equal opportunity) and mitigation algorithms, so the
  per-group computations in {doc}`../module-2/03-dimensions-of-responsible-ai` become one function call, and are auditable.
- **Text has largely moved from sparse to dense.** Bag-of-words and TF-IDF
  ({ref}`bk-classic-text`) are still excellent baselines, but most modern NLP replaces them with **contextual
  embeddings** from transformers, the bridge into this book's generative-AI
  chapters ({doc}`tokens-and-embeddings`,
  {doc}`../module-3/03-retrieval-augmented-generation`).
- **Responsible-AI regulation** (the NIST AI RMF and others in
  {doc}`../module-2/02-foundations-of-responsible-ai`) increasingly expects per-group bias
  checks to be documented, not optional.

#### Check your understanding: correlated features

Try this question before you open the answer. Two features are near-duplicates and four are noise. Which model
zeroes the noise and keeps both duplicates with similar weights?

- **A.** Least squares
- **B.** Ridge
- **C.** Lasso
- **D.** Elastic net

```{admonition} Answer
:class: dropdown
**D.** In the snippet the elastic net zeroes all four noise columns and gives the duplicates 1.66 and 1.68. Least
squares (A) keeps small weights on the noise and splits the pair unevenly, ridge (B) splits the pair evenly but zeroes
nothing, and the lasso (C) zeroes the noise but splits the pair unevenly, 1.42 and 2.02, or drops one on other data.
```

#### Check your understanding: logistic regression

Try this question before you open the answer. Why is logistic regression called regression but used as a classifier?

- **A.** It regresses the log-odds of a yes-or-no outcome on the features, so the model is linear, and its output is a probability that you threshold to decide
- **B.** It fits a straight line to labels of 0 and 1 and rounds the result
- **C.** It is a non-linear regression whose parameters sit inside a curve
- **D.** Its name comes from the logistic growth curve, and it has nothing to do with regression

```{admonition} Answer
:class: dropdown
**A.** The model is linear on the log-odds scale, and the logistic function turns that into a probability for a class.
scikit-learn implements it as a classifier for that reason, and its probabilities never reach exactly 0 or 1. B
describes least squares on 0 and 1 labels, which can predict values outside that range; C describes non-linear
regression; and D ignores the linear model inside.
```

## Key takeaways

The points below summarize the AWS AI services and the classical machine learning workflow this chapter covered.

- **AI -> ML -> generative AI** is a nesting; AWS has managed services at each
  level.
- **Amazon Kendra** is intelligent, meaning-aware enterprise search.
- **Transcribe, Polly, Textract, Translate** are task-specific NLP/speech/document
  services; **Amazon Lex** builds chatbots and voice assistants; **Amazon
  Comprehend** extracts insights from text.
- **SageMaker** builds and operates custom models; **Bedrock** delivers and
  fine-tunes foundation models.
- Classical ML begins with **EDA** and **feature engineering**, each covered in ML Module 2, which turn raw columns
  into model inputs through leak-safe **pipelines**.
- **Regression** fits lines and planes by least squares; ridge shrinks correlated
  coefficients, the lasso zeroes some, the elastic net keeps correlated groups together,
  polynomial regression stays linear in its coefficients, and logistic regression is a
  classifier that outputs probabilities.

```{admonition} Attribution
:class: seealso
Service descriptions are summarized from AWS training and documentation. Confirm
current features, editions, and pricing on the official AWS documentation before
relying on them.
```

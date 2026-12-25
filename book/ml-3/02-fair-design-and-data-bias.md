---
title: "Chapter 2: Designing Fair Models and Measuring Data Bias"
---

(bk-ml3-data)=
# Chapter 2: Designing Fair Models and Measuring Data Bias

Most unfairness in a model starts in its data. This chapter begins with design, asking how a system will affect the
people it serves, and then follows bias into the data: how sampling, labels, and features carry it, how a datasheet
documents a dataset, and how two simple measures quantify imbalance between groups before any model is trained.

## Why it matters

A model learns whatever patterns its data holds, including unfair ones, and no later fix fully recovers information
that was never collected. Measuring the data first tells you whether a problem needs more data, better labels, or a
change to the model, and it gives a baseline to compare the model's predictions against.

## Human-centered design

**Human-centered design (HCD)** builds systems around the people who use them and the people they affect. For an AI
system, it asks three groups of questions before building:

- **Potential harms:** will ML benefit this use case, and could the system reinforce stereotypes?
- **Value proposition:** is AI necessary, or would a simple, interpretable rule-based system do the same job?
- **Safety measures:** how will the system be tested and evaluated continuously, how can people challenge the model
  and its pipeline, and how can users report unexpected behavior?

## Where bias enters the data

Bias in a model's outputs often comes from bias in its training data, in two main ways. **Biased sampling** over- or
underrepresents groups:

- **selection bias** draws samples from a different distribution than the one the model will serve;
- **measurement bias** records groups with different instruments or methods;
- **confirmation bias** discards outliers that contradict existing beliefs.

**Feature and label quality** problems carry bias even in a well-drawn sample. **Historical bias** appears when the
data records a society's past unfair decisions: labels describe what happened, not what a fair outcome would have
been. Imprecise labels can also fail to capture meaningful differences between cases. Good data is **quantifiable**,
a true measurement such as the number of messages between peers rather than a subjective connectedness score;
**directly measured**, not the output of another model or a compound of features; and **understandable**, with names
such as `monthly_bonus` rather than `mb`.

Data collected from the wild carries society's patterns. Word embeddings trained on news text encoded gender
stereotypes, completing *man is to computer programmer* with *woman is to homemaker*
([Bolukbasi and colleagues, 2016](https://doi.org/10.48550/arXiv.1607.06520)), and the ImageNet and Open Images datasets
show an observable Amerocentric and Eurocentric representation bias, with classifiers trained on them performing
differently on images from different places ([Shankar and colleagues, 2017](https://arxiv.org/abs/1711.08536)).

## Datasheets for datasets

A **datasheet** records a dataset's motivation, composition, collection process, recommended uses, and limits, by
analogy with the datasheets that accompany electronic components
([Gebru and colleagues, 2021](https://doi.org/10.1145/3458723)). It answers who collected the data and for what
purpose, when, where, and how it was collected, and what its descriptive statistics are. Filling one in surfaces many
bias questions before a model is trained, and it serves the same role for data that a model card serves for a model.

## Measuring imbalance between groups

EDA from {doc}`../ml-2/01-exploratory-data-analysis` also serves fairness: it looks for gaps in data collection and for
societal and historical bias, not only for anomalies. Two kinds of imbalance matter. **Label imbalance** means the
classes are unequal, for example more denied than approved loans, and a model may learn to favor the common outcome.
**Group-wise label imbalance** is worse: the negative outcomes are concentrated in one group.

Amazon SageMaker Clarify defines two pre-training measures that the course uses
([AWS documentation](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-measure-data-bias.html)):

- **Class imbalance (CI)**, $(n_A - n_B) / (n_A + n_B)$, compares group sizes. It lies between -1 and 1; 0 means
  equal groups, and a value near 1 means almost all rows come from group A. A large CI asks whether there is enough data
  about the smaller group.
- **Difference in proportions of labels (DPL)**, $q_A - q_B$, where $q$ is a group's share of positive labels, compares
  outcomes. It also lies between -1 and 1, and 0 means the labels satisfy demographic parity. The same formula applied
  to a model's predictions is the **DPPL**, which shows whether the model widened the gap in its data.

{doc}`../module-2/03-dimensions-of-responsible-ai` applies these measures, with proxies and reweighing, to an LLM's
loan decisions.

{ref}`Figure ML3.2 <fig-bk-ml3-data-bias>` collects the chapter in six steps. Steps 1 to 3 are where bias enters the
data: sampling, labels and features, and data from the wild. Step 4 is the datasheet. Steps 5 and 6 compute CI and DPL
for the snippet's loan table.

```{figure} ../_static/figures/bk_ml3_data_bias.*
:name: fig-bk-ml3-data-bias
:alt: Six numbered cards. Step 1, biased sampling, with selection, measurement, and confirmation bias. Step 2, historical labels record past decisions rather than fair outcomes, and imprecise labels hide differences, so prefer direct measurements. Step 3, word embeddings learned stereotypes, and ImageNet and Open Images are Amerocentric and Eurocentric. Step 4, a datasheet records who collected the data, why, when, where, and how, with its statistics, uses, and limits. Step 5, class imbalance CI equals n A minus n B over n, and 70 and 38 applicants give 0.296. Step 6, DPL equals q A minus q B, approval shares of 0.571 and 0.263 give 0.308, and group B holds 0.48 of the denials but 0.20 of the approvals.
:width: 95%
:align: center
:class: anim-fig

Figure ML3.2: Where bias enters the data, and how to measure it before training
```

The snippet below computes both measures for a loan table of 108 applicants in two groups. It needs only pandas and
makes no AWS calls.

```python
# Pre-training bias measures on a small loan table: class imbalance (CI) between groups and the
# difference in proportions of labels (DPL), as SageMaker Clarify defines them. No AWS calls.
import pandas as pd

loans = pd.DataFrame({"group": ["A"] * 70 + ["B"] * 38,
                      "approved": [1] * 40 + [0] * 30 + [1] * 10 + [0] * 28})
counts = loans.groupby("group")["approved"].agg(n="size", approved="sum", share="mean")
print(counts.round(3))
n_a, n_b = counts.loc["A", "n"], counts.loc["B", "n"]
ci = (n_a - n_b) / (n_a + n_b)                                  # in [-1, 1]; 0 means equal group sizes
dpl = counts.loc["A", "share"] - counts.loc["B", "share"]        # in [-1, 1]; 0 means demographic parity
print(f"CI = {ci:.3f}, DPL = {dpl:.3f}")
by_label = loans.groupby("approved")["group"].value_counts(normalize=True).unstack()
print(f"group B holds {by_label.loc[0, 'B']:.2f} of the denials but {by_label.loc[1, 'B']:.2f} of the approvals")
```

```text
        n  approved  share
group                     
A      70        40  0.571
B      38        10  0.263
CI = 0.296, DPL = 0.308
group B holds 0.48 of the denials but 0.20 of the approvals
```

Group A is larger, CI 0.296, and approved more often, 0.571 against 0.263, so DPL is 0.308. The denials are split
almost evenly between the groups, but group B receives only a fifth of the approvals, the pattern the course's loan
example describes. A DPL this large is a baseline: a model trained on these labels will tend to reproduce it, and its
DPPL shows whether it does.

### Check your understanding: kinds of data bias

Try this question before you open the answer. A hiring dataset uses the past decisions of interviewers as its labels,
and those interviewers favored one group. Which kind of bias is this?

- **A.** Measurement bias
- **B.** Historical bias
- **C.** Confirmation bias
- **D.** Survivorship bias

```{admonition} Answer
:class: dropdown
**B.** The labels record past decisions, not fair outcomes, so they carry the interviewers' preferences into any model
trained on them. Measurement bias comes from different or faulty instruments, confirmation bias from discarding
inconvenient data, and survivorship bias from seeing only the cases that lasted.
```

### Check your understanding: CI and DPL

Try this question before you open the answer. A dataset has 500 applicants in group A and 500 in group B. Group A has
300 approvals and group B has 150. What are the class imbalance (CI) and the difference in proportions of labels
(DPL)?

- **A.** CI 0, DPL 0.30
- **B.** CI 0.30, DPL 0
- **C.** CI 0, DPL 0
- **D.** CI 0.50, DPL 0.15

```{admonition} Answer
:class: dropdown
**A.** The groups are equal, so $CI = (500 - 500)/1000 = 0$. The approval shares are $300/500 = 0.60$ and
$150/500 = 0.30$, so $DPL = 0.30$. Equal group sizes say nothing about equal outcomes.
```

## Key takeaways

The points below summarize fair design and data bias.

- **Human-centered design** asks about harms, whether AI is needed at all, and how people can test, challenge, and
  report problems with a system.
- Bias enters through **sampling** (selection, measurement, confirmation) and through **labels and features**,
  especially **historical** labels; data from the wild carries societal stereotypes and uneven representation.
- A **datasheet** documents who collected a dataset, why, when, where, how, and its limits.
- **CI** measures imbalance in group sizes and **DPL** the gap in positive labels; the same formula on predictions,
  **DPPL**, shows whether a model widened the gap.

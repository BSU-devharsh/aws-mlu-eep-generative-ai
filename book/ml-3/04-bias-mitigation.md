---
title: "Chapter 4: Bias Mitigation"
---

(bk-ml3-mitigation)=
# Chapter 4: Bias Mitigation

Once a fairness criterion is chosen and the bias is measured, it can be reduced at three points: before training,
by changing the data; during training, by changing how the model learns; and after training, by changing its
outputs. This chapter covers the main methods at each point and their costs, and its snippet compares four of them
on one dataset.

## Why it matters

Each method fixes a different cause, and the wrong one can do nothing or do harm. Reweighing corrects biased labels
but not a biased feature; post-processing can equalize error rates but needs the sensitive attribute at prediction
time, which the law restricts in some domains. Knowing which method fits which cause saves effort and avoids a fix
that only looks fair.

## Before training: changing the data

**Suppression** deletes the sensitive feature. It rarely works on its own, because other features act as **proxies**
that encode the same information, and it removes the means to measure the gap afterwards. US mortgage lending is the
standard example: between 1935 and 1940, the Home Owners' Loan Corporation graded the mortgage risk of neighborhoods
from A, colored green, to D, colored red and called *hazardous*, and its area descriptions treated the presence of
African Americans, and to a lesser extent immigrants and Jews, as a threat to home values, so location carried race into
lending decisions ([Mapping Inequality](https://dsl.richmond.edu/panorama/redlining)). Check which features predict the
sensitive attribute before you trust its removal, and keep the attribute in an audit table for testing.

**Reweighing** gives each training row a weight so that group and label become independent in the weighted data
([Kamiran and Calders, 2012](https://doi.org/10.1007/s10115-011-0463-8)):

$$w(g, y) = \frac{P(g)\,P(y)}{P(g, y)}$$

A combination of group and label that is rarer than independence would predict gets a weight above 1. Models that
accept sample weights, such as `LogisticRegression.fit(X, y, sample_weight=w)`, use them directly, which has the effect
of upsampling without duplicating rows. Reweighing fixes a dependence between group and **label**; if the labels are
already fair and the bias sits in a feature, every weight is close to 1 and nothing changes.

The **disparate impact remover** of Feldman and colleagues repairs a numerical feature instead
([Feldman and colleagues, 2015](https://doi.org/10.48550/arXiv.1412.3756)). It ranks each value within its own group,
then replaces it with the value at the same rank in a common **median distribution**, built from the groups'
distributions, so the feature no longer reveals the group but keeps the order of people within each group. A
**repair level** $\lambda$ between 0 and 1 moves values only part of the way, trading fairness against how much of the
original feature survives. The course's SAT example simplifies this by replacing the unfavored group's values with
the favored group's median within each outcome; that version uses the label, which is not available at prediction
time, so use the rank-based repair in practice. AI Fairness 360 implements the repair as `DisparateImpactRemover`
with a `repair_level` parameter. When a group is simply underrepresented, **synthetic oversampling**, such as SMOTE
from {doc}`../ml-2/01-exploratory-data-analysis`, can add examples instead.

## During training: changing how the model learns

**Constraints and penalties** add a fairness term to the loss, just as regularization adds a penalty on the size of
the weights in {doc}`../ml-2/04-optimization-and-regression`. A loss of the form
$C(\mathbf{w}) + \alpha\,P(\mathbf{w}) + \beta\,F(\mathbf{w})$, where $F$ measures unfairness, lets the
hyperparameters $\alpha$ and $\beta$ set the balance among fit, simplicity, and fairness.

**Adversarial training** pits two models against each other. The main model predicts the label, and an adversary
tries to predict the sensitive attribute from the main model's output. The main model is trained to do well on its
task while making the adversary fail, which pushes its predictions toward independence from the group, or, if the
adversary also sees the true label, toward equalized odds
([Zhang and colleagues, 2018](https://doi.org/10.48550/arXiv.1801.07593)).

## After training: changing the outputs

**Post-processing** adjusts predictions after training, which helps when the model cannot be retrained or is too
costly to retrain. The usual method sets a **separate threshold for each group** so that a chosen criterion, such as
equal true positive rates, holds ([Hardt and colleagues, 2016](https://doi.org/10.48550/arXiv.1610.02413)); exact
equality may need randomizing between two thresholds. Fairlearn implements it as `ThresholdOptimizer`, and its
documentation notes that the sensitive feature must be available at prediction time
([Fairlearn user guide](https://fairlearn.org/main/user_guide/mitigation/postprocessing.html)). In lending and hiring,
using the group at decision time can itself be unlawful, so check with counsel before deploying group thresholds.

The course's loan example shows what equal opportunity does and does not equalize. Group A has 30 applicants who would
repay and 110 who would not; group B has 30 and 50. Approving 10 of the 30 repayers in each group gives both groups
the same true positive rate, 1 in 3, yet group A's overall approval rate is $10/140 \approx 7\%$ and group B's is
$10/80 \approx 13\%$. Equal opportunity and demographic parity cannot both hold here, because the base rates differ.

## The costs of mitigation

Every method gives something up. Preprocessing can lower accuracy and discards information that cannot be recovered,
proxies may remain uncaught, and synthetic data can drift away from real distributions. In-processing needs a model
whose loss you control. Post-processing needs the sensitive attribute at prediction time. So measure every chosen
metric again, by group, after each change, and record what the change cost.

{ref}`Figure ML3.4 <fig-bk-ml3-mitigation>` sets out the methods in six steps. Step 1 is suppression and proxies.
Steps 2 and 3 are reweighing and the disparate impact remover. Step 4 changes training, step 5 adjusts the outputs,
and step 6 measures again.

```{figure} ../_static/figures/bk_ml3_mitigation.*
:name: fig-bk-ml3-mitigation
:alt: Six numbered cards. Step 1, suppression drops the sensitive feature, but proxies such as ZIP code still carry it, as 1930s redlining maps showed. Step 2, reweighing uses weights P of g times P of y over P of g and y to make group and label independent, which fixes biased labels; with fair labels every weight is about 1 and nothing changes. Step 3, the disparate impact remover maps each group's quantiles to a median distribution and keeps ranks; repair level 0.5 raises disparate impact from 0.62 to 0.79 and full repair to 1.03. Step 4, during training, a fairness penalty in the loss or an adversary that predicts the group shapes learning. Step 5, after training, per-group thresholds set the true positive rate near 0.8 in both groups, giving disparate impact 1.05 and a TPR gap of 0.057, but need the group at prediction. Step 6, accuracy and information can be lost, so retest every metric by group.
:width: 95%
:align: center
:class: anim-fig

Figure ML3.4: Mitigating bias before, during, and after training
```

The snippet below builds synthetic admissions data in which success depends only on skill but the test score
underrates group 1, then tries feature repair at two levels, reweighing, and group thresholds, scoring each on held-out
rows. It uses scikit-learn and pandas and makes no AWS calls.

```python
# Three places to mitigate bias: repair a feature before training (Feldman and colleagues' quantile repair),
# reweigh the training rows (Kamiran and Calders), or set per-group thresholds after training (Hardt and colleagues).
# Synthetic admissions data, scikit-learn and pandas only, no AWS calls.
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(0)
n = 6000
g = rng.integers(0, 2, n)                                     # 1 = the group the test underrates
skill = rng.normal(0, 1, n)
test = skill - 0.8 * g + rng.normal(0, 0.5, n)                # the test score is biased against group 1
y = (skill + rng.normal(0, 0.5, n) > 0).astype(int)           # success depends on skill, not on group
tr, te = np.arange(n) < 4000, np.arange(n) >= 4000

def report(name, pred):
    d = pd.DataFrame({"g": g[te], "y": y[te], "p": pred})
    sel = d.groupby("g").p.mean(); tpr = d[d.y == 1].groupby("g").p.mean()
    print(f"{name:24s} accuracy {np.mean(pred == y[te]):.3f}  DI {sel[1] / sel[0]:.2f}  TPR gap {tpr[1] - tpr[0]:+.3f}")

X = test.reshape(-1, 1)
base = LogisticRegression().fit(X[tr], y[tr])
report("unmitigated", base.predict(X[te]))

def repair(x, groups, lam):                                   # map each group's quantiles to the median distribution
    out, qs = x.astype(float).copy(), np.linspace(0, 1, 101)
    target = np.median([np.quantile(x[groups == k], qs) for k in (0, 1)], axis=0)
    for k in (0, 1):
        rank = pd.Series(x[groups == k]).rank(pct=True).to_numpy()
        out[groups == k] = (1 - lam) * x[groups == k] + lam * np.interp(rank, qs, target)
    return out
for lam in (0.5, 1.0):
    Xr = repair(test, g, lam).reshape(-1, 1)
    report(f"pre: repair level {lam}", LogisticRegression().fit(Xr[tr], y[tr]).predict(Xr[te]))

pg, py, pgy = (pd.Series(v[tr]).value_counts(normalize=True) for v in (g, y, g * 2 + y))
w = np.array([pg[a] * py[b] / pgy[a * 2 + b] for a, b in zip(g[tr], y[tr])])
print(f"reweighing weights range from {w.min():.2f} to {w.max():.2f}: labels already independent of group")
report("pre: reweighing", LogisticRegression().fit(X[tr], y[tr], sample_weight=w).predict(X[te]))

p = base.predict_proba(X)[:, 1]
cut = {k: np.quantile(p[tr & (g == k) & (y == 1)], 0.2) for k in (0, 1)}   # TPR of about 0.8 in each group
report("post: group thresholds", np.where(g[te] == 1, p[te] >= cut[1], p[te] >= cut[0]).astype(int))
```

```text
unmitigated              accuracy 0.765  DI 0.62  TPR gap -0.219
pre: repair level 0.5    accuracy 0.773  DI 0.79  TPR gap -0.103
pre: repair level 1.0    accuracy 0.783  DI 1.03  TPR gap +0.041
reweighing weights range from 1.00 to 1.00: labels already independent of group
pre: reweighing          accuracy 0.765  DI 0.62  TPR gap -0.219
post: group thresholds   accuracy 0.783  DI 1.05  TPR gap +0.057
```

The unmitigated model inherits the test's bias: DI 0.62 and a TPR gap of -0.219. Repairing the test score halfway
lifts DI to 0.79, and full repair to 1.03 with a small TPR gap. Accuracy rises here because the repair removes a
measurement error that hurt one group; when the group difference is real, repair usually costs accuracy. Reweighing
changes nothing, because the labels were already independent of the group and every weight is about 1: it was the
wrong tool for a biased feature. Group thresholds reach equal opportunity after training, DI 1.05 and a TPR gap of
0.057, at the price of using the group at decision time.

### Check your understanding: choosing a method

Try this question before you open the answer. An audit finds that the training labels come from past decisions that
approved one group far less often, while the features are measured fairly. Which preprocessing method targets this
most directly?

- **A.** Reweighing, so that group and label become independent in the training data
- **B.** Suppression, so that the sensitive attribute is removed from the training data
- **C.** Repair, so that every feature has the same distribution in both of the groups
- **D.** Thresholding, so that each group gets its own cutoff on the model's score

```{admonition} Answer
:class: dropdown
**A.** Reweighing corrects a dependence between group and label, which is what biased historical labels create.
Suppression leaves proxies in place, repair changes features that were measured fairly, and thresholds act after
training rather than before it.
```

### Check your understanding: post-processing

Try this question before you open the answer. What is the main practical constraint of setting a separate decision
threshold for each group?

- **A.** It needs the model to be retrained whenever one of the thresholds changes
- **B.** It needs a model that outputs classes, because scores cannot be thresholded
- **C.** It needs groups of equal size, because each threshold is set by a rank
- **D.** It needs the sensitive attribute for each decision, because the cutoff depends on it

```{admonition} Answer
:class: dropdown
**D.** The threshold depends on the group, so the group must be known for every prediction, and using it at decision
time can be restricted by law. The method needs no retraining, it works on scores rather than classes, and groups can
have different sizes.
```

### Check your understanding: the disparate impact remover

Try this question before you open the answer. What does a repair level of 1.0 do in Feldman and colleagues' disparate
impact remover?

- **A.** It maps every group onto one shared distribution and keeps each person's rank in the group
- **B.** It deletes the feature from every group and keeps only the columns with no link to the group
- **C.** It adds random noise to every group and keeps doing so until the feature predicts nothing
- **D.** It copies the favored group's labels to the other group and keeps the features unchanged

```{admonition} Answer
:class: dropdown
**A.** Full repair maps each group's values onto the same median distribution while preserving order within each
group, so the feature no longer reveals the group. Deleting the feature is suppression, adding noise is not the
method, and copying labels would be relabeling.
```

## Key takeaways

The points below summarize bias mitigation.

- **Before training:** suppression leaves **proxies**; **reweighing** with $w = P(g)P(y)/P(g, y)$ fixes biased labels;
  the **disparate impact remover** repairs a feature toward a median distribution, with a repair level to trade
  fairness against information.
- **During training:** add a **fairness penalty** to the loss, or train against an **adversary** that tries to predict
  the group.
- **After training:** **group-specific thresholds** can equalize error rates, but they need the sensitive attribute at
  prediction time.
- Match the method to the cause, then **measure every metric again** by group; every method has a cost.

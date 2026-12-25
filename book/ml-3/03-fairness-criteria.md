---
title: "Chapter 3: Fairness Criteria"
---

(bk-ml3-criteria)=
# Chapter 3: Fairness Criteria

To mitigate bias, you first need a precise statement of what fair means. **Fairness criteria** state mathematically
how a model's predictions, the true labels, and a sensitive attribute may relate. This chapter covers the three
families, **independence**, **separation**, and **sufficiency**, shows how each is measured, and explains why one
model can rarely satisfy all of them at once.

## Why it matters

Different criteria encode different ideas of fairness, and they disagree. Picking one is a decision about which
errors and which outcomes matter for the people affected, and it should be made openly and recorded, not left to a
library's default.

## Probability notation

The criteria use conditional probability. $P(A \mid B)$ is the probability of event $A$ given that $B$ happened: in a
deck of cards, the probability that a red card is an ace is $P(\text{ace} \mid \text{red}) = 2/26$. Two events are
**independent** when $P(A \cap B) = P(A)\,P(B)$, which is the same as $P(A \mid B) = P(A)$: knowing $B$ does not
change the chance of $A$. In what follows, $\hat{Y}$ is the model's prediction, $Y$ the true label, and $A$ the
sensitive attribute, with groups $a$ and $b$.

## Independence: equal outcomes

**Independence** asks that the prediction not depend on the group: $\hat{Y}$ is independent of $A$. For a classifier,
the rate of positive predictions is the same in every group, which is **demographic parity**. It can be measured as a
difference, $P(\hat{Y} = 1 \mid A = b) - P(\hat{Y} = 1 \mid A = a)$, which should be near 0, or as a ratio, the
**disparate impact (DI)** ([Feldman and colleagues, 2015](https://doi.org/10.48550/arXiv.1412.3756)):

$$\text{DI} = \frac{P(\hat{Y} = 1 \mid A = \text{unfavored})}{P(\hat{Y} = 1 \mid A = \text{favored})}$$

The **four-fifths rule** treats a DI below 0.8 as evidence of adverse impact: for every five people selected from the
favored group, at least four should be selected from the other, in proportion to their numbers. The rule comes from US
employment guidelines and is a screening threshold, not a legal definition of discrimination;
{doc}`../module-2/03-dimensions-of-responsible-ai` works it through for a hiring assistant. For **regression**, the
same idea compares the average prediction of each group, and the difference in means should be near 0. Independence
can be unfair in its own way: if two groups truly differ in the qualification being predicted, forcing equal
acceptance rates ignores that difference.

## Separation: equal errors

**Separation** asks that the prediction not depend on the group once the true label is known: $\hat{Y}$ is
independent of $A$ given $Y$. In practice, the **true positive rate** (TPR) and the **false positive rate** (FPR) are
the same in every group, which is **equalized odds**; asking only for equal TPRs is **equal opportunity**
([Hardt and colleagues, 2016](https://doi.org/10.48550/arXiv.1610.02413)). Separation lets the outcome rate differ when
the true labels differ, but it punishes a model that is accurate only for the majority. Matching both error rates
exactly is often impossible, so one is usually chosen.

## Sufficiency: equal meaning of a prediction

**Sufficiency** asks that the true label not depend on the group once the prediction is known: $Y$ is independent of
$A$ given $\hat{Y}$. In practice, the **positive predictive value** (PPV), the share of positive predictions that are
correct, is the same in every group, so a yes means the same thing for everyone. In the course's admissions example,
50 percent of admitted applicants graduate in both groups. A model whose scores are **calibrated** within each group,
so that a score of 0.7 means a 70 percent chance in every group, tends to satisfy sufficiency.

## Why one model rarely meets them all

When groups have different **base rates**, different shares of true positives, the criteria conflict. Kleinberg,
Mullainathan, and Raghavan proved that, except in highly constrained special cases, no method can satisfy calibration
within groups and balanced error rates for the positive and negative classes at the same time
([Kleinberg and colleagues, 2017](https://doi.org/10.4230/LIPIcs.ITCS.2017.43)); the special cases are equal base rates
and perfect prediction. Chouldechova showed a similar conflict between equal PPVs and equal error rates
([Chouldechova, 2017](https://doi.org/10.1089/big.2016.0047)). The course adds further limits: optimizing one
criterion can make another worse, some criteria require the sensitive attribute, whose use the law restricts in some
domains, and a criterion can be met by a **lazy** solution, such as random guessing in one group, that is fair on paper
and useless in practice.

{ref}`Figure ML3.3 <fig-bk-ml3-criteria>` sets the criteria side by side. Steps 1 to 3 define independence,
separation, and sufficiency. Step 4 is the snippet's result, step 5 the impossibility result, and step 6 the practical
rule: choose the criterion that fits the harm and record why.

```{figure} ../_static/figures/bk_ml3_criteria.*
:name: fig-bk-ml3-criteria
:alt: Six numbered cards. Step 1, independence means matching selection rates, measured by the demographic parity difference or the disparate impact ratio, with the four-fifths rule asking for at least 0.80. Step 2, separation means matching error rates given the true label, both TPR and FPR for equalized odds and TPR only for equal opportunity. Step 3, sufficiency means matching positive predictive values. Step 4, two groups with base rates 0.568 and 0.401 share one calibrated score and threshold, giving disparate impact 0.45, a TPR gap of minus 0.290, and a PPV gap of only minus 0.014. Step 5, unless base rates are equal or prediction is perfect, calibration and balanced errors cannot all hold, as Kleinberg and colleagues proved in 2017. Step 6, choose the criterion that fits the harm, record the reasons, and check the law of the domain.
:width: 95%
:align: center
:class: anim-fig

Figure ML3.3: Three fairness criteria, and why one model rarely meets all of them
```

The snippet below draws 20,000 synthetic applicants in two groups with different base rates, gives them one
calibrated score, applies the same threshold of 0.5 to everyone, and measures all three criteria. It uses NumPy and
pandas and makes no AWS calls.

```python
# Independence, separation, and sufficiency on one set of decisions. Two groups have different base rates,
# and one calibrated score is thresholded at 0.5 for both. Synthetic data, no AWS calls.
import numpy as np
import pandas as pd

rng = np.random.default_rng(1)
n = 20000
group = rng.choice(["A", "B"], n)
score = np.clip(rng.beta(np.where(group == "A", 4, 2), 3), 0.01, 0.99)   # group A tends to score higher
y = rng.random(n) < score                                                  # calibrated: P(y=1 | score) = score
pred = score >= 0.5
df = pd.DataFrame({"group": group, "y": y, "pred": pred})

def rates(d):
    tp, fp = (d.pred & d.y).sum(), (d.pred & ~d.y).sum()
    return pd.Series({"base rate": d.y.mean(), "selection": d.pred.mean(),
                      "TPR": tp / d.y.sum(), "FPR": fp / (~d.y).sum(), "PPV": tp / d.pred.sum()})

table = df.groupby("group")[["y", "pred"]].apply(rates).round(3)
print(table)
a, b = table.loc["A"], table.loc["B"]
print(f"independence: demographic parity difference {b.selection - a.selection:+.3f}, "
      f"disparate impact {b.selection / a.selection:.2f} (four-fifths rule needs >= 0.80)")
print(f"separation:   TPR gap {b.TPR - a.TPR:+.3f}, FPR gap {b.FPR - a.FPR:+.3f}")
print(f"sufficiency:  PPV gap {b.PPV - a.PPV:+.3f}")
```

```text
       base rate  selection    TPR    FPR    PPV
group                                           
A          0.568      0.665  0.779  0.515  0.666
B          0.401      0.301  0.489  0.174  0.652
independence: demographic parity difference -0.364, disparate impact 0.45 (four-fifths rule needs >= 0.80)
separation:   TPR gap -0.290, FPR gap -0.341
sufficiency:  PPV gap -0.014
```

Because the score is calibrated and the threshold is shared, a positive prediction means almost the same thing in
both groups: the PPVs differ by only 0.014, so sufficiency nearly holds. The other two criteria fail badly. Group B is
selected at less than half the rate of group A, a DI of 0.45, far below 0.8, and its qualified applicants are found
29 points less often, a TPR gap of -0.290. Changing the threshold for one group could close the TPR gap, but it would
open a PPV gap; that is the trade-off the theorem describes.

### Check your understanding: naming the criterion

Try this question before you open the answer. A bank requires that, among applicants who would repay, the share
approved is the same in every group. Which criterion is this?

- **A.** Equal opportunity
- **B.** Demographic parity
- **C.** Predictive parity
- **D.** Individual fairness

```{admonition} Answer
:class: dropdown
**A.** Conditioning on the true outcome, would repay, and equalizing the approval rate is an equal true positive rate,
which is equal opportunity, a form of separation. Demographic parity ignores the true outcome, predictive parity
conditions on the prediction and is a form of sufficiency, and individual fairness compares similar people, not
groups.
```

### Check your understanding: the four-fifths rule

Try this question before you open the answer. A model approves 50 percent of group A and 35 percent of group B. Does
it pass the four-fifths rule?

- **A.** No, because the two rates are not exactly equal
- **B.** Yes, because the gap between the rates is under 20 points
- **C.** Yes, because both of the rates are above 20 percent
- **D.** No, because the ratio of the two rates is 0.70

```{admonition} Answer
:class: dropdown
**D.** The rule compares the ratio of selection rates with 0.8, and $0.35 / 0.50 = 0.70$ falls short. A 15-point
difference can fail or pass depending on the rates, the rule does not require equal rates, and it sets no minimum for
each rate.
```

### Check your understanding: incompatible criteria

Try this question before you open the answer. Two groups have different base rates, and an imperfect model is well
calibrated in both. What does the impossibility result for fairness criteria imply?

- **A.** Because the base rates differ, its error rates cannot also be equal in both groups
- **B.** Because the base rates differ, its scores must be wrong for the group with fewer cases
- **C.** Because it is calibrated, its false positive rates must also be equal in both groups
- **D.** Because it is calibrated, a single threshold makes its approval rates equal in both

```{admonition} Answer
:class: dropdown
**A.** With unequal base rates and imperfect prediction, calibration and balanced error rates cannot all hold, so the
model must give up one. Scores that are calibrated are not wrong for either group, and calibration guarantees neither
equal false positive rates nor equal approval rates.
```

## Key takeaways

The points below summarize the fairness criteria.

- **Independence** asks for equal outcome rates, measured by the demographic parity difference or the **disparate
  impact** ratio; the **four-fifths rule** flags a ratio below 0.8.
- **Separation** asks for equal error rates given the true label: **equalized odds** matches TPR and FPR, and **equal
  opportunity** matches TPR.
- **Sufficiency** asks that a prediction mean the same in every group, through equal **positive predictive values**;
  calibrated scores tend to meet it.
- With unequal base rates, the criteria **conflict**: except with perfect prediction, calibration and balanced error
  rates cannot all hold. Choose the criterion that fits the harm, and record the choice.

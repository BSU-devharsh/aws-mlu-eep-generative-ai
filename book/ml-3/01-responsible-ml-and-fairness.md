---
title: "Chapter 1: Responsible ML and Fairness"
---

(bk-ml3-fairness)=
# Chapter 1: Responsible ML and Fairness

Module 3 of *Machine Learning through Application* turns from building models to building them responsibly. This
chapter defines responsible AI, names its dimensions, and then focuses on one of them, fairness: what it means for
groups and for individuals, why subgroups can hide unfairness that group averages miss, and where in the ML lifecycle
fairness has to be checked.

## Why it matters

A model that scores well on average can still fail one group of people badly, and in lending, hiring, housing, and
health care that failure can be unlawful as well as harmful. The tabular methods of this module are the foundation
for the fairness checks on foundation models in {doc}`../module-2/03-dimensions-of-responsible-ai`, which applies the
same measures to an LLM screening job applicants.

## What responsible AI means

The course quotes the OECD AI Principles, which promote AI that is innovative and trustworthy and that respects human
rights and democratic values. The principles were adopted in May 2019 and updated in May 2024 to address general-purpose
and generative AI, with more attention to safety, privacy, intellectual property, and information integrity
([OECD](https://oecd.ai/principles/)). Responsible AI is worth the effort for several reasons: it is the right thing
to do, it prevents unintended harm, it lets others audit a system and trust it, and it helps meet legal and policy
requirements.

The course names six **dimensions** of responsible AI, each with a guiding question:

- **Fairness and bias:** how does the system affect different subpopulations?
- **Privacy and security:** is the data protected from theft and exposure?
- **Robustness:** does the system operate reliably?
- **Explainability:** can people understand and evaluate its outputs?
- **Governance:** is there a process to define, implement, and enforce responsible practices?
- **Transparency:** do stakeholders get the information they need to make informed choices about using it?

Organizations list these differently, and accuracy, cost, and latency still matter alongside them.
{doc}`../module-2/02-foundations-of-responsible-ai` and {doc}`../module-2/03-dimensions-of-responsible-ai` treat every
dimension for generative AI; this module concentrates on fairness for tabular models.

## Fairness and bias

**Fairness** considers how a system affects different **subpopulations**, groups of people who share a demographic
value such as ethnicity, sex, primary language, physical capability, or religion. In responsible AI, **bias** means a
**disparity in performance or outcomes** between such groups, and fairness is the absence of unwanted bias. The word
is overloaded: the bias term of a linear model, a model's systematic error in the bias-variance trade-off, and a
cognitive bias are different things, so say which one you mean.

The course's running example is a bank that uses a model to answer requests for a credit line increase. The model
returns a score, and a low score means a denial. In the United States, the Equal Credit Opportunity Act (ECOA) and its
Regulation B require a creditor that takes adverse action against an applicant to give a statement of the specific
reasons, and the Fair Credit Reporting Act (FCRA) adds its own adverse action notices
([Federal Register, 2024](https://www.govinfo.gov/content/pkg/FR-2024-04-17/html/2024-08003.htm)), so the model must be
explainable as well as fair.

## Group, individual, and intersectional fairness

**Group fairness** asks that groups be treated or affected equally on average, for example with the same rate of
errors in each group. It has strong theory and practical tools, but it guarantees nothing to any one person, and it
can favor less qualified members of a group to equalize the totals. **Individual fairness** asks that similar
individuals be treated similarly, whatever group they belong to. It binds at the level of the person, but it needs a
trustworthy way to say who is similar to whom, which is why group fairness is used far more often in practice.

People belong to several groups at once, and the intersections of groups are themselves subgroups. A model can look
fair for every single attribute and still treat an intersection badly, which is the point of **intersectional
fairness**. The course's credit example shows married renters with no approvals at all, even though married and
single applicants are approved at the same rate. One response, building a separate model for each subgroup, is not
an option in regulated domains: the course notes that in certain US domains it would constitute **disparate
treatment**, treating people differently because of a protected characteristic.

The snippet below builds a small table, with hypothetical counts in which married renters, as in the course example,
get no approvals. It makes no AWS calls.

```python
# Group fairness can hide a subgroup: approval rates by one attribute, then by two.
# Hypothetical counts in which married renters, as in the course example, get no approvals. No AWS calls.
import pandas as pd

rows = []
def add(marital, housing, approved, denied):
    rows.extend([(marital, housing, 1)] * approved + [(marital, housing, 0)] * denied)
add("married", "owner", 6, 0); add("married", "renter", 0, 6)
add("single", "owner", 0, 6);  add("single", "renter", 6, 0)
df = pd.DataFrame(rows, columns=["marital", "housing", "approved"])

print(df.groupby("marital")["approved"].agg(["mean", "size"]).round(2))
print(df.groupby("housing")["approved"].agg(["mean", "size"]).round(2))
print(df.groupby(["marital", "housing"])["approved"].agg(["mean", "size"]).round(2))
```

```text
         mean  size
marital            
married   0.5    12
single    0.5    12
         mean  size
housing            
owner     0.5    12
renter    0.5    12
                 mean  size
marital housing            
married owner     1.0     6
        renter    0.0     6
single  owner     0.0     6
        renter    1.0     6
```

Each attribute alone shows a 50 percent approval rate in both of its groups, so a check on marital status or on
housing finds nothing. Only the cross-tabulation shows that married renters and single owners are never approved.
Check intersections whenever groups overlap, and remember that each cell then holds fewer people, so its rate is less
certain.

## Fairness throughout the ML lifecycle

Fairness is not a step at the end; it belongs to every stage of the lifecycle of ML Module 1.
{ref}`Figure ML3.1 <fig-bk-ml3-lifecycle>` follows it through six stages. Step 1, **problem formulation**, states the
use case and its risks and asks whether an algorithm is an ethical solution at all, with fairness, privacy, and legal
experts and diverse stakeholders in the discussion. Step 2, **data collection**, checks that each group is represented,
that labels and features are not biased, that no hidden **proxy** such as a ZIP code stands in for a sensitive
attribute, and that licensing, privacy, and consent are in order. Step 3, **data processing**, transforms the data
where needed, remembering that deleting a sensitive feature leaves its proxies in place and that in some domains, such
as health, the sensitive attribute is clinically useful. Step 4, **training and tuning**, chooses explainable algorithms
where decisions need reasons and can add fairness constraints. Step 5, **testing**, reports metrics for each group,
with confidence intervals, and for intersections. Step 6, **deployment and maintenance**, watches for drift and gives
users a way to report problems.

```{figure} ../_static/figures/bk_ml3_lifecycle.*
:name: fig-bk-ml3-lifecycle
:alt: Six numbered cards. Step 1, problem formulation states the use case and risks, asks whether an algorithm is ethical, and includes fairness, privacy, and legal experts. Step 2, data collection checks group representation, biased labels, hidden proxies such as ZIP code, and licensing and consent. Step 3, data processing remembers that dropping a sensitive feature leaves its proxies and keeps the attribute for auditing. Step 4, training and tuning uses explainable algorithms and fairness constraints or penalties. Step 5, testing reports metrics per group with confidence intervals and per intersection, where married renters get 0 of 6 approvals while each attribute alone shows 50 percent. Step 6, deployment and maintenance monitors drift by group and lets users report problems.
:width: 95%
:align: center
:class: anim-fig

Figure ML3.1: Fairness checks at every stage of the ML lifecycle
```

### Check your understanding: group and individual fairness

Try this question before you open the answer. A lender's model approves 40 percent of applicants in every age group,
but two applicants with identical finances get different decisions. Which kind of fairness does the model fail?

- **A.** Group fairness, because the approval rate is the same in every age group
- **B.** Individual fairness, because two similar people are treated differently
- **C.** Demographic parity, because the approval rate is well below one half
- **D.** Intersectional fairness, because age has more than two possible values

```{admonition} Answer
:class: dropdown
**B.** Individual fairness asks that similar individuals get similar outcomes, and these two do not. Equal approval
rates across age groups satisfy demographic parity, a form of group fairness, whatever the level of the rate.
Intersectional fairness concerns combinations of groups, not the number of values.
```

### Check your understanding: intersections

Try this question before you open the answer. Approval rates are equal for men and women and equal for applicants
under and over 40. What can you conclude about women over 40?

- **A.** Nothing, because rates for single attributes do not fix the rates for their combinations
- **B.** Their rate equals the overall rate, because both of their groups match the overall rate
- **C.** Their rate is the average of the two groups' rates, because they belong to both groups
- **D.** Their rate cannot be zero, because women as a group and people over 40 are both approved

```{admonition} Answer
:class: dropdown
**A.** Every single attribute can look balanced while a combination is never approved, for example when approved women
are all under 40 and approved people over 40 are all men. Only a table that crosses the two attributes answers the
question.
```

## Key takeaways

The points below summarize responsible ML and the fairness dimension.

- Responsible AI covers **fairness**, **privacy and security**, **robustness**, **explainability**, **governance**, and
  **transparency**; the OECD AI Principles, from 2019 and updated in 2024, are a common reference.
- In responsible AI, **bias** means a disparity in performance or outcomes between groups.
- **Group fairness** equalizes groups on average; **individual fairness** treats similar people similarly; checking
  **intersections** finds subgroups that single attributes hide.
- Fairness has to be checked at **every stage** of the lifecycle, from problem formulation to monitoring.

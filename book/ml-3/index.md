---
title: "ML Module 3: Responsible Machine Learning"
---

# ML Module 3: Responsible Machine Learning

Module 3 of the AWS Machine Learning University course *Machine Learning through Application*
([course repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)) asks how to build models that are fair
to the people they affect. It defines responsible AI and its dimensions, follows bias from the design of a system into
its data, states fairness mathematically, and mitigates bias before, during, and after training. As in the earlier
modules, the explanations, figures, and snippets are written for this book, and the labs are the course's own notebooks.
{doc}`../module-2/03-dimensions-of-responsible-ai` applies the same ideas to generative AI.
{ref}`Table ML3.1 <tbl-ml3-chapters>` lists the chapters.

```{list-table} Table ML3.1: The chapters of ML Module 3
:header-rows: 1
:widths: 8 40 52
:name: tbl-ml3-chapters

* - No.
  - Chapter
  - What you will learn
* - 1
  - {doc}`01-responsible-ml-and-fairness`
  - The dimensions of responsible AI, group, individual, and intersectional fairness, and fairness checks across the
    ML lifecycle.
* - 2
  - {doc}`02-fair-design-and-data-bias`
  - Human-centered design, where bias enters data, datasheets, and the class imbalance and label gap measures.
* - 3
  - {doc}`03-fairness-criteria`
  - Independence, separation, and sufficiency, disparate impact and the four-fifths rule, and why the criteria
    conflict.
* - 4
  - {doc}`04-bias-mitigation`
  - Suppression, reweighing, and the disparate impact remover; fairness penalties and adversarial training; and group
    thresholds after training.
```

The module's labs, listed in {doc}`labs-overview`, measure and mitigate bias on census income data.

---
title: "DL Module 1 Labs"
---

# DL Module 1 Labs: PyTorch, Multilayer Perceptrons, and a First CNN

These notebooks come from the AWS Machine Learning University course *Application of Deep Learning to Text and Image
Data* ([repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)). They use PyTorch; the requirements
files of Labs 1 and 4 ask for torch 2.8 or later. The book shows the notebooks without running them; clone the repository to
run them with their data and helper files, on a GPU where one is available. {ref}`Table DL1.2 <tbl-dl1-labs>` lists
each lab and the chapter it connects to.

```{list-table} Table DL1.2: The DL Module 1 labs and the chapters they connect to
:header-rows: 1
:widths: 10 46 44
:name: tbl-dl1-labs

* - Lab
  - Notebook
  - Connects to
* - 1a
  - {doc}`labs/Lab-1/lab1a-pytorch-basics`
  - Ch. 1: tensors, data manipulation, and automatic differentiation in PyTorch.
* - 1b
  - {doc}`labs/Lab-1/lab1b-network-architecture`
  - Ch. 1: a small network on simulated data, built and trained with PyTorch and SGD.
* - 2
  - {doc}`labs/Lab-2/lab2-mlp-dropout`
  - Ch. 1 and 2: a multilayer perceptron on Fashion-MNIST, then the same network with `nn.Dropout(0.3)`.
* - 3
  - {doc}`labs/Lab-3/lab3-end-to-end-network`
  - Ch. 1 and 2: an end-to-end network on the shelter data of ML Module 2, with dropout layers.
* - 4
  - {doc}`labs/Lab-4/lab4-intro-cnns`
  - Ch. 3: a first convolutional network on MNIST digits, trained with Adam.
```

```{admonition} Reading dropout in the labs
:class: note
The labs write dropout as `nn.Dropout(0.3)`. In PyTorch, 0.3 is the probability of zeroing a unit, so 70 percent of
units are kept, the convention that {doc}`02-training-neural-networks` contrasts with the course slides' retention
probability.
```

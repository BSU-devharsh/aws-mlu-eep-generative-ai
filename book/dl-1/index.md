---
title: "DL Module 1: Neural Networks"
---

# DL Module 1: Neural Networks

This part follows the AWS Machine Learning University course *Application of Deep Learning to Text and Image Data*,
the sequel to *Machine Learning through Application*, whose lessons, labs, and videos are public
([course repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml),
[video playlist](https://www.youtube.com/playlist?list=PL8P_Z6C4GcuU9-i94bz5WMfCZU-8s0RkY)). Module 1 builds neural
networks from the regression models of ML Module 2, trains them, and shows why images and text need architectures of
their own. The explanations, figures, and snippets are written for this book; the labs are the course's own PyTorch
notebooks. {ref}`Table DL1.1 <tbl-dl1-chapters>` lists the chapters.

```{list-table} Table DL1.1: The chapters of DL Module 1
:header-rows: 1
:widths: 8 40 52
:name: tbl-dl1-chapters

* - No.
  - Chapter
  - What you will learn
* - 1
  - {doc}`01-neural-networks`
  - Neurons, layers, and activation functions, regression as a one-neuron network, and the forward pass, loss, and
    backpropagation worked by hand.
* - 2
  - {doc}`02-training-neural-networks`
  - Full-batch, stochastic, and mini-batch gradient descent, and early stopping, weight decay, and dropout.
* - 3
  - {doc}`03-architectures-and-weight-sharing`
  - Why images and text need their own architectures, and weight sharing in convolutional and recurrent networks.
```

The module's labs, listed in {doc}`labs-overview`, introduce PyTorch, train multilayer perceptrons with dropout, and
build a first convolutional network.

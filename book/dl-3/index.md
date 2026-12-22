---
title: "DL Module 3: Computer Vision"
---

# DL Module 3: Computer Vision

This part follows Module 3 of the AWS Machine Learning University course *Application of Deep Learning to Text and
Image Data* ([course repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml),
[video playlist](https://www.youtube.com/playlist?list=PL8P_Z6C4GcuU9-i94bz5WMfCZU-8s0RkY)). It applies the networks
of DL Module 1 to images: how a computer stores an image, how convolution works, how convolutional networks are
built and trained, how residual networks and newer architectures reach greater depth and accuracy, and how to reuse a
pretrained network through transfer learning. The explanations, figures, and snippets are written for this book; the labs are the course's own
PyTorch notebooks. {ref}`Table DL3.1 <tbl-dl3-chapters>` lists the chapters.

```{list-table} Table DL3.1: The chapters of DL Module 3
:header-rows: 1
:widths: 8 40 52
:name: tbl-dl3-chapters

* - No.
  - Chapter
  - What you will learn
* - 1
  - {doc}`01-images-as-data`
  - Classification, detection, and segmentation, pixel values, rows and columns, color channels, and PyTorch's tensor
    layout.
* - 2
  - {doc}`02-convolution`
  - Convolution by hand, what kernels detect, output size with padding and stride, channels, and 1 by 1 convolutions.
* - 3
  - {doc}`03-convolutional-neural-networks`
  - Pooling, LeNet layer by layer, and the course's CNNs for CIFAR-10 and material images.
* - 4
  - {doc}`04-residual-networks-and-batch-normalization`
  - Degradation, residual blocks and nested function classes, gradient flow, ResNet-18, and batch normalization.
* - 5
  - {doc}`05-modern-architectures`
  - ImageNet and ILSVRC, AlexNet, ResNet, and ConvNeXt's patchify stem, depthwise convolutions, and stage design.
* - 6
  - {doc}`06-transfer-learning`
  - Source and target datasets, the four fine-tuning steps, four ways to reuse a pretrained model, and preprocessing.
```

The module's labs, listed in {doc}`labs-overview`, load and filter images, train CNNs on CIFAR-10 and on material
images, compare residual and plain networks, and classify and fine-tune with a pretrained ConvNeXt.

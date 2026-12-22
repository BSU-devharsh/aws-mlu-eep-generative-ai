---
title: "DL Module 3: Computer Vision"
---

# DL Module 3: Computer Vision

This part follows Module 3 of the AWS Machine Learning University course *Application of Deep Learning to Text and
Image Data* ([course repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml),
[video playlist](https://www.youtube.com/playlist?list=PL8P_Z6C4GcuU9-i94bz5WMfCZU-8s0RkY)). It applies the networks
of DL Module 1 to images: how a computer stores an image, how convolution works, and how convolutional networks are
built and trained. The explanations, figures, and snippets are written for this book; the labs are the course's own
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
```

The module's labs, listed in {doc}`labs-overview`, load and filter images, then train CNNs on CIFAR-10 and on
material images.

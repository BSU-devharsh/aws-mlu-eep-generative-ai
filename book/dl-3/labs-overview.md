---
title: "DL Module 3 Labs"
---

# DL Module 3 Labs: Images, Filters, and CNNs

These notebooks come from the AWS Machine Learning University course *Application of Deep Learning to Text and Image
Data* ([repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)). They use PyTorch and torchvision; their
requirements files ask for `torch>=2.8.0`. The book shows the notebooks without running them; clone the repository to
run them with their data and helper files, on a GPU where one is available. Labs 1 and 2 download CIFAR-10 through
torchvision, and Lab 3 reads the MINC images in the repository's `data` folder. {ref}`Table DL3.2 <tbl-dl3-labs>`
lists each lab and the chapter it connects to.

```{list-table} Table DL3.2: The DL Module 3 labs and the chapters they connect to
:header-rows: 1
:widths: 10 46 44
:name: tbl-dl3-labs

* - Lab
  - Notebook
  - Connects to
* - 1
  - {doc}`labs/Lab-1/lab1-image-data`
  - Ch. 1 and 2: CIFAR-10 images as tensors, and Laplace and sharpening kernels applied with `nn.Conv2d`.
* - 2
  - {doc}`labs/Lab-2/lab2-cnn-cifar10`
  - Ch. 2 and 3: convolution and pooling shapes on a toy input, then a one-block and a two-block CNN on CIFAR-10.
* - 3
  - {doc}`labs/Lab-3/lab3-cnn-minc`
  - Ch. 3: the two-block CNN on six classes of MINC material images resized to 224 by 224.
```

```{admonition} Reading the labs' preprocessing
:class: note
Labs 2 and 3 apply `transforms.Normalize(mean=(0, 0, 0), std=(1, 1, 1))`, which leaves the tensors unchanged, as
{doc}`03-convolutional-neural-networks` shows. In Lab 3, the first dense layer, `nn.Linear(53*53*16, 32)`, holds about
1.4 million of the network's weights because the 224 by 224 images are flattened after only two pooling steps.
```

```{admonition} Library versions
:class: warning
The labs' requirements files pin `numpy<2.0`, `pandas<2.3.0`, and `scikit-learn<1.5.3` and ask for `torch>=2.8.0` and
`torchvision`. The labs were not run for this book; install the pinned versions in a separate environment to run them
as written.
```

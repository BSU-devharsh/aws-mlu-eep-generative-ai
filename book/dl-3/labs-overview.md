---
title: "DL Module 3 Labs"
---

# DL Module 3 Labs: Images, CNNs, ResNets, and ConvNeXt

These notebooks come from the AWS Machine Learning University course *Application of Deep Learning to Text and Image
Data* ([repository](https://github.com/aws-mlu/aws-mlu-eep-traditional-ml)). They use PyTorch and torchvision; their
requirements files ask for `torch>=2.8.0`. The book shows the notebooks without running them; clone the repository to
run them with their data and helper files, on a GPU where one is available. Labs 1 and 2 download CIFAR-10 and Lab 4
Fashion-MNIST through torchvision, Labs 5 and 6 download ConvNeXt weights through torchvision, and Labs 3, 5, and 6 read
the MINC images in the repository's `data` folder. {ref}`Table DL3.2 <tbl-dl3-labs>`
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
* - 4
  - {doc}`labs/Lab-4/lab4-residual-layers`
  - Ch. 4: a residual block with batch normalization against a plain stack of dense layers on Fashion-MNIST.
* - 5
  - {doc}`labs/Lab-5/lab5-convnext-inference`
  - Ch. 5 and 6: a pretrained ConvNeXt-T classifies a MINC image into ImageNet's 1,000 classes.
* - 6
  - {doc}`labs/Lab-6/lab6-convnext-fine-tuning`
  - Ch. 6: ConvNeXt-T with a new six-class head, fine-tuned end to end on MINC.
```

```{admonition} Reading the labs' preprocessing
:class: note
Labs 2 and 3 apply `transforms.Normalize(mean=(0, 0, 0), std=(1, 1, 1))`, which leaves the tensors unchanged, as
{doc}`03-convolutional-neural-networks` shows. In Lab 3, the first dense layer, `nn.Linear(53*53*16, 32)`, holds about
1.4 million of the network's weights because the 224 by 224 images are flattened after only two pooling steps. Lab 4
compares a network with residual blocks *and* batch normalization against one with neither, so its result mixes the
two effects, and the value it records each epoch as a training loss is the training accuracy. Lab 5 normalizes with the
ImageNet mean and standard deviation that the pretrained weights expect, but Lab 6 fine-tunes the same weights with
mean 0 and standard deviation 1, an input mismatch that {doc}`06-transfer-learning` explains.
```

```{admonition} Library versions
:class: warning
The labs' requirements files pin `numpy<2.0`, `pandas<2.3.0`, and `scikit-learn<1.5.3` and ask for `torch>=2.8.0` and
`torchvision`; Labs 5 and 6 also ask for `pyarrow>=21.0.0`. The labs were not run for this book; install the pinned versions in a separate environment to run them
as written.
```

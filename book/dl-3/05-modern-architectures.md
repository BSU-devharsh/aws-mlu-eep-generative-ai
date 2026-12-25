---
title: "Chapter 5: Modern CNN Architectures"
---

(bk-dl3-modern)=
# Chapter 5: Modern CNN Architectures

This chapter follows the course's tour of image classifiers from LeNet to ConvNeXt: the ImageNet dataset that made
large CNNs worth training, AlexNet's 2012 result, ResNet's depth, and ConvNeXt, which brought ideas from vision
transformers back into a pure convolutional network. Several of the course's numbers about ImageNet and ConvNeXt
are corrected against the original papers and torchvision's documentation.

## Why it matters

Pretrained versions of these networks are what you download for transfer learning in the next chapter, and their
design ideas, patchify stems, depthwise convolutions, and inverted bottlenecks, also appear in the image encoders of
multimodal models. Knowing what each architecture changed helps you pick one by its accuracy, size, and cost rather
than by name.

## ImageNet: data at scale

Deep networks need far more labeled data than the datasets of hundreds or thousands of images that were common
before 2009. **ImageNet**, begun in 2009 by researchers led by Fei-Fei Li, organizes images by the synsets of the
WordNet of DL Module 2; it now covers 21,841 synsets and over 14 million images, gathered with image search and
checked by workers on Amazon Mechanical Turk. The benchmark most papers use is the **ILSVRC** classification subset,
with 1,000 classes, 1,281,167 training images, 50,000 validation images, and 100,000 test images
([ILSVRC 2012](https://image-net.org/static_files/files/ilsvrc2012.pdf);
[He and colleagues, 2016](https://arxiv.org/abs/1512.03385)). The course describes it as 1 million images with 1,000
images from each class; the training set has about 1,200 per class, and the full ImageNet is over ten times larger
than the subset ([Russakovsky and colleagues, 2015](https://arxiv.org/abs/1409.0575)).

## AlexNet

**AlexNet**, from Krizhevsky, Sutskever, and Hinton, has 60 million parameters and 650,000 neurons in five
convolutional and three fully connected layers ([Krizhevsky and colleagues, 2012](https://cacm.acm.org/research/imagenet-classification-with-deep-convolutional-neural-networks)).
Compared with LeNet it used ReLU instead of sigmoid, max pooling, dropout in the dense layers, data augmentation, an
11 by 11 first kernel with stride 4 for its larger images, and two GPUs to train. It won ILSVRC-2012 with a top-5 test
error of 15.3 percent, against 26.2 percent for the second-best entry. **VGG** (2014) then showed that stacks of small
3 by 3 convolutions work well, and **ResNet** (2015, {doc}`04-residual-networks-and-batch-normalization`) made networks
of more than 100 layers trainable.

## ConvNeXt

By 2021, vision transformers matched or beat CNNs on ImageNet. **ConvNeXt**, from Liu and colleagues at Facebook AI
Research and UC Berkeley, asked how far a pure convolutional network could go if it borrowed the transformers' design
choices ([Liu and colleagues, 2022](https://arxiv.org/abs/2201.03545)). The paper was first posted on January 10, 2022,
and revised on March 2, 2022, the date the course gives, and it appeared at CVPR 2022. Its main changes to a ResNet
are:

- **Patchify stem.** ResNet starts with a 7 by 7 convolution with stride 2 and max pooling; ConvNeXt uses a 4 by 4
  convolution with stride 4, which cuts the image into non-overlapping patches as a vision transformer does.
- **Stage ratios.** ConvNeXt-T stacks 3, 3, 9, and 3 blocks in its four stages, with 96, 192, 384, and 768 channels,
  and downsamples between stages with separate 2 by 2 convolutions with stride 2.
- **Depthwise convolution and an inverted bottleneck.** Each block applies a 7 by 7 **depthwise** convolution, one
  filter per channel, then expands the channels four times with a 1 by 1 layer and projects back with another.
- **Fewer, different normalizations and activations.** One **LayerNorm** replaces batch normalization, and one
  **GELU** between the two 1 by 1 layers replaces ReLU.

The course says the depthwise convolution *avoids channel and spatial mixing*. It avoids only channel mixing: the
paper describes depthwise convolution as mixing information only in the spatial dimension, and the 1 by 1 layers mix
channels, so the block separates the two. The course also reports top-5 accuracy on the ImageNet-1K *test* split; the
paper reports ImageNet-1K accuracy on the validation set, as is standard, since the test labels are not public.
torchvision's pretrained ConvNeXt-T, which Labs 5 and 6 load, has 28,589,128 parameters and 82.52 percent top-1
accuracy on ImageNet-1K ([torchvision convnext_tiny](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.convnext_tiny.html)).

{ref}`Figure DL3.5 <fig-bk-dl3-modern>` follows the chapter in six steps. Step 1 is ImageNet, steps 2 and 3 are AlexNet
and ResNet, and steps 4 to 6 are ConvNeXt's stem, block, and sizes.

```{figure} ../_static/figures/bk_dl3_modern.*
:name: fig-bk-dl3-modern
:alt: Six numbered cards. Step 1, ImageNet, begun in 2009, now holds over 14 million images in 21,841 categories, and its ILSVRC-2012 subset has 1,000 classes with 1,281,167 training, 50,000 validation, and 100,000 test images. Step 2, AlexNet in 2012 had 60 million parameters, five convolutional and three fully connected layers, ReLU, dropout, and two GPUs, and won ILSVRC-2012 with 15.3 percent top-5 test error against 26.2 percent. Step 3, ResNet in 2015 made networks of over 100 layers trainable. Step 4, ConvNeXt, first posted in January 2022, replaces ResNet's 7 by 7 stride 2 stem with a 4 by 4 stride 4 patchify layer. Step 5, its block is a 7 by 7 depthwise convolution, which mixes only within each channel, then LayerNorm and two 1 by 1 layers with a GELU between them, 79,296 weights per ConvNeXt-T block. Step 6, ConvNeXt-T has stages of 3, 3, 9, and 3 blocks and 28.6 million parameters, with 82.5 percent top-1 accuracy in torchvision.
:width: 95%
:align: center
:class: anim-fig

Figure DL3.5: From AlexNet to ConvNeXt: data, compute, and modernized convolutions
```

The snippet below compares the two stems, counts the weights of a depthwise and a standard 7 by 7 convolution and of
one ConvNeXt-T block, checks that a depthwise convolution keeps channels apart, and computes top-1 and top-5 accuracy
for three predictions. It uses NumPy only and makes no AWS calls.

```python
# ResNet's stem against ConvNeXt's patchify stem, a depthwise against a standard 7x7 convolution, the weights of one
# ConvNeXt-T block, a check that depthwise convolution keeps channels apart, and top-1 and top-5 accuracy.
# NumPy only, no AWS calls.
import numpy as np

out = lambda n, k, s, p=0: (n - k + 2 * p) // s + 1
print(f"ResNet stem: 7x7 conv, stride 2, 64 channels -> {out(224, 7, 2, 3)}x{out(224, 7, 2, 3)}, "
      f"{7 * 7 * 3 * 64:,} weights, then max pooling -> 56x56")
print(f"ConvNeXt stem: 4x4 conv, stride 4, 96 channels -> {out(224, 4, 4)}x{out(224, 4, 4)}, "
      f"{4 * 4 * 3 * 96 + 96:,} weights, no overlap between patches")

C = 96
dw, std = 7 * 7 * C + C, 7 * 7 * C * C + C
block = dw + 2 * C + (C * 4 * C + 4 * C) + (4 * C * C + C) + C   # depthwise, LayerNorm, 1x1 up, 1x1 down, scale
print(f"7x7 conv on {C} channels: depthwise {dw:,} weights vs standard {std:,}; one ConvNeXt-T block {block:,}")

rng = np.random.default_rng(0)
x, K = rng.normal(size=(2, 6, 6)), rng.normal(size=(2, 3, 3))  # 2 channels, one 3x3 kernel per channel
dwconv = lambda x: np.array([[[(x[c, i:i + 3, j:j + 3] * K[c]).sum() for j in range(4)] for i in range(4)]
                             for c in range(2)])
x2 = x.copy(); x2[1] += 5.0                                    # change only channel 2
y, y2 = dwconv(x), dwconv(x2)
print("depthwise: channel 1 output unchanged after editing channel 2:", np.allclose(y[0], y2[0]),
      "| channel 2 changed:", not np.allclose(y[1], y2[1]))

logits = np.array([[0.1, 2.0, 0.3, 1.5, 0.2, 0.9], [1.2, 0.1, 0.4, 0.3, 2.2, 0.8], [0.5, 0.4, 3.1, 0.2, 0.1, 0.6]])
labels = np.array([3, 4, 2])
top5 = np.argsort(-logits, axis=1)[:, :5]
print("top-1 accuracy", (logits.argmax(axis=1) == labels).mean().round(3),
      "| top-5 accuracy", np.mean([labels[i] in top5[i] for i in range(3)]).round(3))
```

```text
ResNet stem: 7x7 conv, stride 2, 64 channels -> 112x112, 9,408 weights, then max pooling -> 56x56
ConvNeXt stem: 4x4 conv, stride 4, 96 channels -> 56x56, 4,704 weights, no overlap between patches
7x7 conv on 96 channels: depthwise 4,800 weights vs standard 451,680; one ConvNeXt-T block 79,296
depthwise: channel 1 output unchanged after editing channel 2: True | channel 2 changed: True
top-1 accuracy 0.667 | top-5 accuracy 1.0
```

Both stems reach 56 by 56, but ConvNeXt's uses half the weights and computes a quarter as many output positions in
its first layer. A depthwise 7 by 7 convolution on 96 channels needs 4,800 weights where a standard one needs 451,680,
so most of a ConvNeXt block's 79,296 weights sit in its two 1 by 1 layers. Editing one input channel changes only the
matching output channel, which is the spatial-only mixing the paper describes. Top-5 accuracy counts a prediction as
right when the label is among the five highest scores, so it is never lower than top-1.

### Check your understanding: what made AlexNet possible

Try this question before you open the answer. Which two developments, missing in the 1990s, made AlexNet's 2012 result
possible?

- **A.** Batch normalization, and residual connections that allow more depth
- **B.** Attention layers, and positional encodings for the image patches
- **C.** Better hand-designed features, and support vector machines on top
- **D.** Large labeled image datasets, and GPUs fast enough to train on them

```{admonition} Answer
:class: dropdown
**D.** ImageNet supplied the data and two GPUs supplied the compute for a network of 60 million parameters. Batch
normalization and residual connections came in 2015, attention over image patches later still, and AlexNet replaced
hand-designed features with learned ones.
```

### Check your understanding: depthwise convolution

Try this question before you open the answer. What does the 7 by 7 depthwise convolution in a ConvNeXt block do?

- **A.** It mixes information across space within each channel, one filter per channel
- **B.** It mixes information across channels at each position, one filter per pixel
- **C.** It mixes information across both space and channels, as a standard convolution does
- **D.** It mixes neither space nor channels, and only widens the receptive field of the block

```{admonition} Answer
:class: dropdown
**A.** Depthwise convolution is spatial and per channel; channel mixing is left to the 1 by 1 layers. A standard
convolution mixes both at once, which costs far more weights, and the receptive field grows only because the layer
mixes space.
```

### Check your understanding: ImageNet numbers

Try this question before you open the answer. Which description of the ILSVRC-2012 classification data is accurate?

- **A.** 1,000 classes with 1 million training images, exactly 1,000 for every class
- **B.** 1,000 classes with about 1.28 million training images, roughly 1,200 per class
- **C.** 1,000 classes with about 14 million training images, roughly 14,000 per class
- **D.** 21,841 classes with about 1.28 million training images, roughly 59 per class

```{admonition} Answer
:class: dropdown
**B.** The set has 1,281,167 training images, plus 50,000 for validation and 100,000 for testing. The 14 million
images and 21,841 categories describe the full ImageNet, and the counts per class vary rather than being exactly
1,000.
```

## Key takeaways

The points below summarize modern CNN architectures.

- **ImageNet** (from 2009) has over 14 million images in 21,841 synsets; its **ILSVRC** subset has 1,000 classes and
  1,281,167 training images, about 1,200 per class.
- **AlexNet** (2012, 60 million parameters) won ILSVRC-2012 with 15.3 percent top-5 error, using ReLU, dropout, max
  pooling, augmentation, and GPUs.
- **ResNet** (2015) made very deep networks trainable with residual blocks.
- **ConvNeXt** (January 2022) modernizes ResNet with a **patchify stem**, stages of 3, 3, 9, and 3, **depthwise**
  7 by 7 convolutions that mix space only, inverted bottlenecks, **LayerNorm**, and **GELU**.
- ConvNeXt's results are on the ImageNet-1K **validation** set; torchvision's ConvNeXt-T has 28.6 million parameters
  and 82.52 percent top-1.

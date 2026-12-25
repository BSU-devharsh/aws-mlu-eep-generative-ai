---
title: "Chapter 3: Convolutional Neural Networks"
---

(bk-dl3-cnn)=
# Chapter 3: Convolutional Neural Networks

A **convolutional neural network (CNN)** stacks the convolutions of Chapter 2 with activations and pooling, then
classifies with dense layers. This chapter explains pooling, walks through LeNet layer by layer with its shapes and
weights, and follows the course's two CNN labs, one on CIFAR-10 and one on material images, including where their
weights sit and one preprocessing step that does nothing.

## Why it matters

The pattern of LeNet, features from convolutions and a decision from dense layers, runs through every later vision
model, including the residual networks and ConvNeXt of the next chapters and the image encoders of multimodal
models. Counting shapes and weights layer by layer is how you size a model, spot a mistake, and see where memory
goes.

## The parts of a CNN

A CNN repeats a block of **convolution**, a nonlinear **activation** such as ReLU, and **pooling**. Early blocks find
edges and textures, and later blocks combine them into larger parts. A **flatten** step then turns the final feature
maps into a vector, and **dense** (fully connected) layers map it to the classes.

**Pooling** summarizes each window of a feature map: **max pooling** keeps the largest value and **average pooling**
the mean. It has the same window, stride, and padding options as convolution, but **no weights**, and it works on
each channel separately, so the number of channels stays the same while height and width shrink; a 2 by 2 window with
stride 2 halves both. The course says pooling speeds computation because it reduces the number of training
parameters. More precisely, pooling has no parameters of its own; it shrinks the feature maps, which cuts the work of
later layers and the weights of any dense layer that follows.

## LeNet

**LeNet**, from LeCun, Bottou, Bengio, and Haffner, read handwritten digits and was deployed commercially to read
checks ([LeCun and colleagues, 1998](https://doi.org/10.1109/5.726791)); the shared-weight networks it grew from date
to 1989, as {doc}`../dl-1/03-architectures-and-weight-sharing` notes. The course builds it as *Dive into Deep
Learning* does, with sigmoid activations and average pooling in place of some details of the 1998 original:

1. A 28 by 28 grayscale digit enters a 5 by 5 convolution with 6 output channels and `padding=2`, giving 6 by 28 by
   28, then 2 by 2 average pooling to 6 by 14 by 14.
2. A 5 by 5 convolution with 16 channels gives 16 by 10 by 10, and pooling gives 16 by 5 by 5.
3. Flattening gives 400 values, and dense layers of 120, 84, and 10 units produce the class scores.

In PyTorch, `torch.utils.data.Dataset` wraps the data and `DataLoader` serves it in shuffled mini-batches, the
pattern every lab in this module uses.

## The course's CNN labs

Lab 2 trains a small CNN on **CIFAR-10**, 60,000 color images of 32 by 32 pixels in 10 classes, with 50,000 for
training and 10,000 for testing ([CIFAR-10 dataset](https://www.cs.utoronto.ca/~kriz/cifar.html)). One block of a 5
by 5 convolution with 16 channels, ReLU, and 2 by 2 max pooling is extended to two, which leaves 16 by 5 by 5, or 400
features, for the dense layers. Lab 3 applies the same two blocks to six classes of the Materials in Context
Database (MINC), such as *brick*, *carpet*, and *water*, resized to 224 by 224
([Bell and colleagues, 2015](https://arxiv.org/abs/1412.0623)). At that size the two blocks leave 16 by 53 by 53, or
44,944 features, so the first dense layer, `nn.Linear(53*53*16, 32)`, holds over 1.4 million weights while both
convolutions together hold 7,632. Larger images make the flatten step expensive, which is one reason later
architectures downsample harder and end with global average pooling.

Labs 2 and 3 also apply `transforms.Normalize(mean=(0, 0, 0), std=(1, 1, 1))`. Normalizing computes (value minus
mean) divided by standard deviation, so a mean of 0 and a standard deviation of 1 leave every value unchanged; the
step only matters with the dataset's real mean and standard deviation, or with the ones a pretrained model expects.

{ref}`Figure DL3.3 <fig-bk-dl3-cnn>` follows the chapter in six steps. Steps 1 and 2 are the layout and pooling, step
3 is LeNet, steps 4 and 5 are the two labs, and step 6 is the normalization step.

```{figure} ../_static/figures/bk_dl3_cnn.*
:name: fig-bk-dl3-cnn
:alt: Six numbered cards. Step 1, a CNN stacks convolution, activation, and pooling blocks, then dense layers that classify. Step 2, pooling takes the maximum or average of each window, has no weights, and works on each channel separately, so 2 by 2 pooling halves height and width. Step 3, LeNet takes a 28 by 28 digit through 6 and then 16 channels of 5 by 5 convolutions with average pooling to 16 by 5 by 5, then dense layers of 120, 84, and 10, for 61,706 weights. Step 4, the labs' CIFAR-10 network turns a 32 by 32 image into 400 features after two convolution and max pooling blocks. Step 5, on 224 by 224 MINC material images the same blocks leave 44,944 features, so the first dense layer holds 1,438,240 weights against 7,632 in the convolutions. Step 6, the labs' Normalize with mean 0 and standard deviation 1 leaves every value unchanged.
:width: 95%
:align: center
:class: anim-fig

Figure DL3.3: Convolutional neural networks: LeNet and the course's labs
```

The snippet below traces LeNet's shapes and weights layer by layer, pools a 4 by 4 example both ways, traces the
labs' two-block CNN on 32 by 32 and 224 by 224 inputs, and checks the normalization step. It uses NumPy only and makes
no AWS calls.

```python
# Layer-by-layer shapes and weights of LeNet as the course builds it, max and average pooling, the lab's CIFAR-10
# CNN shapes, and why Normalize(mean=0, std=1) changes nothing. NumPy only, no AWS calls.
import numpy as np

def conv(shape, c_out, k, pad=0):
    c, h, w = shape
    return (c_out, h - k + 2 * pad + 1, w - k + 2 * pad + 1), c_out * c * k * k + c_out

def pool(shape, k=2):
    c, h, w = shape
    return (c, h // k, w // k), 0                           # pooling has no weights

def dense(n_in, n_out):
    return n_out * n_in + n_out

shape, total = (1, 28, 28), 0
for name, step in [("Conv2d(1, 6, 5, padding=2)", lambda s: conv(s, 6, 5, 2)), ("AvgPool2d(2)", pool),
                   ("Conv2d(6, 16, 5)", lambda s: conv(s, 16, 5)), ("AvgPool2d(2)", pool)]:
    shape, n = step(shape)
    total += n
    print(f"{name:28s} -> {shape}, {n:,} weights")
flat = int(np.prod(shape))
for n_in, n_out in [(flat, 120), (120, 84), (84, 10)]:
    total += dense(n_in, n_out)
    print(f"{'Linear(%d, %d)' % (n_in, n_out):28s} -> {n_out}, {dense(n_in, n_out):,} weights")
print(f"LeNet total: {total:,} weights")

x = np.array([[1, 3, 2, 0], [4, 8, 1, 1], [0, 2, 9, 5], [1, 1, 3, 7]])
blocks = x.reshape(2, 2, 2, 2).swapaxes(1, 2)
print("2x2 max pooling:", blocks.max(axis=(2, 3)).tolist(), "| average pooling:", blocks.mean(axis=(2, 3)).tolist())

shape = (3, 32, 32)                                          # CIFAR-10 image through the lab's two conv blocks
for step in [lambda s: conv(s, 16, 5), pool, lambda s: conv(s, 16, 5), pool]:
    shape, _ = step(shape)
print("lab CNN on 32x32 CIFAR-10 images, after two conv and pool blocks:", shape, "->",
      int(np.prod(shape)), "features")

shape, conv_w = (3, 224, 224), 0                            # the MINC lab resizes images to 224 x 224
for step in [lambda s: conv(s, 16, 5), pool, lambda s: conv(s, 16, 5), pool]:
    shape, n = step(shape)
    conv_w += n
flat = int(np.prod(shape))
print(f"lab CNN on 224x224 images: {shape} -> {flat:,} features; conv weights {conv_w:,}, "
      f"Linear({flat}, 32) weights {dense(flat, 32):,}")

img = np.random.default_rng(0).random((3, 4, 4)).astype(np.float32)
mean0, std1 = np.zeros((3, 1, 1)), np.ones((3, 1, 1))
print("Normalize(mean=(0,0,0), std=(1,1,1)) is the identity:", np.allclose((img - mean0) / std1, img))
```

```text
Conv2d(1, 6, 5, padding=2)   -> (6, 28, 28), 156 weights
AvgPool2d(2)                 -> (6, 14, 14), 0 weights
Conv2d(6, 16, 5)             -> (16, 10, 10), 2,416 weights
AvgPool2d(2)                 -> (16, 5, 5), 0 weights
Linear(400, 120)             -> 120, 48,120 weights
Linear(120, 84)              -> 84, 10,164 weights
Linear(84, 10)               -> 10, 850 weights
LeNet total: 61,706 weights
2x2 max pooling: [[8, 2], [2, 9]] | average pooling: [[4.0, 1.0], [1.0, 6.0]]
lab CNN on 32x32 CIFAR-10 images, after two conv and pool blocks: (16, 5, 5) -> 400 features
lab CNN on 224x224 images: (16, 53, 53) -> 44,944 features; conv weights 7,632, Linear(44944, 32) weights 1,438,240
Normalize(mean=(0,0,0), std=(1,1,1)) is the identity: True
```

LeNet has 61,706 weights, and 59,134 of them, 96 percent, are in the three dense layers; the two convolutions hold
2,572 and the pooling layers none. Max pooling keeps 8, 2, 2, and 9 from the four windows, while average pooling
keeps their means. The same two convolution blocks give 400 features on CIFAR-10 but 44,944 on 224 by 224 images, so
the lab's first dense layer has about 190 times the weights of its convolutions. The normalization step returns its
input unchanged.

### Check your understanding: pooling

Try this question before you open the answer. Which statement about a 2 by 2 max pooling layer with stride 2 is true?

- **A.** It learns which values to keep, and it halves the height and the width
- **B.** It has no weights, and it merges all the channels into a single one
- **C.** It learns one weight for each window, and it keeps the map the same size
- **D.** It has no weights, and it halves the height and the width of each channel

```{admonition} Answer
:class: dropdown
**D.** Pooling is a fixed operation applied to each channel separately: it keeps the largest value in each 2 by 2
window. It learns nothing, it keeps the number of channels, and with stride 2 it shrinks the map.
```

### Check your understanding: where the weights are

Try this question before you open the answer. A CNN takes 224 by 224 photos. Two stages of convolution and pooling end
in 16 maps of 53 by 53, which are flattened into a dense layer of 32 units and then an output layer. Where are most of
the weights?

- **A.** In the first convolution, which reads the photo
- **B.** In the second convolution, which has more filters
- **C.** In the first dense layer after the flattening
- **D.** In the pooling layers, which see every position

```{admonition} Answer
:class: dropdown
**C.** Flattening 16 by 53 by 53 maps gives 44,944 inputs, each connected to 32 units, which is over 1.4 million
weights. The convolutions share small kernels and hold a few thousand weights together, and pooling has none.
```

### Check your understanding: normalization

Try this question before you open the answer. A lab applies `transforms.Normalize(mean=(0, 0, 0), std=(1, 1, 1))`
after `ToTensor`. What does it change?

- **A.** Nothing, because the values it returns are the same
- **B.** The mean, because each channel is centered on zero
- **C.** The range, because values are scaled to 0 to 255
- **D.** The channels, because they are averaged into one

```{admonition} Answer
:class: dropdown
**A.** Normalization subtracts the given mean and divides by the given standard deviation, so 0 and 1 make it the
identity. Centering needs the real channel means, scaling to 255 would undo `ToTensor`, and `Normalize` keeps all the
channels.
```

## Key takeaways

The points below summarize convolutional networks.

- A **CNN** repeats convolution, activation, and **pooling**, then flattens and classifies with **dense** layers.
- **Pooling** (max or average) has **no weights**, works per channel, and shrinks height and width.
- **LeNet** (1998, from shared-weight work of 1989) has **61,706 weights**, 96 percent in its dense layers.
- In the course's MINC lab, the first dense layer holds **1,438,240** of the weights; large flattened maps are
  expensive.
- `Normalize(mean=0, std=1)` is a no-op; normalize with the data's statistics, or those a pretrained model expects.

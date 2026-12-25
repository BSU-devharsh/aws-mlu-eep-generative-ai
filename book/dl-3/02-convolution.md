---
title: "Chapter 2: Convolution, Padding, and Stride"
---

(bk-dl3-convolution)=
# Chapter 2: Convolution, Padding, and Stride

A convolutional layer slides one small set of weights, the **kernel**, across an image. This chapter works through
the operation by hand, shows what kernels detect, gives the formula for the output size with **padding** and
**stride**, and explains how kernels handle several channels, including the 1 by 1 convolution. It also corrects one
number in the course's stride slide.

## Why it matters

Every vision model, from the small networks in this module's labs to the image encoders inside multimodal foundation
models, is built from layers whose shapes follow these rules. Most errors when building a convolutional network are
shape errors, and the output-size formula is how you find them before training.

## Slide, multiply, and add

To convolve a two-dimensional input with a kernel, place the kernel over the top-left corner, multiply each kernel
weight by the input value under it, and add the products to get one output value. Then slide the kernel one position
and repeat. A 3 by 3 input with values 0 to 8 and the 2 by 2 kernel [[0, 1], [2, 3]] give the 2 by 2 output
[[19, 25], [37, 43]]; the first value is $0 \cdot 0 + 1 \cdot 1 + 3 \cdot 2 + 4 \cdot 3 = 19$. Strictly, this
operation is **cross-correlation**, because the kernel is not flipped; PyTorch's `nn.Conv2d` computes it this way,
and since the kernel is learned, the flip makes no difference.

The kernel decides what the layer detects. A Laplace kernel, with 8 at the center and $-1$ around it, responds to
edges in every direction, and Lab 1 applies one to a CIFAR-10 image; other fixed kernels sharpen or blur. A convolutional
network does not use hand-made kernels: it learns their values, so each layer finds the patterns that help the task.
Smaller kernels look at local detail, and larger ones see more context per step.

## Output size, padding, and stride

Without padding, each output is smaller than its input, because the kernel cannot be centered on the border pixels.
For an input of size $n$, a kernel of size $k$, padding $p$ added to *each* side, and stride $s$, the output size is

$$\left\lfloor \frac{n - k + 2p}{s} \right\rfloor + 1.$$

PyTorch's `padding=p` is the amount added to each side; the course's slide gives the total, and its notes point out
the difference. **Padding** adds a border, usually of zeros, so that $p = (k - 1)/2$ keeps the size: a 5 by 5 kernel
with `padding=2` maps 224 to 224. **Stride** moves the kernel $s$ positions at a time, so `stride=2` with
`padding=2` maps 224 to 112 and cuts the work by about four.

The course motivates stride by noting how slowly unpadded layers shrink an image, and says that a 224 by 224 input
needs 44 successive 5 by 5 convolutions to reach 4 by 4. Each unpadded 5 by 5 layer removes 4 pixels, so it takes
$(224 - 4) / 4 = 55$ layers; 44 layers would leave 48 by 48. The point stands: without stride or pooling, a network
needs far too many layers to summarize an image.

## Channels and 1 by 1 convolutions

For a color image, each kernel has as many channels as its input and still produces one output value per position,
adding over all channels. A layer with several kernels produces one output channel per kernel, so `nn.Conv2d(3, 16,
5)` holds $16 \times 3 \times 5 \times 5 + 16 = 1{,}216$ weights, whatever the image size. A **1 by 1 convolution**
looks at one pixel at a time and mixes its channels, so it changes the number of channels without looking at
neighbors; networks use it to cut channels and computation before larger kernels.

{ref}`Figure DL3.2 <fig-bk-dl3-convolution>` follows the chapter in six steps. Steps 1 and 2 are the operation and
what kernels find, steps 3 to 5 are output size, shrinking, and stride, and step 6 is channels.

```{figure} ../_static/figures/bk_dl3_convolution.*
:name: fig-bk-dl3-convolution
:alt: Six numbered cards. Step 1, a kernel slides over the input and at each position multiplies and adds, so a 3 by 3 input and a 2 by 2 kernel give a 2 by 2 output of 19, 25, 37, and 43, and deep learning libraries compute cross-correlation without flipping the kernel. Step 2, kernels detect structure, such as edges with a Laplace kernel or a 1, minus 1 pair, or sharpening and blurring. Step 3, the output size is n minus k plus 2p, divided by s, plus 1, with p the padding per side as PyTorch takes it. Step 4, without padding, each 5 by 5 layer removes 4 pixels, so shrinking 224 to 4 takes 55 layers, not the course's 44, and padding of 2 keeps 224. Step 5, stride skips positions, padding 2 and stride 2 halve 224 to 112. Step 6, a kernel spans all input channels and gives one output channel, so Conv2d 3 to 16 with 5 by 5 kernels has 1,216 weights, and a 1 by 1 convolution mixes channels without looking at neighbors.
:width: 95%
:align: center
:class: anim-fig

Figure DL3.2: Convolution: one small kernel slid across the image
```

The snippet below implements two-dimensional convolution with padding and stride in NumPy, checks it on the worked
example and on an edge, applies the output-size formula, counts the unpadded 5 by 5 layers needed to shrink 224 to 4,
runs a 1 by 1 convolution, and counts the weights of three layers from the labs. It makes no AWS calls.

```python
# 2D convolution as deep learning computes it (cross-correlation), the output-shape formula with padding and stride,
# how many unpadded 5x5 layers shrink 224 to 4, a 1x1 convolution, and weights per layer. NumPy only, no AWS calls.
import numpy as np

def conv2d(X, K, stride=1, pad=0):                    # slide K over X; multiply and add at each position
    X = np.pad(X, pad)
    kh, kw = K.shape
    oh, ow = (X.shape[0] - kh) // stride + 1, (X.shape[1] - kw) // stride + 1
    return np.array([[(X[i * stride:i * stride + kh, j * stride:j * stride + kw] * K).sum()
                      for j in range(ow)] for i in range(oh)])

X, K = np.arange(9).reshape(3, 3), np.array([[0, 1], [2, 3]])
print("3x3 input with a 2x2 kernel:", conv2d(X, K).tolist())

edge = np.zeros((6, 6)); edge[:, 3:] = 1               # dark left half, bright right half
print("vertical-edge kernel response, row 0:", conv2d(edge, np.array([[1, -1]])).astype(int)[0].tolist())

out = lambda n, k, p=0, s=1: (n - k + 2 * p) // s + 1   # p is padding per side, as PyTorch's padding=p
print("224 with 5x5: no padding", out(224, 5), "| padding=2", out(224, 5, 2),
      "| padding=2, stride=2", out(224, 5, 2, 2))
n, layers = 224, 0
while n > 4:
    n, layers = out(n, 5), layers + 1
print("unpadded 5x5 layers to shrink 224 to 4:", layers)

rgb = np.random.default_rng(0).normal(size=(3, 4, 4))  # 3 channels, 4x4
W = np.array([[0.2, 0.5, 0.3], [1.0, -1.0, 0.0]])      # 1x1 convolution: 3 channels in, 2 out
print("1x1 convolution output shape:", np.einsum("oc,chw->ohw", W, rgb).shape, "(mixes channels, keeps 4x4)")
params = lambda c_in, c_out, k: c_out * c_in * k * k + c_out
print("weights: Conv2d(3, 16, 5)", params(3, 16, 5), "| Conv2d(16, 16, 5)", params(16, 16, 5),
      "| Conv2d(3, 1, 3)", params(3, 1, 3))
```

```text
3x3 input with a 2x2 kernel: [[19, 25], [37, 43]]
vertical-edge kernel response, row 0: [0, 0, -1, 0, 0]
224 with 5x5: no padding 220 | padding=2 224 | padding=2, stride=2 112
unpadded 5x5 layers to shrink 224 to 4: 55
1x1 convolution output shape: (2, 4, 4) (mixes channels, keeps 4x4)
weights: Conv2d(3, 16, 5) 1216 | Conv2d(16, 16, 5) 6416 | Conv2d(3, 1, 3) 28
```

The worked example matches the hand calculation, and the edge kernel responds only where dark meets bright. The
formula gives 220, 224, and 112 for the three settings, and the loop confirms 55 unpadded layers, not 44. The 1 by 1
convolution turns three channels into two at every pixel, and a layer's weights depend on its channels and kernel
size, not on the image: a three-channel 3 by 3 filter like Lab 1's has 27 weights plus one bias, and Lab 1 sets
`bias=False` to keep just the 27.

### Check your understanding: output size

Try this question before you open the answer. A 32 by 32 image passes through `nn.Conv2d(3, 16, kernel_size=5)` with
no padding and stride 1. What is the output's height and width?

- **A.** 32 by 32
- **B.** 28 by 28
- **C.** 27 by 27
- **D.** 16 by 16

```{admonition} Answer
:class: dropdown
**B.** $(32 - 5 + 0) / 1 + 1 = 28$. The size stays 32 only with `padding=2`, 27 leaves out the final plus one, and 16
is the number of output channels, not the size.
```

### Check your understanding: padding in PyTorch

Try this question before you open the answer. You want a 7 by 7 kernel with stride 1 to keep a 56 by 56 feature map
the same size. What do you pass to `nn.Conv2d`?

- **A.** `padding=6`
- **B.** `padding=0`
- **C.** `padding=7`
- **D.** `padding=3`

```{admonition} Answer
:class: dropdown
**D.** PyTorch's padding is per side, and $(k - 1)/2 = 3$ keeps the size: $56 - 7 + 6 + 1 = 56$. Six is the total
across both sides and would grow the map to 62, seven would grow it to 64, and no padding would shrink it to 50.
```

### Check your understanding: weights in a convolutional layer

Try this question before you open the answer. How many weights, including biases, does
`nn.Conv2d(16, 32, kernel_size=3)` have?

- **A.** 4,640
- **B.** 288
- **C.** 4,608
- **D.** 1,480

```{admonition} Answer
:class: dropdown
**A.** $32 \times 16 \times 3 \times 3 = 4{,}608$ weights plus 32 biases. Leaving out the biases gives 4,608, and 288
counts nine weights for each output channel but forgets the 16 input channels. The image size does not matter, because
the kernels are shared across positions.
```

## Key takeaways

The points below summarize convolution.

- A **kernel** slides over the input, multiplying and adding at each position; frameworks compute
  **cross-correlation**, and the kernel's values are **learned**.
- Output size is $\lfloor (n - k + 2p)/s \rfloor + 1$, with $p$ the **padding per side**, as PyTorch takes it.
- **Padding** of $(k-1)/2$ keeps the size; **stride** 2 roughly halves it.
- Shrinking 224 to 4 with unpadded 5 by 5 layers takes **55** layers, not the course's 44.
- A kernel spans all input **channels** and gives one output channel; a **1 by 1 convolution** mixes channels only.

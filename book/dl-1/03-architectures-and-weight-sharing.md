---
title: "Chapter 3: Architectures and Weight Sharing"
---

(bk-dl1-architectures)=
# Chapter 3: Architectures and Weight Sharing

The dense networks of the first two chapters treat every input as unrelated to every other. That suits a table, but
not an image, where neighboring pixels belong together, or a sentence, where word order carries meaning. This chapter
explains why the architecture should match the structure of the data, why dense layers break down on images and
text, and how **weight sharing** in convolutional and recurrent networks solves the problem.

## Why it matters

Every model family in the rest of the book is an architecture chosen for its data: convolutional networks for
images, recurrent networks and then transformers for text, and multimodal models that combine them. Bedrock's model
catalog is a list of such choices, and knowing what each architecture assumes about its input explains what it is
good at.

## Matching the architecture to the problem

A network's **architecture** is its arrangement of layers and connections: how many layers, how many units in each,
and which units connect. Like a building's floor plan, it should fit its use. A dense network can in principle
approximate many functions, but an architecture that builds in what is known about the data needs fewer weights,
less data, and less training to learn the same thing.

**Tabular data** has rows of features with no order between the columns, and dense layers fit it. **Images** are
grids of pixels in two dimensions, with three color channels: a pixel's meaning depends on its neighbors, and
flattening the grid into one long row, as a dense layer requires, throws the neighborhoods away. **Text** is a
sequence of words or tokens whose order carries meaning, *dog bites man* against *man bites dog*, and whose length
varies from one example to the next.

## Too many weights

Dense layers also grow too large on such data. A 224 by 224 color image has 150,528 input values, and a dense layer
that connects each of them to 1,000 hidden neurons needs over 150 million weights before the network has learned
anything. Deep networks can have billions of weights, so training fully connected networks on raw images and text
would cost too much and need far too much data.

## Weight sharing

The solution is to reuse the same weights in many places, which works when the same pattern can appear anywhere in
the input. In images, an object is the same object wherever it appears, so a detector for an edge or a puppy's ear
learned in one place should apply everywhere. A **convolutional neural network (CNN)** keeps the two-dimensional
input and slides a small window of weights, a **filter**, across the whole image, so one set of weights covers every
position: 64 filters of size 3 by 3 over three color channels need 1,792 weights in total. Strictly, a convolution is
**equivariant** to shifts, its output shifts when the input shifts, and pooling layers later make the network
partly **invariant**, giving the same answer wherever the pattern is; the course calls both invariance in position.

In text, a word means the same thing at the start of a sentence and at the end. A **recurrent neural network (RNN)**
processes a sequence one time step at a time and uses the same weights at every step, so it handles any length and
keeps the order. Transformers, covered in {doc}`../module-1/02-foundation-models-and-llms`, share weights across
positions in a different way.

The course dates weight sharing to LeCun and colleagues in 1998, the year of the LeNet-5 paper. The idea is older:
in 1989, LeCun and colleagues trained a network with shared weights by backpropagation to read handwritten ZIP Code
digits for the US Postal Service ([LeCun and colleagues, 1989](https://doi.org/10.1162/neco.1989.1.4.541)), and the
paper argued that building such constraints into the architecture improves generalization.

{ref}`Figure DL1.3 <fig-bk-dl1-architecture>` puts the chapter in six steps. Step 1 is the principle, and steps 2 to 4
are the structure of tables, images, and text. Step 5 is convolution, sharing weights across space, and step 6 is
recurrence, sharing them across time.

```{figure} ../_static/figures/bk_dl1_architecture.*
:name: fig-bk-dl1-architecture
:alt: Six numbered cards. Step 1, match the architecture to the structure of the data, like a floor plan to a building's use. Step 2, tables have no order between columns, and dense layers fit them. Step 3, an image is a 2D grid of pixels, and a dense layer from a 224 by 224 by 3 image to 1,000 neurons has 150,529,000 weights. Step 4, text is a sequence in which order matters and length varies. Step 5, a convolutional network shares one small filter across every position, 64 filters of 3 by 3 by 3 need 1,792 weights, and a filter finds a pattern anywhere, as LeCun and colleagues showed in 1989. Step 6, a recurrent network uses the same weights at every time step, keeping order with any length.
:width: 95%
:align: center
:class: anim-fig

Figure DL1.3: Matching the architecture to the data: weight sharing for images and text
```

The snippet below counts the weights of a dense layer and a convolutional layer for one image, then slides one
three-weight filter along a signal and a shifted copy of it. It uses NumPy only and makes no AWS calls.

```python
# Why weight sharing matters: weights in a dense layer against a convolutional layer for one 224 x 224 color image,
# and a check that a shared 1D filter finds a pattern wherever it appears. NumPy only, no AWS calls.
import numpy as np

pixels = 224 * 224 * 3
dense = pixels * 1000 + 1000                      # every pixel connects to each of 1,000 hidden neurons
conv = 3 * 3 * 3 * 64 + 64                        # 64 filters of 3 x 3 x 3, shared across every position
print(f"inputs {pixels:,}; dense layer weights {dense:,}; 3x3 conv layer with 64 filters {conv:,}")

signal = np.zeros(20); signal[3:6] = [1, 2, 1]    # a small bump near the start
shifted = np.roll(signal, 10)                     # the same bump, 10 steps later
kernel = np.array([1, 2, 1])                      # one filter, reused at every position
response = lambda s: np.correlate(s, kernel, mode="same")
print("peak at", response(signal).argmax(), "and", response(shifted).argmax(),
      "| responses equal after the shift:", np.allclose(np.roll(response(signal), 10), response(shifted)))
```

```text
inputs 150,528; dense layer weights 150,529,000; 3x3 conv layer with 64 filters 1,792
peak at 4 and 14 | responses equal after the shift: True
```

The convolutional layer needs about 84,000 times fewer weights than the dense layer, because its 64 small filters are
reused at every position. The filter's peak response moves by exactly the shift, from position 4 to 14, and the two
response curves match once shifted: the shared weights detect the bump wherever it appears, without having to learn
it separately at each position.

### Check your understanding: weight sharing

Try this question before you open the answer. Why does a convolutional layer need far fewer weights than a dense layer
on the same image?

- **A.** It reuses one small set of filter weights at every position in the image
- **B.** It reads one color channel and leaves out the weights of the other two
- **C.** It covers the center of the image and skips the pixels near the edges
- **D.** It stores its weights in 8-bit precision instead of 32-bit precision

```{admonition} Answer
:class: dropdown
**A.** Weight sharing is the reason: a 3 by 3 filter is applied everywhere, so its weights do not grow with the image
size. The layer still reads all three channels and the whole image, and precision changes the bytes, not the number of
weights.
```

### Check your understanding: matching data and architecture

Try this question before you open the answer. Which pairing of data and architecture builds in the right structure?

- **A.** Customer records in a table, with a recurrent network that reads the columns in order
- **B.** Photos of products, with each one flattened into a single row for a dense network
- **C.** Customer reviews, with the words sorted alphabetically for a recurrent network
- **D.** Sensor readings over time, with a recurrent network that shares weights across steps

```{admonition} Answer
:class: dropdown
**D.** Time series are sequences, and a recurrent network keeps their order with the same weights at each step. Table
columns have no natural order, flattening photos discards neighborhoods, and sorting the words discards the meaning
that order carries.
```

## Key takeaways

The points below summarize why architectures differ.

- Match the **architecture** to the structure of the data: tables suit dense layers, images have a 2D grid, and text
  is an ordered sequence of variable length.
- Dense layers on raw images need far **too many weights**: over 150 million for one layer on a 224 by 224 color
  image.
- **Weight sharing** reuses the same weights where the same pattern can appear: **CNNs** share filters across positions
  in an image, and **RNNs** share weights across time steps.
- Convolution is shift **equivariant**, and pooling adds some **invariance**; weight sharing for digit recognition
  dates to LeCun and colleagues in 1989, before LeNet-5 in 1998.

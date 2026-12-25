---
title: "Chapter 1: Images as Data"
---

(bk-dl3-images)=
# Chapter 1: Images as Data

Module 3 of *Application of Deep Learning to Text and Image Data* turns to images. This chapter covers the three
main computer vision tasks and how a computer stores an image: pixels and their values, rows and columns, color
channels, and the tensor layout that PyTorch expects. The next chapters slide kernels over these arrays and stack them
into convolutional networks.

## Why it matters

Amazon Bedrock's multimodal models read images, and Amazon Rekognition and Amazon Bedrock Data Automation analyze
them as services. Whether you call a service or train a model, the image becomes an array of numbers first, and the
mistakes that matter, such as channels in the wrong order or values on the wrong scale, happen at this step.

## Three computer vision tasks

**Image classification** assigns one or more labels to a whole image, such as *breakfast* or *dinner*. **Object
detection** finds each object and draws a **bounding box** around it with a label, such as *orange juice*,
*sausage*, and *bread* on one plate. **Semantic segmentation** labels every pixel, so the boundary of each region,
such as *food* and *plate*, follows the object's outline rather than a box. Each task needs a different kind of
label: one per image, one box per object, or one class per pixel.

## Pixels, rows, and columns

A digital image is a grid of **pixels**. In an 8-bit **grayscale** image, each pixel is one number from 0 to 255:
**0 is black and 255 is white**, and values in between are shades of gray. An image with $N$ rows and $M$ columns is
an $N \times M$ matrix, addressed as `image[y, x]`: `y` rows down and `x` columns across, with `image[0, 0]` at the
top-left corner and `image[N-1, M-1]` at the bottom right. The course's slide reads a value of 198 at row 10, column
11 of a 16 by 16 image. Its notes place the pixel at row 5 and call 198 *dark but not quite black, which has the value
255*, which reverses the scale that its own earlier slide states: 198 is about 78 percent of white, a light gray.

A **color** image stores light intensity in three **channels**, usually red, green, and blue (RGB), so each pixel is
three numbers, such as [139, 136, 128], and the image is an $N \times M \times 3$ array. Each channel on its own looks
like a grayscale image whose brightness shows how much of that color the pixel holds.

## From image files to PyTorch tensors

Image libraries load a color image as height by width by channels, $(H, W, C)$. PyTorch layers expect channels first,
$(C, H, W)$, and a batch adds a leading dimension, $(N, C, H, W)$. torchvision's `transforms.ToTensor()`, which the
labs use, does both conversions for an 8-bit image: it moves channels first and scales the values from 0 to 255 into
0.0 to 1.0. In the newer `torchvision.transforms.v2` API, `ToTensor` is deprecated in favor of
`v2.Compose([v2.ToImage(), v2.ToDtype(torch.float32, scale=True)])`
([torchvision documentation](https://docs.pytorch.org/vision/stable/generated/torchvision.transforms.v2.ToTensor.html)).

Images are large inputs. A 224 by 224 color image holds 150,528 numbers, and a dense layer from it to 1,000 units would
need about 150 million weights, the problem that weight sharing in {doc}`../dl-1/03-architectures-and-weight-sharing`
solves and that the next chapter builds on.

{ref}`Figure DL3.1 <fig-bk-dl3-images>` sets out the chapter in six steps. Step 1 is the tasks, steps 2 to 4 are
pixels, indexing, and channels, step 5 is the tensor layout, and step 6 is the size of the input.

```{figure} ../_static/figures/bk_dl3_images.*
:name: fig-bk-dl3-images
:alt: Six numbered cards. Step 1, computer vision tasks are image classification, which labels the whole image, object detection, which draws a box around each object, and semantic segmentation, which labels every pixel. Step 2, a grayscale image is a grid of 8-bit pixels where 0 is black and 255 is white, so 198 is a light gray, 0.78 of white. Step 3, a pixel is addressed as image y, x, row first, with 0, 0 at the top left. Step 4, a color image has three channels, red, green, and blue, so one pixel such as 139, 136, 128 is three numbers. Step 5, image files load as height by width by channels, while PyTorch wants channels first, and ToTensor also scales values from 0 to 255 into 0 to 1. Step 6, a 224 by 224 color image is 150,528 numbers, which is why images need architectures that share weights.
:width: 95%
:align: center
:class: anim-fig

Figure DL3.1: Images as data: tasks, pixels, channels, and tensors
```

The snippet below builds a 16 by 16 grayscale image and a color image as NumPy arrays, reads pixels by row and
column, moves the channels first, and applies the same scaling as `ToTensor`. It makes no AWS calls.

```python
# An image is an array of numbers: what pixel values mean, indexing by row and column, channel order, and the
# scaling that torchvision's ToTensor applies. NumPy only, no AWS calls.
import numpy as np

gray = np.zeros((16, 16), dtype=np.uint8)            # 16 rows by 16 columns, all black
gray[4:12, 4:12] = 198                               # a light gray square that covers row y=10, column x=11
gray[2, 2] = 255                                     # one white pixel
print("dtype", gray.dtype, "| range", gray.min(), "to", gray.max(), "| 0 is black, 255 is white")
print("gray[10, 11] =", gray[10, 11], "| gray[2, 2] =", gray[2, 2], "| gray[0, 0] (top left) =", gray[0, 0])
print("198 as a share of white:", round(198 / 255, 2), "-> a light gray, not near black")

rgb = np.zeros((16, 16, 3), dtype=np.uint8)          # height x width x channels, as image files load
rgb[10, 11] = [139, 136, 128]                        # red, green, and blue at one pixel
chw = rgb.transpose(2, 0, 1)                         # PyTorch wants channels first
print("file layout (H, W, C):", rgb.shape, "| PyTorch layout (C, H, W):", chw.shape,
      "| red channel at (10, 11):", chw[0, 10, 11])
scaled = chw.astype(np.float32) / 255                # what transforms.ToTensor does to uint8 images
print("after ToTensor-style scaling:", scaled.dtype, scaled[:, 10, 11].round(3))
print("values per image: grayscale", gray.size, "| color", rgb.size, "| 224 x 224 color", 224 * 224 * 3)
```

```text
dtype uint8 | range 0 to 255 | 0 is black, 255 is white
gray[10, 11] = 198 | gray[2, 2] = 255 | gray[0, 0] (top left) = 0
198 as a share of white: 0.78 -> a light gray, not near black
file layout (H, W, C): (16, 16, 3) | PyTorch layout (C, H, W): (3, 16, 16) | red channel at (10, 11): 139
after ToTensor-style scaling: float32 [0.545 0.533 0.502]
values per image: grayscale 256 | color 768 | 224 x 224 color 150528
```

The pixel at row 10, column 11 reads 198, a light gray at 78 percent of white. Moving channels first changes only the
order of the dimensions, so the red value of that pixel is still 139, and scaling turns [139, 136, 128] into values
between 0 and 1. A 224 by 224 color image already has over 150,000 inputs.

### Check your understanding: pixel values

Try this question before you open the answer. In an 8-bit grayscale image, which pixel is brightest?

- **A.** 0
- **B.** 64
- **C.** 198
- **D.** 255

```{admonition} Answer
:class: dropdown
**D.** 255 is white and 0 is black, so brightness rises with the value; 198 is a light gray and 64 a dark gray.
```

### Check your understanding: tensor layout

Try this question before you open the answer. An RGB image loads from a file with shape (480, 640, 3). What shape does
a PyTorch convolution layer expect for a batch of one such image?

- **A.** (480, 640, 3)
- **B.** (1, 480, 640, 3)
- **C.** (3, 640, 480)
- **D.** (1, 3, 480, 640)

```{admonition} Answer
:class: dropdown
**D.** PyTorch expects batch, channels, height, width. The file layout has channels last and no batch dimension,
adding only a batch still leaves the channels last, and (3, 640, 480) swaps height and width as well as leaving out
the batch.
```

### Check your understanding: vision tasks

Try this question before you open the answer. A model must outline every pixel of road in a dashcam frame. Which task
is it?

- **A.** Image classification
- **B.** Object detection
- **C.** Semantic segmentation
- **D.** Keypoint detection

```{admonition} Answer
:class: dropdown
**C.** Segmentation assigns a class to each pixel, which outlines the road. Classification labels the whole frame,
object detection draws boxes, and keypoint detection marks single points, such as the corners of a sign.
```

## Key takeaways

The points below summarize how images become data.

- **Classification** labels an image, **detection** boxes each object, and **semantic segmentation** labels every
  pixel.
- An 8-bit **grayscale** pixel runs from **0 (black) to 255 (white)**; the course's notes reverse this once.
- Pixels are addressed `image[y, x]`, row first, from the top-left corner; **color** images add three **channels**.
- Files load as (H, W, C); PyTorch wants (C, H, W), and `ToTensor` reorders and scales to 0 to 1 (in v2,
  `ToImage` plus `ToDtype(scale=True)`).
- A 224 by 224 color image is **150,528 numbers**, too many for dense layers alone.

---
title: "Chapter 6: Transfer Learning"
---

(bk-dl3-transfer)=
# Chapter 6: Transfer Learning

Training a network like ConvNeXt from scratch takes over a million labeled images and a great deal of compute.
**Transfer learning** reuses what a network learned on one problem for another. This chapter follows the course's last
vision lesson: source and target datasets, the four steps of fine-tuning, the range of ways to reuse a pretrained
model from cheapest to most costly, and the best practices, with a small experiment on when transfer helps and a note
on a preprocessing mismatch in Lab 6.

## Why it matters

Transfer learning is how most teams build vision and language models today, and it is the idea behind foundation
models: pretrain once on broad data, then adapt. Customizing a model on Amazon Bedrock, covered in
{doc}`../module-1/02-foundation-models-and-llms`, applies the same trade-offs at a larger scale: how much of the model
to train, how much labeled data you have, and what the pretrained model expects as input.

## Source, target, and the four steps

Transfer learning involves two datasets. The **source dataset** trains the original model, and it is usually large
and general, such as ImageNet with 1.3 million images in 1,000 classes. The **target dataset** defines the new
problem, such as 10,000 images labeled *cat* or *not cat*. The course's slide says the model is retrained *with a
source dataset (10,000 images with 2 classes)*; by its own definitions that is the target dataset.

The course follows the four steps of fine-tuning from *Dive into Deep Learning*:

1. Get a model pretrained on the source dataset; torchvision, Hugging Face, and others publish many.
2. Build the target network and copy the pretrained parameters into it.
3. Replace the output layer with a new, randomly initialized one sized for the target classes, such as 2 outputs
   instead of 1,000.
4. Train the new output layer from scratch and fine-tune the rest.

Pretrained features help because early layers learn general patterns, such as edges, textures, and shapes, that
serve many image tasks.

## From cheapest to most costly

The course lists four ways to use a pretrained model, ordered by cost:

- **Use it as is**, with no training, when its classes already cover the task; Lab 5 classifies a MINC image with
  ConvNeXt-T's 1,000 ImageNet classes.
- **Train only the last layer**, freezing the pretrained body as a fixed feature extractor; for ConvNeXt-T with six
  classes that is 4,614 weights.
- **Fine-tune end to end**, updating all 27.8 million weights from the pretrained start, as Lab 6 does on six MINC
  classes.
- **Train from scratch** on the target data, which needs the most data and compute.

The best practices follow from the same logic: fine-tune with strong regularization, meaning a **smaller learning
rate** and **fewer epochs**, so the pretrained weights move only as far as the new task needs; prefer a **broad,
diverse source dataset**; and know the properties of the pretrained models you choose from.

## Preprocess as the pretrained model expects

A pretrained network has learned its weights on inputs prepared in one specific way, and it should see the same at
fine-tuning and inference. torchvision's ConvNeXt-T weights expect images resized to 236 pixels, center-cropped to
224, scaled to 0 to 1, and normalized with the ImageNet mean [0.485, 0.456, 0.406] and standard deviation [0.229,
0.224, 0.225]
([torchvision convnext_tiny](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.convnext_tiny.html)).
Lab 5 applies this mean and standard deviation. Lab 6 fine-tunes the same weights but normalizes with mean 0 and
standard deviation 1, which leaves the inputs unnormalized, so every pixel the network sees is on a different scale
from the one it was trained on. Fine-tuning can partly adapt to this, but using the weights' own transforms, available
as `ConvNeXt_Tiny_Weights.IMAGENET1K_V1.transforms()`, avoids the mismatch.

{ref}`Figure DL3.6 <fig-bk-dl3-transfer>` follows the chapter in six steps. Steps 1 to 4 are the datasets and the
fine-tuning steps, step 5 is preprocessing, and step 6 is when transfer helps.

```{figure} ../_static/figures/bk_dl3_transfer.*
:name: fig-bk-dl3-transfer
:alt: Six numbered cards. Step 1, a source dataset such as ImageNet trains the network, and a smaller target dataset, such as cat or not cat, defines the new problem, and the course's slide calls the cat dataset a source dataset by mistake. Step 2, copy the pretrained weights into the target network. Step 3, replace the output layer with a new, randomly initialized one for the target classes, such as 768 to 6 in ConvNeXt-T, 4,614 weights. Step 4, train the new layer from scratch and fine-tune the rest with a small learning rate and few epochs, or freeze the body and train only the head. Step 5, preprocess as the pretrained weights expect, torchvision's ConvNeXt weights expect ImageNet mean and standard deviation, which Lab 6 omits. Step 6, transfer works when the source is broad, features learned on digits 0 to 4 gave 0.885 accuracy on digits 5 to 9 against 0.929 from raw pixels.
:width: 95%
:align: center
:class: anim-fig

Figure DL3.6: Transfer learning: reuse a pretrained network for a new task
```

The snippet below counts the weights each option trains for ConvNeXt-T with six classes, shows what ImageNet
normalization does to black, gray, and white pixels, and runs a small transfer experiment with scikit-learn's 8 by 8
digits: a network trained on digits 0 to 4 provides frozen features for classifying digits 5 to 9 from only 50 labeled
images. It makes no AWS calls.

```python
# What each way of reusing a pretrained ConvNeXt-T trains, what ImageNet normalization does to a pixel, and a small
# experiment in which features from a narrow source task transfer poorly. scikit-learn and NumPy, no AWS calls.
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

total, old_head, new_head = 28_589_128, 768 * 1000 + 1000, 768 * 6 + 6     # torchvision ConvNeXt-T, 1,000 classes
body = total - old_head
print(f"ConvNeXt-T for 6 classes: fixed model 0 trained | last layer only {new_head:,} | "
      f"fine-tune all {body + new_head:,}")

mean, std = np.array([0.485, 0.456, 0.406]), np.array([0.229, 0.224, 0.225])   # what the pretrained weights expect
for name, pixel in [("black", np.zeros(3)), ("mid gray", np.full(3, 0.5)), ("white", np.ones(3))]:
    print(f"{name:8s} after ToTensor {pixel} -> ImageNet-normalized {((pixel - mean) / std).round(2)}")

X, y = load_digits(return_X_y=True)
X = X / 16
source, target = y < 5, np.flatnonzero(y >= 5)                # source task: digits 0-4; target task: digits 5-9
rng = np.random.default_rng(0)
rng.shuffle(target)
train, test = target[:50], target[50:]                        # only 50 labeled target images
pre = MLPClassifier(hidden_layer_sizes=(64,), max_iter=500, random_state=0).fit(X[source], y[source])
features = lambda Z: np.maximum(Z @ pre.coefs_[0] + pre.intercepts_[0], 0)   # frozen hidden layer of the source net
raw = LogisticRegression(max_iter=2000).fit(X[train], y[train]).score(X[test], y[test])
moved = LogisticRegression(max_iter=2000).fit(features(X[train]), y[train]).score(features(X[test]), y[test])
print(f"digits 5-9 from 50 labels: logistic regression on pixels {raw:.3f} | on frozen 0-4 features {moved:.3f}")
```

```text
ConvNeXt-T for 6 classes: fixed model 0 trained | last layer only 4,614 | fine-tune all 27,824,742
black    after ToTensor [0. 0. 0.] -> ImageNet-normalized [-2.12 -2.04 -1.8 ]
mid gray after ToTensor [0.5 0.5 0.5] -> ImageNet-normalized [0.07 0.2  0.42]
white    after ToTensor [1. 1. 1.] -> ImageNet-normalized [2.25 2.43 2.64]
digits 5-9 from 50 labels: logistic regression on pixels 0.929 | on frozen 0-4 features 0.885
```

Training only the new head updates 4,614 weights, while fine-tuning end to end updates almost 28 million. ImageNet
normalization maps black to about $-2$ and white to about $+2.5$ in each channel, so an unnormalized input from 0 to 1
reaches a pretrained network on a scale its first layer never saw. The digits experiment shows that transfer is not
automatic: features learned on a narrow source task, five digit classes from 901 images, score 0.885 on the new
digits against 0.929 for raw pixels, which is why the course recommends large, diverse source data such as ImageNet.

### Check your understanding: source and target

Try this question before you open the answer. You fine-tune an ImageNet model on 10,000 photos labeled *cat* or *not
cat*. Which is the target dataset?

- **A.** The ImageNet photos, which the model saw first
- **B.** The 10,000 cat and not-cat photos
- **C.** The part of ImageNet that shows cats
- **D.** The ImageNet photos and the cat photos together

```{admonition} Answer
:class: dropdown
**B.** The target dataset defines the new problem, and the source dataset is what the model was pretrained on.
ImageNet, or any part of it, is the source here, and mixing both would no longer separate the two roles.
```

### Check your understanding: what to train

Try this question before you open the answer. You have 300 labeled images in six classes and little compute. Which
option fits best?

- **A.** Train a small ConvNeXt from scratch with strong augmentation
- **B.** Fine-tune every layer with a large learning rate for many epochs
- **C.** Keep the pretrained output layer and map its 1,000 classes to yours
- **D.** Freeze the pretrained body and train only a new output layer

```{admonition} Answer
:class: dropdown
**D.** With little data and compute, a frozen feature extractor and a small new head is the cheapest option that
learns the new classes. Training from scratch needs far more than 300 images, aggressive fine-tuning risks overfitting
and destroying the pretrained features, and the old output layer cannot name classes it never learned.
```

### Check your understanding: preprocessing

Try this question before you open the answer. Why should a fine-tuned torchvision ConvNeXt see images normalized with
the ImageNet mean and standard deviation?

- **A.** The values make training converge faster for any network and any dataset
- **B.** The pretrained weights were learned on inputs scaled that way
- **C.** The values are required by PyTorch before it accepts an image tensor
- **D.** The values convert the three color channels to one shared gray scale

```{admonition} Answer
:class: dropdown
**B.** Pretrained weights assume the preprocessing used in training, and torchvision publishes it with each set of
weights. A model trained from scratch can use its own dataset's values, PyTorch accepts tensors of any scale, and
normalization keeps all three channels.
```

## Key takeaways

The points below summarize transfer learning.

- The **source dataset** trains the original model; the **target dataset** defines the new problem. The course's slide
  swaps the two names once.
- Fine-tuning: **copy** the pretrained weights, **replace** the output layer, **train** the new layer and fine-tune the
  rest.
- Options run from **using the model as is**, to **training only the head** (4,614 weights for ConvNeXt-T with six
  classes), to **fine-tuning all** 27.8 million weights, to **training from scratch**.
- Fine-tune with a **small learning rate** and **few epochs**, and prefer **broad source data**; narrow source features
  can transfer worse than raw pixels.
- **Preprocess as the weights expect**: torchvision's ConvNeXt weights use the ImageNet mean and standard deviation,
  which Lab 6 omits.

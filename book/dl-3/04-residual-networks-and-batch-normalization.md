---
title: "Chapter 4: Residual Networks and Batch Normalization"
---

(bk-dl3-resnet)=
# Chapter 4: Residual Networks and Batch Normalization

Deeper networks should be able to learn anything shallower ones can, yet adding layers to a plain network often
makes it worse. This chapter follows the course's ResNet lesson: the degradation problem, the residual block that
fixes it, why gradients flow through residual networks, and **batch normalization**, the other ingredient of modern
deep networks. It also corrects several points in the lesson against the ResNet paper and the PyTorch documentation.

## Why it matters

Residual connections are in almost every deep network trained today, including every transformer layer behind the
foundation models on Amazon Bedrock, and normalization layers sit beside them. Knowing what each does, and what the
evidence says about why, helps you read architectures and debug training that stalls as models get deeper.

## Degradation and the residual block

He and colleagues found that when they added layers to a plain network, accuracy saturated and then fell, and the
*training* error rose too ([He and colleagues, 2016](https://arxiv.org/abs/1512.03385)). They called this
**degradation** and showed it is not overfitting, since the training error itself gets worse. The course's notes say
degradation is believed to be caused by vanishing gradients. The paper argues the opposite: its plain networks were
trained with batch normalization, which keeps forward signals at a healthy variance, and the authors checked that the
backward gradients had healthy norms, so they attribute degradation to an optimization difficulty, not to vanishing
gradients.

Their fix is the **residual block**: instead of learning a mapping $f(x)$ directly, a block outputs
$x + f(x)$ through a **skip connection**, so its layers learn only the change to the input. If the layers' weights
are zero, the block is exactly the identity, so a deeper network can always represent what a shallower one could.
The course explains this with **nested function classes**: each added residual block enlarges the set of functions
the network can express without losing any it had, whereas adding a plain layer can move the set away from the target
function. The gradient also has a direct path: the derivative of $x + f(x)$ is the identity plus the derivative of
$f$, so the signal reaches early layers even when $f$'s own gradient is small.

A **ResNet** repeats such blocks. ResNet-18 starts with a 7 by 7 convolution with stride 2 and max pooling, then has
four stages of two blocks, each with two 3 by 3 convolutions, and ends with global average pooling and one fully
connected layer: 17 convolutional layers and 1 dense layer, or 18 weighted layers. The course says ResNet-18 has 18
convolution layers; the eighteenth is the dense layer. Deeper versions, ResNet-34, 50, 101, and 152, repeat more
blocks, and an ensemble of ResNets won ILSVRC 2015 classification with 3.57 percent top-5 error.

## Batch normalization

**Batch normalization**, from Ioffe and Szegedy, standardizes each feature over the current mini-batch to mean 0 and
standard deviation 1, then applies a learned scale $\gamma$ and shift $\beta$, so the layer can undo the
normalization if that helps ([Ioffe and Szegedy, 2015](https://arxiv.org/abs/1502.03167)). During training it also
keeps running averages of the mean and variance, which it uses at inference instead of batch statistics. These
running averages are computed, not learned by gradient descent, although the course's slide says they are learned.

The original paper motivated batch normalization by reducing **internal covariate shift**, the change in each layer's
input distribution during training, and the course gives the same explanation. Later work found little link between
batch normalization's benefit and internal covariate shift, and showed instead that it makes the loss landscape
smoother, so gradients behave more predictably and larger learning rates work
([Santurkar and colleagues, 2018](https://arxiv.org/abs/1805.11604)). Its noise from batch to batch also acts as a
mild regularizer.

Two details in the course's code need care. Its from-scratch function updates the running mean as
`momentum * moving_mean + (1.0 - momentum) * mean`, so a momentum of 0.9 keeps 90 percent of the old value. PyTorch's
`nn.BatchNorm2d` uses the reverse convention: its default `momentum=0.1` gives the *new* batch a weight of 0.1
([PyTorch BatchNorm2d](https://docs.pytorch.org/docs/main/generated/torch.nn.BatchNorm2d.html)), so passing 0.9 to
PyTorch would make the running statistics follow each batch almost entirely. The slide's code also calls
`torch.grad.is_enabled()`, which does not exist (the function is `torch.is_grad_enabled()`), and defines its residual
layers as `nn.Block`, a class from Apache MXNet's Gluon API; in PyTorch they subclass `nn.Module`, as Lab 4 does.

{ref}`Figure DL3.4 <fig-bk-dl3-resnet>` follows the chapter in six steps. Steps 1 and 2 are degradation and its cause,
steps 3 and 4 are the residual block and gradient flow, step 5 is batch normalization, and step 6 is ResNet-18.

```{figure} ../_static/figures/bk_dl3_resnet.*
:name: fig-bk-dl3-resnet
:alt: Six numbered cards. Step 1, adding layers to a plain network can raise even its training error, which He and colleagues called degradation and showed is not overfitting. Step 2, they also argued it is not vanishing gradients, since their plain networks used batch normalization and had healthy gradient norms, it is an optimization difficulty. Step 3, a residual block outputs x plus f of x, so with zero weights it is the identity and a deeper network can always match a shallower one. Step 4, through 50 tanh layers a plain chain passes a gradient of about 7 times 10 to the minus 15, while residual blocks pass about 1.4. Step 5, batch normalization standardizes each feature over the batch and then applies a learned scale and shift, and PyTorch's momentum 0.1 weights the new batch by 0.1, the reverse of the slide's formula. Step 6, ResNet-18 has 17 convolutional layers and 1 fully connected layer.
:width: 95%
:align: center
:class: anim-fig

Figure DL3.4: Residual networks and batch normalization: making depth safe
```

The snippet below checks that a residual block with zero weights is the identity, multiplies the layer-by-layer
Jacobians of 50 plain and 50 residual tanh layers to measure the gradient that reaches the first layer, normalizes a
batch by hand, applies both momentum conventions, and counts ResNet-18's layers. It uses NumPy only and makes no AWS
calls.

```python
# Why residual blocks make depth safe: a block with zero weights is the identity, and gradients through 50 residual
# blocks keep their size. Batch normalization by hand, the two momentum conventions, and ResNet-18's layer count.
# NumPy only, no AWS calls.
import numpy as np

rng = np.random.default_rng(0)
relu = lambda z: np.maximum(z, 0)
x = rng.normal(size=8)
W0 = np.zeros((8, 8))
print("block with zero weights: plain f(x) = relu(xW) gives", relu(x @ W0)[:3],
      "| residual x + f(x) returns x:", np.allclose(x + relu(x @ W0), x))

depth, width, branch = 50, 32, 0.1                           # residual branches start small
Ws = [rng.normal(scale=0.5 / np.sqrt(width), size=(width, width)) for _ in range(depth)]
J_plain, J_res = np.eye(width), np.eye(width)
h = h_res = rng.normal(size=width)
for W in Ws:                                                 # chain rule, one tanh layer at a time
    z, z_res = h @ W, h_res @ W
    J_plain = J_plain @ (W * (1 - np.tanh(z) ** 2))          # plain: h = tanh(hW)
    J_res = J_res @ (np.eye(width) + branch * W * (1 - np.tanh(z_res) ** 2))   # residual: h = h + 0.1 tanh(hW)
    h, h_res = np.tanh(z), h_res + branch * np.tanh(z_res)
print(f"gradient size reaching layer 1 through {depth} layers: plain {np.linalg.norm(J_plain, 2):.1e}, "
      f"residual {np.linalg.norm(J_res, 2):.2f}")

batch = rng.normal(loc=5.0, scale=3.0, size=(64, 4))       # 64 examples, 4 features, far from zero mean
mean, var = batch.mean(axis=0), batch.var(axis=0)
x_hat = (batch - mean) / np.sqrt(var + 1e-5)
gamma, beta = np.array([1.0, 2.0, 0.5, 1.0]), np.array([0.0, 1.0, 0.0, -1.0])
y = gamma * x_hat + beta                                     # learnable scale and shift
print("batch means", mean.round(2), "-> after normalizing", x_hat.mean(axis=0).round(6) + 0.0,
      "stds", x_hat.std(axis=0).round(3))
print("after scale and shift: means", y.mean(axis=0).round(3) + 0.0, "stds", y.std(axis=0).round(3))

running, new = 0.0, 10.0                                     # running mean before, batch mean now
pytorch = (1 - 0.1) * running + 0.1 * new                    # nn.BatchNorm2d(momentum=0.1)
slide = 0.9 * running + (1 - 0.9) * new                      # the slide's formula with momentum=0.9
mixed = 0.1 * running + (1 - 0.1) * new                      # the slide's formula given PyTorch's 0.1
print(f"running mean after one batch of mean 10: PyTorch {pytorch:.1f} | slide with 0.9 {slide:.1f} | "
      f"slide with 0.1 {mixed:.1f}")

convs = 1 + 4 * 2 * 2                                        # stem, then 4 stages of 2 blocks with 2 convs each
print(f"ResNet-18: {convs} convolutional layers + 1 fully connected = {convs + 1} weighted layers")
```

```text
block with zero weights: plain f(x) = relu(xW) gives [0. 0. 0.] | residual x + f(x) returns x: True
gradient size reaching layer 1 through 50 layers: plain 7.0e-15, residual 1.42
batch means [5.   4.6  5.13 4.88] -> after normalizing [0. 0. 0. 0.] stds [1. 1. 1. 1.]
after scale and shift: means [ 0.  1.  0. -1.] stds [1.  2.  0.5 1. ]
running mean after one batch of mean 10: PyTorch 1.0 | slide with 0.9 1.0 | slide with 0.1 9.0
ResNet-18: 17 convolutional layers + 1 fully connected = 18 weighted layers
```

A plain layer with zero weights outputs zeros, while a residual block with zero weights passes its input through
unchanged. Through 50 tanh layers, the plain chain shrinks the gradient to $7 \times 10^{-15}$, while the residual
version, whose branches start small, keeps it near 1. Batch normalization brings means near 5 to 0 and standard
deviations to 1, and $\gamma$ and $\beta$ then set them to whatever the network learns. The two momentum conventions
agree when one is 1 minus the other, and mixing them moves the running mean to 9 instead of 1.

### Check your understanding: degradation

Try this question before you open the answer. A 56-layer plain network has higher *training* error than a 20-layer
one. What does the ResNet paper conclude?

- **A.** It is overfitting, since the deeper network has more weights than the shallower one
- **B.** It is an optimization difficulty, not overfitting, since the training error is what rose
- **C.** It is vanishing gradients, since batch normalization was not yet in use in these networks
- **D.** It is a limit of depth, since a deeper network cannot represent the shallower one's function

```{admonition} Answer
:class: dropdown
**B.** Overfitting would lower the training error and raise the test error. The networks used batch normalization and
their gradients were healthy, so the paper considers vanishing gradients unlikely. A deeper network can represent the
shallower one by learning identity layers; the trouble is that a plain network finds this hard, which residual blocks
fix.
```

### Check your understanding: the residual block

Try this question before you open the answer. Why does a residual block make adding depth safe?

- **A.** With zero weights the block outputs zero, so the network drops the layers it does not need
- **B.** With zero weights the block passes its input through, so extra depth can do no harm
- **C.** The block halves the weights of each layer, so a deeper network costs no more to train
- **D.** The block removes the activation functions, so gradients never shrink on the way back

```{admonition} Answer
:class: dropdown
**B.** The output is $x + f(x)$, so a block can start as the identity and learn only the change it needs, and the
gradient has a direct path through the skip connection. An output of zero would block the signal, a skip connection
does not save weights, and residual blocks keep their activations.
```

### Check your understanding: batch normalization momentum

Try this question before you open the answer. A tutorial updates its running mean with
`momentum * moving_mean + (1 - momentum) * mean` and `momentum=0.9`. You move the model to `nn.BatchNorm2d`. Which
momentum keeps the same behavior?

- **A.** 0.9
- **B.** 0.1
- **C.** 1.0
- **D.** 0.01

```{admonition} Answer
:class: dropdown
**B.** PyTorch computes `(1 - momentum) * running + momentum * batch`, so its momentum is the weight on the new batch,
and 0.1 matches 0.9 in the other convention. Passing 0.9 makes the running statistics follow each batch, 1.0 keeps
only the last batch, and 0.01 updates ten times more slowly.
```

## Key takeaways

The points below summarize residual networks and batch normalization.

- **Degradation**: deeper plain networks can have higher *training* error; the ResNet paper attributes it to an
  optimization difficulty, **not** overfitting or vanishing gradients.
- A **residual block** outputs $x + f(x)$: zero weights give the identity, function classes nest, and gradients flow
  through the skip connection.
- **ResNet-18** has 17 convolutional layers plus 1 dense layer; a ResNet ensemble won ILSVRC 2015 with 3.57 percent
  top-5 error.
- **Batch normalization** standardizes per batch and applies a learned scale and shift; its benefit is better
  explained by a smoother loss landscape than by internal covariate shift.
- PyTorch's BatchNorm **momentum 0.1** weights the new batch, the reverse of the course's formula; `nn.Block` is
  MXNet, and the grad check is `torch.is_grad_enabled()`.

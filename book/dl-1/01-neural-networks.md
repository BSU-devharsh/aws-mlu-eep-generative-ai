---
title: "Chapter 1: Neural Networks, Layers, and Activations"
---

(bk-dl1-networks)=
# Chapter 1: Neural Networks, Layers, and Activations

A neural network is a model built from many simple units, **neurons**, arranged in **layers**. Each neuron computes a
weighted sum of its inputs and passes it through an **activation function**, and the network learns its weights from
data by **backpropagation**. This chapter starts from models you already know, linear and logistic regression, shows
that each is a one-neuron network, and then builds and trains a network with a hidden layer by hand.

## Why it matters

Every foundation model on Amazon Bedrock is a neural network, and its training follows the steps in this chapter at a
far larger scale: a forward pass, a loss, gradients by backpropagation, and a small step for every weight. Knowing
these steps makes the vocabulary of model cards, fine-tuning jobs, and hyperparameters concrete.

## From machine learning to deep learning

**Deep learning** is machine learning with neural networks of many layers. It sits inside ML, which sits inside AI.
Classical ML on tables relies on features that people engineer, as in {doc}`../ml-2/02-feature-engineering`. Deep
networks learn a **hierarchy of representations** instead: on images, early layers respond to edges, later layers to
parts, and the last layers to whole objects, so much of the feature engineering moves into the model. The course
reviews the classical ideas this builds on: regression and classification, loss functions, gradient descent, and
regularization, all from {doc}`../ml-2/04-optimization-and-regression`.

## A neuron, and regression as a network

An **artificial neuron** has inputs $x_1, \dots, x_n$, a **weight** $w_i$ for each input, a **bias** $b$, and an
activation function $f$. It outputs

$$a = f\left(\sum_i w_i x_i + b\right)$$

With the identity function as $f$, the neuron is linear regression. With the sigmoid, $\sigma(z) = 1/(1 + e^{-z})$,
it is logistic regression, and its output is the probability of class 1. Training sets the weights and bias by
minimizing a **loss function**: the mean squared error for regression and the **cross-entropy**, or log loss, for
classification. A single layer of such neurons is the classic **perceptron** model.

## Hidden layers and activation functions

A single neuron draws a straight boundary. A **multilayer perceptron (MLP)** adds **hidden layers** between the input
and output layers, and every neuron in one layer connects to every neuron in the next, which is why these are also
called fully connected or dense layers. The hidden neurons need a **nonlinear** activation: if every activation were
linear, the whole network would collapse to one linear function, however many layers it had. The common hidden-layer
activations are:

- **sigmoid**, which squashes any input into the range 0 to 1;
- **tanh**, which squashes into -1 to 1 and is symmetric about 0;
- the **rectified linear unit (ReLU)**, $\max(0, z)$, which keeps positive values and sets negative ones to 0.

The course says ReLU has been the most popular choice since about 2022. It has been the default for much longer:
Nair and Hinton used rectified linear units in 2010, Glorot, Bordes, and Bengio showed in 2011 that deep rectifier
networks train well without unsupervised pre-training
([Glorot and colleagues, 2011](https://proceedings.mlr.press/v15/glorot11a.html)), and the 2012 ImageNet winner,
AlexNet, used them because they trained several times faster than tanh units. The **output layer** uses an activation
that fits the task: the sigmoid for binary classification, the **softmax**, which turns $k$ scores into $k$
probabilities that sum to 1, for multiclass classification, and the identity, or ReLU when only non-negative values
make sense, for regression.

## Training: forward pass, loss, and backpropagation

Training moves data through the network in two directions. In the **forward pass**, each layer's outputs become the
next layer's inputs until the output layer produces a prediction. The **loss** compares the prediction with the
label. In the **backward pass**, **backpropagation** applies the chain rule of calculus from the output layer back to
the input layer to get the gradient of the loss for every weight
([Rumelhart, Hinton, and Williams, 1986](https://doi.org/10.1038/323533a0)), and gradient descent moves each weight a
small step against its gradient. One pass of the whole training set forward and back is an **epoch**, and training
runs for many epochs until the model is good enough for the agreed business goal.

The course works one forward pass by hand for a network with two inputs, two sigmoid hidden neurons, and one sigmoid
output. With inputs 0.5 and 0.1, the first hidden neuron receives $0.15 \times 0.5 + 0.25 \times 0.1 = 0.1$ and
outputs $\sigma(0.1) = 0.525$; the second receives 0.13 and outputs 0.532. The output neuron receives
$0.4 \times 0.525 + 0.45 \times 0.532 = 0.45$ and outputs $\sigma(0.45) = 0.61$, so the point is classified as class
1. The slides round the hidden outputs to 0.52 and 0.53 before multiplying and show 0.44 for the output neuron's sum;
the exact value is 0.450, and the output is 0.61 either way. For the weight $w_5$ from the second hidden neuron, the
chain rule with a sigmoid output and cross-entropy loss gives a simple gradient, $(o - y) \times h_2$.

{ref}`Figure DL1.1 <fig-bk-dl1-network>` follows these steps. Step 1 is a single neuron and step 2 the hidden layers.
Step 3 is the course's forward pass, step 4 the loss, step 5 backpropagation and one update, and step 6 the epochs that
repeat them.

```{figure} ../_static/figures/bk_dl1_network.*
:name: fig-bk-dl1-network
:alt: Six numbered cards. Step 1, a neuron applies an activation to a weighted sum plus a bias, and one sigmoid neuron is logistic regression. Step 2, hidden layers with sigmoid, tanh, or ReLU activations learn patterns such as XOR that no line can separate, with sigmoid, softmax, or linear outputs. Step 3, inputs 0.5 and 0.1 give hidden sums 0.1 and 0.13, sigmoid outputs 0.525 and 0.532, and an output of 0.611, class 1. Step 4, for the label 1 the cross-entropy loss is 0.493. Step 5, backpropagation applies the chain rule, the gradient for w5 is minus 0.207 and matches a numerical check, and a step with rate 0.5 moves w5 from 0.45 to 0.554. Step 6, one pass of all data forward and back is an epoch, and XOR is solved after 5,000 epochs with four hidden neurons.
:width: 95%
:align: center
:class: anim-fig

Figure DL1.1: A neural network: forward pass, loss, and backpropagation
```

The snippet below repeats the course's forward pass, computes the gradient for $w_5$ by the chain rule and checks it
numerically, takes one gradient step, and then trains a network with four hidden neurons on XOR, a problem no linear
model can solve. The slides do not list the second hidden neuron's weights, so the snippet uses 0.20 and 0.30, which
give the slide's sum of 0.13. It uses NumPy only and makes no AWS calls.

```python
# The course's 2-2-1 network: one forward pass, the chain-rule gradient for the weight w5, a numerical check,
# and one update. Then a small network learns XOR, which no linear model can. NumPy only, no AWS calls.
import numpy as np

sigmoid = lambda z: 1 / (1 + np.exp(-z))
x, y = np.array([0.5, 0.1]), 1.0
W1 = np.array([[0.15, 0.25],          # weights into h1 (the course's w1 and w2)
               [0.20, 0.30]])         # weights into h2 (chosen so that h2_in = 0.13, as on the slide)
w_out = np.array([0.40, 0.45])        # the course's w4 (from h1) and w5 (from h2)

def forward(W1, w_out):
    h = sigmoid(W1 @ x)
    return h, sigmoid(w_out @ h)

h, o = forward(W1, w_out)
loss = lambda o: -(y * np.log(o) + (1 - y) * np.log(1 - o))          # binary cross-entropy
print(f"h_in {W1 @ x}, h_out {h.round(3)}, o_in {w_out @ h:.3f}, o_out {o:.3f}, loss {loss(o):.4f}")

grad_w5 = (o - y) * h[1]               # chain rule: dL/do_in = o - y for sigmoid with cross-entropy, times do_in/dw5
eps = 1e-6
numeric = (loss(forward(W1, w_out + [0, eps])[1]) - loss(forward(W1, w_out - [0, eps])[1])) / (2 * eps)
print(f"dL/dw5: chain rule {grad_w5:.6f}, finite difference {numeric:.6f}")
print(f"update with learning rate 0.5: w5 {w_out[1]} -> {w_out[1] - 0.5 * grad_w5:.4f}")

# XOR: the output is 1 when exactly one input is 1.
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float); Y = np.array([0, 1, 1, 0], float)
rng = np.random.default_rng(1)
A, a = rng.normal(0, 1, (4, 2)), np.zeros(4)                      # 4 hidden neurons
B, b = rng.normal(0, 1, 4), 0.0
for epoch in range(5000):
    H = np.tanh(X @ A.T + a)                                       # forward pass
    P = sigmoid(H @ B + b)
    d_out = (P - Y) / 4                                            # backward pass, averaged over the 4 rows
    d_hidden = np.outer(d_out, B) * (1 - H ** 2)
    B -= 1.0 * H.T @ d_out; b -= 1.0 * d_out.sum()
    A -= 1.0 * d_hidden.T @ X; a -= 1.0 * d_hidden.sum(axis=0)
print("XOR predictions after 5,000 epochs:", P.round(3), "-> classes", (P > 0.5).astype(int))
```

```text
h_in [0.1  0.13], h_out [0.525 0.532], o_in 0.450, o_out 0.611, loss 0.4934
dL/dw5: chain rule -0.207368, finite difference -0.207368
update with learning rate 0.5: w5 0.45 -> 0.5537
XOR predictions after 5,000 epochs: [0.    0.999 0.999 0.001] -> classes [0 1 1 0]
```

The chain-rule gradient and the finite-difference estimate agree to six decimals, which is how deep learning
libraries test their own backpropagation code. Because the label is 1 and the output only 0.611, the gradient for
$w_5$ is negative, so the update raises $w_5$ to 0.554 and the next output moves toward 1. On XOR, the hidden layer
learns two intermediate features that a straight line can then separate, and the network gets all four cases right.

### Check your understanding: why nonlinear activations

Try this question before you open the answer. A network has three hidden layers, all with the identity activation, and
a sigmoid output. What can it represent?

- **A.** Any continuous function, because three hidden layers are enough for that
- **B.** Only what logistic regression can, because stacked linear layers act as one
- **C.** Any function that is piecewise linear, with one bend for each hidden unit
- **D.** Exclusive or, because the hidden layers can combine two linear boundaries

```{admonition} Answer
:class: dropdown
**B.** Composing linear functions gives a linear function, so the hidden layers add nothing and the model is logistic
regression. Nonlinear activations such as ReLU are what let depth add expressive power, bend the function, or solve
exclusive or.
```

### Check your understanding: choosing the output activation

Try this question before you open the answer. A network classifies product photos into 12 categories, exactly one per
photo. Which output layer fits?

- **A.** Twelve neurons with a sigmoid each, which gives 12 independent probabilities
- **B.** Twelve neurons with a softmax, which gives 12 probabilities that sum to 1
- **C.** Twelve neurons with a ReLU each, which gives 12 scores of zero or more
- **D.** One linear neuron, which gives the number of the category from 1 to 12

```{admonition} Answer
:class: dropdown
**B.** Softmax turns 12 scores into one probability distribution over the 12 mutually exclusive classes. Independent
sigmoids suit photos that can have several labels, ReLU outputs are not probabilities, and one number for the category
imposes a false order on the classes.
```

## Key takeaways

The points below summarize how a neural network is built and trained.

- A **neuron** applies an activation to a weighted sum of its inputs plus a bias; one sigmoid neuron is logistic
  regression, and one identity neuron is linear regression.
- **Hidden layers** with **nonlinear activations**, sigmoid, tanh, or ReLU, let a network learn patterns such as XOR;
  ReLU has been the common default since the early 2010s.
- The **output activation** fits the task: sigmoid for binary, **softmax** for multiclass, identity for regression.
- Training repeats a **forward pass**, a **loss**, and **backpropagation**, the chain rule from output to input, then a
  gradient step for every weight; one pass of all the data is an **epoch**.

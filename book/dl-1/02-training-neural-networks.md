---
title: "Chapter 2: Training Neural Networks"
---

(bk-dl1-training)=
# Chapter 2: Training Neural Networks

Gradient descent can use all the training data for each step, one row, or a small batch of rows, and the choice
changes how fast and how smoothly a network trains. Neural networks also overfit easily, because they have many
weights. This chapter compares the three ways to apply gradient descent and the three regularization methods the
course teaches: early stopping, weight decay, and dropout.

## Why it matters

These are the settings exposed by every training job, including Amazon Bedrock model customization: fine-tuning
Claude 3 Haiku takes `epochCount`, `batchSize`, and `learningRateMultiplier`, with optional early stopping, as
{doc}`../module-1/02-foundation-models-and-llms` shows. A job that trains too long, with
no validation data to stop it, memorizes its examples; knowing why tells you which setting to change.

## Three ways to apply gradient descent

Each gradient descent step uses the gradient of the loss, and the question is over how many rows it is computed. With
the learning rate as in {doc}`../ml-2/04-optimization-and-regression`, there are three options:

- **Full-batch gradient descent** averages the gradient over every training row before each update. The gradient is
  exact and the path is smooth, but each step is slow, the whole dataset must fit in memory, and there is only one
  update per epoch.
- **Stochastic gradient descent (SGD)** updates after every single row. The steps are cheap and frequent, so training
  starts quickly, but each step is noisy and the path zigzags.
- **Mini-batch gradient descent** updates after each small batch of $b$ rows, such as 16 or 256. It balances the two,
  and it is what deep learning libraries do by default; the word SGD in their names usually means mini-batch SGD.

The **batch size** is a hyperparameter. Too small, and the hardware's fast matrix operations sit partly idle; too
large, and the batch may not fit in memory, and many rows in it may carry the same information. Choose a size large
enough to keep the hardware busy without running out of memory.

## Regularization for neural networks

Networks become more prone to overfitting as layers and neurons are added. The course's three main remedies are
early stopping, weight decay, and dropout.

**Early stopping** watches the loss on validation data during training. Training loss keeps falling, but validation
loss falls only until the network starts to learn noise, then rises. Stopping at the lowest validation loss keeps the
model from memorizing the training set; in the course's example, validation loss is lowest before epoch 50 of 500. It
is the same idea as choosing the number of boosting trees in {doc}`../ml-2/06-ensembles`.

**Weight decay** penalizes large weights, which can make the output change sharply for small changes in the input. It
adds the sum of squared weights, times a coefficient, to the loss, the L2 penalty of ridge regression. For plain SGD
this is the same as shrinking every weight by a small factor at each step. For adaptive optimizers such as Adam it is
not: Loshchilov and Hutter showed that L2 regularization and weight decay differ there, and proposed decoupled weight
decay, the AdamW optimizer ([Loshchilov and Hutter, 2019](https://doi.org/10.48550/arXiv.1711.05101)).

**Dropout** randomly switches off units during training, so the network cannot rely on any single unit or on fragile
combinations of them ([Srivastava and colleagues, 2014](https://jmlr.org/papers/v15/srivastava14a.html)). At
validation and test time, the whole network is used. Two conventions exist, and they are easy to confuse. The course,
like the original paper, sets a **retention probability**, such as 0.8, the chance that a unit is kept. PyTorch's
`nn.Dropout(p)` takes the opposite, the probability that a unit is **zeroed**, 0.5 by default, and it scales the kept
outputs by $1/(1-p)$ during training, so that evaluation needs no change and the module simply passes its input
through ([PyTorch documentation](https://docs.pytorch.org/docs/2.16/generated/torch.nn.Dropout.html)). A course
retention probability of 0.8 is therefore `nn.Dropout(p=0.2)`.

{ref}`Figure DL1.2 <fig-bk-dl1-training>` sets out the chapter in six steps. Steps 1 to 3 compare full-batch,
stochastic, and mini-batch gradient descent. Steps 4 to 6 are early stopping, weight decay, and dropout, with the
snippet's results.

```{figure} ../_static/figures/bk_dl1_training.*
:name: fig-bk-dl1-training
:alt: Six numbered cards. Step 1, full-batch gradient descent uses every row for each update, one update per epoch, accurate but slow and memory-hungry. Step 2, stochastic gradient descent updates after every row, 100 updates per epoch on 100 rows, noisy but fast to start. Step 3, mini-batches of 16 rows give 7 updates per epoch and are the usual choice. Step 4, early stopping stops when validation loss stops improving, after 42 epochs instead of 2,882, with test accuracy 0.875 against 0.850, while the unchecked network reaches 1.000 on training data. Step 5, weight decay with alpha 0.1 gives test accuracy 0.881, and with Adam decoupled decay as in AdamW differs from an L2 penalty. Step 6, dropout zeroes each unit with probability p and scales survivors by 1 over 1 minus p, so evaluation uses the full network unchanged.
:width: 95%
:align: center
:class: anim-fig

Figure DL1.2: Training a network: batch size, and three ways to stop overfitting
```

The snippet below counts updates per epoch for the three kinds of gradient descent, trains a network with two
hidden layers of 256 units on only 100 noisy two-moons points three ways, and checks that inverted dropout keeps the
average activation the same. It uses scikit-learn's `MLPClassifier` and NumPy, ran on scikit-learn 1.10.0 in about a
minute on a laptop CPU, and makes no AWS calls.

```python
# Batch size, early stopping, weight decay, and inverted dropout on a small two-moons problem.
# scikit-learn's MLPClassifier and NumPy, no AWS calls.
import warnings
import numpy as np
from sklearn.datasets import make_moons
from sklearn.exceptions import ConvergenceWarning
from sklearn.neural_network import MLPClassifier

X, y = make_moons(n_samples=2100, noise=0.35, random_state=0)
X_tr, y_tr, X_te, y_te = X[:100], y[:100], X[100:], y[100:]          # only 100 training rows: easy to overfit

for name, size in [("full batch", 100), ("mini-batch of 16", 16), ("stochastic, 1 row", 1)]:
    print(f"{name:18s} updates per epoch: {int(np.ceil(100 / size))}")

settings = {"no regularization": dict(alpha=0.0, n_iter_no_change=300),
            "weight decay (L2)": dict(alpha=0.1, n_iter_no_change=300),
            "early stopping": dict(alpha=0.0, early_stopping=True, validation_fraction=0.2, n_iter_no_change=30)}
with warnings.catch_warnings():
    warnings.simplefilter("ignore", ConvergenceWarning)
    for name, kw in settings.items():
        m = MLPClassifier(hidden_layer_sizes=(256, 256), max_iter=3000, batch_size=16, learning_rate_init=0.003,
                          tol=1e-7, random_state=0, **kw)
        m.fit(X_tr, y_tr)
        print(f"{name:18s} epochs {m.n_iter_:4d}  train {m.score(X_tr, y_tr):.3f}  test {m.score(X_te, y_te):.3f}")

# Inverted dropout, as PyTorch's nn.Dropout(p) applies it: zero each unit with probability p in training and
# scale the survivors by 1 / (1 - p), so evaluation needs no change.
rng = np.random.default_rng(0)
activations, p = rng.uniform(0, 2, 100_000), 0.2
mask = rng.random(activations.size) >= p
train_out = activations * mask / (1 - p)
print(f"dropout p={p}: share kept {mask.mean():.3f}, mean in training {train_out.mean():.3f}, "
      f"mean in evaluation {activations.mean():.3f}")
```

```text
full batch         updates per epoch: 1
mini-batch of 16   updates per epoch: 7
stochastic, 1 row  updates per epoch: 100
no regularization  epochs 2882  train 1.000  test 0.850
weight decay (L2)  epochs  505  train 0.880  test 0.881
early stopping     epochs   42  train 0.890  test 0.875
dropout p=0.2: share kept 0.801, mean in training 1.000, mean in evaluation 0.999
```

Left alone for 2,882 epochs, the network memorizes its 100 training points, 1.000 accuracy, and scores 0.850 on
2,000 new points. Weight decay keeps the weights small and gives up training accuracy, 0.880, for the best test
score, 0.881. Early stopping, holding out a fifth of the training rows, stops after 42 epochs at 0.875 on the test
set. Dropout itself is not available in `MLPClassifier`, so the last lines check its arithmetic: scaling the 80
percent of units that survive by $1/0.8$ keeps the mean activation at 1.000, the same as with the full network.

### Check your understanding: batch size

Try this question before you open the answer. A training set has 10,000 rows and the batch size is 50. How many weight
updates happen in one epoch?

- **A.** 50
- **B.** 500
- **C.** 200
- **D.** 10,000

```{admonition} Answer
:class: dropdown
**C.** There is one update per batch, and $10{,}000 / 50 = 200$ batches. The batch size itself is not the number of
updates, and 10,000 updates would need one row per update, which is stochastic gradient descent.
```

### Check your understanding: dropout conventions

Try this question before you open the answer. A hidden layer should keep each unit with probability 0.8 during
training. Which PyTorch code does that?

- **A.** `nn.Dropout(p=0.8)` during training, with dropout switched off by `model.eval()`
- **B.** `nn.Dropout(p=0.8)` during training, with `nn.Dropout(p=0.2)` during evaluation
- **C.** `nn.Dropout(p=0.2)` during training, with all weights scaled by 0.8 at evaluation
- **D.** `nn.Dropout(p=0.2)` during training, with dropout switched off by `model.eval()`

```{admonition} Answer
:class: dropdown
**D.** Keeping 80 percent of units means zeroing 20 percent, and PyTorch's `p` is the probability of zeroing a unit,
so `p=0.8` would drop most of the layer. Dropout is turned off at evaluation by `model.eval()`, and PyTorch's inverted
dropout already scales during training, so no weight rescaling is needed.
```

### Check your understanding: early stopping

Try this question before you open the answer. Training loss falls steadily for 300 epochs, while validation loss is
lowest at epoch 40 and rises after it. Which model should you keep?

- **A.** The model at epoch 300, where the training loss is lowest
- **B.** The model at epoch 170, halfway between the two minima
- **C.** The average of the weights from epoch 40 to epoch 300
- **D.** The model at epoch 40, where the validation loss is lowest

```{admonition} Answer
:class: dropdown
**D.** Rising validation loss with falling training loss is overfitting, so the best generalizing model is the one
with the lowest validation loss. Every epoch after 40 fits more noise, so a later model, or an average over later
models, gives that advantage away.
```

## Key takeaways

The points below summarize how neural networks are trained and regularized.

- **Full-batch** gradient descent makes one exact, slow update per epoch; **stochastic** gradient descent updates after
  every row; **mini-batch** gradient descent, the usual choice, updates after each batch, with the batch size as a
  hyperparameter.
- **Early stopping** keeps the model with the lowest validation loss.
- **Weight decay** penalizes large weights; for Adam, use decoupled weight decay, **AdamW**, which differs from an L2
  penalty.
- **Dropout** switches off units only during training; PyTorch's `p` is the probability of **zeroing** a unit, the
  opposite of the course's retention probability.

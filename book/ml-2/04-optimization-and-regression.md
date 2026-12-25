---
title: "Chapter 4: Optimization, Regression, and Regularization"
---

(bk-ml2-regression)=
# Chapter 4: Optimization, Regression, and Regularization

Every model in this module makes errors, and training is the search for the weights that make them small. This
chapter turns that search into a method, gradient descent, and uses it to fit the regression family: linear
regression for numbers, logistic regression for classes, and regularized versions of both that trade a little fit for
a simpler, steadier model.

## Why it matters

Gradient descent is how almost every modern model is trained, from a two-weight regression to a foundation model with
billions of weights. Regression models are also the strong, interpretable baselines that a Bedrock application should
beat before its extra cost is justified, and logistic regression is the usual classifier placed on top of text
embeddings.

## Training as optimization

A model takes features and produces predictions, and the difference between the predictions and the targets is the
**error**. The error depends on the model's parameters, its weights, collected in a vector $\mathbf{w}$, so the error
is a function $f(\mathbf{w})$. The best model is the one with the lowest error, which makes training an
**optimization** problem: find the $\mathbf{w}$ that minimizes $f$.

The course uses a one-weight example, $f(w) = 0.6w^2$, the shape a sum of squared errors takes. Its **gradient**, the
rate of change, is $f'(w) = 1.2w$: 2.4 at $w = 2$, 4.8 at $w = 4$, -3.6 at $w = -3$, and 0 at the minimum, $w = 0$.
The sign of the gradient shows the direction in which the error rises, and its size shrinks near the minimum. With
many weights, the gradient is a vector of these slopes, one per weight, and it points uphill.

## Gradient descent

**Gradient descent** moves the weights a step against the gradient, again and again:

$$\mathbf{w}_\text{new} = \mathbf{w}_\text{current} - \eta \, \nabla f(\mathbf{w}_\text{current})$$

The **learning rate** $\eta$, also called the step size, controls how far each step goes. From $w = 4$ with
$\eta = 0.8$, the steps reach 0.16 and then 0.01. With $\eta = 0.1$, the weight still sits at 1.11 after ten steps,
and with $\eta = 1.7$ every step overshoots the minimum and the weight grows to 5.92 instead. Real error surfaces add
two problems. They can have **local minima**, low points that are not the lowest, and a large step can jump from one
basin to another, for better or worse. And with more than two weights they cannot be drawn, so you rely on the
mathematics rather than a picture. The learning rate is therefore a **hyperparameter**, chosen on validation data.

{ref}`Figure ML2.4 <fig-bk-ml2-gradient-descent>` follows the method in six steps. Step 1 writes the error as a
function of the weights. Step 2 reads the gradient. Step 3 steps against it. Step 4 shows what too small and too
large a learning rate do. Step 5 fits linear and logistic regression with the same steps, and step 6 adds a penalty
for regularization.

```{figure} ../_static/figures/bk_ml2_gradient_descent.*
:name: fig-bk-ml2-gradient-descent
:alt: Six numbered cards. Step 1, training is optimization of an error that depends on the weights, here f of w equals 0.6 w squared. Step 2, the gradient is 1.2 w, so 2.4 at w equals 2, 4.8 at 4, minus 3.6 at minus 3, and 0 at the minimum. Step 3, each step sets w to w minus the learning rate times the gradient, and with rate 0.8 w goes from 4 to 0.16 to 0.01. Step 4, rate 0.1 leaves w at 1.11 after 10 steps, rate 1.7 overshoots to 5.92, and local minima make the rate a hyperparameter. Step 5, gradient descent on the mean squared error finds the least-squares line 52.07 plus 149.02 x, and logistic regression minimizes the log loss of a sigmoid output. Step 6, regularization adds alpha times a penalty, L2 in ridge, L1 in the lasso, and both in the elastic net, after scaling the features; scikit-learn 1.10 logistic regression takes alpha, with C deprecated.
:width: 95%
:align: center
:class: anim-fig

Figure ML2.4: Gradient descent: following the slope of the error down to a good model
```

## Linear regression

**Linear regression** assumes the target is a linear combination of the features. With one feature, such as a
house's living area, the model is a line, $\hat{y} = w_0 + w_1 x$, where $w_0$ is the intercept and $w_1$ the slope:
every extra square foot adds $w_1$ dollars to the predicted price. With several features it is **multiple linear
regression**, $\hat{y} = w_0 + w_1 x_1 + \dots + w_q x_q$, and each weight is the change in the prediction when its
feature grows by one unit and the others stay fixed.

The best weights make the predictions as close as possible to the targets. The errors are the vertical distances from
each point to the line, and squaring them keeps positive and negative errors from cancelling. The standard measure is
the **mean squared error**, $\text{MSE} = \frac{1}{n}\sum_{i=1}^{n} (y_i - \hat{y}_i)^2$ (the slides start the sum at
$i = 0$, one term too many). Two methods minimize it: gradient descent, as above, and the direct least-squares
solution that scikit-learn's `LinearRegression` computes. On the chapter's housing data both give the same line,
$52.07 + 149.02x$.

## Logistic regression

A classification target is a class, such as sold or not sold, while a regression output can be any real number.
**Logistic regression** links the two with the **sigmoid** or logistic function, $\sigma(z) = 1 / (1 + e^{-z})$, which
maps the linear combination $z = w_0 + w_1 x_1 + \dots$ to a number between 0 and 1, read as the probability of class
1. A threshold, 0.5 by default, turns the probability into a class. The loss is the **log loss**, or binary
cross-entropy, $-\frac{1}{n}\sum_i [y_i \log p_i + (1 - y_i)\log(1 - p_i)]$, which is small when the model gives the
true class a high probability and grows without limit as a confident prediction turns out wrong. Gradient descent
minimizes it the same way. The weights no longer act linearly on the output: each one changes the log-odds,
$\log\frac{p}{1-p}$, linearly.

Both models extend to curved relationships by adding features built from the existing ones, such as squares or
products of two features. Their strengths and weaknesses follow from their simplicity. They are interpretable, fast,
and reliable baselines, and the building blocks of neural networks. They also assume a form for the data, react to
outliers, underfit curved data, and overfit when too many such extra features are added.

## Regularization

An **underfit** model is too simple: it misses the pattern and does poorly on training and validation data alike. An
**overfit** model is too complex: it learns the noise of the training data and does poorly on new data. In a
regression, complexity shows in the weights, many and large in an overfit model, few or small in an underfit one.
**Regularization** finds a compromise by adding a penalty on the size of the weights to the error:

$$\text{minimize } \; C(\mathbf{w}) + \alpha \, P(\mathbf{w})$$

The **regularization strength** $\alpha$ sets the balance. At $\alpha = 0$ there is no penalty and the model chases the
best fit; a very large $\alpha$ forces a simple, probably underfit model. Like the learning rate, $\alpha$ is a
hyperparameter chosen on validation data or with k-fold cross-validation. **Ridge** regression uses the L2 penalty,
the sum of squared weights, which shrinks every weight toward 0 without reaching it. The **lasso** uses the L1
penalty, the sum of absolute weights, which drives some weights exactly to 0 and so selects features. The **elastic
net** mixes the two. Penalties depend on the scale of each feature, so scale the features first, as in
{doc}`02-feature-engineering`.

## The regression family in scikit-learn

The slides list the scikit-learn classes with two parameter names that no longer work.
{ref}`Table ML2.4 <tbl-ml2-sklearn-linear>` gives the current calls; the cross-validated classes take a list of
strengths, `alphas`, and pick the best on internal folds.

```{list-table} Table ML2.4: Linear models in scikit-learn 1.10
:header-rows: 1
:widths: 30 36 34
:name: tbl-ml2-sklearn-linear

* - Model
  - Current call
  - Notes
* - Least squares
  - `LinearRegression()`
  - No penalty; unstable when features are highly correlated
* - Ridge (L2)
  - `Ridge(alpha=1.0)`, `RidgeCV(alphas=(0.1, 1.0, 10.0))`
  - The slide's `RidgeCV(alpha=1.0, cv=5)` fails: the argument is `alphas`
* - Lasso (L1)
  - `Lasso(alpha=1.0)`, `LassoCV(cv=5)`
  - `LassoCV` tries 100 strengths by default through `alphas`
* - Elastic net
  - `ElasticNet(alpha=1.0, l1_ratio=0.5)`, `ElasticNetCV(cv=5)`
  - `l1_ratio` mixes L1 and L2
* - Logistic regression
  - `LogisticRegression(alpha=1.0, l1_ratio=0.0)`, `LogisticRegressionCV(alphas=10, cv=5)`
  - No `penalty` parameter; `C` deprecated, with `alpha = 1 / C`
```

The logistic regression change is new. scikit-learn 1.10, released in December 2026, replaced `C`, the inverse of the
regularization strength, with `alpha`, matching `Ridge` and `Lasso`, and will remove `C` in version 1.14; the penalty
type is set by `l1_ratio`, 0 for L2 and 1 for L1, and `LogisticRegression` no longer has a `penalty` parameter
([scikit-learn documentation](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html)).
`LogisticRegressionCV` likewise takes `alphas` instead of `Cs`, so an explicit grid must be inverted
([release highlights](https://scikit-learn.org/stable/auto_examples/release_highlights/plot_release_highlights_1_10_0.html)).
The slide calls `LogisticRegression(penalty='l2', C=1.0, l1_ratio=None)` and the lab's
`LogisticRegression(solver="liblinear", penalty="l1", C=0.001)` raise a `TypeError` on 1.10; the equivalents are
`LogisticRegression()` and `LogisticRegression(alpha=1000, l1_ratio=1.0)`, and the `liblinear` solver is deprecated
for removal in 1.12.

{ref}`Table ML2.5 <tbl-p-regression>` lists the regression family, from least squares through the penalized fits to logistic regression, with what each fits, its penalty, and when to reach for it.

```{list-table} Table ML2.5: The regression family
:header-rows: 1
:widths: 18 34 24 24
:name: tbl-p-regression

* - Model
  - What it fits
  - Penalty
  - Reach for it when
* - Simple and multiple linear regression
  - A line, or a plane over several features, by least squares
  - None
  - Features are few and not strongly correlated
* - Polynomial regression
  - Powers of a feature as extra columns; still linear in its coefficients
  - None, or a ridge penalty against overfitting
  - The relationship curves smoothly
* - Ridge
  - A linear model whose coefficients shrink toward zero
  - L2, the sum of squared coefficients ([Hoerl and Kennard, 1970](https://www.jstor.org/stable/1267351))
  - Features are correlated and all may matter
* - Lasso
  - A linear model that sets some coefficients exactly to zero
  - L1, the sum of absolute coefficients ([Tibshirani, 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x))
  - You want a short list of features
* - Elastic net
  - A linear model that zeroes noise and keeps correlated features together
  - A mix of L1 and L2 ([Zou and Hastie, 2005](https://doi.org/10.1111/j.1467-9868.2005.00503.x))
  - Features come in correlated groups
* - Logistic regression
  - The log-odds of a yes-or-no outcome as a linear function; outputs a probability
  - L2 by default; L1 or elastic net through `l1_ratio`
  - The target is a class, so it is a classifier ([Cox, 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00292.x))
```

{ref}`Figure ML2.5 <fig-bk-regression-map>` puts the family to work on synthetic incident data in four
panels. Step 1, a simple regression of incident cost on records exposed has slope 6.05 and R squared 0.57, and a
multiple regression on 8 features reaches 0.94. Step 2 plots the coefficients of the 8 features under least squares,
ridge, lasso, and elastic net: ridge splits two near-duplicate features evenly, lasso keeps one and zeroes five, and
elastic net keeps both and zeroes three. Step 3 fits 20 points: a degree-2 polynomial follows the true curve, while
degree 9 swings between the points. Step 4 shows that logistic regression keeps probabilities between 0 and 1, and
that 8 poisoned points drag a least-squares slope from 2.93 to 0.58 while TRIM recovers 2.93.


```{figure} ../_static/figures/bk_regression_map.*
:name: fig-bk-regression-map
:alt: Four panels on synthetic incident data. Step 1, a simple regression of incident cost on records exposed has slope 6.05 and R squared 0.57, and a multiple regression on 8 features reaches 0.94. Step 2, circles show the coefficients of 8 features under least squares, ridge, lasso, and elastic net, where ridge splits two near-duplicate features evenly, lasso keeps one and zeroes five, and elastic net keeps both and zeroes 3. Step 3, on 20 points a degree-2 polynomial follows the true curve while degree 9 swings between the points. Step 4, logistic regression keeps probabilities between 0 and 1, and 8 poisoned points drag a least-squares slope from 2.93 to 0.58 while TRIM recovers 2.93
:width: 95%
:align: center
:class: anim-fig


Figure ML2.5: Regression models at a glance: least squares, penalties, polynomials, and logistic regression
```

## Gradient descent in one run

The snippet below runs gradient descent three times: on the course's error function with three learning rates, on a
linear regression of house prices, where it reaches the least-squares answer, and on a logistic regression of whether
a house sells above 300 thousand dollars. It uses NumPy only and makes no AWS calls.

```python
# Gradient descent on the course's error function f(w) = 0.6 w^2, then on a linear regression
# and a logistic regression. NumPy only, no AWS calls.
import numpy as np

grad = lambda w: 1.2 * w                              # derivative of 0.6 w^2
for lr in (0.1, 0.8, 1.7):
    w, path = 4.0, [4.0]
    for _ in range(10):
        w = w - lr * grad(w)                          # step against the gradient
        path.append(w)
    print(f"learning rate {lr}: w after 1, 2, 10 steps = {path[1]:.2f}, {path[2]:.2f}, {path[10]:.2f}")

rng = np.random.default_rng(3)
x = rng.uniform(0, 3, 200)                            # living area in thousands of square feet
y = 50 + 150 * x + rng.normal(0, 20, 200)             # price in thousands of dollars
X = np.column_stack([np.ones_like(x), x])             # a bias column for w0
w = np.zeros(2)
for step in range(2000):
    error = X @ w - y
    w -= 0.1 * (2 / len(y)) * X.T @ error             # gradient of the mean squared error
print("gradient descent w0, w1:", w.round(2), "| least squares:", np.linalg.lstsq(X, y, rcond=None)[0].round(2))

label = (y > 300).astype(float)                        # did the house sell above 300 thousand?
sigmoid = lambda z: 1 / (1 + np.exp(-z))
log_loss = lambda p: -np.mean(label * np.log(p) + (1 - label) * np.log(1 - p))
v = np.zeros(2)
for step in range(5000):
    p = sigmoid(X @ v)
    v -= 0.5 * X.T @ (p - label) / len(y)            # gradient of the log loss
print(f"logistic weights {v.round(2)}, log loss {log_loss(sigmoid(X @ v)):.3f}, "
      f"P(above 300 | 1,500 sq ft) = {sigmoid(v @ [1, 1.5]):.2f}")
```

```text
learning rate 0.1: w after 1, 2, 10 steps = 3.52, 3.10, 1.11
learning rate 0.8: w after 1, 2, 10 steps = 0.16, 0.01, 0.00
learning rate 1.7: w after 1, 2, 10 steps = -4.16, 4.33, 5.92
gradient descent w0, w1: [ 52.07 149.02] | least squares: [ 52.07 149.02]
logistic weights [-13.84   8.61], log loss 0.127, P(above 300 | 1,500 sq ft) = 0.28
```

A learning rate of 0.8 reaches the minimum in a few steps, 0.1 crawls, and 1.7 overshoots further on every step.
Two thousand gradient steps on the mean squared error land on exactly the least-squares weights, an intercept of
52.07 and 149.02 per thousand square feet, close to the 50 and 150 that generated the data. The logistic model's
probability that a 1,500-square-foot house sells above 300 thousand is 0.28, which fits a predicted price near 275
thousand.

## Penalties compared on incident data

The snippet fits each model with scikit-learn on synthetic data: incident cost from two near-duplicate features, days to detect and days to contain, plus four columns of noise. Penalties depend on scale, so the features are standardized first.

```python
import numpy as np
from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, LogisticRegression, Ridge
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(11)
n = 200
detect = rng.normal(size=n)                        # days to detect an incident
contain = detect + rng.normal(0, 0.1, n)           # days to contain it: nearly a copy
X = np.column_stack([detect, contain, rng.normal(size=(n, 4))])   # plus 4 columns of noise
y = 2 * detect + 2 * contain + rng.normal(0, 1, n)                # incident cost
X = StandardScaler().fit_transform(X)

for model in (LinearRegression(), Ridge(alpha=100), Lasso(alpha=0.3), ElasticNet(alpha=0.3, l1_ratio=0.5)):
    coef = model.fit(X, y).coef_
    print(f"{type(model).__name__:<17}", " ".join(f"{c:6.2f}" for c in coef + 0.0),
          " zeros:", int((coef == 0).sum()))

clf = LogisticRegression().fit(X, (y > 0).astype(int))   # a classifier: is the cost above average?
p = clf.predict_proba(X)[:, 1]
print(f"LogisticRegression accuracy {clf.score(X, y > 0):.1%}; every probability strictly between 0 and 1: "
      f"{bool(((p > 0) & (p < 1)).all())}")
```

```text
LinearRegression    1.68   2.06  -0.06  -0.04   0.02   0.07  zeros: 0
Ridge               1.48   1.49   0.02  -0.05   0.09   0.03  zeros: 0
Lasso               1.42   2.02   0.00   0.00   0.00   0.00  zeros: 4
ElasticNet          1.66   1.68   0.00   0.00   0.00   0.00  zeros: 4
LogisticRegression accuracy 93.5%; every probability strictly between 0 and 1: True
```

Least squares gives the near-duplicates 1.68 and 2.06 although both truly carry 2, and it gives small nonzero weights to every noise column. Ridge splits the pair evenly, 1.48 and 1.49, shrinks everything, and zeroes nothing. The lasso zeroes all four noise columns but splits the pair unevenly, 1.42 and 2.02; on other data it drops one of them entirely, as the companion textbook's example shows. The elastic net zeroes the noise and keeps the pair together, 1.66 and 1.68, the grouping effect that Zou and Hastie describe. Logistic regression answers a different question, whether a cost is above average, and its outputs are probabilities that never reach 0 or 1. The same model is a cheap, strong classifier on top of Titan text embeddings, which is the head that organizations federate in {doc}`../module-2/04-improving-security-and-safety`.

```{admonition} Common mistakes in regression diagrams
:class: warning
Ridge regression drawn as a wavy curve is wrong: the L2 penalty shrinks the coefficients of a linear model and leaves it linear. Multiple regression drawn as one line through two-dimensional points is misleading, because the fit is a plane or hyperplane over several features. Listing logistic and non-linear regression as kinds of linear regression mixes categories: logistic regression is a linear classifier on the log-odds scale, and non-linear regression puts its parameters inside a non-linear function, while polynomial regression stays linear in its coefficients. And the lasso does not shrink every coefficient to zero; it shrinks all of them and sets only some exactly to zero.
```

Regression models are attack targets too. The first version of the Exploit Prediction Scoring System was a logistic regression ([Jacobs and colleagues](https://doi.org/10.1145/3436242)), and [Jagielski and colleagues](https://doi.org/10.1109/SP.2018.00057) showed that a few crafted training points can steer least squares, ridge, lasso, and elastic net models, and proposed TRIM, which refits on the points with the smallest residuals. The companion textbook demonstrates the attack and the defense ([Regression Models: Least Squares, Penalties, and Logistic Regression](https://book.com.puter.tips/chapters/17_emerging/chapter17.html#regression-models-least-squares-penalties-and-logistic-regression)).

### Check your understanding: the learning rate

Try this question before you open the answer. Gradient descent on a training loss makes the loss jump up and down and
grow over the iterations instead of falling. What is the most likely fix?

- **A.** Decrease the learning rate
- **B.** Increase the learning rate
- **C.** Increase the number of iterations
- **D.** Remove the bias term

```{admonition} Answer
:class: dropdown
**A.** A loss that oscillates and grows is the sign of steps that overshoot the minimum; a smaller rate takes smaller
steps. A larger rate makes the overshoot worse, more iterations let the loss grow further, and the bias term does not
cause divergence.
```

### Check your understanding: correlated features

Try this question before you open the answer. Two features are near-duplicates and four are noise. Which linear model
tends to set the noise weights to zero and still give both duplicates similar weights?

- **A.** Least squares, with neither the L1 nor the L2 penalty
- **B.** Ridge regression, with only the L2 penalty
- **C.** Lasso regression, with only the L1 penalty
- **D.** Elastic net, with both the L1 and the L2 penalty

```{admonition} Answer
:class: dropdown
**D.** The L1 part zeroes the noise, and the L2 part spreads weight evenly over correlated features. Least squares
keeps small weights on the noise and splits the pair unevenly, ridge splits the pair evenly but zeroes nothing, and
the lasso zeroes the noise but tends to favor one of the pair.
```

### Check your understanding: logistic regression

Try this question before you open the answer. Why is logistic regression called regression but used as a classifier?

- **A.** It fits a linear model to the log-odds, and a threshold on the probability gives the class
- **B.** It fits a straight line to labels of 0 and 1, and rounding the prediction gives the class
- **C.** It fits a curve whose parameters are not linear, and the curve's peak gives the class
- **D.** It fits one mean value for each class, and the distance to the nearest mean gives the class

```{admonition} Answer
:class: dropdown
**A.** The model is linear on the log-odds scale, and the logistic function turns that into a probability between 0
and 1. A straight line on 0 and 1 labels is least squares, which can predict values outside that range. The logistic
curve has no peak, and comparing distances to class means describes a nearest-centroid classifier.
```

## Key takeaways

The points below summarize how regression models are trained and regularized.

- Training is **optimization**: find the weights that minimize the error. **Gradient descent** steps against the
  gradient, $\mathbf{w} \leftarrow \mathbf{w} - \eta \nabla f(\mathbf{w})$, with a **learning rate** tuned as a
  hyperparameter; too small crawls and too large overshoots.
- **Linear regression** predicts a number as a weighted sum of features and minimizes the **mean squared error**;
  gradient descent and least squares reach the same weights.
- **Logistic regression** passes the weighted sum through the **sigmoid** to get a probability and minimizes the
  **log loss**; it is a classifier that is linear on the log-odds scale.
- **Regularization** adds $\alpha$ times a penalty: **ridge** (L2) shrinks all weights, the **lasso** (L1) zeroes
  some, and the **elastic net** mixes both. Scale features first, and choose $\alpha$ on validation data.
- In scikit-learn 1.10, write `LogisticRegression(alpha=..., l1_ratio=...)`: `C` is deprecated and `penalty` is gone,
  and the cross-validated classes take `alphas`.

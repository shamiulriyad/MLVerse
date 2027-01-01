---
title: Ensemble Learning
description: "Ensemble learning from first principles: why many models beat one, then bagging, random forest, boosting, AdaBoost, XGBoost, CatBoost and stacking, each with its theory and a small example worked by hand."
---

# Ensemble Learning: Many Models, One Better Answer

<div class="mv-page-intro" markdown>
An ensemble trains **several models** and combines their answers into **one**.
This page explains why that works, and then covers seven methods: **bagging,
random forest, boosting, AdaBoost, XGBoost, CatBoost and stacking**. Each one has
its idea, its key formula and a small example worked by hand.
</div>

<div class="mv-player mv-player--video mv-lesson-video">
  <a class="mv-player__screen" href="https://www.youtube.com/watch?v=wYjyRlrMVC4" target="_blank" rel="noopener"
     data-mv-video="wYjyRlrMVC4" data-mv-title="Ensemble Learning Explained: Bagging, Random Forest, AdaBoost, XGBoost, CatBoost, Stacking | MLVerse"
     aria-label="Play the video lesson: Ensemble Learning, Many Models, One Better Answer (YouTube)">
    <img class="mv-player__thumb" src="../../assets/images/video-ensemble-learning.jpg" alt="" width="1280" height="720" decoding="async">
    <svg class="mv-player__play" viewBox="0 0 64 64" width="64" height="64" aria-hidden="true" focusable="false">
      <circle cx="32" cy="32" r="27" stroke="currentColor" stroke-width="1.5"/>
      <path d="M26 21.5 L44 32 L26 42.5 Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
    </svg>
  </a>
  <div class="mv-player__bar mv-player__bar--video">
    <span class="mv-player__kicker">Module 05 · Video lesson</span>
    <span class="mv-player__title">Ensemble Learning: Many Models, One Better Answer</span>
    <a class="mv-player__channel" href="https://www.youtube.com/@shamiulriyaddev" target="_blank" rel="noopener">
      MLVerse on YouTube
      <span class="mv-player__handle">@shamiulriyaddev</span>
    </a>
  </div>
</div>

!!! info "Theory only"
    This page covers concepts, formulas and calculations. There is no code here;
    an implementation can build on these ideas later.

<div class="grid cards" markdown>

-   :material-notebook-outline: __Notes__

    ---

    This page, plus a one-page
    [quick reference](https://github.com/shamiulriyad/MLVerse/blob/main/notes/machine-learning/ensemble-learning.md)
    in the repository.

-   :material-play-circle-outline: __Video lesson__

    ---

    [Watch on YouTube](https://youtu.be/wYjyRlrMVC4): the full lesson, 20 minutes,
    with English subtitles.

-   :material-school-outline: __Helpful first__

    ---

    The idea of a **decision tree**: a model that asks yes/no questions about the
    features. Everything else is explained here.

</div>

## Learning objectives

By the end of this page you should be able to:

1. Explain why a group of models can beat every one of its members, and when it cannot.
2. Tell the three families apart: **bagging**, **boosting** and **stacking**.
3. Work through a small example of each method by hand.
4. Explain what each method adds to the one before it.
5. Choose a sensible first method for a new problem.

## What is ensemble learning?

Three models answer the same three questions. Each one gets one question wrong,
but in a different place:

| | Question 1 | Question 2 | Question 3 |
| --- | :---: | :---: | :---: |
| Model A | ✗ | ✓ | ✓ |
| Model B | ✓ | ✗ | ✓ |
| Model C | ✓ | ✓ | ✗ |
| **Vote** | **✓** | **✓** | **✓** |

The vote is right every time. **Ensemble learning** means training several models
and combining their answers: a **vote** for classes, an **average** for numbers.

- A **base learner** is one member of the ensemble.
- A **weak learner** is only a little better than guessing. Many weak learners,
  combined well, can build one **strong learner**.

### The data for the examples

Six students studied for one to six hours. Did they pass?

| Student | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Hours studied | 1 | 2 | 3 | 4 | 5 | 6 |
| Result | Fail | Fail | **Pass** | Fail | **Pass** | **Pass** |

Try one simple rule: "pass, if hours are above a cut". A cut at 2.5 gets student 4
wrong. A cut at 4.5 gets student 3 wrong. **No single cut gets all six right**, so
one simple model is not enough. A tree with a single question like this is called a
**decision stump**.

## Why does it work?

### The arithmetic of voting

*Purpose: calculate how often a majority is right.*

Three models are each right 70% of the time, and their mistakes are independent.
The majority is right when all three are right, or exactly two are:

$$
0.7^3 + 3 \times 0.7^2 \times 0.3 = 0.343 + 0.441 = 0.784
$$

So the vote is right **78.4%** of the time, better than any member. With more
independent models, it keeps growing:

| Models | 1 | 3 | 5 | 11 | 21 | 51 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Majority is right | 70.0% | 78.4% | 83.7% | 92.2% | 97.4% | 99.9% |

This is known as **Condorcet's jury theorem**.

### Two conditions

1. **Every model must be better than guessing.** Three models that are right only
   40% of the time vote their way down to 35.2%.
2. **Their mistakes must be different.** A hundred copies of one model are worth
   exactly one model.

Real models are never fully independent, because they learn from the same data. So
every method on this page answers the same question: *how do we get models that are
good, and different?*

### Bias and variance

| Problem | Meaning | Typical example | Family that helps |
| --- | --- | --- | --- |
| **High bias** | Too simple: misses the pattern in the same way every time | A very short tree | Boosting |
| **High variance** | Too nervous: new training data, new answer | A very deep tree | Bagging |

## Three families

```mermaid
flowchart LR
    E["Ensemble learning"] --> B["Bagging<br>in parallel"]
    E --> C["Boosting<br>one by one"]
    E --> S["Stacking<br>a model on top of models"]
    B --> RF["Random forest"]
    C --> ADA["AdaBoost"]
    C --> GB["Gradient boosting"]
    GB --> XGB["XGBoost"]
    GB --> CAT["CatBoost"]
```

## Bagging

**Idea:** train the same kind of model on different random samples, and let them
vote. The name is short for **b**ootstrap **agg**regat**ing** (Breiman, 1996).

### How it works

1. **Bootstrap.** Draw a new dataset of the same size from your data, *with
   replacement*. Some rows come twice, and some never.
2. **Train** one model on each sample. The models do not need each other, so this
   can run in parallel.
3. **Aggregate.** Vote for classes, average for numbers.

### Example by hand

Three bags from the six students, and the best single cut for each bag:

| Bag | Students drawn | Never drawn | Best cut | New student, 3.5 h |
| :---: | --- | :---: | :---: | :---: |
| 1 | 1, 1, 2, 3, 5, 6 | 4 | 2.5 h | Pass |
| 2 | 1, 2, 4, 4, 5, 6 | 3 | 4.5 h | Fail |
| 3 | 2, 3, 3, 4, 5, 6 | 1 | 2.5 h | Pass |

Two votes against one: the ensemble says **Pass**.

### Why it helps

*Purpose: show what averaging does to variance.* For \(B\) models with variance
\(\sigma^2\) and correlation \(\rho\) between them:

$$
\operatorname{Var}(\text{average}) = \rho\,\sigma^2 + \frac{1-\rho}{B}\,\sigma^2
$$

More models shrink the second part to zero. The first part stays, and only **less
similar** models make it smaller. Remember this \(\rho\): it is the reason for random
forests.

!!! tip "A free test set"
    The chance that a row is never drawn is \((1 - 1/n)^n\), which approaches
    \(1/e \approx 0.37\). So each model misses about 37% of the rows of a large
    dataset. These **out-of-bag** rows can be used to test that model.

- **Use it for** strong but nervous models, such as deep trees.
- **Limit:** if every model is too simple, their average is too simple as well.

## Random forest

**Idea:** bagging, plus random features (Breiman, 2001).

If one feature is much stronger than the others, almost every bagged tree asks about
it first. The trees look alike, \(\rho\) is high, and the vote gains little. A random
forest therefore shows a tree only **a few randomly chosen features at every split**.

### How a tree chooses its question

*Purpose: measure how mixed a group is.*

$$
G = 1 - \sum_c p_c^2
$$

\(p_c\) is the share of class \(c\) in the group. For two classes, 0 is a pure group
and 0.5 is a complete mix. Three passes and three fails give
\(1 - 0.5^2 - 0.5^2 = 0.5\).

### Example by hand

Two more features for the same students:

| Student | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Hours | 1 | 2 | 3 | 4 | 5 | 6 |
| Good attendance | – | ✓ | ✓ | – | ✓ | – |
| Enough sleep | ✓ | – | – | – | ✓ | – |
| Result | Fail | Fail | Pass | Fail | Pass | Pass |

The Gini impurity after each question, weighted by group size:

| Question | "No" group | "Yes" group | Impurity after |
| --- | --- | --- | :---: |
| Hours > 2.5? | 2 Fail, 0 Pass | 1 Fail, 3 Pass | **0.25** |
| Good attendance? | 2 Fail, 1 Pass | 1 Fail, 2 Pass | 0.44 |
| Enough sleep? | 2 Fail, 2 Pass | 1 Fail, 1 Pass | 0.50 |

For hours: \(\tfrac26 \times 0 + \tfrac46 \times 0.375 = 0.25\). The lowest value
wins, so a normal tree always starts with **hours**. Now hide one feature:

- **Tree 1** may look at hours and sleep. It picks **hours**.
- **Tree 2** may look at attendance and sleep. It has to pick **attendance**.

The second question is weaker, but the tree is **different**, and it makes different
mistakes. With 100 trees and \(\sigma^2 = 1\):

| Correlation ρ | Variance of the average |
| :---: | :---: |
| 0.9 | 0.90 |
| 0.3 | 0.31 |

- **Use it as** a first choice for tables of data. It needs little tuning. A common
  start for classification is \(\sqrt{\text{number of features}}\) per split.
- **Limits:** harder to explain than one tree, and larger in memory. Feature
  importance is a hint, not proof of cause and effect.

## Boosting

**Idea:** build the team one model at a time, and let each new model fix what is
still wrong.

Think of golf. The first shot goes towards the hole. The second starts where the
first one stopped. Each shot only has to cover what is left.

### How gradient boosting works

1. Start with a simple prediction, such as the average.
2. Calculate the **residuals**: truth − current prediction.
3. Train a small tree on the residuals.
4. Take a small step in its direction, and repeat.

$$
F_m(x) = F_{m-1}(x) + \eta\, h_m(x)
$$

\(F_m\) is the prediction after round \(m\), \(h_m\) is the small tree, and \(\eta\) is
the **learning rate**, between 0 and 1. For squared error, the residual is exactly the
direction in which the loss falls fastest, which gives *gradient* boosting its name
(Friedman, 2001).

### Example by hand

Four students with exam scores, one-question trees, and \(\eta = 0.5\):

| Hours | 1 | 2 | 3 | 4 | Squared error |
| --- | :---: | :---: | :---: | :---: | :---: |
| **Score** | 40 | 50 | 70 | 80 | |
| Start: the average | 60 | 60 | 60 | 60 | **1000** |
| Residuals | −20 | −10 | +10 | +20 | |
| After round 1 | 52.5 | 52.5 | 67.5 | 67.5 | **325** |
| Residuals | −12.5 | −2.5 | +2.5 | +12.5 | |
| After round 2 | 48.75 | 48.75 | 71.25 | 71.25 | **156.25** |

In round 1 the best cut is at 2.5 hours. The average residual is −15 on the left and
+15 on the right, so the predictions move by half of that:
\(60 + 0.5 \times (-15) = 52.5\) and \(60 + 0.5 \times 15 = 67.5\).

!!! warning "Know when to stop"
    On the training data the error keeps falling. On new data it can start to rise
    again, because the model begins to learn noise. Use a small learning rate and
    **early stopping**: stop when the error on unseen data no longer improves.

## AdaBoost

**Idea:** make the mistakes heavier (Freund and Schapire, 1997). The name is short for
*adaptive boosting*.

AdaBoost does not use residuals. Every training example has a **weight**. After each
round, the examples that were wrong become heavier, so the next learner has to take
them seriously. And better learners get a bigger vote.

### The formulas

| Step | Formula | Meaning |
| --- | --- | --- |
| Weighted error | \(\varepsilon = \sum_{\text{wrong}} w_i\) | Total weight of the mistakes |
| Vote | \(\alpha = \tfrac12 \ln \frac{1-\varepsilon}{\varepsilon}\) | 0 for guessing (\(\varepsilon = 0.5\)), large for a small error |
| New weights | \(w_i \leftarrow w_i\, e^{\mp\alpha} / Z\) | Minus if right, plus if wrong; \(Z\) makes the sum 1 |

The final answer is the sign of the weighted vote, with Pass = +1 and Fail = −1:

$$
H(x) = \operatorname{sign}\Big(\sum_m \alpha_m h_m(x)\Big)
$$

### Example by hand

Six students, three rounds of one-question rules:

| Round | Rule | Wrong | ε | α |
| :---: | --- | --- | :---: | :---: |
| 1 | Pass if hours > 2.5 | Student 4 | 1/6 | 0.80 |
| 2 | Pass if hours > 4.5 | Student 3 | 0.10 | 1.10 |
| 3 | Pass if hours **<** 3.5 | Students 1, 2, 5, 6 | 0.22 | 0.63 |

The weights at the **start** of each round:

| Student | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Round 1 | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 | 1/6 |
| Round 2 | 0.10 | 0.10 | 0.10 | **0.50** | 0.10 | 0.10 |
| Round 3 | 0.06 | 0.06 | **0.50** | 0.28 | 0.06 | 0.06 |

After every update, the mistakes of the last round hold exactly **half** of the total
weight. (In round 1 the cuts at 2.5 and 4.5 are equally good; we take the first.) The
rule of round 3 looks strange, but its four mistakes are all light.

Now add the votes:

| Student | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Round 1 | −0.80 | −0.80 | +0.80 | +0.80 | +0.80 | +0.80 |
| Round 2 | −1.10 | −1.10 | −1.10 | −1.10 | +1.10 | +1.10 |
| Round 3 | +0.63 | +0.63 | +0.63 | −0.63 | −0.63 | −0.63 |
| **Sum** | −1.28 | −1.28 | **+0.33** | −0.92 | +1.28 | +1.28 |
| **Answer** | Fail | Fail | **Pass** | Fail | Pass | Pass |

Three weak rules, each of them wrong somewhere, and together **all six training
examples are right**. (The sums use unrounded values.)

- **Use it** on clean data, when you want a small and simple booster.
- **Limit:** wrong labels and outliers collect more and more weight.

## XGBoost

**Idea:** gradient boosting in which every leaf has to earn its place (Chen and
Guestrin, 2016). The name is short for *extreme gradient boosting*. It adds:

1. **Regularization:** complicated trees pay a penalty, inside the objective.
2. **Second-order information:** the slope *and* the curvature of the loss.
3. **Engineering:** missing values, parallel split search, very large data.

### The objective

$$
\text{Obj} = \sum_i \ell(y_i, \hat y_i) + \gamma\,T + \tfrac12 \lambda \sum_{j=1}^{T} w_j^2
$$

\(T\) is the number of leaves, and each one costs \(\gamma\). \(w_j\) is the value of
leaf \(j\), and large values cost \(\lambda\).

### Leaf value and gain

For each example, \(g\) is the slope of the loss and \(h\) its curvature. For squared
error \(\tfrac12(y - \hat y)^2\), this is simply \(g = \hat y - y\) and \(h = 1\). With
\(G = \sum g\) and \(H = \sum h\) inside a leaf:

$$
w^* = -\frac{G}{H + \lambda}
\qquad
\text{Gain} = \tfrac12\left[\frac{G_L^2}{H_L+\lambda} + \frac{G_R^2}{H_R+\lambda} - \frac{G^2}{H+\lambda}\right] - \gamma
$$

??? note "Where does the leaf value come from?"
    Close to the current prediction, the loss of a leaf with value \(w\) is about
    \(G w + \tfrac12 H w^2\). Add the penalty \(\tfrac12 \lambda w^2\):

    $$
    G w + \tfrac12 (H + \lambda) w^2
    $$

    This is a parabola. Its slope \(G + (H + \lambda) w\) is zero at
    \(w^* = -G / (H + \lambda)\), and the value there is
    \(-\tfrac12\, G^2 / (H + \lambda)\). The gain compares this value for the two
    children with the value for their parent.

### Example by hand

The four exam scores again, starting at 60, with \(\lambda = 1\) and \(\gamma = 0\):

| Hours | 1 | 2 | 3 | 4 |
| --- | :---: | :---: | :---: | :---: |
| Score | 40 | 50 | 70 | 80 |
| \(g = 60 - y\) | 20 | 10 | −10 | −20 |

**Cut at 2.5 hours.** Left: \(30^2 / (2+1) = 300\). Right: \((-30)^2 / (2+1) = 300\).
Parent: 0, because all gradients add up to 0. So the gain is
\(\tfrac12(300 + 300 - 0) = \mathbf{300}\). The cuts at 1.5 and 3.5 only reach 150.

**Leaf values.** \(-30/3 = \mathbf{-10}\) and \(30/3 = \mathbf{+10}\). Without
\(\lambda\) they would be −15 and +15, as in the boosting example. The penalty makes the
step smaller and safer.

**Split the left leaf again?**

$$
\tfrac12\left[\frac{20^2}{2} + \frac{10^2}{2} - \frac{30^2}{3}\right] = \tfrac12(200 + 50 - 300) = -25
$$

The gain is negative, so the extra split is **pruned**.

**New predictions** with \(\eta = 0.3\): \(60 - 3 = 57\) and \(60 + 3 = 63\).

- **Use it** for tables, when you want high accuracy and have time to tune.
- **Limits:** many settings (tree depth, learning rate, number of trees, λ, γ), and it
  can overfit. Use early stopping.

## CatBoost

**Idea:** turn words into numbers without cheating (Yandex, released in 2017). *Cat* is
short for *category*.

### The problem: target leakage

Some features are words: a city, a brand, a study method. A common trick is **target
encoding**: replace the word with the average result of its group. But that average
contains the row's **own answer**. If a group has a single row, the code *is* the
answer. The model looks great in training and fails on new data.

### The solution: ordered encoding

Put the rows in a random order and pretend that this order is time. Every row may only
look at **earlier rows** of the same category:

$$
\text{code} = \frac{\text{passes before} + a \cdot p}{\text{rows before} + a}
$$

\(p\) is a prior, our first guess, and \(a\) is its weight. Here \(p = 0.5\) and \(a = 1\).

### Example by hand

The six students learned from a video or from a book. The random order is 3, 1, 5, 4, 2, 6:

| Order | Student | Method | Result | Same method before | Calculation | Code |
| :---: | :---: | --- | --- | --- | :---: | :---: |
| 1 | 3 | Video | Pass | none | (0 + 0.5) / (0 + 1) | **0.50** |
| 2 | 1 | Book | Fail | none | (0 + 0.5) / (0 + 1) | **0.50** |
| 3 | 5 | Video | Pass | 1, and 1 passed | (1 + 0.5) / (1 + 1) | **0.75** |
| 4 | 4 | Video | Fail | 2, and 2 passed | (2 + 0.5) / (2 + 1) | **0.83** |
| 5 | 2 | Book | Fail | 1, and 0 passed | (0 + 0.5) / (1 + 1) | **0.25** |
| 6 | 6 | Video | Pass | 3, and 2 passed | (2 + 0.5) / (3 + 1) | **0.63** |

No row ever uses its own result. Early rows have little history, so CatBoost uses
several random orders.

### Two more ideas

- **Symmetric trees.** Every level asks one question, the same in all branches. This
  simple shape works against overfitting and makes prediction very fast.
- **Ordered boosting.** The same time trick for the residuals: a row is never judged by
  a model that has already seen it.

### When to use it

- **Use it** when many features are categories, and you want strong default settings.
- **Limit:** with numbers only, the ordered encoding brings nothing. Compare it with the
  other boosters first.

## Stacking

**Idea:** let one more model learn whom to trust (Wolpert, 1992).

1. Train **different kinds** of base models, for example a tree, a linear model and
   nearest neighbours.
2. Collect their predictions. They become the new features.
3. Train a **meta-model** on them, often a simple linear model.

!!! warning "The golden rule: out-of-fold predictions"
    The meta-model must not learn from predictions on rows that the base models were
    trained on. Those are too good to be true. Split the data into folds, train on all
    but one, and predict the one that was left out. In the end, every row has a
    prediction from a model that never saw it.

### Example by hand

Demonstration numbers; A and B stand for out-of-fold predictions:

| | Student 1 | Student 2 | Student 3 | Student 4 | Squared error |
| --- | :---: | :---: | :---: | :---: | :---: |
| **Truth** | 40 | 50 | 70 | 80 | |
| Model A | 44 | 48 | 66 | 82 | 40 |
| Model B | 36 | 56 | 74 | 74 | 104 |
| Simple average | 40 | 52 | 70 | 78 | 8 |
| **Stacked** | 41 | 51 | 69 | 79 | **4** |

The average already helps, because A and B are wrong in opposite directions. The
meta-model looks for the blend \(wA + (1-w)B\) with the smallest squared error:

$$
w = \frac{\sum (y - B)(A - B)}{\sum (A - B)^2} = \frac{160}{256} = 0.625
$$

So it takes 62.5% of A and 37.5% of B. Always check the blend on data that neither the
base models nor the meta-model have seen.

- **Use it** when you already have several good and *different* models.
- **Limits:** the most expensive method to train, store and explain. If the base models
  are alike, there is nothing to combine.

## The methods compared

| Method | Training | Mainly reduces | Combines by | Watch out for |
| --- | --- | --- | --- | --- |
| **Bagging** | In parallel | Variance | Vote or average | Base models that are too simple |
| **Random forest** | In parallel | Variance | Vote or average | Harder to explain |
| **Boosting** | One by one | Bias | Sum of small steps | Too many rounds |
| **AdaBoost** | One by one | Bias | Weighted vote | Wrong labels |
| **XGBoost** | One by one | Bias, with a penalty | Sum of small steps | Many settings |
| **CatBoost** | One by one | Bias, without leakage | Sum of small steps | Numbers only: compare first |
| **Stacking** | In layers | Depends on the mix | A meta-model | Cost and leakage |

### Which one should I try?

| Your situation | Start with |
| --- | --- |
| A table of data, little time for tuning | Random forest |
| You need more accuracy and have time to tune | XGBoost |
| Many features are categories | CatBoost |
| Clean data, and you want a small, simple booster | AdaBoost |
| You already have several good, different models | Stacking |

These are starting points, not rules. Always compare on unseen data: **no method wins
everywhere**.

## Common misconceptions

| Claim | Correction |
| --- | --- |
| "More models are always better." | In bagging, the gain fades out. In boosting, too many rounds can overfit. |
| "An ensemble always beats a single model." | Not if its members make the same mistakes. |
| "Boosting is just bagging with more trees." | Bagging works in parallel. Boosting repairs mistakes, one model after another. |
| "A random forest cannot overfit." | It can: very deep trees on noisy data still learn noise. |

## Key takeaways

- **Bagging:** random samples, one vote.
- **Random forest:** random rows and random features.
- **Boosting:** learn from what is left.
- **AdaBoost:** make the mistakes heavier.
- **XGBoost:** every leaf has to earn its place.
- **CatBoost:** only look at the past.
- **Stacking:** learn whom to trust.

## Check your understanding

1. Why does a group of identical models not help?
2. In AdaBoost, the weighted error is \(\varepsilon = 0.5\). What is \(\alpha\)?
3. In XGBoost, \(G = -12\), \(H = 3\) and \(\lambda = 1\). What is the best leaf value?
4. Why does CatBoost look only at earlier rows?
5. Bagging uses 50 models with \(\sigma^2 = 1\) and \(\rho = 0.5\). What is the variance
   of the average?

??? success "Answers"
    1. They make the same mistakes, so the vote repeats them. In the variance formula,
       \(\rho = 1\), and the average is no better than one model.
    2. \(\tfrac12 \ln(0.5 / 0.5) = \tfrac12 \ln 1 = \mathbf{0}\). A learner that only
       guesses gets no vote.
    3. \(w^* = -(-12) / (3 + 1) = \mathbf{3}\).
    4. So that a row never uses its own answer. This prevents target leakage.
    5. \(0.5 + 0.5 / 50 = \mathbf{0.51}\). More models would hardly help; less similar
       ones would.

## Learning resources

- [scikit-learn user guide: Ensembles](https://scikit-learn.org/stable/modules/ensemble.html):
  bagging, random forests, AdaBoost, gradient boosting, voting and stacking.
- [XGBoost: Introduction to Boosted Trees](https://xgboost.readthedocs.io/en/stable/tutorials/model.html):
  the objective, leaf value and gain, from the authors of the library.
- [CatBoost documentation](https://catboost.ai/docs/): categorical features and ordered boosting.

## References

1. Breiman, L. (1996). Bagging predictors. *Machine Learning*, 24(2), 123–140.
2. Breiman, L. (2001). Random forests. *Machine Learning*, 45(1), 5–32.
3. Freund, Y., and Schapire, R. E. (1997). A decision-theoretic generalization of
   on-line learning and an application to boosting. *Journal of Computer and System
   Sciences*, 55(1), 119–139.
4. Friedman, J. H. (2001). Greedy function approximation: A gradient boosting machine.
   *The Annals of Statistics*, 29(5), 1189–1232.
5. Chen, T., and Guestrin, C. (2016). XGBoost: A scalable tree boosting system.
   *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery
   and Data Mining*, 785–794.
6. Prokhorenkova, L., Gusev, G., Vorobev, A., Dorogush, A. V., and Gulin, A. (2018).
   CatBoost: Unbiased boosting with categorical features. *Advances in Neural
   Information Processing Systems 31*.
7. Wolpert, D. H. (1992). Stacked generalization. *Neural Networks*, 5(2), 241–259.

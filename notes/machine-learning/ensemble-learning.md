# Ensemble learning: quick reference

Module 05 · Machine Learning · Theory only
Full page: [Ensemble Learning on the MLVerse website](https://shamiulriyad.github.io/MLVerse/machine-learning/ensemble-learning/)
(source: [`docs/machine-learning/ensemble-learning.md`](../../docs/machine-learning/ensemble-learning.md)).
Video lesson: [Ensemble Learning on YouTube](https://youtu.be/wYjyRlrMVC4).

## In one sentence

Train **several models** and combine their answers; it works when the models are
**good** and make **different** mistakes.

## Why it works

- Three independent models at 70% → the majority is right 78.4% of the time.
- Variance of an average: $\rho\sigma^2 + \frac{1-\rho}{B}\sigma^2$. More models shrink only
  the second part; less similar models shrink the first.

## The seven methods

| Method | In one line | Training | Watch out for |
| ------ | ----------- | -------- | ------------- |
| Bagging | Random samples, one vote | Parallel | Base models that are too simple |
| Random forest | Random rows + random features | Parallel | Harder to explain |
| Boosting | Learn from what is left | One by one | Too many rounds |
| AdaBoost | Make the mistakes heavier | One by one | Wrong labels |
| XGBoost | Every leaf has to earn its place | One by one | Many settings |
| CatBoost | Only look at the past | One by one | Numbers only: compare first |
| Stacking | Learn whom to trust | In layers | Cost, leakage |

## Formulas

| What | Formula |
| ---- | ------- |
| Gini impurity | $G = 1 - \sum_c p_c^2$ |
| Gradient boosting | $F_m = F_{m-1} + \eta\,h_m$, with $h_m$ trained on the residuals |
| AdaBoost error and vote | $\varepsilon = \sum_{\text{wrong}} w_i$, $\alpha = \frac12 \ln\frac{1-\varepsilon}{\varepsilon}$ |
| XGBoost leaf value | $w^* = -\frac{G}{H+\lambda}$ |
| XGBoost gain | $\frac12\left[\frac{G_L^2}{H_L+\lambda} + \frac{G_R^2}{H_R+\lambda} - \frac{G^2}{H+\lambda}\right] - \gamma$ |
| CatBoost code | (passes before + a·p) / (rows before + a) |

## Worked examples

Six students, hours 1 to 6: Fail, Fail, Pass, Fail, Pass, Pass. Four scores: 40, 50, 70, 80.

- **Bagging:** cuts 2.5, 4.5, 2.5 → a student with 3.5 h: Pass, Fail, Pass → **Pass**.
- **Random forest:** Gini after hours 0.25, attendance 0.44, sleep 0.50. Hide hours → a
  different tree.
- **Boosting** (η = 0.5): squared error 1000 → 325 → 156.25.
- **AdaBoost:** α = 0.80, 1.10, 0.63 → all six right.
- **XGBoost** (λ = 1, γ = 0): gain 300 at 2.5 h; leaves −10 and +10; next split −25 → pruned.
- **CatBoost** (order 3, 1, 5, 4, 2, 6): 0.50, 0.50, 0.75, 0.83, 0.25, 0.63.
- **Stacking:** 0.625 A + 0.375 B; squared error 40 and 104 → **4**.

## Common mistakes

- Combining models that all make the same mistakes.
- Boosting for too many rounds without early stopping.
- Training a meta-model on predictions for rows the base models have already seen.

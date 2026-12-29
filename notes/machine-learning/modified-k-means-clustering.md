# Modified K-Means (farthest-pair initialization, K = 2): quick reference

Module 02 · Machine Learning · Builds on Module 01 · Theory only · **A proposed modification, not an established algorithm.**
Full page: [Modified K-Means on the MLVerse website](https://shamiulriyad.github.io/MLVerse/machine-learning/modified-k-means-clustering/)
(source: [`docs/machine-learning/modified-k-means-clustering.md`](../../docs/machine-learning/modified-k-means-clustering.md)).
Video lesson: [Modified K-Means Clustering on YouTube](https://youtu.be/YpzPiyNy3OA).
Prerequisite: [K-Means Clustering quick reference](k-means-clustering.md).

## In one sentence

For K = 2, start K-Means from the **two data points that are farthest apart**
instead of two random points, then run the standard loop unchanged.

## What changes

| | Standard K-Means | Proposed |
| - | ---------------- | -------- |
| Initial centroids | 2 random data points | The farthest pair of data points |
| Extra work | none | n(n−1)/2 pairwise distances, O(n²) |
| Repeat runs | can differ | identical (fixed tie rule) |
| Assign / update / stop | standard | **same** |

Not K-Means++: K-Means++ is randomized (D² sampling, O(nK)); this method is deterministic and checks all pairs.

## Steps

1. **Pairwise distances**: every pair of points, n(n−1)/2 of them.
2. **Initial centroids**: the pair with the largest distance (d_max).
3. **Assign**: each point to the nearer centroid.
4. **Update**: each centroid becomes the mean of **all** its points.
5. **Reassign**: each point to the nearer updated centroid.
6. **Converged?** No assignment changed → stop. Otherwise go to 4.

Tie rules: farthest-pair tie → first pair in dataset order; equal distance to
both centroids → stay in the current cluster (first assignment: Cluster 1).
Compare squared distances. Never average an empty cluster; use an explicit rule.

## Formulas

| What | Formula |
| ---- | ------- |
| Euclidean distance | $d(P_i,P_j) = \sqrt{(x_i-x_j)^2 + (y_i-y_j)^2}$ |
| Number of pairs | $n(n-1)/2$ |
| Farthest pair | $d_{\max} = \max_{i<j} d(P_i,P_j)$ |
| Centroid | $C_x = \frac{x_1+\dots+x_m}{m}$, $C_y = \frac{y_1+\dots+y_m}{m}$ |

## Worked example

A(2,6), B(3,2), C(4,1), D(8,6), E(9,2). Farthest pair: A–E, √65 ≈ 8.06 (unique).

| Round | c₁ | c₂ | Clusters | WCSS |
| ----- | -- | -- | -------- | ---- |
| Assign 1 | A (2, 6) | E (9, 2) | {A, B} · {C, D, E} (C: √26 < √29) | 60 |
| Update 1 | (2.5, 4) | (7, 3) | unchanged | 36.5 |
| Assign 2 | (2.5, 4) | (7, 3) | {A, B, C} · {D, E} (C moves: √11.25 < √13) | 34.75 |
| Update 2 | (3, 3) | (8.5, 4) | unchanged | 24.5 |
| Assign 3 | (3, 3) | (8.5, 4) | no change → converged | 24.5 |

## Honest summary

- **Potential advantages:** uses all pairwise distances; deterministic; the
  starting centroids are well separated.
- **Limitations:** outliers tend to be chosen; the extreme pair may not reflect
  the cluster structure; O(n²) cost; no guarantee of a better result; still a
  local optimum; no benefit from rerunning.
- **Status:** no experimental results yet. Compare against many random runs
  (and K-Means++) on the same data with K = 2: initial centroids, final
  assignments, WCSS, iterations, several datasets, and outliers.

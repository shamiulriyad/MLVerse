# HDBSCAN: quick reference

Module 04 · Machine Learning · Theory only
Full page: [HDBSCAN on the MLVerse website](https://shamiulriyad.github.io/MLVerse/machine-learning/hdbscan/)
(source: [`docs/machine-learning/hdbscan.md`](../../docs/machine-learning/hdbscan.md)).
Video lesson: [HDBSCAN on YouTube](https://youtu.be/xUT--B7I064).
Helpful first: [DBSCAN quick reference](dbscan.md).

## In one sentence

Look at **every density level**, build a tree of clusters, and keep the clusters
that **survive the longest**; everything else is noise.

## Parameters

| Term | Meaning |
| ---- | ------- |
| Minimum cluster size | The smallest group accepted as a cluster |
| k | Which neighbour measures density, **the point itself not counted** |

The original paper and scikit-learn count the point itself: k = 2 here is
`min_samples = 3` there.

## Steps

1. Distances between all pairs.
2. Core distance: distance to the k-th nearest neighbour (ties count separately).
3. Mutual reachability distance: the largest of three numbers.
4. Minimum spanning tree on the **mutual reachability** distances, shortest links
   first, no loops.
5. Hierarchy: remove the longest links first.
6. Condense. Both sides ≥ minimum size → true split. One side too small → it falls
   out. Both too small → the cluster ends.
7. Keep the most stable clusters that do not overlap.

## Formulas

| What | Formula |
| ---- | ------- |
| Core distance | $\text{core}_k(p) = d(p, \text{NN}_k(p))$ |
| Mutual reachability | $\max(\text{core}_k(a), \text{core}_k(b), d(a,b))$ |
| Density level | $\lambda = 1 / \text{distance}$ |
| Stability | $S(C) = \sum_{p \in C} (\lambda_p - \lambda_{\text{birth}})$ |
| Selection | $\hat{S}(C) = \max(S(C), \sum \hat{S}(\text{children}))$ |

## Why it works

- **The maximum:** it is the smallest ε at which DBSCAN links a and b as core points.
- **The spanning tree:** it always uses a shortest link between two sides, so cutting
  it gives the same groups as cutting the full graph.
- **Stability:** the area under "points still in the cluster" over λ, counted point
  by point.

## Worked example

A(1,1), B(1,2), C(2,1), D(6,6), E(6,7), F(7,6), G(12,1); k = 2, minimum size 3.

- **Core distances:** A, D = 1 · B, C, E, F = 1.41 · G = 7.81
- **Spanning tree:** A–B, A–C, D–E, D–F (1.41) · B–D (6.40) · D–G (7.81)
- **At 7.81:** G is 1 point → falls out. **At 6.40:** 3 and 3 points → true split.
- **Stability:** each child 3 × (0.707 − 0.156) = 1.65; together 3.31 > 1.07 (all points)
- **Result:** {A, B, C}, {D, E, F}, noise {G}

## Strengths and limits

- **Strengths:** different densities, any shape, noise, no ε, no K, no random start.
- **Limits:** up to O(n²), can produce much noise, weak in many dimensions, two
  parameters still matter.
- **Common mistakes:** building the tree from the plain distances, or stopping at the
  spanning tree.

# DBSCAN: quick reference

Module 03 · Machine Learning · Theory only
Full page: [DBSCAN on the MLVerse website](https://shamiulriyad.github.io/MLVerse/machine-learning/dbscan/)
(source: [`docs/machine-learning/dbscan.md`](../../docs/machine-learning/dbscan.md)).
Video lesson: [DBSCAN on YouTube](https://youtu.be/PfaDDR_A0Ac).
Helpful first: [K-Means Clustering quick reference](k-means-clustering.md).

## In one sentence

A cluster is a **dense region**: start from a point with enough neighbours, keep
growing through other such points, and leave isolated points out as noise.

## Parameters and point types

| Term | Meaning |
| ---- | ------- |
| ε | Radius. q is a neighbour of p if d(p, q) **≤** ε |
| MinPts | Minimum number of points within ε, **the point itself included** |
| Core | count ≥ MinPts |
| Border | count < MinPts, but within ε of a core point |
| Noise | Neither |

## Steps

1. Pick an unvisited point.
2. Find all points with d ≤ ε.
3. Count, itself included. Below MinPts → noise **for now**, go to 1.
4. Core → start a cluster; its neighbours join.
5. Every new member that is core brings in its own neighbours. Border points
   join but do not grow the cluster.
6. Repeat until every point is visited.

## Formulas

| What | Formula |
| ---- | ------- |
| Euclidean distance | $d(p,q) = \sqrt{(x_p-x_q)^2 + (y_p-y_q)^2}$ |
| Neighbourhood | $N_\varepsilon(p) = \{q \in D : d(p,q) \le \varepsilon\}$ |
| Core condition | $\lvert N_\varepsilon(p) \rvert \ge \text{MinPts}$ |

## Worked example

A(2,3), B(5,4), C(1,2), D(4,3), E(8,1), F(9,1), G(8,6) with ε = 2.
Pairs with d ≤ 2: A–C (1.41), A–D (2.00), B–D (1.41), E–F (1.00).

| Point | Neighbours | Count | MinPts = 2 | MinPts = 3 |
| ----- | ---------- | ----- | ---------- | ---------- |
| A | C, D | 3 | core | core |
| B | D | 2 | core | border |
| C | A | 2 | core | border |
| D | A, B | 3 | core | core |
| E | F | 2 | core | noise |
| F | E | 2 | core | noise |
| G | – | 1 | noise | noise |

- **MinPts = 2:** {A, B, C, D}, {E, F}, noise {G}
- **MinPts = 3:** {A, B, C, D}, noise {E, F, G}
- d(A, B) ≈ 3.16 > ε, but the chain A → D → B connects them.

## Choosing the parameters

- **ε:** look for the elbow in the k-distance graph (k = MinPts − 1). Too small
  splits clusters; too large merges them. Here, with MinPts = 2: ε = 1.5 → 3
  clusters, 2 → 2, 4 → 2 and no noise, 4.5 → 1.
- **MinPts:** at least D + 1; 2 × D is a popular start (4 in 2D).
- Scale the features first.

## Strengths and limits

- **Strengths:** no K, any shape, noise built in, two parameters.
- **Limits:** one ε for all densities (see OPTICS, HDBSCAN), sensitive to ε, weak
  in many dimensions, O(n²) in the worst case.
- **Common mistakes:** using d ≥ ε, or skipping the MinPts check.

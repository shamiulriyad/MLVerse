# K-Means Clustering: quick reference

Module 01 · Machine Learning · Theory only.
Full lesson: [K-Means Clustering on the MLVerse website](https://shamiulriyad.github.io/MLVerse/machine-learning/k-means-clustering/)
(source: [`docs/machine-learning/k-means-clustering.md`](../../docs/machine-learning/k-means-clustering.md)).
Video lesson: [K-Means Clustering Explained on YouTube](https://youtu.be/0EebDZBKfHk).

## In one sentence

K-Means splits unlabelled data into **K** groups, putting each point in the
cluster whose **centroid** (mean position) is nearest.

## Terms

| Term | Meaning |
| ---- | ------- |
| Data point | One observation (for example one customer), a point in feature space |
| Cluster | A group of similar data points |
| Centroid | Mean position of a cluster's points, usually not a real data point |
| K | Number of clusters, chosen by you |
| Distance | How far a point is from a centroid (Euclidean) |

## Algorithm

1. **Choose K.**
2. **Initialize** K centroids (random data points or random positions).
3. **Distance:** every point to every centroid.
4. **Assign:** each point to its nearest centroid.
5. **Update:** each centroid becomes the mean of **all** its assigned points.
6. **Repeat** steps 3–5.
7. **Stop** when assignments no longer change, centroids move less than a
   tolerance, or the maximum number of iterations is reached.

## Formulas

| What | Formula | In words |
| ---- | ------- | -------- |
| Euclidean distance | $d = \sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$ | square the coordinate differences, add, take the root |
| Centroid | $\mu_k = \frac{1}{\lvert C_k \rvert}\sum_{x \in C_k} x$ | average x and y separately |
| WCSS | $\sum_{k}\sum_{x \in C_k} \lVert x - \mu_k \rVert^2$ | squared distance of every point to its own centroid, summed |

K-Means minimises the WCSS. The assign and update steps never increase it, so
the loop always settles, possibly in a local optimum.

## Worked example (K = 2)

Points A(2,2), B(3,1), C(4,3), D(5,7), E(6,9), F(7,5). Start: C1 = A, C2 = C.

| Stage | C1 | C2 | Clusters | WCSS |
| ----- | -- | -- | -------- | ---- |
| Assign 1 | (2, 2) | (4, 3) | {A, B} · {C, D, E, F} | 72 |
| Update 1 | (2.5, 1.5) | (5.5, 6) | unchanged | 26 |
| Assign 2 | (2.5, 1.5) | (5.5, 6) | {A, B, C} · {D, E, F} (C moves: 2.12 < 3.35) | 19.25 |
| Update 2 | (3, 2) | (6, 7) | unchanged | 14 |
| Assign 3 | (3, 2) | (6, 7) | no change → converged | 14 |

## Practical checklist

- [ ] Scale the features first (standardization or min-max).
- [ ] Choose K with the Elbow Method and domain knowledge.
- [ ] Run several initializations (or K-Means++) and keep the lowest WCSS.
- [ ] Look for outliers: they pull the mean.
- [ ] Expect compact, roundish clusters. Rings and crescents need other algorithms.

## Common mistakes

- Thinking the centroid is a data point. It is a mean.
- Expecting K-Means to find K by itself.
- Treating clusters as true class labels. People interpret them.
- Skipping feature scaling.

---
title: DBSCAN
description: "DBSCAN from first principles: density, epsilon and MinPts, core, border and noise points, the algorithm step by step, a complete seven-point example, how to choose the parameters, and practical limitations."
---

# DBSCAN: Density-Based Clustering

<div class="mv-page-intro" markdown>
DBSCAN finds clusters by looking for **crowded areas**. It does not need the
number of clusters in advance, it can follow clusters of any shape, and it is
allowed to say that a point belongs to no cluster at all. This page explains the
rules behind it, the mathematics, and a complete example worked by hand.
</div>

<div class="mv-player mv-player--video mv-lesson-video">
  <a class="mv-player__screen" href="https://www.youtube.com/watch?v=PfaDDR_A0Ac" target="_blank" rel="noopener"
     data-mv-video="PfaDDR_A0Ac" data-mv-title="DBSCAN Clustering Explained: Core, Border, Noise | Step-by-Step Example by Hand | MLVerse"
     aria-label="Play the video lesson: DBSCAN, Density-Based Clustering (YouTube)">
    <img class="mv-player__thumb" src="../../assets/images/video-dbscan.jpg" alt="" width="1280" height="720" decoding="async">
    <svg class="mv-player__play" viewBox="0 0 64 64" width="64" height="64" aria-hidden="true" focusable="false">
      <circle cx="32" cy="32" r="27" stroke="currentColor" stroke-width="1.5"/>
      <path d="M26 21.5 L44 32 L26 42.5 Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
    </svg>
  </a>
  <div class="mv-player__bar mv-player__bar--video">
    <span class="mv-player__kicker">Module 03 · Video lesson</span>
    <span class="mv-player__title">DBSCAN: Density-Based Clustering</span>
    <a class="mv-player__channel" href="https://www.youtube.com/@shamiulriyaddev" target="_blank" rel="noopener">
      MLVerse on YouTube
      <span class="mv-player__handle">@shamiulriyaddev</span>
    </a>
  </div>
</div>

!!! info "Theory only"
    This page covers concepts and calculations. There is no code here; an
    implementation can build on these ideas later.

<div class="grid cards" markdown>

-   :material-notebook-outline: __Notes__

    ---

    This page, plus a one-page
    [quick reference](https://github.com/shamiulriyad/MLVerse/blob/main/notes/machine-learning/dbscan.md)
    in the repository.

-   :material-play-circle-outline: __Video lesson__

    ---

    [Watch on YouTube](https://youtu.be/PfaDDR_A0Ac): the full lesson, 11 minutes,
    with English subtitles.

-   :material-map-outline: __Roadmap__

    ---

    Module 03 of the [Learning Roadmap](../roadmap.md). Helpful first:
    [K-Means Clustering](k-means-clustering.md).

</div>

## Learning objectives

By the end of this page you should be able to:

1. Explain what **density** means in clustering, and what **ε** and **MinPts** control.
2. Classify any point as **core**, **border** or **noise**.
3. Run DBSCAN by hand on a small dataset.
4. Explain why two points farther apart than ε can still share a cluster.
5. Choose reasonable starting values for ε and MinPts, and recognise when
   DBSCAN is a poor fit.

## Introduction

[K-Means](k-means-clustering.md) describes a cluster by its centre: every point
joins the nearest centroid. That works well for compact, roughly round groups,
but it has two consequences. Curved groups get cut into pieces, and every point
must join some cluster, even a point that is far from everything.

**DBSCAN** (Density-Based Spatial Clustering of Applications with Noise),
published by Ester, Kriegel, Sander and Xu in 1996, starts from a different
question: *where are the points crowded together?*

- A **cluster** is a dense region of points.
- Clusters are separated by **sparse** regions.
- Points in sparse regions are **noise**.

## The two parameters

| Parameter | Question it answers | Meaning |
| --- | --- | --- |
| **ε** (epsilon, `eps`) | How close is "close"? | The radius of a circle drawn around a point |
| **MinPts** (`min_samples`) | How many points make an area dense? | The minimum number of points inside that circle |

A point \(q\) is a **neighbour** of \(p\) when \(d(p, q) \le \varepsilon\):
inside the circle, or exactly on its edge.

!!! note "Does the point count itself?"
    On this page, **yes**: MinPts includes the point itself. This is the
    definition in the original paper, and scikit-learn's `min_samples` counts
    the same way. Some textbooks and exercises leave the point itself out, which
    changes which points are core. Check which convention your course uses.

## Core, border and noise points

| Type | Rule | Role |
| --- | --- | --- |
| **Core** | At least MinPts points within ε (itself included) | Starts and grows a cluster |
| **Border** | Fewer than MinPts points within ε, but within ε of a core point | Joins a cluster, does not grow it |
| **Noise** | Not core, and not within ε of any core point | Belongs to no cluster |

```mermaid
flowchart TD
    A["Count the points within ε<br/>(the point itself included)"] --> B{"count ≥ MinPts?"}
    B -- "Yes" --> C["<b>Core</b>"]
    B -- "No" --> D{"Within ε of a core point?"}
    D -- "Yes" --> E["<b>Border</b>"]
    D -- "No" --> F["<b>Noise</b>"]
```

## Algorithm steps

**Step 1: Pick an unvisited point.** Every point starts unvisited. The order
does not matter much; this page uses alphabetical order.

**Step 2: Find its neighbours.** Measure the distance to every other point and
keep those with \(d \le \varepsilon\).

**Step 3: Count.** Count the neighbours plus the point itself.

- If the count is **below MinPts**, mark the point as noise **for now** and
  return to Step 1.
- If the count is **at least MinPts**, the point is core. Continue.

**Step 4: Start a cluster.** The core point opens a new cluster, and all its
neighbours join.

**Step 5: Grow the cluster.** Check each new member. If it is also core, its
neighbours join too, and they are checked in turn. If it is a border point, it
stays in the cluster but brings nobody in. Continue until no new point is found.

**Step 6: Repeat.** Return to Step 1 with the next unvisited point. Stop when
every point has been visited.

!!! tip "Noise is only final at the end"
    A point marked as noise early on may later turn out to lie within ε of a core
    point. It then becomes a **border** point of that cluster.

## Mathematical formulas

### Euclidean distance

For two points \(p = (x_p, y_p)\) and \(q = (x_q, y_q)\):

$$
d(p, q) = \sqrt{(x_p - x_q)^2 + (y_p - y_q)^2}
$$

Other distance measures can be used as well. The rest of the algorithm stays the
same.

### ε-neighbourhood

$$
N_\varepsilon(p) = \{\, q \in D : d(p, q) \le \varepsilon \,\}
$$

**In words:** all points of the dataset \(D\) that lie within distance ε of
\(p\). Because \(d(p, p) = 0\), the point \(p\) is always in its own
neighbourhood.

### Core condition

$$
|N_\varepsilon(p)| \ge \text{MinPts} \;\Rightarrow\; p \text{ is a core point}
$$

### Reachability

- \(q\) is **directly density-reachable** from \(p\) if \(p\) is core and
  \(q \in N_\varepsilon(p)\): one step.
- \(q\) is **density-reachable** from \(p\) if a chain of such steps leads from
  \(p\) to \(q\). Every point on the chain, except possibly \(q\) itself, must be
  core.

A cluster is **everything that can be reached from one of its core points**. This
is why two points much farther apart than ε can share a cluster.

## Complete seven-point example

**Given:** ε = 2, MinPts = 2 (the point itself included).

| Point | x | y |
| :---: | :---: | :---: |
| A | 2 | 3 |
| B | 5 | 4 |
| C | 1 | 2 |
| D | 4 | 3 |
| E | 8 | 1 |
| F | 9 | 1 |
| G | 8 | 6 |

!!! note "Why MinPts = 2?"
    A small value keeps the hand calculation short. Real datasets usually need a
    larger one; see [Choosing ε and MinPts](#choosing-and-minpts).

### Step 1: All pairwise distances

Seven points give \(7 \times 6 / 2 = 21\) pairs. Pairs with \(d \le 2\) are in
bold.

| Pair | \(\Delta x^2 + \Delta y^2\) | \(d\) | \(d \le 2\)? |
| :---: | :---: | :---: | :---: |
| A–B | 9 + 1 = 10 | 3.16 | no |
| **A–C** | **1 + 1 = 2** | **1.41** | **yes** |
| **A–D** | **4 + 0 = 4** | **2.00** | **yes** |
| A–E | 36 + 4 = 40 | 6.32 | no |
| A–F | 49 + 4 = 53 | 7.28 | no |
| A–G | 36 + 9 = 45 | 6.71 | no |
| B–C | 16 + 4 = 20 | 4.47 | no |
| **B–D** | **1 + 1 = 2** | **1.41** | **yes** |
| B–E | 9 + 9 = 18 | 4.24 | no |
| B–F | 16 + 9 = 25 | 5.00 | no |
| B–G | 9 + 4 = 13 | 3.61 | no |
| C–D | 9 + 1 = 10 | 3.16 | no |
| C–E | 49 + 1 = 50 | 7.07 | no |
| C–F | 64 + 1 = 65 | 8.06 | no |
| C–G | 49 + 16 = 65 | 8.06 | no |
| D–E | 16 + 4 = 20 | 4.47 | no |
| D–F | 25 + 4 = 29 | 5.39 | no |
| D–G | 16 + 9 = 25 | 5.00 | no |
| **E–F** | **1 + 0 = 1** | **1.00** | **yes** |
| E–G | 0 + 25 = 25 | 5.00 | no |
| F–G | 1 + 25 = 26 | 5.10 | no |

A–D is exactly 2. Because the rule is "less than **or equal to**", the pair
counts.

### Step 2: Neighbours, counts and types

| Point | Neighbours | Count (+ itself) | Count ≥ 2? | Type |
| :---: | :---: | :---: | :---: | :---: |
| A | C, D | 3 | yes | core |
| B | D | 2 | yes | core |
| C | A | 2 | yes | core |
| D | A, B | 3 | yes | core |
| E | F | 2 | yes | core |
| F | E | 2 | yes | core |
| G | – | 1 | no | noise |

A short way to write the neighbour lists is A(C, D), B(D), C(A), D(A, B), E(F),
F(E).

### Step 3: Build the clusters

| Check | Its neighbours | New members | Cluster so far |
| :---: | :---: | :---: | --- |
| A (new cluster) | C, D | C, D | Cluster 1 = {A, C, D} |
| C | A | none | {A, C, D} |
| D | A, B | B | {A, B, C, D} |
| B | D | none | {A, B, C, D}, complete |
| E (new cluster) | F | F | Cluster 2 = {E, F} |
| F | E | none | {E, F}, complete |
| G | none | none | noise |

### Final result

| Group | Points |
| --- | --- |
| Cluster 1 | A, B, C, D |
| Cluster 2 | E, F |
| Noise | G |

**The chain matters.** \(d(A, B) = \sqrt{10} \approx 3.16\) is larger than ε, yet
A and B are in the same cluster, because the chain A → D → B connects them. In
the same way, C and B are 4.47 apart and still share a cluster.

!!! warning "Two common mistakes"
    1. **Reversing the inequality.** Points join when \(d \le \varepsilon\), not
       when \(d \ge \varepsilon\). Neighbours are close, not far.
    2. **Stopping at the distance check.** The distance only gives the neighbours.
       The count must still be compared with MinPts, and the cluster grows only
       through core points.

## The same data with MinPts = 3

The example above has no border points, and with MinPts = 2 there can never be
any: one neighbour plus the point itself already makes two, so any point with a
neighbour is core.

Keep ε = 2 and raise MinPts to 3. The distances and the neighbour lists do not
change; only the counts are judged again.

| Point | Count (+ itself) | Core? | Near a core point? | Type |
| :---: | :---: | :---: | :---: | :---: |
| A | 3 | yes | – | core |
| B | 2 | no | yes, D | border |
| C | 2 | no | yes, A | border |
| D | 3 | yes | – | core |
| E | 2 | no | no (F is not core) | noise |
| F | 2 | no | no (E is not core) | noise |
| G | 1 | no | no | noise |

**Result:** one cluster {A, B, C, D}, and the noise points E, F and G. A higher
MinPts is stricter about what counts as dense.

## Choosing ε and MinPts

### The effect of ε

Same seven points, MinPts = 2:

| ε | Clusters | Noise | What happened |
| :---: | --- | :---: | --- |
| 1.5 | {A, C}, {B, D}, {E, F} | G | The A–D link (2.00) is lost, so Cluster 1 splits |
| **2** | **{A, B, C, D}, {E, F}** | **G** | **The worked example** |
| 4 | {A, B, C, D, G}, {E, F} | – | G joins through B (3.61) |
| 4.5 | {A, B, C, D, E, F, G} | – | Everything merges |

Too small an ε breaks clusters apart and creates noise. Too large an ε glues
separate clusters together.

### The k-distance graph

A common way to find a starting value for ε:

1. For every point, take the distance to its \(k\)-th nearest neighbour, with
   \(k = \text{MinPts} - 1\) when the point itself is not counted.
2. Sort these distances and plot them.
3. Look for the **elbow**, where the curve bends sharply, and choose ε near it.

In the example \(k = 1\), so this is the distance to the nearest neighbour:

| Point | G | A | B | C | D | E | F |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Distance | 3.61 | 1.41 | 1.41 | 1.41 | 1.41 | 1.00 | 1.00 |

G stands out, so ε should lie between 1.41 and 3.61. The graph is a **guide, not
a proof**: ε = 1.5 is also in that range, and it splits Cluster 1. Try several
values and inspect the results.

### Rules of thumb for MinPts

- At least \(D + 1\), where \(D\) is the number of features.
- \(2 \times D\) is a popular starting point, so 4 for two-dimensional data.
- Larger or noisier datasets often need a larger value.

These are starting points, not laws.

!!! tip "Scale the features first"
    ε is one radius for all features. If one feature runs from 0 to 1 and another
    from 0 to 10,000, the second one decides almost every distance. See
    [feature scaling](k-means-clustering.md#feature-scaling).

## Pseudocode

```text
Algorithm: DBSCAN

Input:  points P[1..n], radius eps, MinPts
Output: label[1..n], where 0 = noise and 1, 2, ... = cluster number

 1  label[i] ← undefined for every i
 2  k ← 0
 3  for i ← 1 to n:
 4      if label[i] is defined: continue
 5      N ← all j with distance(P[i], P[j]) ≤ eps      // includes i itself
 6      if |N| < MinPts:
 7          label[i] ← 0                               // noise, for now
 8          continue
 9      k ← k + 1                                      // i is core: new cluster
10      label[i] ← k
11      queue ← N without i
12      while queue is not empty:
13          q ← remove the first element of queue
14          if label[q] = 0: label[q] ← k              // noise becomes border
15          if label[q] is defined: continue
16          label[q] ← k
17          Nq ← all j with distance(P[q], P[j]) ≤ eps
18          if |Nq| ≥ MinPts:                          // q is core: keep growing
19              add Nq to queue
20  return label
```

## Time complexity

Every point needs one neighbour search.

| Method | Cost |
| --- | --- |
| Compare every pair of points | \(O(n^2)\) distance calculations |
| Spatial index (for example an R\*-tree or k-d tree) | Often much faster in low dimensions with a suitable ε, but still \(O(n^2)\) in the worst case |

Storing a full distance matrix takes \(O(n^2)\) memory. Computing neighbours when
they are needed avoids that.

## Does the order of the points matter?

- **Core points and noise points:** no. Which points are core, which core points
  belong together, and which points end up as noise are the same for every order.
- **Border points:** sometimes. If a border point lies within ε of core points
  from two clusters, it joins the cluster that reaches it first.
- **Cluster numbers** depend on the order, but they are only names.

## Strengths

- **No K needed.** The number of clusters follows from the data and the
  parameters.
- **Clusters of any shape**, such as curves, rings and long chains.
- **Noise is built in.** Isolated points are left out, not forced into a
  cluster.
- **Few parameters**, both with a clear geometric meaning.

## Limitations

- **Different densities.** One ε applies to the whole dataset. If one cluster is
  tight and another is loose, a small ε turns the loose one into noise, and a
  large ε can merge tight clusters that are close together. OPTICS and
  [HDBSCAN](hdbscan.md) were designed for this problem.
- **Sensitive to ε.** As the table above shows, a modest change can split or
  merge clusters.
- **Many dimensions.** Distances become more alike as the number of features
  grows, which makes a useful ε hard to find.
- **Cost.** Neighbour search can take \(O(n^2)\) time.
- **No cluster centre.** DBSCAN gives labels, not centroids, and it has no
  built-in rule for assigning new points.

## DBSCAN and K-Means compared

| Question | K-Means | DBSCAN |
| --- | --- | --- |
| What do you choose? | K | ε and MinPts |
| Cluster shape | Roughly round | Any shape |
| Isolated points | Assigned to a cluster | Can be marked as noise |
| Cluster centre | A centroid | None |
| Random start? | Usually yes | No |
| Clusters of different density | Can also struggle | Struggles with a single ε |

Neither is always better. K-Means suits compact groups when K is known. DBSCAN
suits irregular shapes and data with outliers, when the clusters have similar
density.

## Key takeaways

- **ε** is the radius and **MinPts** is the count, with the point itself included.
- Neighbours satisfy \(d \le \varepsilon\).
- **Core** points grow clusters, **border** points only join, and **noise** stays
  out.
- A chain of core points can connect points that are far apart.
- The result depends strongly on ε, and one ε must suit every cluster.

## Check your understanding

1. In the example, \(d(A, B) \approx 3.16 > 2\). Why are A and B in the same
   cluster?
2. Why can MinPts = 2 never produce a border point?
3. With ε = 2 and MinPts = 3, why are E and F noise although they are neighbours?
4. A point has 3 neighbours within ε, not counting itself. Is it core when
   MinPts = 4?
5. With MinPts = 3, suppose the algorithm visits C first. What happens to C?

??? success "Answers"
    1. D is core and lies within ε of both, so the chain A → D → B connects them.
    2. A border point needs a core neighbour. But one neighbour plus the point
       itself already gives a count of 2, which makes the point core.
    3. Each has a count of 2, so neither is core, and there is no core point
       within ε of them.
    4. Yes. Counting itself, it has 4 points, and \(4 \ge 4\).
    5. C has a count of 2, so it is first marked as noise. Later A, a core point,
       reaches it, and C becomes a border point of A's cluster.

## Learning resources

- [scikit-learn: `DBSCAN` reference](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.DBSCAN.html):
  the parameters `eps` and `min_samples`, and the label `-1` for noise.
- [scikit-learn user guide: DBSCAN](https://scikit-learn.org/stable/modules/clustering.html#dbscan):
  core samples, the role of both parameters, and how the order of the data can
  affect border points.
- [K-Means Clustering: Theory and Intuition](k-means-clustering.md): the MLVerse
  lesson on centroid-based clustering, useful for comparison.

## References

1. Ester, M., Kriegel, H.-P., Sander, J., and Xu, X. (1996). A density-based
   algorithm for discovering clusters in large spatial databases with noise.
   *Proceedings of the 2nd International Conference on Knowledge Discovery and
   Data Mining (KDD-96)*, 226–231.
2. Sander, J., Ester, M., Kriegel, H.-P., and Xu, X. (1998). Density-based
   clustering in spatial databases: The algorithm GDBSCAN and its applications.
   *Data Mining and Knowledge Discovery*, 2(2), 169–194.
3. Ankerst, M., Breunig, M. M., Kriegel, H.-P., and Sander, J. (1999). OPTICS:
   Ordering points to identify the clustering structure. *Proceedings of the 1999
   ACM SIGMOD International Conference on Management of Data*, 49–60.
4. Campello, R. J. G. B., Moulavi, D., and Sander, J. (2013). Density-based
   clustering based on hierarchical density estimates. *Advances in Knowledge
   Discovery and Data Mining (PAKDD 2013)*, 160–172.
5. Schubert, E., Sander, J., Ester, M., Kriegel, H.-P., and Xu, X. (2017). DBSCAN
   revisited, revisited: Why and how you should (still) use DBSCAN. *ACM
   Transactions on Database Systems*, 42(3), Article 19.
